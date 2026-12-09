# Mines-Ponts PSI — Physique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2023 (durée 4 h, **calculatrice interdite**), intitulée « Planche à voile et vagues ». Le sujet comporte **deux parties totalement indépendantes et 30 questions** :

- **Partie I — Étude de la planche à voile** (Q1–Q14) : un modèle cinétique élémentaire de la force du vent sur la voile en vent arrière (Q1–Q6), puis la navigation « au près » modélisée comme un profil d'aile (portance + traînée, Q7–Q11) équilibrée par la résistance de l'eau sur la planche et sa dérive (Q8–Q14) ;
- **Partie II — Physique des vagues** (Q15–Q30) : établissement des équations de la dynamique des fluides et des conditions aux limites (Q15–Q20), puis théorie de la « vague linéaire » par séparation des variables (Q21–Q27), et enfin réfraction et amplitude à l'abord d'un changement de profondeur (Q28–Q30).

**Notions mobilisées** : quantité de mouvement et chocs, changement de référentiel (vent apparent), principe fondamental de la dynamique, mécanique des fluides parfaits incompressibles (conservation de la masse, équation d'Euler, théorème de Bernoulli, potentiel des vitesses, équation de Laplace), ondes progressives sinusoïdales (relation de dispersion, vitesses de phase et de groupe, interférences/battements), conservation de l'énergie d'une onde.

**Difficulté et gestion du temps** : 4 h pour 30 questions, soit 8 minutes par question en moyenne. La partie I est calculatoire mais guidée ; la partie II est plus conceptuelle (Q15–Q20 sont des questions de cours à rédiger soigneusement, Q21–Q26 enchaînent des calculs standards, Q27–Q30 demandent du recul physique). **Questions abordables à ne pas manquer** : Q1–Q3 (choc élémentaire), Q5–Q6 (vent apparent, vitesse limite), Q7, Q11 (inégalités simples), Q15–Q18 (cours), Q24–Q26 (dispersion et vitesses), Q28 (Snell). **Questions plus délicates** : Q4 (géométrie 2D de la vue de face), Q10 (bilan vectoriel avec deux décompositions orthogonales), Q12–Q14 (optimisation), Q30 (conservation du flux d'énergie avec réfraction). **Conseil de rédaction** : en Q15–Q20, poser explicitement le bilan ou le torseur avant d'écrire l'équation ; en Q24, vérifier le signe de la condition dynamique en exigeant $\omega^2>0$ ; les applications numériques se limitent à Q4 ($\theta_d$ pour $\alpha=60°$), à 2 chiffres significatifs.

**Limite de la source** : dans l'extraction texte, les figures 1 à 4 sont des images non lisibles. Pour les questions qui s'y appuient (géométrie de la voile en Q4, schéma à compléter de la figure 3 en Q8, profil des battements en Q27), la méthode est donnée et le résultat déductible du texte est indiqué ; la limite est signalée dans la revue.

## Partie I.A — Navigation par vent arrière

Cette sous-partie construit un modèle cinétique de la propulsion vélique en vent arrière : des particules d'air viennent frapper une voile perpendiculaire au vent et lui cèdent leur quantité de mouvement (Q1–Q3), on en déduit la géométrie de la voile pour un déplacement en ligne droite (Q4), puis on remplace ce modèle par la loi phénoménologique (1) avec vent apparent et on équilibre par la traînée de l'eau (Q5–Q6). **Rappels de cours** : dans un choc, la force moyenne vaut l'impulsion divisée par la durée ; la densité volumique de nombre vaut $n = \rho/m$ ; le nombre de particules contenues dans un cylindre de base $S$ et de longueur $v\tau$ vaut $n S v\tau$. En vent arrière, la voile est perpendiculaire au vent : le choc est frontal et la force est dirigée selon $\vec{e}_x$.

### Q1
> [!INDICATION]
> Quelles particules frappent la voile pendant le temps $\tau$ ? Penser au volume balayé par le vent devant la voile.

> [!INDICATION]
> Relier la densité volumique de nombre $n$ des particules à la masse volumique $\rho_a$ et à la masse $m$ d'une particule.

#### Solution
Les particules d'air, de masse $m$ et de vitesse $\vec{v}_v = v_v\vec{e}_x$, ont pour densité volumique de nombre $n = \rho_a/m$. Pendant un temps $\tau$, toutes les particules contenues dans le cylindre de base $S$ (la voile) et de longueur $v_v\tau$ côté amont heurtent la voile :

$$\boxed{N = \frac{\rho_a\,S\,v_v\,\tau}{m}}$$

> [!METHODE]
> Flux de particules à travers une surface : compter les particules dans le cylindre de base la surface et de longueur $v\tau$.

### Q2
> [!INDICATION]
> Quelle impulsion la voile reçoit-elle d'une particule qui s'y arrête ? Quelle hypothèse sur la durée du choc ?

> [!INDICATION]
> Force moyenne = variation de quantité de mouvement divisée par la durée du transfert.

#### Solution
Hypothèses : la collision dure le temps $\tau$ ; la particule cède intégralement sa quantité de mouvement à la voile (choc parfaitement mou) ; on néglige la pesanteur pendant le choc. La particule arrive avec $m v_v\vec{e}_x$ et repart avec une quantité de mouvement nulle ; l'impulsion cédée à la voile vaut $m v_v\vec{e}_x$, d'où :

$$\boxed{\vec{f} = \frac{m v_v}{\tau}\,\vec{e}_x}$$

### Q3
> [!INDICATION]
> Sommer les $N$ forces élémentaires.

#### Solution
La force propulsive totale est $\vec{F} = N\vec{f}$ :

$$\vec{F} = \frac{\rho_a S v_v \tau}{m}\times\frac{m v_v}{\tau}\vec{e}_x$$

$$\boxed{\vec{F} = \rho_a S v_v^2\,\vec{e}_x}$$

> [!PIEGE]
> Ne pas confondre $v_v$ (vent réel) et la vitesse relative : ici la voile est supposée fixe, le modèle s'applique tel quel.

### Q4
> [!INDICATION]
> Quelle est l'aire d'un triangle dont deux côtés de longueur $a$ font un angle $\alpha$ ?

> [!INDICATION]
> En vue de face (repère $(O,\vec{e}_y,\vec{e}_z)$), écrire les coordonnées des deux sommets autres que $O$ en fonction de $a$, $\alpha$, $\theta$, puis déterminer où la verticale passant par $O$ coupe le côté opposé.

> [!INDICATION]
> La partie grisée est un triangle de sommet $O$ ; son aire vaut $S$ fois le rapport des bases sur la même droite. La répartition symétrique de la force uniforme signifie que les deux parties ont même aire ($S_0 = S/2$).

#### Solution
La voile est un triangle isocèle dont les deux côtés de longueur $a$ font l'angle au sommet $\alpha$ :

$$S = \frac{1}{2}a^2\sin\alpha$$

En vue de face, avec le mât $OA$ incliné de $\theta$ par rapport à la verticale (mât vers la gauche, voile à droite), les sommets sont $A = a(-\sin\theta\,\vec{e}_y+\cos\theta\,\vec{e}_z)$ et $B = a\big[(\sin(\alpha+\theta)-\sin\theta)\vec{e}_y+(\cos\theta-\cos(\alpha+\theta))\vec{e}_z\big]$. La verticale $(O,\vec{e}_z)$ coupe $AB$ en $C$ ; la partie grisée est le triangle $OCB$, d'aire $S_0 = S\times(CB/AB)$, et $AC/AB = \sin\theta/\sin(\alpha+\theta)$ :

$$\boxed{S_0 = \frac{1}{2}a^2\sin\alpha\;\frac{\sin(\alpha+\theta)-\sin\theta}{\sin(\alpha+\theta)}}$$

La répartition symétrique ($S_0 = S/2$) correspond à $C$ milieu de $AB$, soit $y_A+y_B = 0$ :

$$\sin(\alpha+\theta_d) = 2\sin\theta_d$$

$$\boxed{\tan\theta_d = \frac{\sin\alpha}{2-\cos\alpha}}$$

Pour $\alpha = 60°$ : $\tan\theta_d = \frac{\sqrt{3}/2}{3/2} = \frac{1}{\sqrt{3}}$, donc

$$\boxed{\theta_d = 30°}$$

> [!METHODE]
> Aire d'une portion de triangle coupée par une droite passant par un sommet : rapport des bases sur la droite qui porte le côté opposé.

> [!PIEGE]
> La force du vent est une pression uniforme : « répartition symétrique de la force » = aires égales, pas périmètres égaux.

### Q5
> [!INDICATION]
> Dans le référentiel de la planche, quelle est la loi de composition des vitesses (Galilée) ?

#### Solution
Le vent apparent est la vitesse du vent relative à la planche :

$$\boxed{\vec{v}_{va} = \vec{v}_v-\vec{v}_p = (v_v-v_p)\,\vec{e}_x}$$

C'est $v_{va}$ qu'il faut utiliser dans la relation (1).

### Q6
> [!INDICATION]
> Mouvement uniforme = résultante des forces nulle. Écrire l'égalité des normes de la force propulsive (avec vent apparent) et de la traînée.

> [!INDICATION]
> Poser $K = \rho_e C_p S_p/(\rho_a C_v S)$, prendre la racine positive, conclure sur la comparaison $v_p$ / $v_v$.

#### Solution
Mouvement uniforme : $\vec{F}_{pro}+\vec{F}_{res} = \vec{0}$, donc (avec $v_p<v_v$) :

$$\frac{1}{2}\rho_a C_v S (v_v-v_p)^2 = \frac{1}{2}\rho_e C_p S_p v_p^2$$

$$K v_p^2 = (v_v-v_p)^2 \ \Rightarrow\ v_p\sqrt{K} = v_v-v_p$$

$$\boxed{v_p = \frac{v_v}{1+\sqrt{K}} = \frac{v_v}{1+\sqrt{\dfrac{\rho_e C_p S_p}{\rho_a C_v S}}}}$$

Comme $\sqrt{K}>0$, $v_p<v_v$ : **la planche ne peut pas dépasser le vent en vent arrière** dans ce modèle.

> [!PIEGE]
> Ne pas oublier que la force propulsive (1) s'exprime avec le vent apparent, pas le vent réel.

## Partie I.B — Navigation « au près »

Ici la planche remonte contre le vent ($\vec{v}_v\cdot\vec{v}_p<0$). On note $\theta\in(0,\pi/2)$ l'angle entre la direction de la planche et la direction opposée au vent. La voile se comporte comme une aile : portance (perpendiculaire au vent apparent) et traînée (selon le vent apparent), relations (3) ; la résistance de l'eau sur la planche et la dérive a deux composantes (4). **Rappels de cours** : vent apparent $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$ ; en mouvement uniforme, le PFD donne $\vec{F}_{pro}+\vec{F}_{res}=\vec{0}$ ; norme d'une somme de deux vecteurs orthogonaux.

### Q7
> [!INDICATION]
> Exprimer $v_{va}^2 = \|\vec{v}_v-\vec{v}_p\|^2$ en fonction de $v_v$, $v_p$ et du produit scalaire $\vec{v}_v\cdot\vec{v}_p$.

> [!INDICATION]
> Signe de $\cos\theta$ sur l'intervalle annoncé : conclure.

#### Solution
$$v_{va}^2 = v_v^2+v_p^2-2\vec{v}_v\cdot\vec{v}_p = v_v^2+v_p^2+2v_v v_p\cos\theta$$

avec $\cos\theta>0$, donc $v_{va}^2 > v_v^2$ :

$$\boxed{v_{va} > v_v}$$

### Q8
> [!INDICATION]
> Vitesse constante = accélération nulle : que dit le PFD sur la résultante des forces ?

> [!INDICATION]
> Sur la figure, $\vec{F}_{res}$ est opposée à $\vec{F}_{pro}$ ; $\vec{v}_v$ et $\vec{v}_p$ se déduisent de $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$.

#### Solution
Le PFD donne $\vec{F}_{pro}+\vec{F}_{res}=\vec{0}$ :

$$\boxed{\|\vec{F}_{res}\| = \|\vec{F}_{pro}\|}$$

Sur la figure 3 (image non lisible dans l'extraction), on trace $\vec{v}_p$ (norme arbitraire), $\vec{v}_v$ tel que $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$, et $\vec{F}_{res}=-\vec{F}_{pro}$ dans le plan horizontal.

### Q9
> [!INDICATION]
> En mouvement uniforme, la composante latérale de $\vec{F}_{pro}$ doit être compensée par une composante latérale de $\vec{F}_{res}$. Que vaut $C_{p,\perp}$ quand $\varepsilon=0$ ?

#### Solution
Si $\varepsilon=0$, alors $C_{p,\perp}(0)=0$ et $\vec{F}_{\perp}=\vec{0}$ : la résistance de l'eau est purement longitudinale, opposée à $\vec{v}_p$, et ne peut compenser la composante de $\vec{F}_{pro}$ perpendiculaire à la trajectoire. **Il faut donc $\varepsilon\neq0$** : la dérive, inclinée par rapport à la direction de déplacement, fournit l'appui latéral.

### Q10
> [!INDICATION]
> $\vec{F}_{por}\perp\vec{F}_{tra}$ et $\vec{F}_k\perp\vec{F}_{\perp}$ : écrire les normes au carré des deux résultantes.

> [!INDICATION]
> L'égalité des normes (Q8) donne $v_{va}^2=\lambda_1 v_p^2$ ; identifier $\lambda_1$ puis réécrire $v_{va}^2$ avec $\theta$.

#### Solution
$$\|\vec{F}_{res}\|^2 = \left(\frac{1}{2}\rho_e S_p v_p^2\right)^2\left(C_{p,k}^2+C_{p,\perp}^2\right)$$

$$\|\vec{F}_{pro}\|^2 = \left(\frac{1}{2}\rho_a S v_{va}^2\right)^2\left(C_{por}^2+C_{tra}^2\right)$$

L'égalité des normes donne $v_{va}^2 = \lambda_1 v_p^2$ avec :

$$\boxed{\lambda_1 = \left(\frac{\rho_e S_p}{\rho_a S}\right)^2\frac{C_{p,k}(\varepsilon)^2+C_{p,\perp}(\varepsilon)^2}{C_{por}^2+C_{tra}^2}}$$

et $v_{va}^2 = v_p^2+v_v^2+2v_p v_v\cos\theta$, d'où la relation (5) :

$$\boxed{v_p^2+v_v^2+2v_p v_v\cos\theta = \lambda_1 v_p^2}$$

> [!METHODE]
> Pour égaler deux vecteurs inconnus en direction, passer aux normes quand on connaît deux décompositions orthogonales.

### Q11
> [!INDICATION]
> Réécrire $\lambda_1$ à partir de (5) sous la forme $1 + (v_v/v_p)^2 + 2(v_v/v_p)\cos\theta$ et conclure avec le signe de $\cos\theta$.

#### Solution
$$\lambda_1 = 1+\left(\frac{v_v}{v_p}\right)^2+2\frac{v_v}{v_p}\cos\theta$$

Si $0<\theta<\pi/2$, $\cos\theta>0$, donc :

$$\boxed{\lambda_1 > 1}$$

### Q12
> [!INDICATION]
> Poser $u=v_p/v_v$ : (5) devient une équation du second degré en $u$. Prendre la racine positive et écrire la condition $u>1$.

> [!INDICATION]
> Après mise en forme, élever au carré et simplifier : il reste une condition linéaire sur $\cos\theta$.

#### Solution
Avec $u=v_p/v_v$ et $c=\cos\theta$ : $(\lambda_1-1)u^2-2cu-1=0$, racine positive :

$$u = \frac{c+\sqrt{c^2+\lambda_1-1}}{\lambda_1-1}$$

$u>1$ équivaut à $\sqrt{c^2+\lambda_1-1} > \lambda_1-1-c$, soit après élévation au carré et simplification $\lambda_1 < 2+2c$ :

$$\boxed{v_p > v_v \iff \cos\theta > \frac{\lambda_1-2}{2}}$$

### Q13
> [!INDICATION]
> À $\lambda_1$ fixé, exprimer $v_p$ en fonction de $\cos\theta$ (Q12) et étudier la monotonie par rapport à $\cos\theta$.

#### Solution
$v_p = v_v\dfrac{\cos\theta+\sqrt{\cos^2\theta+\lambda_1-1}}{\lambda_1-1}$ est croissante en $\cos\theta$ (dérivée $\frac{1}{\lambda_1-1}[1+\frac{\cos\theta}{\sqrt{\cos^2\theta+\lambda_1-1}}]>0$). Le maximum est atteint pour $\theta$ minimal :

$$\boxed{\theta\to0\ \text{(au plus près du vent)},\qquad v_{p,\max}=\frac{v_v(1+\sqrt{\lambda_1})}{\lambda_1-1}=\frac{v_v}{\sqrt{\lambda_1}-1}}$$

### Q14
> [!INDICATION]
> À $\theta$ fixé, étudier la monotonie de $v_p$ comme fonction de $\lambda_1$ (poser $a=\lambda_1-1$).

#### Solution
Avec $a=\lambda_1-1$ et $c=\cos\theta$, $\frac{d}{da}[\frac{c+\sqrt{c^2+a}}{a}] = -\frac{1}{a^2}[\frac{\sqrt{c^2+a}}{2}+c+\frac{c^2}{2\sqrt{c^2+a}}]<0$ : $v_p$ décroît quand $\lambda_1$ croît. Le maximum est pour la plus petite valeur de $\lambda_1$ :

$$\boxed{\lambda_1\to1^+\ \text{(traînée minimale, voile la plus portante)}}$$

Dans le modèle, $v_p\to+\infty$ quand $\lambda_1\to1^+$ : le modèle cesse d'être valable ; en pratique $\lambda_1>1$ et on minimise $\lambda_1$.

#### Compléments de cours — Partie I (propulsion vélique)

**Modèle cinétique de la voile (Q1–Q3).** Si des particules de masse $m$ et de vitesse $v$ frappent perpendiculairement une surface $S$ et s'y arrêtent, la force exercée vaut $F = n S m v^2 = \rho S v^2$, où $n=\rho/m$ est la densité volumique de nombre. C'est un ordre de grandeur : en réalité, l'écoulement autour de la voile (portance, traînée) domine, d'où la loi phénoménologique $F = \frac12\rho_{air} C S v^2$.

**Vent apparent (Q5–Q6).** Dans le référentiel de la planche, $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$. En vent arrière, l'équilibre propulsion/traînée donne $v_p = v_v/(1+\sqrt{K})$ avec $K = \rho_e C_p S_p/(\rho_a C_v S) > 0$, donc $v_p<v_v$ : on ne dépasse pas le vent vent arrière. Au près (Q7–Q14), $v_{va}^2 = v_v^2+v_p^2+2v_v v_p\cos\theta > v_v^2$, ce qui permet $v_p>v_v$ si $\cos\theta>(\lambda_1-2)/2$.

**Aile et dérive (Q8–Q10).** La voile fournit portance (perpendiculaire au vent apparent) et traînée (selon le vent apparent), orthogonales ; côté eau, la planche et la dérive exercent une résistance à deux composantes orthogonales, la composante latérale n'existant que si $\varepsilon\neq0$ (Q9). L'équilibre s'écrit sur les normes : $v_{va}^2=\lambda_1 v_p^2$.

## Partie II.A — Les équations de la vague linéaire

Cette partie établit les équations de la dynamique des fluides pour une surface libre (Q15–Q20), puis linéarise et résout par séparation des variables (Q21–Q26), et termine par les battements de deux ondes (Q27). **Rappels de cours** : conservation de la masse $\partial_t\rho+\vec{\nabla}\cdot(\rho\vec{u})=0$ ; pour un fluide parfait incompressible irrotationnel, $\vec{u}=\vec{\nabla}\varphi$ avec $\Delta\varphi=0$ ; équation d'Euler ; théorème de Bernoulli $p+\frac12\rho u^2+\rho gz=\text{cste}$ en stationnaire ; dérivée particulaire $\frac{D}{Dt}=\partial_t+\vec{u}\cdot\vec{\nabla}$ ; condition de surface libre cinématique et dynamique.

### Q15
> [!INDICATION]
> Faire le bilan de masse dans le volume fixe $dx\,dy\,dz$ pendant $dt$ : variation de masse = flux entrant par les faces.

> [!INDICATION]
> L'invariance selon $y$ annule les flux selon $y$ ; il reste les dérivées selon $x$ et $z$.

#### Solution
$$\frac{\partial\rho}{\partial t}\,d\tau\,dt = -\left[\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z}\right]d\tau\,dt$$

$$\boxed{\frac{\partial\rho}{\partial t}+\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z} = 0}$$

### Q16
> [!INDICATION]
> Si $\rho$ est constante, que devient la relation de Q15 ?

#### Solution
$$\boxed{\frac{\partial u_x}{\partial x}+\frac{\partial u_z}{\partial z} = 0\quad\text{c'est-à-dire}\quad \vec{\nabla}\cdot\vec{u} = \vec{0}}$$

### Q17
> [!INDICATION]
> Injecter $\vec{u}=\vec{\nabla}\varphi$ dans $\vec{\nabla}\cdot\vec{u}=0$.

#### Solution
$$\boxed{\Delta\varphi = \frac{\partial^2\varphi}{\partial x^2}+\frac{\partial^2\varphi}{\partial z^2} = 0}$$

### Q18
> [!INDICATION]
> En irrotationnel, $(\vec{u}\cdot\vec{\nabla})\vec{u}=\vec{\nabla}(u^2/2)$ : montrer que l'équation d'Euler (6) n'a que des gradients, avec $\vec{g}=-g\vec{e}_z$.

> [!INDICATION]
> Quel résultat classique obtient-on en régime stationnaire ?

#### Solution
$$\rho\frac{\partial\vec{u}}{\partial t}+\rho\vec{\nabla}\frac{u^2}{2} = -\rho g\vec{e}_z-\vec{\nabla}p$$

$$\vec{\nabla}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho}\right)=\vec{0}$$

$$\boxed{\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho} = f(t)}$$

En stationnaire : **théorème de Bernoulli**, $p+\frac12\rho u^2+\rho gz=\text{cste}$.

### Q19
> [!INDICATION]
> Un point de la surface libre $z=\eta(x,t)$ y reste : écrire $\frac{D}{Dt}(z-\eta)=0$ avec la dérivée particulaire.

#### Solution
$$\frac{D}{Dt}(z-\eta) = u_z-\frac{\partial\eta}{\partial t}-u_x\frac{\partial\eta}{\partial x} = 0 \ \text{en } z=\eta$$

$$\boxed{u_z(x,z=\eta,t) = \frac{\partial\eta}{\partial t}+u_x\frac{\partial\eta}{\partial x}}$$

### Q20
> [!INDICATION]
> À la surface libre, la pression vaut $p_0$ (tension superficielle négligée). Réécrire l'équation de Q18 en $z=\eta$ avec $f_0=p_0/\rho$.

#### Solution
$$p(x,z=\eta,t)=p_0$$

$$\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+g\eta+\frac{p_0}{\rho}=\frac{p_0}{\rho}$$

$$\boxed{\eta = -\frac{1}{g}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}\right)_{z=\eta}}$$

> [!PIEGE]
> Le signe de la condition dynamique est fixé par la positivité de $\omega^2$ obtenue en Q24.

### Q21
> [!INDICATION]
> Poser $\varphi=X(x,t)Z(z)$ dans l'équation de Laplace et séparer les variables : $X''/X = -Z''/Z = \text{cste}$.

> [!INDICATION]
> La solution en $x$ étant sinusoïdale (onde progressive), la constante vaut $-k^2$ avec $k>0$.

#### Solution
$$\frac{X''}{X} = -\frac{Z''}{Z} = -k^2$$

$$\boxed{\frac{\partial^2 X}{\partial x^2} = -k^2 X \qquad \frac{d^2 Z}{dz^2} = k^2 Z}$$

### Q22
> [!INDICATION]
> Utiliser la condition cinématique linéarisée en $z=0$ avec $\eta=A\cos(kx-\omega t)$.

#### Solution
$$X\,Z'(0) = \frac{\partial\eta}{\partial t} = A\omega\sin(kx-\omega t)$$

$$\boxed{X(x,t)=\sin(kx-\omega t)\qquad\text{et}\qquad \frac{dZ}{dz}\bigg|_{z=0}=A\omega=\text{constante}}$$

### Q23
> [!INDICATION]
> Résoudre $Z''=k^2Z$ avec la condition au fond $Z'(-H)=0$, puis utiliser $Z'(0)=A\omega$.

#### Solution
$Z(z)=C\cosh[k(z+H)]$ satisfait $Z'(-H)=0$. Avec $Z'(0)=kC\sinh(kH)=A\omega$ :

$$\boxed{Z(z)=\xi\,\frac{\cosh[k(z+H)]}{\sinh(kH)}\qquad\text{avec}\qquad \xi=\frac{A\omega}{k}}$$

### Q24
> [!INDICATION]
> Utiliser la condition dynamique linéarisée en $z=0$ (signe assurant $\omega^2>0$) avec $\eta=A\cos(kx-\omega t)$.

#### Solution
$$gA\cos(kx-\omega t) = \omega Z(0)\cos(kx-\omega t)$$

$$gA = \omega\,\frac{A\omega}{k}\coth(kH)$$

$$\boxed{\omega^2 = gk\tanh(kH)}$$

> [!METHODE]
> Relation de dispersion des vagues de gravité : $\omega^2 = gk\tanh(kH)$, limite eau profonde $\omega^2=gk$, limite eau peu profonde $\omega^2=gk^2H$.

### Q25
> [!INDICATION]
> $v_\varphi=\omega/k$ ; discuter les limites $kH\ll1$ et $kH\gg1$ de $\tanh(kH)$.

#### Solution
$$\boxed{v_\varphi=\sqrt{\frac{g}{k}\tanh(kH)}}$$

- $kH\ll1$ : $v_\varphi\simeq\sqrt{gH}$ (non dispersif, toutes les longueurs d'onde à la même vitesse) ;
- $kH\gg1$ : $v_\varphi\simeq\sqrt{g/k}=\sqrt{g\lambda/(2\pi)}$ (dispersif, croît avec $\lambda$).

### Q26
> [!INDICATION]
> $v_g=d\omega/dk$ ; dériver $\omega^2=gk\tanh(kH)$ par rapport à $k$.

> [!INDICATION]
> Mettre le résultat sous la forme $(v_\varphi/n)[1+nkH/\sinh(2kH)]$ et discuter les limites $kH\to0$ et $kH\to\infty$.

#### Solution
$$2\omega\frac{d\omega}{dk}=g\tanh(kH)+gkH\,\mathrm{sech}^2(kH)$$

$$\boxed{v_g=\frac{v_\varphi}{2}\left[1+\frac{2kH}{\sinh(2kH)}\right]\qquad(n=2)}$$

Extrêmes : $kH\to0$ donne $v_g/v_\varphi\to1$ ; $kH\to\infty$ donne $v_g/v_\varphi\to1/2$.

$$\boxed{\frac{1}{2}\le\frac{v_g}{v_\varphi}\le 1}$$

### Q27
> [!INDICATION]
> Utiliser la formule de duplication $\cos a+\cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$.

> [!INDICATION]
> Identifier la porteuse (grande fréquence spatiale) et l'enveloppe (petite fréquence spatiale) ; à $t$ fixé, représenter $\lambda=2\pi/k$ et $\lambda^0=2\pi/k^0$.

#### Solution
$$\eta=2A\cos\left(\frac{k_1+k_2}{2}x-\frac{\omega_1+\omega_2}{2}t\right)\cos\left(\frac{k_1-k_2}{2}x-\frac{\omega_1-\omega_2}{2}t\right)$$

$$\boxed{\eta(x,t)=2A\cos(kx-\omega t)\cos(k^0x-\omega^0t)}$$

avec $k=(k_2-k_1)/2$, $k^0=(k_1+k_2)/2$, $\omega=(\omega_2-\omega_1)/2$, $\omega^0=(\omega_1+\omega_2)/2$ (pour $k_1<k_2$), donc $k<k^0$, $\omega<\omega^0$. À $t$ fixé : porteuse de longueur d'onde $\lambda^0=2\pi/k^0$ modulée par l'enveloppe de longueur d'onde $\lambda=2\pi/k>\lambda^0$ (battements) :

```text
eta
 2A |    __          __          __
    |   /  \        /  \        /  \
  0 |--/----\------/----\------/----\----> x
    |  \    /      \    /      \    /
-2A |   \__/        \__/        \__/
    |<-------- lambda (enveloppe) -------->|
    |   <-- lambda^0 (porteuse) -->        |
```

> [!METHODE]
> Deux ondes de fréquences proches = une porteuse (moyenne) modulée par une enveloppe (demi-différence) ; la vitesse de l'enveloppe est la vitesse de groupe.

## Partie II.B — De l'influence du fond

Cette partie étudie le changement brutal de profondeur en $x=0$ (figure 4) : réfraction par continuité du profil à l'interface (Q28–Q29), puis variation d'amplitude par conservation du flux d'énergie (Q30). **Rappels de cours** : en eau peu profonde, $v_\varphi=v_g=\sqrt{gH}$ et la relation de Snell s'écrit $\sin i/v_\varphi=\text{cste}$ ; l'énergie moyenne d'une vague par unité de surface horizontale vaut $E_m=\frac12\rho g A^2$ et se propage à la vitesse de groupe ; loi de Green en eau peu profonde : $A\propto H^{-1/4}$.

### Q28
> [!INDICATION]
> Les lignes pointillées orthogonales à $\vec{k}$ sont les lignes de phase constante : que représentent-elles physiquement ?

> [!INDICATION]
> Continuité de $\eta$ en $x=0$ pour tout $y,t$ : égaler les phases → amplitudes égales et $k_1\sin i_1=k_2\sin i_2$. En eau peu profonde, $k=\omega/\sqrt{gH}$.

#### Solution
Ce sont les **crêtes** (lignes de phase constante). La continuité à l'interface impose :

$$A_1=A_2\qquad\text{et}\qquad k_1\sin i_1=k_2\sin i_2$$

En eau peu profonde, $k_2/k_1=\sqrt{H_1/H_2}$ :

$$\boxed{\frac{\sin i_1}{\sin i_2}=\sqrt{\frac{H_1}{H_2}}=f\!\left(\frac{H_1}{H_2}\right)\quad\text{avec}\quad f(x)=\sqrt{x}}$$

### Q29
> [!INDICATION]
> Si $H$ diminue continûment vers le rivage, comment varie $\sin i$ ? Interpréter géométriquement.

#### Solution
$\sin i_2 = \sin i_1\sqrt{H_2/H_1} < \sin i_1$ quand $H_2<H_1$ : **le vecteur d'onde se rapproche de la normale au rivage** ; pour une variation continue de la profondeur, les crêtes abordent le rivage de plus en plus parallèlement à la côte (réfraction).

### Q30
> [!INDICATION]
> Pas de dissipation ni d'onde réfléchie : le flux d'énergie traversant l'interface est conservé. Par unité de longueur d'interface, ce flux vaut $E_m v_g\cos i$.

> [!INDICATION]
> $E_m=\frac12\rho g A^2$ : en déduire $A_2/A_1$ en fonction des $v_g$ (et des $\cos i$). En eau peu profonde $v_g=\sqrt{gH}$ : conclure sur le sens de variation de l'amplitude vers le rivage.

#### Solution
$$\frac{1}{2}\rho g A_1^2\,v_{g1}\cos i_1 = \frac{1}{2}\rho g A_2^2\,v_{g2}\cos i_2$$

$$\boxed{\frac{A_2}{A_1}=\sqrt{\frac{v_{g1}\cos i_1}{v_{g2}\cos i_2}}\simeq\sqrt{\frac{v_{g1}}{v_{g2}}}}$$

En eau peu profonde, $v_g=\sqrt{gH}$ diminue vers le rivage, donc $A_2>A_1$ : **l'amplitude croît à l'abord du rivage** ($A\propto v_g^{-1/2}\propto H^{-1/4}$). C'est cohérent avec Q28–Q29 : la vague ralentit, se redresse (normale au rivage) et grossit (shoaling), jusqu'au déferlement.

#### Compléments de cours — Partie II (vagues de gravité)

**Équations d'un fluide parfait incompressible (Q15–Q18).** Conservation de la masse : $\partial_t\rho+\vec{\nabla}\cdot(\rho\vec{u})=0$, qui se réduit à $\vec{\nabla}\cdot\vec{u}=0$ en incompressible. Si de plus l'écoulement est irrotationnel, $\vec{u}=\vec{\nabla}\varphi$ et $\Delta\varphi=0$. L'équation d'Euler $\rho\frac{D\vec{u}}{Dt}=-\vec{\nabla}p+\rho\vec{g}$ s'intègre alors en $\partial_t\varphi+\frac{u^2}{2}+gz+\frac{p}{\rho}=f(t)$ ; en stationnaire, c'est Bernoulli.

**Conditions de surface libre (Q19–Q20).** Condition cinématique : une particule de surface y reste, $u_z = \partial_t\eta+u_x\partial_x\eta$ en $z=\eta$. Condition dynamique : $p=p_0$ en $z=\eta$, d'où $g\eta = -(\partial_t\varphi+\frac{u^2}{2})_{z=\eta}$. En linéarisant (petites amplitudes, petites vitesses) en $z=0$ : $\partial_z\varphi = \partial_t\eta$ et $g\eta = -\partial_t\varphi$.

**Vague linéaire (Q21–Q26).** Avec $\varphi = X(x,t)Z(z)$, Laplace donne $X''=-k^2X$ et $Z''=k^2Z$ ; la condition au fond $Z'(-H)=0$ sélectionne $Z\propto\cosh[k(z+H)]$. La dispersion $\omega^2 = gk\tanh(kH)$ redonne les limites classiques : eau profonde $\omega^2=gk$ ($v_\varphi=\sqrt{g/k}$, $v_g=v_\varphi/2$), eau peu profonde $\omega^2=gk^2H$ ($v_\varphi=v_g=\sqrt{gH}$, non dispersif). En profondeur quelconque, $v_g=(v_\varphi/2)[1+2kH/\sinh(2kH)]$.

**Réfraction et shoaling (Q28–Q30).** À un changement de profondeur, la continuité des phases à l'interface donne la loi de Snell $\sin i/v_\varphi=\text{cste}$ (ici $\sin i_1/\sin i_2=\sqrt{H_1/H_2}$ en eau peu profonde) : les vagues se couchent parallèlement au rivage. La conservation du flux d'énergie $E_m v_g\cos i$ avec $E_m=\frac12\rho gA^2$ donne $A_2/A_1\simeq\sqrt{v_{g1}/v_{g2}}$, soit la loi de Green $A\propto H^{-1/4}$ en eau peu profonde : l'amplitude croît à l'abord du rivage.

## Bilan

**Méthodes à retenir** :

- Choc élémentaire : compter les particules dans le cylindre balayé ($N=\rho S v\tau/m$), force = impulsion/durée (Q1–Q3).
- Vent apparent : $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$ ; mouvement uniforme = résultante nulle (Q5, Q6, Q8).
- Bilan vectoriel avec décompositions orthogonales : égaler les normes au carré (Q10) ; inégalité $\lambda_1>1$ (Q11) ; optimisation de $v_p$ en $\theta$ et $\lambda_1$ (Q12–Q14).
- Vague linéaire : $\Delta\varphi=0$, conditions de surface linéarisées en $z=0$, $Z\propto\cosh[k(z+H)]$, dispersion $\omega^2=gk\tanh(kH)$, $v_g=(v_\varphi/2)[1+2kH/\sinh(2kH)]$ (Q15–Q26).
- Changement de profondeur : Snell $\sin i_1/\sin i_2=\sqrt{H_1/H_2}$, conservation du flux $E_m v_g\cos i$ → $A\propto H^{-1/4}$ (Q28–Q30).

**Pré-requis à revoir** : dérivée particulaire et conditions de surface libre, équation d'Euler et Bernoulli, séparation des variables pour l'équation de Laplace, vitesse de phase/groupe, loi de Snell pour les ondes, conservation de l'énergie d'une onde.

**Questions classiques transposables** : Q6 (vitesse limite vent arrière), Q10 (norme d'une résultante à deux composantes orthogonales), Q24–Q26 (dispersion des vagues de gravité, limites peu profonde/profonde), Q27 (battements), Q28 (réfraction des vagues), Q30 (loi de Green).

**Limites** : figures 1–4 non lisibles dans l'extraction texte → méthodes données, résultats déductibles du texte (Q4 : géométrie de la vue de face ; Q8 : schéma décrit ; Q27 : profil décrit en bloc texte) ; détail dans la revue.
