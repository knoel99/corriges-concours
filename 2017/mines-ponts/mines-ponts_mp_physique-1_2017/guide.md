# Mines-Ponts MP — Physique 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment un dipôle peut-il avoir, à chaque instant, une tension proportionnelle au courant, sans pour autant être un résistor ? La clef de l'épreuve est de suivre le **coefficient de proportionnalité** : pour le memristor, il dépend d'une grandeur que le courant a modifiée au cours du temps.

L'épreuve comporte 28 questions en 3 h, sans calculatrice. On peut organiser le travail en quatre blocs :

| Bloc | Objet | Outils |
|---|---|---|
| I.A, Q1–Q9 | Construire le quatrième dipôle et lire sa caractéristique | Différentielles, intégration d'une sinusoïde, lecture de pentes |
| I.B, Q10–Q17 | Passer du mouvement d'un porteur au modèle du conducteur | Loi de Newton, relaxation, impédance complexe, puissance |
| II, Q18–Q23 | Identifier la grandeur physique qui porte la mémoire du film | Résistances en série, mobilité, charge algébrique |
| III, Q24–Q28 | Tester une hypothèse de conduction directionnelle | États stationnaires, raccordement d'ondes, courants de probabilité |

**Organisation possible :** 40 min pour I.A, 45 min pour I.B, 45 min pour II, 40 min pour III et 10 min de vérification. Les relations de Q1–Q3, les passages local-global de Q12 et Q16 et les ondes planes de Q24–Q25 sont accessibles indépendamment des lectures graphiques. Les difficultés portent davantage sur les interprétations : quelle pente lit-on ? Quelle charge compte-t-on ? Quelle énergie garde-t-on fixe lorsqu'on inverse le sens d'incidence ?

## Partie I — Généralités sur les memristors

### I.A — Le quatrième dipôle

Dans ce bloc, $q$ est la charge algébrique transportée à travers une borne du dipôle depuis une origine choisie. Le flux $\phi$ est défini dans le problème par l'intégrale de la tension : on peut donc l'utiliser comme variable de circuit même lorsqu'il n'y a pas de bobinage.

### Q1
> [!INDICATION]
> Partir de la définition d'un débit. Pour les dipôles, identifier les grandeurs reliées par la résistance, la capacité et l'inductance.

> [!INDICATION]
> Pour la bobine, employer le flux propre lié au courant ; pour le résistor, différencier sa loi à résistance constante.

#### Solution

Si un courant positif entre par la borne de référence pendant $\mathrm dt$, la charge comptée dans ce sens augmente. La première relation du graphe est donc $\mathrm dq=i\,\mathrm dt$. Les trois relations de composants complètent le tableau :

| Variables | Relation différentielle | Coefficient et unité |
|---|---|---|
| Charge et temps | $\mathrm dq=i\,\mathrm dt$ | Intensité algébrique $i$, en $\mathrm A$ |
| Tension et courant du résistor | $\mathrm du=R\,\mathrm di$ | Résistance $R$, en $\mathrm{V/A}$, soit $\Omega$ |
| Flux propre et courant de la bobine | $\mathrm d\phi=L\,\mathrm di$ | Inductance $L$, en $\mathrm{Wb/A}$, soit $\mathrm H$ |
| Charge d'une armature et tension du condensateur | $\mathrm dq=C\,\mathrm du$ | Capacité $C$, en $\mathrm{C/V}$, soit $\mathrm F$ |

On a utilisé $u=Ri$ pour le résistor et $q=Cu$ pour le condensateur avec les orientations correspondantes. Pour la bobine idéale, la variation de flux propre donne la tension $L\,\mathrm di/\mathrm dt$ en convention récepteur.

### Q2
> [!INDICATION]
> Faire varier la borne supérieure de l'intégrale qui définit le flux.

#### Solution

Entre deux dates voisines, la variation du flux est l'intégrale de la tension sur ce petit intervalle. On a donc exactement, sous forme différentielle,

$$\boxed{\mathrm d\phi=u\,\mathrm dt}$$

Ainsi $u$ est en volts et $\phi$ en volts-secondes, ou webers. Le signe est fixé par la définition de l'énoncé ; on ne calcule pas ici une force électromotrice d'orientation opposée à la tension réceptrice.

### Q3
> [!INDICATION]
> Former le quotient des unités du flux et de la charge. Pour l'interpréter, faire apparaître des dérivées temporelles.

#### Solution

L'unité de $M=\mathrm d\phi/\mathrm dq$ est le weber par coulomb. Un weber vaut un volt-seconde et un coulomb un ampère-seconde : il reste donc **un volt par ampère, c'est-à-dire un ohm**.

La dérivation de la loi de comportement rend cette unité naturelle :

$$\begin{aligned}
u(t)&=\frac{\mathrm d\phi}{\mathrm dt},\\
&=\frac{\mathrm d\phi}{\mathrm dq}\frac{\mathrm dq}{\mathrm dt},\\
&=M(q(t))\,i(t).
\end{aligned}$$

Cette relation reste valable lorsque $i=0$ si $M$ est finie : pour l'établir, on n'a pas divisé par le courant.

### Q4
> [!INDICATION]
> Repartir des lois de Kirchhoff plutôt que d'appliquer directement une formule d'association. Quelle grandeur est commune aux deux composants ?

> [!INDICATION]
> Après avoir combiné les lois de tension, préciser si les arguments des deux memristances sont nécessairement les mêmes.

#### Solution

En **série**, le même courant traverse les deux éléments. La somme des tensions est $M_1(q_1)i+M_2(q_2)i$. Le coefficient du courant est donc

$$\boxed{M_{\mathrm s}=M_1(q_1)+M_2(q_2)}$$

Les charges $q_1$ et $q_2$ ont reçu le même accroissement depuis le début de l'expérience ; elles peuvent différer par leurs valeurs initiales.

En **parallèle**, chaque dipôle subit la même tension $u$. Les contributions au courant total sont $u/M_1$ et $u/M_2$. Les inverses des memristances s'ajoutent, soit

$$\boxed{M_{\mathrm p}=\frac{M_1(q_1)M_2(q_2)}{M_1(q_1)+M_2(q_2)}}$$

Cette fois, les accroissements de $q_1$ et $q_2$ s'ajoutent pour former la charge totale. C'est l'intégrale de $u$, donc l'accroissement de flux, qui est identique dans les deux branches.

> [!PIEGE]
> La formule du parallèle ressemble à celle des résistors, mais substituer la charge **totale** dans chacune des deux fonctions $M_k$ serait en général faux.

### Q5
> [!INDICATION]
> Une primitive du courant ne suffit pas : utiliser l'état du dipôle à la date de mise en route.

> [!INDICATION]
> Pour le tracé, prendre la phase pour abscisse et choisir une échelle de charge qui rende les ordonnées comparables. Repérer les changements de signe du courant.

#### Solution

Pour $t<0$, la charge est constante, donc nulle compte tenu de $q(0)=0$. Pour $t\geq0$,

$$\begin{aligned}
q(t)&=\int_0^t i_0\sin(\omega t')\,\mathrm dt',\\
&=\frac{i_0}{\omega}(1-\cos\omega t).
\end{aligned}$$

Notons $\theta=\omega t$ et $Q=i_0/\omega$. La courbe de $i/i_0$ est la sinusoïde $\sin\theta$. Celle de $q/Q$ est un cosinus retourné puis relevé d'une unité. Voici les points d'appui du tracé commun :

| $\theta$ | $0$ | $\pi/2$ | $\pi$ | $3\pi/2$ | $2\pi$ |
|---|---:|---:|---:|---:|---:|
| $i/i_0$ | 0 | 1 | 0 | −1 | 0 |
| $q/Q$ | 0 | 1 | 2 | 1 | 0 |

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

Les lettres repèrent les deux courbes normalisées ; `*` indique leur coïncidence. **La charge n'est jamais négative sur ce cycle.** Un courant négatif signifie qu'elle *diminue*, pas nécessairement qu'elle est négative.

### Q6
> [!INDICATION]
> Lire la tangente à la courbe fournie. Distinguer l'ordonnée du flux, le signe de sa pente et la valeur absolue de cette pente.

> [!INDICATION]
> Placer d'abord les zéros de la tension. Sur chaque intervalle restant, situer sa crête ou son creux à l'aide des inflexions du flux.

#### Solution

On veut ajouter $u=\dot\phi$ sur le même axe des temps. La fonction $\phi(q)$ croît avec $q$ : le flux part de zéro, atteint $\phi(2Q)$ au premier maximum de charge, puis redescend à zéro. Le tracé suivant spécifie les deux courbes sur une même base de temps, sans avoir à dériver leur expression trigonométrique :

| Phase | $0$ | entre $0$ et $\pi$ | $\pi$ | entre $\pi$ et $2\pi$ | $2\pi$ |
|---|---|---|---|---|---|
| Flux | minimum, tangente horizontale | monte | maximum, tangente horizontale | descend | minimum, tangente horizontale |
| Tension à tracer | nulle | monte puis redescend, positive | nulle | descend puis remonte, négative | nulle |

Au-delà de $2\pi$ on reproduit le début du tracé. Sur la montée du flux, le maximum de tension est à l'endroit où la montée est la plus rapide. Il se situe **après** la phase $\pi/2$ : jusque-là le courant croît, et le facteur $M(q)=\alpha+\beta q^2$ qui le multiplie continue de croître même au maximum du courant. Sur la descente, le creux se place symétriquement **avant** $3\pi/2$ : à deux phases symétriques autour de $\pi$, la charge est la même mais le courant est opposé.

> [!METHODE]
> Pour contrôler un tracé de dérivée, vérifier aussi les aires : ici l'aire du lobe de tension positif est la montée du flux, celle du lobe négatif est sa variation opposée.

### Q7
> [!INDICATION]
> Choisir une intensité positive inférieure au maximum. Comparer les charges au passage aller et au passage retour, puis les tensions nécessaires.

#### Solution

Pour un courant non nul, $u/i$ est la pente de la **sécante issue de l'origine**. Dans le modèle cubique, elle vaut

$$\boxed{M(q)=\alpha+\beta q^2}$$

Considérons les phases $\theta$ et $\pi-\theta$ avec $0<\theta<\pi/2$. Les courants sont égaux. En revanche, la charge vaut $Q(1-\cos\theta)$ au premier passage et $Q(1+\cos\theta)$ au second. Il faut donc davantage de tension au second passage pour faire circuler la même intensité.

La branche de faible pente $u/i$ représente ainsi un **état conducteur**, l'autre un **état plus résistif**. Ces expressions décrivent un contraste et non un interrupteur idéal : aucune des deux résistances n'est nulle ou infinie.

> [!PIEGE]
> La tangente locale $\mathrm du/\mathrm di$ à une branche quelconque du cycle n'est pas, en général, la résistance $u/i$ : l'état évolue pendant le tracé.

### Q8
> [!INDICATION]
> Identifier la grandeur qui reste à connaître lorsque l'on connaît déjà le courant instantané. Imaginer ensuite une opération d'écriture et une opération de lecture.

#### Solution

Le dédoublement de la caractéristique est une **hystérésis** : le présent courant ne suffit pas à déterminer la tension. Il faut aussi connaître la charge

$$q(t)=q(t_{\mathrm{init}})+\int_{t_{\mathrm{init}}}^{t}i(t')\,\mathrm dt'.$$

Deux histoires différentes peuvent conduire à deux valeurs de $\alpha+\beta q^2$ pour le même courant. Pour **écrire**, on impose des impulsions qui amènent la charge à l'une ou l'autre de deux valeurs donnant des résistances distinctes. On peut affecter un bit à chacune de ces résistances. Pour **lire**, on mesure la tension sous un petit courant d'essai. C'est la charge débitée pendant l'essai qui doit rester assez faible pour ne pas modifier sensiblement l'information.

### Q9
> [!INDICATION]
> Examiner les passages à courant nul sur les deux branches. Puis remplacer le passage instantané par une coupure qui dure : que devient la variable d'état ?

#### Solution

La courbe est **pincée à l'origine**. Lors d'un passage en $(0,0)$, la charge peut être nulle ou égale à $2Q$. Le rapport $u/i$ *au voisinage* de l'origine tend donc, selon la branche, vers $\alpha$ ou vers $\alpha+4\beta Q^2$. Ce sont les pentes des deux tangentes au point commun. Les deux états sont distinguables à la remise sous tension, alors qu'à la coupure la tension et le courant sont identiquement nuls.

Le mécanisme de conservation est explicite : pendant toute la coupure, $\dot q=i=0$, donc $q$, et avec elle $M(q)$, ne change pas. **La mémoire du modèle se conserve sans alimentation.** Un cycle expérimental pincé suggère ce comportement, mais ne mesure pas, à lui seul, une durée de rétention.

### I.B — Conductivité

On change d'échelle et de notation : dans ce bloc, $q$ désigne la charge d'**un porteur**, non la charge cumulée à une borne. La chaîne de calcul va de la vitesse de dérive au courant, puis du champ électrique à la tension.

### Q10
> [!INDICATION]
> Écrire la loi de Newton dans le référentiel du conducteur. Pour résoudre l'équation, chercher d'abord une vitesse constante puis l'évolution de l'écart à cette vitesse.

#### Solution

Les forces prises en compte sont la force électrique $q\vec E_0$ et le frottement moyen $-m\vec v/\tau$. La somme de ces forces est égale à $m\,\mathrm d\vec v/\mathrm dt$, donc

$$\frac{\mathrm d\vec v}{\mathrm dt}+\frac{\vec v}{\tau}=\frac{q}{m}\vec E_0.$$

À vitesse constante, le frottement compense la force électrique. La solution particulière est

$$\boxed{\vec v_{\mathrm{perm}}=\frac{q\tau}{m}\vec E_0}$$

En la retranchant de la solution cherchée, on obtient une équation homogène du premier ordre, d'où

$$\boxed{\vec v(t)=\vec v_{\mathrm{perm}}+\vec K e^{-t/\tau}}$$

La constante vectorielle dépend de l'état initial, sans influer sur le régime final. Pour une expérience en champ constant, attendre quelques $\tau$ est généralement peu exigeant car $\tau$ est un temps microscopique de collision. En revanche, lorsqu'on observe l'établissement du courant à l'échelle de $\tau$, supprimer l'exponentielle ferait précisément disparaître le phénomène étudié.

### Q11
> [!INDICATION]
> Conserver le signe de la charge dans la mobilité telle qu'elle est définie ici. Combien de fois ce signe intervient-il dans le calcul du courant ?

#### Solution

La comparaison de $\vec v_{\mathrm{perm}}$ avec $\mu\vec E_0$ donne la mobilité signée

$$\boxed{\mu=\frac{q\tau}{m}}$$

La mobilité s'exprime en $\mathrm{m^2\,V^{-1}\,s^{-1}}$. Pour obtenir la densité de courant, on multiplie la vitesse moyenne des porteurs par leur charge volumique $nq$ :

$$\begin{aligned}
\vec j_0&=nq\vec v_{\mathrm{perm}},\\
&=\frac{nq^2\tau}{m}\vec E_0.
\end{aligned}$$

La relation entre $\vec j_0$ et $\vec E_0$ est la **loi d'Ohm locale**, de conductivité

$$\boxed{\gamma_0=\frac{nq^2\tau}{m}}$$

Pour des charges négatives, la dérive s'effectue à l'opposé du champ, mais la densité de courant est dans le sens du champ. La conductivité, mesurée en siemens par mètre, est donc bien positive.

### Q12
> [!INDICATION]
> Intégrer le champ électrique le long de l'axe du cylindre et la densité de courant à travers une section droite.

#### Solution

Orientons l'axe dans le sens de référence du courant. Le champ axial étant uniforme, la chute de potentiel est $U_0=E_{0\parallel}\ell$. L'intensité est le flux de la densité de courant à travers une section : $I_0=j_{0\parallel}S$. Ainsi,

$$I_0=\gamma_0\frac{S}{\ell}U_0.$$

Le facteur qui multiplie la tension est la **conductance**. Son inverse est la résistance :

$$\boxed{R_0=\frac{\ell}{\gamma_0 S}}$$

À matériau donné, allonger le chemin accroît la résistance ; augmenter la section la diminue.

### Q13
> [!INDICATION]
> Distinguer la définition d'un composant idéal de l'équation du mouvement qui décrit un matériau réel. Un échelon de champ permet de les comparer.

#### Solution

Le **résistor idéal** est sans mémoire par définition : à l'instant $t$, $u(t)$ est entièrement déterminée par $i(t)$ et la constante $R_0$. Deux histoires conduisant au même courant donnent la même tension.

Pour le **conducteur matériel** soumis à un échelon de champ, le courant est proportionnel à la vitesse de Q10. Il conserve momentanément la trace de la vitesse initiale et n'atteint sa nouvelle valeur qu'après relaxation. Il n'est donc pas exact d'utiliser la loi de proportionnalité instantanée à toutes les échelles de temps. Cette correction n'en fait pas un memristor : en l'absence de champ la vitesse de dérive décroît, au lieu de conserver un état de résistance programmé.

### Q14
> [!INDICATION]
> Transformer l'équation de la vitesse en équation pour la densité de courant. En régime harmonique, comparer l'impédance obtenue à celles de composants en série.

> [!INDICATION]
> Regarder le signe de la partie imaginaire avec la convention temporelle choisie. Pour l'interprétation physique, se demander où de l'énergie peut être stockée dans le mouvement des porteurs.

#### Solution

En multipliant l'équation de Newton par $nq\tau/m$ si elle est écrite pour $m\dot{\vec v}$, on obtient

$$\tau\dot{\vec j}+\vec j=\gamma_0\vec E_1.$$

En notation complexe avec $e^{\mathrm j\omega t}$, la dérivation multiplie l'amplitude complexe par $\mathrm j\omega$. La conductivité complexe vaut alors

$$\gamma(\omega)=\frac{\gamma_0}{1+\mathrm j\omega\tau}.$$

Les mêmes intégrations géométriques qu'en continu donnent $Z=\ell/[S\gamma(\omega)]$. Il vient

$$\boxed{Z=R_0+\mathrm j\omega R_0\tau}$$

Les impédances s'ajoutent : c'est une **résistance $R_0$ en série avec une inductance cinétique $L_{\mathrm c}=R_0\tau$**. Dans le domaine temporel, la tension contient, en plus de $R_0 i$, le terme $L_{\mathrm c}\,\mathrm di/\mathrm dt$. En sinusoïdal, son avance de phase sur l'intensité est donc $\arctan(\omega\tau)$.

- Si $\omega\tau\ll 1$, la relaxation est rapide à l'échelle des variations : $Z\simeq R_0$.
- Si $\omega\tau\gg 1$, la partie inductive domine dans le modèle à champ uniforme.

L'interprétation est mécanique : il faut accélérer les porteurs pour changer le courant. On peut le vérifier sur l'énergie : avec $i=nqSv_\parallel$, l'énergie cinétique de dérive des $nS\ell$ porteurs vaut $L_{\mathrm c}i^2/2$. Il n'est pas nécessaire d'invoquer un bobinage.

### Q15
> [!INDICATION]
> Repartir de la puissance d'une force sur un mobile, puis compter les porteurs dans une unité de volume.

#### Solution

La puissance de la force électrique sur un porteur est son produit scalaire avec la vitesse. En régime permanent :

$$\boxed{\mathcal P_q=q\vec E_0\cdot\vec v_{\mathrm{perm}}=\frac{q^2\tau}{m}\lVert\vec E_0\rVert^2}$$

Il y a $n$ porteurs par unité de volume. Comme $nq\vec v_{\mathrm{perm}}$ est précisément $\vec j_0$, la puissance volumique est

$$\boxed{p_{\mathrm v}=\vec j_0\cdot\vec E_0=\gamma_0\lVert\vec E_0\rVert^2}$$

Elle est en $\mathrm{W\,m^{-3}}$. En régime permanent, l'énergie cinétique moyenne de dérive n'augmente plus : la puissance fournie par le champ compense celle que le frottement retire aux porteurs.

### Q16
> [!INDICATION]
> Intégrer la puissance volumique. Dans le produit obtenu, regrouper les facteurs pour reconnaître une tension et une intensité algébriques.

#### Solution

Dans le cylindre homogène, le produit scalaire est uniforme. L'intégration sur le volume donne

$$\begin{aligned}
p&=\int_{\mathrm{cylindre}}\vec j_0\cdot\vec E_0\,\mathrm dV,\\
&=(j_{0\parallel}S)(E_{0\parallel}\ell).
\end{aligned}$$

Le premier facteur est le courant orienté de l'entrée vers la sortie. Le second est le potentiel à l'entrée moins celui à la sortie, donc la tension en convention récepteur. On obtient **$p=ui$**. Dans l'approximation des régimes lentement variables du sujet, on évalue ces deux grandeurs à la même date pour obtenir la puissance instantanée.

### Q17
> [!INDICATION]
> Conserver l'expression générale de la puissance aux bornes. C'est la loi reliant la tension au courant qui change.

#### Solution

Dans le produit $u(t)i(t)$, on substitue à la tension sa valeur $M(q(t))i(t)$. La puissance reçue est donc

$$\boxed{p(t)=M(q(t))\,i^2(t)}$$

Pour le memristor passif considéré, elle est positive ou nulle, dans un sens du courant comme dans l'autre. En particulier, mémoriser un état n'implique pas de restituer de l'énergie aux bornes : l'état est encore défini lorsque le courant et la puissance sont nuls.

## Partie II — Le memristor des HP Labs

La variable d'état devient observable dans le modèle : c'est la longueur $z$ de la zone dopée. La démarche consiste à établir séparément la loi électrique **à frontière fixe** et la loi de **déplacement de la frontière**, avant de les combiner.

### Q18
> [!INDICATION]
> Imaginer le trajet du courant d'une électrode à l'autre. Que représentent exactement les valeurs $R_{\mathrm{on}}$ et $R_{\mathrm{off}}$ données pour le film entier ?

#### Solution

À section et conductivité données, la résistance est proportionnelle à la longueur. Le tronçon dopé, de longueur $z_0$, a donc une résistance $R_{\mathrm{on}}z_0/\ell$. Le tronçon non dopé, de longueur $\ell-z_0$, a une résistance $R_{\mathrm{off}}(\ell-z_0)/\ell$. Le courant les traverse successivement ; il faut sommer les chutes de tension. Ainsi,

$$\boxed{R_{\mathrm{mem}0}=R_{\mathrm{on}}\frac{z_0}{\ell}+R_{\mathrm{off}}\left(1-\frac{z_0}{\ell}\right)}$$

Le contrôle par les extrémités fixe sans ambiguïté les pondérations : à $z_0=0$ le film est tout entier non dopé, et à $z_0=\ell$ il est tout entier dopé.

### Q19
> [!INDICATION]
> Comparer la loi proposée à celle de la mobilité. Calculer pour cela la chute de tension dans la zone dopée seule, et non dans tout le film.

#### Solution

À une date où $z>0$, la chute de tension dans la région dopée est

$$u_{\mathrm d}=R_{\mathrm{on}}\frac{z}{\ell}i(t).$$

Le champ algébrique dans cette région se déduit en divisant par la longueur $z$ de la région :

$$E_{\mathrm d}=\frac{R_{\mathrm{on}}}{\ell}i(t).$$

Ainsi **$\dot z=\mu E_{\mathrm d}$** : on assimile la vitesse de la limite du dopage à la vitesse de dérive des lacunes d'oxygène de charge positive. Un courant positif fait avancer la frontière vers les $z$ croissants et diminue la résistance ; un courant négatif la fait reculer. En l'absence de courant, la position reste acquise. Le champ identifié n'est généralement pas le champ moyen $u/\ell$ dans tout le dispositif.

### Q20
> [!INDICATION]
> Intégrer la vitesse entre l'état initial et l'état courant. Pour la seconde demande, chercher d'abord la charge nécessaire depuis une position initiale quelconque, puis la position la plus défavorable.

#### Solution

Dans cette question, $q(t)$ est à nouveau une charge de circuit : $q(t)=\int_0^t i(t')\,\mathrm dt'$. Ce n'est pas la charge $+2e$ d'une lacune. L'intégration de la loi de dérive donne

$$\boxed{z(t)=z_0+\frac{\mu R_{\mathrm{on}}}{\ell}q(t)}$$

La conductivité est maximale lorsque la région non dopée disparaît, soit $z=\ell$. Pour atteindre cet état depuis $z_0$, la charge positive à faire passer est

$$q_{\mathrm{vers\,on}}=\frac{\ell(\ell-z_0)}{\mu R_{\mathrm{on}}}.$$

Le trajet le plus long commence à $z_0=0$. On trouve la charge minimale nécessaire dans ce cas :

$$\boxed{Q_{\min}=\frac{\ell^2}{\mu R_{\mathrm{on}}}}$$

L'unité est bien celle d'une charge : $\mu R_{\mathrm{on}}$ s'exprime en $\mathrm{m^2/C}$. La relation intégrée suppose que la frontière n'a pas été poussée au-delà d'une extrémité ; une longueur dopée négative ou supérieure à $\ell$ n'a pas de sens.

### Q21
> [!INDICATION]
> Écrire la résistance comme fonction affine de $z$. De quelle fraction de la longueur totale la frontière avance-t-elle sous l'effet d'une charge donnée ?

#### Solution

À chaque date, le film a pour résistance

$$R(z)=R_{\mathrm{off}}+(R_{\mathrm{on}}-R_{\mathrm{off}})\frac{z}{\ell}.$$

D'après Q20, l'accroissement de $z/\ell$ depuis la préparation est $q/Q_{\min}$. En séparant la valeur initiale de la variation, on obtient

$$\boxed{M(q)=R_{\mathrm{mem}0}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{q}{Q_{\min}}}$$

Le signe moins est physique : faire passer une charge positive rend le film plus conducteur. La grandeur sans dimension qui contrôle l'effet mémoire est

$$\frac{q}{Q_{\min}}=\frac{\mu R_{\mathrm{on}}q}{\ell^2}.$$

Une petite longueur rend ce rapport appréciable même pour une faible charge transportée. À $\mu$ et $R_{\mathrm{on}}$ fixés, diviser la longueur par un facteur donné divise la charge de commutation par le carré de ce facteur. C'est l'intérêt du dispositif nanométrique pour déceler cette modulation.

> [!PIEGE]
> La longueur à considérer est le trajet de la frontière entre les électrodes, ici $\ell=10\,\mathrm{nm}$, et non l'épaisseur de $5\,\mathrm{nm}$ citée pour le film.

### Q22
> [!INDICATION]
> Réutiliser la charge obtenue sous courant sinusoïdal. Pour le flux, choisir la variable d'intégration qui rend la memristance la plus simple.

> [!INDICATION]
> Ne négliger $R_{\mathrm{on}}$ devant $R_{\mathrm{off}}$ que dans une somme ou une différence où ils sont comparés. Vérifier ensuite l'excursion maximale de la frontière.

#### Solution

Posons $\theta=\omega t$ et $Q=i_0/\omega$. Le courant est imposé : le résultat de son intégration ne dépend pas du composant. Il vient

$$\boxed{q(t)=Q(1-\cos\theta)}$$

Le film est initialement non dopé. Avec $R_{\mathrm{mem}0}=R_{\mathrm{off}}$, la loi de Q21 donne, à l'approximation demandée,

$$M(q)\simeq R_{\mathrm{off}}\left(1-\frac{q}{Q_{\min}}\right).$$

On conserve bien $R_{\mathrm{on}}$ dans l'expression de $Q_{\min}$. Pour obtenir le flux, nul initialement, il est plus direct d'intégrer sur la charge que de développer des produits trigonométriques :

$$\begin{aligned}
\phi(t)&=\int_0^{q(t)} M(q')\,\mathrm dq',\\
&\simeq R_{\mathrm{off}}\left[q(t)-\frac{q^2(t)}{2Q_{\min}}\right].
\end{aligned}$$

On en déduit le flux explicite, puis la tension par $u=M(q)i$ :

$$\boxed{\phi(t)\simeq R_{\mathrm{off}}Q(1-\cos\theta)\left[1-\frac{Q}{2Q_{\min}}(1-\cos\theta)\right]}$$

$$\boxed{u(t)\simeq R_{\mathrm{off}}i_0\sin\theta\left[1-\frac{Q}{Q_{\min}}(1-\cos\theta)\right]}$$

**Domaine de la réponse.** La charge maximale au cours de la période est $2Q$. Pour décrire le cycle entier avec la loi linéaire de front, il faut $2Q\leq Q_{\min}$. Sinon $q(t)$ reste connu, mais le calcul de $M$ doit être modifié à partir du moment où la frontière atteint le bord. Même en l'absence de dépassement, l'approximation sur $M$ n'est pas précise en valeur relative près du dopage complet : la résistance exacte du film entièrement dopé est $R_{\mathrm{on}}$, pas zéro.

### Q23
> [!INDICATION]
> Lire les unités des axes avant de comparer les branches. Distinguer ce qu'un cycle permet de tester qualitativement de ce qui exigerait des mesures de pente ou de seuil.

#### Solution

La légende parle d'une courbe $u(i)$, mais les unités placent la tension en abscisse et le courant en ordonnée. Sur ce graphique, une droite joignant l'origine à un point a donc pour pente **la conductance $i/u$**. Pour une même tension non nulle, une branche portant davantage de courant représente l'état le plus conducteur.

Le trait caractéristique à rechercher est une **hystérésis pincée** : les trajets aller et retour diffèrent, tout en revenant au voisinage de $(0,0)$. Le modèle en donne la raison : un passage de courant positif étend la zone conductrice, si bien que le retour peut se faire avec une résistance différente de celle de l'aller ; le sens négatif fait reculer la frontière. Le passage par l'origine est compatible avec des résistances différentes et finies.

C'est un test qualitatif du modèle, non une mesure de la loi affine de Q21. Dans l'extraction fournie, on ne peut pas suivre assez précisément le trait expérimental pour déterminer une tension de commutation, quantifier une dissymétrie ou contrôler la précision du passage par zéro.

## Partie III — Une falaise de potentiel ?

On quitte le modèle de dérive pour une expérience de pensée à une dimension. Une onde arrive de gauche sur une chute d'énergie potentielle. Il faut distinguer trois objets : la fonction d'onde, son amplitude sur chaque trajet et le **flux de probabilité** porté par ce trajet.

### Q24
> [!INDICATION]
> Exploiter le caractère indépendant du temps du potentiel. Substituer la forme d'un état stationnaire du formulaire avant de simplifier.

#### Solution

On cherche un état stationnaire d'énergie $E$, donc

$$\psi(x,t)=\varphi(x)e^{-\mathrm iEt/\hbar}.$$

La dérivation temporelle du facteur exponentiel fait apparaître $-\mathrm iE/\hbar$ ; le membre de gauche de l'équation de Schrödinger vaut donc $E\psi$. Dans la dérivée spatiale seconde, seul $\varphi$ est dérivé. En divisant par le facteur temporel commun, il reste

$$-\frac{\hbar^2}{2m}\varphi''(x)+V(x)\varphi(x)=E\varphi(x).$$

La forme adaptée à la recherche des ondes est

$$\boxed{\varphi''(x)+\frac{2m}{\hbar^2}\bigl[E-V(x)\bigr]\varphi(x)=0}$$

C'est l'énergie **cinétique** $E-V(x)$ qui fixe le caractère oscillant ou évanescent de la solution dans un milieu de potentiel constant.

### Q25
> [!INDICATION]
> Déterminer séparément l'énergie cinétique sur chacun des plateaux de la falaise descendante.

> [!INDICATION]
> Avec le facteur temporel retenu, suivre un point de phase constante pour reconnaître le sens de propagation. De quel côté l'expérience impose-t-elle l'absence d'onde incidente ?

#### Solution

À gauche, on choisit le plateau $V_1=0$. À droite, le plateau est plus bas de $V_0$, donc $V_2=-V_0$. Les énergies cinétiques sont positives des deux côtés. Les nombres d'onde vérifient

$$k_1=\frac{\sqrt{2mE}}{\hbar},$$

$$k_2=\frac{\sqrt{2m(E+V_0)}}{\hbar}.$$

Dans un milieu fixé, la solution est la somme de deux exponentielles de phases spatiales opposées. Pour $e^{\mathrm ikx-\mathrm iEt/\hbar}$, un point de phase constante se déplace vers les $x$ croissants : à gauche il s'agit de l'onde incidente. L'autre exponentielle y représente la réflexion :

$$\boxed{\varphi_1(x)=A e^{\mathrm ik_1x}+B e^{-\mathrm ik_1x}\qquad (x<0)}$$

À droite, on admet une onde qui s'éloigne de l'interface, mais il n'y a pas de source incidente à $+\infty$ :

$$\boxed{\varphi_2(x)=C e^{\mathrm ik_2x}\qquad (x>0)}$$

La chute du potentiel augmente l'énergie cinétique, donc $k_2>k_1$ : la longueur d'onde diminue en transmission.

### Q26
> [!INDICATION]
> Utiliser les deux conditions de raccordement à une discontinuité finie du potentiel. Écrire le système directement pour les rapports à l'amplitude incidente.

#### Solution

La fonction d'onde et sa dérivée première sont continues en $0$ pour cette marche finie. En particulier, l'intégrale de l'équation de Q24 sur un intervalle de largeur tendant vers zéro ne fournit aucun saut de $\varphi'$. L'évaluation des ondes en $0$ donne

$$\begin{aligned}
A+B&=C,\\
k_1(A-B)&=k_2C.
\end{aligned}$$

Le signe moins devant $B$ dans la seconde ligne vient de l'onde qui repart vers la gauche. Divisons par $A$ : la première ligne donne $t=1+r$, que l'on reporte dans $k_1(1-r)=k_2 t$. D'où

$$\boxed{r=\frac{k_1-k_2}{k_1+k_2}}$$

$$\boxed{t=\frac{2k_1}{k_1+k_2}}$$

Ici $r<0$. Cela représente un déphasage de $\pi$ de l'onde réfléchie à l'interface et non un coefficient de probabilité négatif.

### Q27
> [!INDICATION]
> Comparer les courants de probabilité des ondes individuelles. Le facteur qui multiplie le carré du module de l'amplitude est-il le même pour la réflexion et pour la transmission ?

#### Solution

Le courant incident est dirigé vers la droite et a pour valeur $(\hbar k_1/m)|A|^2$. Le courant réfléchi est dirigé vers la gauche et son **module** est $(\hbar k_1/m)|B|^2$. Le rapport de ces deux modules vaut

$$\boxed{R=|r|^2=\frac{(k_1-k_2)^2}{(k_1+k_2)^2}}$$

Le courant transmis est dirigé vers la droite, avec la valeur $(\hbar k_2/m)|C|^2$. La comparaison au courant incident fournit cette fois

$$\boxed{T=\frac{k_2}{k_1}|t|^2=\frac{4k_1k_2}{(k_1+k_2)^2}}$$

Le numérateur de $R+T$ est $(k_1-k_2)^2+4k_1k_2$, égal à $(k_1+k_2)^2$ : toute la probabilité incidente est comptabilisée.

Pour $V_0=8E$, le rapport des énergies cinétiques est $9$, donc celui des nombres d'onde est $3$. On trouve $r=-1/2$ et $t=1/2$, mais des **fractions de courant** très différentes :

$$\boxed{R=\tfrac14}$$

$$\boxed{T=\tfrac34}$$

> [!PIEGE]
> Utiliser $T=|t|^2$ donnerait ici un courant total sortant égal à la moitié du courant incident. Le facteur manquant est un rapport de vitesses, donc de nombres d'onde.

### Q28
> [!INDICATION]
> Refaire l'expérience à énergie totale inchangée en échangeant les deux côtés. Examiner la symétrie du coefficient pertinent pour un transport de particules, et non celle d'une amplitude.

> [!INDICATION]
> Revenir à la différence entre « inverser le courant dans un état donné » et « modifier l'état du film en faisant circuler un courant de sens opposé ».

#### Solution

À la même énergie totale $E>0$, un quanton issu de la droite rencontre d'abord le milieu de nombre d'onde $k_2$, puis celui de nombre d'onde $k_1$. Or $4k_1k_2/(k_1+k_2)^2$ est invariant par échange des indices. **La transmission en courant est la même dans les deux sens**, bien que le coefficient de transmission en amplitude ait changé. Une falaise fixe n'explique donc pas la différence recherchée à énergie totale donnée.

Une autre comparaison serait possible si les particules étaient préparées avec la même **énergie cinétique incidente** $K$ de chaque côté. Pour $0<K<V_0$, la descente permet une propagation transmise ; en montée, le plateau supérieur est inaccessible à une onde propagative, et l'onde évanescente n'y transporte pas de courant vers l'infini. Cette différence ne contredit pas Q27 : les énergies totales de préparation ne sont plus les mêmes. Elle n'introduit d'ailleurs aucun état mémorisé.

Pour le memristor, la différence essentielle est ailleurs. **À frontière fixe**, la loi de Q18 est résistive dans les deux sens. **À frontière mobile**, un courant fait croître la fraction dopée et le courant opposé la réduit : on ne compare plus les mêmes états matériels. Si l'on souhaite en donner une représentation quantique, on peut proposer une barrière associée à la région peu conductrice, de largeur dépendant de $\ell-z(t)$. Une variation de cette largeur modifierait la transmission par effet tunnel. C'est la dépendance au *passé du courant* qui rendrait ce modèle pertinent, pas la seule présence d'un obstacle quantique.

## Bilan

Trois distinctions permettent de retrouver les résultats essentiels :

- **Résistance et pente d'une courbe.** Dans le plan $(i,u)$, la résistance instantanée se lit sur la droite issue de l'origine, pas en général sur la tangente. Dans le plan $(u,i)$, on lit ainsi son inverse.
- **Retard et mémoire permanente.** La vitesse de dérive se relaxe sur le temps $\tau$, d'où une inductance cinétique en régime variable. La frontière du film, elle, s'immobilise à la coupure ; sa position conserve l'intégrale du courant.
- **Amplitude et transport.** Une amplitude transmise doit être convertie en courant de probabilité avant de conclure. C'est cette conversion qui révèle la réciprocité de la falaise à énergie totale fixée.

Pour vérifier une copie, quatre cas limites suffisent à déceler beaucoup d'erreurs : $i=0$ pour la mémoire, $\omega\tau\to0$ pour le conducteur, $z=0$ et $z=\ell$ pour les deux résistances extrêmes. En mécanique quantique, le contrôle correspondant est $R+T=1$.
