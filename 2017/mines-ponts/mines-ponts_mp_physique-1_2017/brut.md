# Mines-Ponts MP — Physique 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 3 h, sans calculatrice. Les 28 questions étudient successivement la définition du memristor (I.A), la conduction électrique et ses limites dynamiques (I.B), un film de dioxyde de titane dont la résistance dépend de la charge qui l'a traversé (II), puis la pertinence d'une explication par une marche de potentiel quantique (III). Les dipôles sont orientés en convention récepteur.

## Partie I — Généralités sur les memristors

### I.A — Le quatrième dipôle

### Q1
#### Solution

Pour des dipôles parfaits à paramètres constants :

| Relation | Forme différentielle | Sens physique et unité du coefficient |
|---|---|---|
| Charge transportée et courant | $\mathrm dq=i\,\mathrm dt$ | $i$ : débit algébrique de charge, en ampères ($\mathrm{C\,s^{-1}}$) |
| Résistor, $u=Ri$ | $\mathrm du=R\,\mathrm di$ | $R$ : résistance, en ohms ($\Omega$) |
| Bobine, $u=L\,\mathrm di/\mathrm dt$ | $\mathrm d\phi=L\,\mathrm di$ | $L$ : inductance propre, en henrys ($\mathrm{Wb\,A^{-1}}$) |
| Condensateur, $q=Cu$ | $\mathrm dq=C\,\mathrm du$ | $C$ : capacité, en farads ($\mathrm{C\,V^{-1}}$) |

### Q2
#### Solution

En différentiant l'intégrale de la tension donnée dans l'énoncé, on obtient la cinquième relation :

$$\boxed{\mathrm d\phi=u\,\mathrm dt}$$

Le coefficient est la tension aux bornes du dipôle, en volts.

### Q3
#### Solution

Le flux s'exprime en volts-secondes et la charge en ampères-secondes. Leur quotient a pour unité **l'ohm** :

$$[M]=\frac{\mathrm{V\,s}}{\mathrm{A\,s}}=\Omega.$$

De fait, en dérivant $\phi(q(t))$ par rapport au temps, on trouve la loi de tension du memristor :

$$\boxed{u(t)=M(q(t))\,i(t)}$$

### Q4
#### Solution

En série, les deux dipôles sont parcourus par le même courant et les tensions s'ajoutent. La tension totale est donc $(M_1+M_2)i$, d'où

$$\boxed{M_{\mathrm s}=M_1+M_2}$$

En parallèle, la tension est commune et les courants s'ajoutent : $i=u/M_1+u/M_2$. Pour des memristances positives,

$$\boxed{M_{\mathrm p}=\frac{M_1M_2}{M_1+M_2}}$$

Chaque $M_k$ est évaluée dans l'état de sa branche. En série, les **variations de charge** sont communes ; en parallèle, ce sont les **variations de flux**, et non les charges, qui sont communes.

### Q5
#### Solution

Posons $Q=i_0/\omega$ et $\theta=\omega t$. La charge est nulle avant l'établissement du courant. Pour $t\geq 0$, l'intégration avec $q(0)=0$ donne

$$\boxed{q(t)=Q(1-\cos\theta)}$$

Tracé commun sur une période, avec deux échelles d'ordonnées : `i` représente $i/i_0$, `q` représente $q/Q$ et `*` un point commun aux courbes normalisées.

```text
 2 |                      q q q
   |                  q q       q q
   |                q               q
   |              q                   q
 1 |          i * i                     q
   |      i i q     i i                   q
   |    i   q           i                   q
   |  i q q               i                   q q
 0 |*-----------------------i-----------------------*  → ωt
   |                          i                   i
   |                            i               i
   |                              i i       i i
-1 |                                  i i i
    0           π/2         π           3π/2        2π
```

La charge augmente de $0$ à $2Q$ pendant l'alternance positive, puis revient à zéro pendant l'alternance négative. Le tracé se répète.

### Q6
#### Solution

La tension est **la pente de la courbe de flux**. Comme $\phi(q)=\alpha q+\beta q^3/3$ est croissante en $q$, le flux suit les variations de la charge. En notant $\phi_m=\phi(2Q)$, le tracé superposé a l'allure suivante :

| $\omega t$ | $0$ | de $0$ à $\pi$ | $\pi$ | de $\pi$ à $2\pi$ | $2\pi$ | de $2\pi$ à $3\pi$ | $3\pi$ |
|---|---|---|---|---|---|---|---|
| $\phi$ | $0$ | croît | $\phi_m$ | décroît | $0$ | croît | $\phi_m$ |
| $u$ | $0$ | lobe positif | $0$ | lobe négatif | $0$ | lobe positif | $0$ |

Les extrema de $u$ se placent aux points de plus forte pente en valeur absolue de $\phi$, et non aux sommets de $\phi$. Le lobe négatif se déduit du positif par symétrie centrale autour de $(\pi/\omega,0)$ dans le plan $(t,u)$.

### Q7
#### Solution

Dans le plan $(i,u)$, la pente de la droite joignant l'origine au point de fonctionnement vaut, pour $i\ne 0$,

$$\frac{u}{i}=M(q)=\alpha+\beta q^2.$$

Pour une même intensité, la branche de faible $u/i$ nécessite peu de tension : le dispositif est **relativement conducteur**. La branche de grand $u/i$ nécessite davantage de tension : le courant y est **limité** à tension donnée. Il ne s'agit pas d'un blocage parfait ; la memristance varie continûment entre $\alpha$ et $\alpha+4\beta Q^2$ sur ce cycle.

### Q8
#### Solution

La caractéristique présente une **hystérésis pincée**. La résistance dépend de la charge algébrique cumulée, donc de l'histoire du courant et non de sa seule valeur à l'instant considéré :

$$q(t)=q(t_0)+\int_{t_0}^{t} i(t')\,\mathrm dt'.$$

On peut écrire une information en faisant passer une impulsion de charge choisie pour préparer une résistance basse ou haute. On la lit en mesurant $u/i$ avec une excitation qui modifie très peu la charge.

### Q9
#### Solution

Les deux branches passent par **la même origine $i=u=0$, avec deux tangentes distinctes** : leurs pentes sont $\alpha$ pour $q=0$ et $\alpha+4\beta Q^2$ pour $q=2Q$. On peut donc supprimer l'alimentation dans des états de résistance différents. Dans le modèle, maintenir $i=0$ impose $\dot q=0$ : la memristance acquise subsiste sans puissance fournie. C'est cette loi d'état, et non le seul passage du tracé par l'origine, qui justifie la non-volatilité.

### I.B — Conductivité

### Q10
#### Solution

Ici $q$ désigne la charge d'un porteur. La loi de Newton, avec la force électrique et le frottement moyen, donne

$$\boxed{\frac{\mathrm d\vec v}{\mathrm dt}+\frac{\vec v}{\tau}=\frac{q}{m}\vec E_0}$$

Pour un champ constant, la solution est

$$\vec v(t)=\frac{q\tau}{m}\vec E_0+\vec K e^{-t/\tau},$$

où $\vec K$ est constante. Ainsi,

$$\boxed{\vec v_{\mathrm{perm}}=\frac{q\tau}{m}\vec E_0}$$

L'hypothèse de régime permanent est peu contraignante pour une mesure macroscopique en champ constant effectuée après plusieurs temps de collision $\tau$. Elle exclut en revanche le transitoire d'établissement.

### Q11
#### Solution

Avec la convention de mobilité **signée** de l'énoncé,

$$\boxed{\mu=\frac{q\tau}{m}}$$

Son unité est $\mathrm{m^2\,V^{-1}\,s^{-1}}$. La densité de courant est la densité de charge mobile multipliée par la vitesse de dérive : $\vec j_0=nq\vec v_{\mathrm{perm}}$. On obtient la **loi d'Ohm locale** $\vec j_0=\gamma_0\vec E_0$, avec

$$\boxed{\gamma_0=\frac{nq^2\tau}{m}}$$

La conductivité, en $\mathrm{S\,m^{-1}}$, est positive quel que soit le signe de $q$.

### Q12
#### Solution

En projetant sur l'axe orienté du cylindre, $U_0=\ell E_{0\parallel}$ et $I_0=Sj_{0\parallel}$. La loi d'Ohm locale donne donc

$$\boxed{R_0=\frac{U_0}{I_0}=\frac{\ell}{\gamma_0 S}}$$

### Q13
#### Solution

**Oui pour le résistor idéal** : la loi $u(t)=R_0i(t)$ ne fait intervenir aucun état antérieur. **Ce n'est qu'une approximation pour le conducteur matériel** : après un échelon de champ, le courant, proportionnel à la vitesse, ne s'établit qu'avec le temps de relaxation $\tau$. La loi instantanée convient lorsque les variations sont lentes devant cette relaxation.

### Q14
#### Solution

En multipliant l'équation de Q10 par $nq\tau$, on obtient

$$\tau\frac{\mathrm d\vec j}{\mathrm dt}+\vec j=\gamma_0\vec E_1.$$

En régime sinusoïdal établi, avec la convention $e^{\mathrm j\omega t}$, la conductivité complexe est $\gamma_0/(1+\mathrm j\omega\tau)$. En passant du champ à la tension et de la densité de courant au courant :

$$\boxed{Z=R_0(1+\mathrm j\omega\tau)}$$

C'est un résistor $R_0$ **en série** avec une inductance $L_{\mathrm c}=R_0\tau$. La tension est en avance de $\arctan(\omega\tau)$ sur le courant. Pour $\omega\tau\ll1$, on retrouve $Z\simeq R_0$ ; pour $\omega\tau\gg1$, la réponse est principalement inductive dans ce modèle. Cette inductance traduit l'inertie des porteurs.

### Q15
#### Solution

La puissance de la force électrique sur un porteur en régime permanent est

$$\boxed{\mathcal P_q=q\vec E_0\cdot\vec v_{\mathrm{perm}}=\frac{q^2\tau}{m}\lVert\vec E_0\rVert^2}$$

La puissance volumique s'obtient en multipliant par $n$ :

$$\boxed{p_{\mathrm v}=\vec j_0\cdot\vec E_0=\gamma_0\lVert\vec E_0\rVert^2}$$

Elle est positive, en $\mathrm{W\,m^{-3}}$ ; en régime permanent elle est dissipée par effet Joule.

### Q16
#### Solution

Les champs étant axiaux et uniformes, la puissance reçue par le volume $S\ell$ vaut

$$p=(E_{0\parallel}\ell)(j_{0\parallel}S).$$

Les deux facteurs sont précisément la tension et l'intensité en convention récepteur. Ainsi **$p=ui$**, relation applicable instantanément dans l'approximation des régimes lentement variables indiquée.

### Q17
#### Solution

En utilisant la loi de Q3 dans l'expression de la puissance reçue,

$$\boxed{p(t)=M(q(t))\,i^2(t)}$$

Elle est non négative pour une memristance positive et s'annule lorsque le courant est coupé.

## Partie II — Le memristor des HP Labs

### Q18
#### Solution

Chaque région occupe toute la section du film ; les deux résistances sont en série. La résistance d'une région homogène est proportionnelle à sa longueur, d'où

$$\boxed{R_{\mathrm{mem}0}=R_{\mathrm{on}}\frac{z_0}{\ell}+R_{\mathrm{off}}\left(1-\frac{z_0}{\ell}\right)}$$

### Q19
#### Solution

Pour une zone dopée de longueur $z>0$, la chute de tension vaut $R_{\mathrm{on}}(z/\ell)i$. Le champ algébrique dans cette zone est donc $E_{\mathrm d}=R_{\mathrm{on}}i/\ell$. La relation proposée est **une loi de dérive**, $\dot z=\mu E_{\mathrm d}$ : la frontière se déplace à la vitesse des lacunes positives. Un courant positif étend la zone dopée, un courant négatif la réduit et un courant nul laisse la frontière immobile.

### Q20
#### Solution

En notant $q(t)$ la charge algébrique ayant circulé depuis $t=0$, l'intégration donne

$$\boxed{z(t)=z_0+\frac{\mu R_{\mathrm{on}}}{\ell}q(t)}$$

Cette loi s'applique tant que la frontière reste dans le film. L'état le plus conducteur correspond à $z=\ell$ ; la charge à faire passer dans le sens positif est alors $\ell(\ell-z_0)/(\mu R_{\mathrm{on}})$. Elle est maximale pour $z_0=0$. La charge minimale assurant la commutation depuis cet état le plus défavorable est

$$\boxed{Q_{\min}=\frac{\ell^2}{\mu R_{\mathrm{on}}}}$$

### Q21
#### Solution

En substituant $z(t)$ à $z_0$ dans la loi des résistances en série, on trouve

$$\boxed{M(q)=R_{\mathrm{mem}0}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{q}{Q_{\min}}}$$

La variation de la fraction dopée est $q/Q_{\min}$. À mobilité et $R_{\mathrm{on}}$ donnés, elle est proportionnelle à $1/\ell^2$ pour une même charge. **Une longueur nanométrique permet donc une modulation notable de la résistance avec une faible charge de commande.**

### Q22
#### Solution

Posons à nouveau $\theta=\omega t$ et $Q=i_0/\omega$. L'intégration du courant donne exactement

$$\boxed{q(t)=Q(1-\cos\theta)}$$

Avec $z_0=0$, la résistance initiale vaut $R_{\mathrm{off}}$. Pour $R_{\mathrm{off}}\gg R_{\mathrm{on}}$, on prend $M(q)\simeq R_{\mathrm{off}}(1-q/Q_{\min})$. En intégrant $\mathrm d\phi=M(q)\,\mathrm dq$ depuis $\phi(0)=0$, puis en utilisant $u=M(q)i$, on obtient

$$\boxed{\phi(t)\simeq R_{\mathrm{off}}Q(1-\cos\theta)\left[1-\frac{Q}{2Q_{\min}}(1-\cos\theta)\right]}$$

$$\boxed{u(t)\simeq R_{\mathrm{off}}i_0\sin\theta\left[1-\frac{Q}{Q_{\min}}(1-\cos\theta)\right]}$$

La loi de déplacement sans saturation est utilisable sur tout le cycle si $2Q\leq Q_{\min}$. Près du dopage complet, il faut conserver $R_{\mathrm{on}}$ pour décrire la résistance résiduelle.

### Q23
#### Solution

Les unités indiquent que le **courant est en ordonnée** et la tension en abscisse. La signature à comparer au modèle est une **boucle d'hystérésis pincée à l'origine** : à même tension non nulle, deux courants selon le trajet correspondent à deux états de la frontière. La branche de grand $|i/u|$ est la plus conductrice. Le modèle explique le retour à tension et courant nuls sans imposer le retour à la même résistance. Le trait expérimental est mal restitué dans l'extrait : on ne peut en tirer de pentes chiffrées ni vérifier la forme exacte du pincement.

## Partie III — Une falaise de potentiel ?

### Q24
#### Solution

Pour un état stationnaire, on pose $\psi(x,t)=\varphi(x)e^{-\mathrm iEt/\hbar}$. La dérivée temporelle fournit le facteur $-\mathrm iE/\hbar$. Après simplification du facteur temporel dans l'équation de Schrödinger,

$$\boxed{\varphi''(x)+\frac{2m}{\hbar^2}\bigl[E-V(x)\bigr]\varphi(x)=0}$$

### Q25
#### Solution

Pour la falaise descendante, on prend $V_1=0$ à gauche et $V_2=-V_0$ à droite. Les nombres d'onde sont réels :

$$k_1=\frac{\sqrt{2mE}}{\hbar},$$

$$k_2=\frac{\sqrt{2m(E+V_0)}}{\hbar}.$$

L'onde incidente et l'onde réfléchie sont présentes à gauche. À droite, il n'y a pas d'onde incidente issue de $+\infty$. Avec la convention temporelle de Q24 :

$$\boxed{\varphi_1(x)=A e^{\mathrm ik_1x}+B e^{-\mathrm ik_1x}\qquad (x<0)}$$

$$\boxed{\varphi_2(x)=C e^{\mathrm ik_2x}\qquad (x>0)}$$

### Q26
#### Solution

La marche est finie : $\varphi$ et $\varphi'$ sont continues en $0$. Les raccordements donnent

$$\begin{aligned}
A+B&=C,\\
k_1(A-B)&=k_2 C.
\end{aligned}$$

En résolvant pour $r=B/A$ et $t=C/A$, on trouve

$$\boxed{r=\frac{k_1-k_2}{k_1+k_2}}$$

$$\boxed{t=\frac{2k_1}{k_1+k_2}}$$

### Q27
#### Solution

Le courant algébrique d'une onde plane d'amplitude $D$ vaut $\pm(\hbar k/m)|D|^2$. Le rapport des modules des courants réfléchi et incident est donc

$$\boxed{R=|r|^2=\frac{(k_1-k_2)^2}{(k_1+k_2)^2}}$$

Pour la transmission, le nombre d'onde change :

$$\boxed{T=\frac{k_2}{k_1}|t|^2=\frac{4k_1k_2}{(k_1+k_2)^2}}$$

On vérifie $R+T=1$. Pour $V_0=8E$, l'énergie cinétique à droite est $9E$, donc $k_2=3k_1$. Les coefficients, sans dimension, valent **$R=1/4$ et $T=3/4$**.

### Q28
#### Solution

**À même énergie totale $E>0$, une falaise fixe ne convient pas.** Inverser le sens d'incidence échange $k_1$ et $k_2$, ce qui ne change ni $R$ ni $T$. Si l'on imposait plutôt la même énergie **cinétique incidente** inférieure à $V_0$ de chaque côté, la montée ne donnerait pas d'onde transmise propagative, contrairement à la descente ; on comparerait alors des énergies totales différentes, sans expliquer la mémoire.

Pour le film, il faut faire intervenir **un état modifié par le courant** : à $z$ fixé, la résistance de Q18 est la même dans les deux sens, mais les deux sens déplacent la frontière en sens opposés. Une proposition quantique serait une barrière dont la largeur dépend de la longueur non dopée $\ell-z(t)$ : sa transmission, éventuellement par effet tunnel, dépendrait ainsi de l'histoire du dispositif.

## Bilan

La relation $u=M(q)i$ explique à la fois la dissipation et les deux résistances possibles à courant nul, distinguées par l'histoire du courant. Le film de titane oxydé en donne un modèle où la position de la frontière mémorise cette histoire. Ni l'inertie des porteurs, qui produit un retard relaxant, ni une falaise de potentiel fixe, dont la transmission est réciproque à énergie donnée, ne suffisent à expliquer cette mémoire.
