# Mines-Ponts PSI — Physique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f24cbf02e421a892192a0c1aae6b4d736299fa7#diff-48497354d6db644f3d67c82f1c00fd374d4c94f31417a813657454154871b06d) |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2023 (durée 4 h, **calculatrice interdite**), intitulée « Planche à voile et vagues ». Le sujet comporte **deux parties totalement indépendantes et 30 questions** :

- **Partie I — Étude de la planche à voile** (Q1–Q14) : un modèle cinétique élémentaire de la force du vent sur la voile en vent arrière (Q1–Q6), puis la navigation « au près » modélisée comme un profil d'aile (portance + traînée, Q7–Q11) équilibrée par la résistance de l'eau sur la planche et sa dérive (Q8–Q14) ;
- **Partie II — Physique des vagues** (Q15–Q30) : établissement des équations de la dynamique des fluides et des conditions aux limites (Q15–Q20), puis théorie de la « vague linéaire » par séparation des variables (Q21–Q27), et enfin réfraction et amplitude à l'abord d'un changement de profondeur (Q28–Q30).

**Notions mobilisées** : quantité de mouvement et chocs, changement de référentiel (vent apparent), principe fondamental de la dynamique, mécanique des fluides parfaits incompressibles (conservation de la masse, équation d'Euler, théorème de Bernoulli, potentiel des vitesses, équation de Laplace), ondes progressives sinusoïdales (relation de dispersion, vitesses de phase et de groupe, interférences/battements), conservation de l'énergie d'une onde.

**Difficulté et gestion du temps** : 4 h pour 30 questions, soit 8 minutes par question en moyenne. La partie I est calculatoire mais guidée ; la partie II est plus conceptuelle (Q15–Q20 partent du bilan de masse et de l'équation d'Euler fournie, Q21–Q26 enchaînent des calculs standards, Q27–Q30 demandent du recul physique). **Questions abordables à ne pas manquer** : Q1–Q3 (choc élémentaire), Q5–Q6 (vent apparent, vitesse limite), Q7, Q11 (inégalités simples), Q15–Q18 (bilan de masse et mise en forme de l'équation fournie), Q24–Q26 (dispersion et vitesses), Q28 (Snell). **Questions plus délicates** : Q4 (géométrie 2D de la vue de face), Q10 (bilan vectoriel avec deux décompositions orthogonales), Q12–Q14 (optimisation), Q30 (conservation du flux d'énergie en incidence normale). **Conseil de rédaction** : en Q15, détailler les flux à travers les faces du volume fixe ; en Q24, vérifier le signe de la condition dynamique en exigeant $\omega^2>0$ ; les applications numériques se limitent à Q4 ($\theta_d$ pour $\alpha=60^\circ$), à 2 chiffres significatifs.

## Partie I.A — Navigation par vent arrière

Cette sous-partie construit un modèle cinétique de la propulsion vélique en vent arrière : des particules d'air viennent frapper une voile perpendiculaire au vent et lui cèdent leur quantité de mouvement (Q1–Q3), on en déduit la géométrie de la voile pour un déplacement en ligne droite (Q4), puis on remplace ce modèle par la loi phénoménologique (1) avec vent apparent et on équilibre par la traînée de l'eau (Q5–Q6). **Rappels de cours** : dans un choc, la force moyenne vaut l'impulsion divisée par la durée ; la densité volumique de nombre vaut $n = \rho/m$ ; le nombre de particules contenues dans un cylindre de base $S$ et de longueur $v\tau$ vaut $n S v\tau$. En vent arrière, la voile est perpendiculaire au vent : le choc est frontal et la force est dirigée selon $\vec{e}_x$.

### Q1
> [!INDICATION]
> Quelles particules frappent la voile pendant le temps $\tau$ ? Penser au volume balayé par le vent devant la voile.

> [!INDICATION]
> Relier la densité volumique de nombre $n$ des particules à la masse volumique $\rho_a$ et à la masse $m$ d'une particule.

#### Solution
Pour les Q1 à Q3, on néglige le déplacement de la voile devant celui de l'air, ce qui revient à traiter la voile comme fixe. La Q5 introduira la vitesse relative.

Les particules d'air, de masse $m$ et de vitesse $\vec{v}_v = v_v\vec{e}_x$, ont pour densité volumique de nombre $n = \rho_a/m$. Pendant un temps $\tau$, toutes les particules contenues dans le cylindre de base $S$ (la voile) et de longueur $v_v\tau$ côté amont heurtent la voile :

$$\boxed{N = \frac{\rho_a\,S\,v_v\,\tau}{m}}$$

> [!METHODE]
> Pour un flux uniforme perpendiculaire à la surface, compter les particules dans le cylindre de base $S$ et de longueur $v\tau$, où $v$ est la vitesse relative à la surface.

### Q2
> [!INDICATION]
> Quelle impulsion la voile reçoit-elle d'une particule qui s'y arrête ? Quelle hypothèse sur la durée du choc ?

> [!INDICATION]
> Calculer la variation de quantité de mouvement de la particule et en déduire l'impulsion reçue par la voile en utilisant le principe des actions réciproques.

#### Solution
Hypothèses : la collision dure le temps $\tau$ ; la particule cède intégralement sa quantité de mouvement à la voile (choc parfaitement mou) ; on néglige la pesanteur pendant le choc. La particule arrive avec $m v_v\vec{e}_x$ et s'arrête au contact de la voile ; l'impulsion cédée à la voile vaut $m v_v\vec{e}_x$, d'où :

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
> En vue de face, projeter le mât et la portion du côté supérieur située à droite de la verticale sur l'axe horizontal.

> [!INDICATION]
> Comparer les bases des deux triangles de sommet $O$ sur le côté opposé. Comment traduire la répartition symétrique des efforts si la pression est uniforme ?

#### Solution
La voile est un triangle isocèle dont les deux côtés de longueur $a$ font l'angle au sommet $\alpha$ :

$$S = \frac{1}{2}a^2\sin\alpha$$

Sur la figure 1, le mât $OA$ est incliné vers la droite. On note $B$ le troisième sommet et $C$ l'intersection de $AB$ avec la verticale passant par $O$.

Le segment $AC$ fait l'angle $\alpha+\theta$ avec la verticale descendante. En projetant sur l'axe horizontal dirigé vers la droite, on obtient $AC\sin(\alpha+\theta)=a\sin\theta$.

Le triangle grisé $OAC$ et la voile $OAB$ ont la même hauteur issue de $O$. Le rapport de leurs aires vaut donc $AC/AB$, avec $AB=a$.

$$\boxed{S' = S\,\frac{AC}{AB} = \frac{1}{2}a^2\sin\alpha\,\frac{\sin\theta}{\sin(\alpha+\theta)}}$$

La pression étant uniforme, la répartition symétrique de la force impose $S'=S/2$. Le point $C$ est alors le milieu de $AB$. On obtient

$$\sin(\alpha+\theta_d) = 2\sin\theta_d$$

En développant le sinus de la somme, on trouve $(2-\cos\alpha)\sin\theta_d=\sin\alpha\cos\theta_d$, d'où

$$\boxed{\tan\theta_d = \frac{\sin\alpha}{2-\cos\alpha}}$$

Pour $\alpha = 60^\circ$ : $\tan\theta_d = \frac{\sqrt{3}/2}{3/2} = \frac{1}{\sqrt{3}}$, donc

$$\boxed{\theta_d = 30^\circ}$$

> [!METHODE]
> Aire d'une portion de triangle coupée par une droite passant par un sommet : rapport des bases sur la droite qui porte le côté opposé.

> [!PIEGE]
> La pression exercée par le vent est uniforme. L'égalité des forces sur les deux parties de la voile se traduit donc par l'égalité de leurs aires.

### Q5
> [!INDICATION]
> Dans le référentiel de la planche, quelle est la loi de composition des vitesses (Galilée) ?

#### Solution
Le vent apparent est la vitesse du vent relative à la planche :

$$\boxed{\vec{v}_{va} = \vec{v}_v-\vec{v}_p = (v_v-v_p)\,\vec{e}_x}$$

La norme du vent apparent est $v_{va}=|v_v-v_p|$. La force de la relation (1) est dirigée dans le sens de ce vent quand il est non nul.

### Q6
> [!INDICATION]
> Mouvement uniforme = résultante des forces nulle. Écrire l'égalité des normes de la force propulsive (avec vent apparent) et de la traînée.

> [!INDICATION]
> Examiner le sens de la force du vent si $v_p\ge v_v$ avant de prendre la racine carrée. Utiliser ensuite le paramètre $\sigma$ du sujet.

#### Solution
En mouvement uniforme, la résultante des forces horizontales est nulle, soit $\vec{F}_{pro}+\vec{F}_{res} = \vec{0}$. Si $v_p\ge v_v$, la force du vent est nulle ou dirigée vers l'arrière et ne peut équilibrer la résistance de l'eau. On a donc $v_p<v_v$.

Les relations (1) et (2) donnent

$$\frac{1}{2}\rho_a C_v S (v_v-v_p)^2 = \frac{1}{2}\rho_e C_p S_p v_p^2$$

Avec $\sigma = \sqrt{\rho_e C_p S_p/(\rho_a C_v S)}>0$, on obtient $\sigma^2 v_p^2=(v_v-v_p)^2$. La racine positive donne $\sigma v_p=v_v-v_p$.

$$\boxed{v_p = \frac{v_v}{1+\sigma} = \frac{v_v}{1+\sqrt{\dfrac{\rho_e C_p S_p}{\rho_a C_v S}}}}$$

Comme $\sigma>0$, $v_p<v_v$ : **la planche ne peut pas dépasser le vent en vent arrière** dans ce modèle.

> [!PIEGE]
> Ne pas oublier que la force propulsive (1) s'exprime avec le vent apparent, pas le vent réel.

## Partie I.B — Navigation « au près »

Ici la planche remonte contre le vent ($\vec{v}_v\cdot\vec{v}_p<0$). On note $\beta_0\in(0,\pi/2)$ l'angle entre $\vec{v}_p$ et la direction opposée au vent. La voile se comporte comme une aile : portance (perpendiculaire au vent apparent) et traînée (selon le vent apparent), relations (3) ; la résistance de l'eau sur la planche et la dérive a deux composantes (4). **Rappels de cours** : vent apparent $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$ ; en mouvement uniforme, le PFD donne $\vec{F}_{pro}+\vec{F}_{res}=\vec{0}$ ; norme d'une somme de deux vecteurs orthogonaux.

### Q7
> [!INDICATION]
> Exprimer $v_{va}^2 = \|\vec{v}_v-\vec{v}_p\|^2$ en fonction de $v_v$, $v_p$ et du produit scalaire $\vec{v}_v\cdot\vec{v}_p$.

> [!INDICATION]
> Signe de $\cos\beta_0$ sur l'intervalle annoncé : conclure.

#### Solution
$$v_{va}^2 = v_v^2+v_p^2-2\vec{v}_v\cdot\vec{v}_p = v_v^2+v_p^2+2v_v v_p\cos\beta_0$$

avec $\cos\beta_0>0$, donc $v_{va}^2 > v_v^2$ :

$$\boxed{v_{va} > v_v}$$

### Q8
> [!INDICATION]
> Vitesse constante = accélération nulle : que dit le PFD sur la résultante des forces ?

> [!INDICATION]
> Utiliser la direction du mouvement tracée sur la figure 3 et construire un triangle des vitesses. Dans quel plan faut-il représenter la force de l'eau ?

#### Solution
Le PFD donne $\vec{F}_{pro}+\vec{F}_{res}=\vec{0}$ :

$$\boxed{\|\vec{F}_{res}\| = \|\vec{F}_{pro}\|}$$

Sur la figure 3, on reporte $\vec{v}_{va}=\overrightarrow{AB}$, puis $\vec{v}_p=\overrightarrow{BC}$ vers le haut et la droite, parallèlement à la trajectoire. Le vent réel est $\vec{v}_v=\overrightarrow{AC}=\vec{v}_{va}+\vec{v}_p$. On choisit ici la longueur de $BC$ pour que le vent réel soit vertical sur la page, comme sur la figure 2.

```text
   Vitesses (vue de dessus)          Forces (vue de dessus)

                   A                 F_res
                  /|                    ↖
                 / |                      \
           v_va /  | v_v                    •  eau
               /   ↓
              /    C                 C_E •     voile
             /   ↗                         \
            /  / v_p                         ↘
           ↙ /                                F_pro
          B
```

Dans le plan horizontal de l'eau, on trace $\vec{F}_{res}$ vers le haut et la gauche, de même longueur que $\vec{F}_{pro}$ dans le plan horizontal de la voile.

### Q9
> [!INDICATION]
> En mouvement uniforme, la composante latérale de $\vec{F}_{pro}$ doit être compensée par une composante latérale de $\vec{F}_{res}$. Que vaut $C_{p,\perp}$ quand $\beta_e=0$ ?

#### Solution
Sur la figure 3, $\vec{F}_{pro}$ est oblique à la trajectoire. Sa composante latérale doit donc être compensée par celle de la force de l'eau.

$$\vec{F}_{\perp} = \frac{1}{2}\rho_e C_{p,\perp}(\beta_e)S_p v_p^2\,\vec{e}_{\perp,p}$$

Or $C_{p,\perp}(0)=0$. Si l'angle $\beta_e$ entre l'axe de la planche et sa vitesse était nul, la résistance de l'eau serait purement longitudinale. **Il faut donc $\beta_e\neq 0$** pour que la dérive fournisse l'appui latéral.

### Q10
> [!INDICATION]
> $\vec{F}_{por}\perp\vec{F}_{tra}$ et $\vec{F}_{\parallel}\perp\vec{F}_{\perp}$ : écrire les normes au carré des deux résultantes.

> [!INDICATION]
> L'égalité des normes (Q8) donne $v_{va}^2=\sigma_1 v_p^2$ ; identifier $\sigma_1$ puis réécrire $v_{va}^2$ avec $\beta_0$.

#### Solution
$$\|\vec{F}_{res}\|^2 = \left(\frac{1}{2}\rho_e S_p v_p^2\right)^2\left(C_{p,\parallel}^2+C_{p,\perp}^2\right)$$

$$\|\vec{F}_{pro}\|^2 = \left(\frac{1}{2}\rho_a S v_{va}^2\right)^2\left(C_{v,\perp}^2+C_{v,\parallel}^2\right)$$

En prenant les racines positives et en égalant les normes (Q8), on obtient $v_{va}^2 = \sigma_1 v_p^2$ avec

$$\boxed{\sigma_1 = \frac{\rho_e S_p}{\rho_a S}\sqrt{\frac{C_{p,\parallel}(\beta_e)^2+C_{p,\perp}(\beta_e)^2}{C_{v,\parallel}(\beta)^2+C_{v,\perp}(\beta)^2}}}$$

et $v_{va}^2 = v_p^2+v_v^2+2v_p v_v\cos\beta_0$, d'où la relation (5) :

$$\boxed{v_p^2+v_v^2+2v_p v_v\cos\beta_0 = \sigma_1 v_p^2}$$

> [!METHODE]
> Deux forces opposées ont la même norme. Cette condition nécessaire donne une relation entre les vitesses. Pour vérifier l'équilibre, il faut aussi contrôler les directions et les sens.

### Q11
> [!INDICATION]
> Diviser (5) par $v_p^2$ et examiner le signe de chaque terme.

#### Solution
$$\sigma_1 = 1+\left(\frac{v_v}{v_p}\right)^2+2\frac{v_v}{v_p}\cos\beta_0$$

Si $0<\beta_0<\pi/2$, $\cos\beta_0>0$, donc :

$$\boxed{\sigma_1 > 1}$$

### Q12
> [!INDICATION]
> Poser $u=v_p/v_v$ : (5) devient une équation du second degré en $u$. Prendre la racine positive et écrire la condition $u>1$.

> [!INDICATION]
> Comparer la position de $1$ aux deux racines à l'aide du signe du polynôme en $1$.

#### Solution
Avec $u=v_p/v_v$ et $c=\cos\beta_0$ : $(\sigma_1-1)u^2-2cu-1=0$, racine positive :

$$u = \frac{c+\sqrt{c^2+\sigma_1-1}}{\sigma_1-1}$$

Le polynôme $P(X)=(\sigma_1-1)X^2-2cX-1$ a deux racines de signes opposés, puisque leur produit vaut $-1/(\sigma_1-1)<0$. Il est négatif entre elles. Ainsi $u>1$ équivaut à $P(1)=\sigma_1-2-2c<0$.

$$\boxed{v_p > v_v \iff \cos\beta_0 > \frac{\sigma_1-2}{2}}$$

### Q13
> [!INDICATION]
> À $\sigma_1$ fixé, exprimer $v_p$ en fonction de $\cos\beta_0$ (Q12) et étudier la monotonie par rapport à $\cos\beta_0$.

#### Solution
Pour $c=\cos\beta_0$, la formule de Q12 donne

$$\frac{dv_p}{dc} = \frac{v_v}{\sigma_1-1}\left(1+\frac{c}{\sqrt{c^2+\sigma_1-1}}\right)>0.$$

Il faut donc choisir $\beta_0$ aussi petit que possible. Comme $0<\beta_0<\pi/2$, la borne supérieure n'est pas atteinte.

$$\boxed{\lim_{\beta_0\to0^+}v_p = \frac{v_v(1+\sqrt{\sigma_1})}{\sigma_1-1} = \frac{v_v}{\sqrt{\sigma_1}-1}}$$

### Q14
> [!INDICATION]
> À $\beta_0$ fixé, étudier la monotonie de $v_p$ comme fonction de $\sigma_1$ (poser $a=\sigma_1-1$).

#### Solution
Avec $a=\sigma_1-1$ et $c=\cos\beta_0$, $\frac{d}{da}[\frac{c+\sqrt{c^2+a}}{a}] = -\frac{1}{a^2}[\frac{\sqrt{c^2+a}}{2}+c+\frac{c^2}{2\sqrt{c^2+a}}]<0$ : $v_p$ décroît quand $\sigma_1$ croît.

**Il faut minimiser $\sigma_1$ parmi les réglages compatibles avec l'équilibre des forces.** D'après Q10, le rapport à minimiser fait intervenir les deux composantes de chaque force.

Si l'on impose seulement $\sigma_1>1$, le modèle n'admet aucun maximum fini puisque $v_p\to+\infty$ lorsque $\sigma_1\to1^+$.

#### Compléments de cours — Partie I (propulsion vélique)

**Modèle cinétique de la voile (Q1–Q3).** Si des particules de masse $m$ et de vitesse $v$ frappent perpendiculairement une surface $S$ et s'y arrêtent, la force exercée vaut $F = n S m v^2 = \rho S v^2$, où $n=\rho/m$ est la densité volumique de nombre. C'est un ordre de grandeur : en réalité, l'écoulement autour de la voile (portance, traînée) domine, d'où la loi phénoménologique $F = \frac12\rho_{air} C S v^2$.

**Vent apparent (Q5–Q6).** Dans le référentiel de la planche, $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$. En vent arrière, l'équilibre propulsion/traînée donne $v_p = v_v/(1+\sigma)$ avec $\sigma^2 = \rho_e C_p S_p/(\rho_a C_v S) > 0$, donc $v_p<v_v$ : on ne dépasse pas le vent par vent arrière.

Au près (Q7–Q14), $v_{va}^2 = v_v^2+v_p^2+2v_v v_p\cos\beta_0 > v_v^2$, ce qui permet $v_p>v_v$ si $\cos\beta_0>(\sigma_1-2)/2$.

**Aile et dérive (Q8–Q10).** La voile fournit portance (perpendiculaire au vent apparent) et traînée (selon le vent apparent), orthogonales. L'eau exerce sur la planche et la dérive une résistance à deux composantes orthogonales, la composante latérale n'existant que si $\beta_e\neq0$ (Q9). L'égalité des normes à l'équilibre donne $v_{va}^2=\sigma_1 v_p^2$.

## Partie II.A — Les équations de la vague linéaire

Cette partie établit les équations de la dynamique des fluides pour une surface libre (Q15–Q20), puis linéarise et résout par séparation des variables (Q21–Q26), et termine par les battements de deux ondes (Q27). **Rappels de cours** : conservation de la masse $\partial_t\rho+\vec{\nabla}\cdot(\rho\vec{u})=0$ ; pour un fluide parfait incompressible homogène en écoulement irrotationnel, $\vec{u}=\vec{\nabla}\varphi$ avec $\Delta\varphi=0$ ; équation d'Euler fournie par (6) ; théorème de Bernoulli $p+\frac12\rho u^2+\rho gz=\text{cste}$ en stationnaire ; dérivée particulaire $\frac{D}{Dt}=\partial_t+\vec{u}\cdot\vec{\nabla}$ ; condition de surface libre cinématique et dynamique.

### Q15
> [!INDICATION]
> Comparer la masse qui entre par la face d'abscisse $x$ pendant $dt$ à celle qui sort par la face d'abscisse $x+dx$.

> [!INDICATION]
> Procéder de même selon $z$. Que vaut le débit à travers les faces normales à l'axe $y$ sachant que $u_y=0$ ?

#### Solution
Dans le volume fixe $d\tau=dx\,dy\,dz$, la masse nette reçue par les faces normales à l'axe $x$ pendant $dt$ vaut, au premier ordre en $dx$,

$$\begin{aligned}\delta m_x &= \big[(\rho u_x)(x,z,t)-(\rho u_x)(x+dx,z,t)\big]\,dy\,dz\,dt\\ &\simeq -\frac{\partial(\rho u_x)}{\partial x}\,d\tau\,dt.\end{aligned}$$

On procède de même selon $z$. Comme $u_y=0$, la variation de masse dans le volume est $\delta m_x+\delta m_z$. On obtient ainsi

$$\frac{\partial\rho}{\partial t}\,d\tau\,dt = -\left[\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z}\right]d\tau\,dt$$

$$\boxed{\frac{\partial\rho}{\partial t}+\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z} = 0}$$

### Q16
> [!INDICATION]
> Développer les produits dans l'équation de continuité. Quels termes décrivent la variation de masse volumique d'une particule que l'on suit ?

#### Solution
En développant les dérivées de Q15, on obtient

$$\underbrace{\frac{\partial\rho}{\partial t}+u_x\frac{\partial\rho}{\partial x}+u_z\frac{\partial\rho}{\partial z}}_{D\rho/Dt}+\rho\,\vec{\nabla}\cdot\vec{u}=0.$$

L'incompressibilité signifie que chaque particule conserve sa masse volumique, donc $D\rho/Dt=0$. Comme $\rho>0$,

$$\boxed{\vec{\nabla}\cdot\vec{u}=\frac{\partial u_x}{\partial x}+\frac{\partial u_z}{\partial z}=0}$$

### Q17
> [!INDICATION]
> Injecter $\vec{u}=\vec{\nabla}\varphi$ dans $\vec{\nabla}\cdot\vec{u}=0$.

#### Solution
En remplaçant les composantes de la vitesse par les dérivées du potentiel dans le résultat de Q16, on obtient

$$\boxed{\Delta\varphi = \frac{\partial^2\varphi}{\partial x^2}+\frac{\partial^2\varphi}{\partial z^2} = 0}$$

### Q18
> [!INDICATION]
> En irrotationnel, $(\vec{u}\cdot\vec{\nabla})\vec{u}=\vec{\nabla}(u^2/2)$ : montrer que l'équation d'Euler (6) n'a que des gradients, avec $\vec{g}=-g\vec{e}_z$.

> [!INDICATION]
> Quel résultat classique obtient-on en régime stationnaire ?

#### Solution
L'axe $z$ étant orienté vers le haut, on prend $\vec{g}=-g\vec{e}_z$ avec $g>0$, comme dans (6). Le signe moins manque dans la phrase qui précède cette équation.

$$\rho\frac{\partial\vec{u}}{\partial t}+\rho\vec{\nabla}\frac{u^2}{2} = -\rho g\vec{e}_z-\vec{\nabla}p$$

On suppose en outre le fluide homogène, de sorte que $\rho$ est uniforme et $\vec{\nabla}p/\rho = \vec{\nabla}(p/\rho)$. Comme $\vec{u}=\vec{\nabla}\varphi$, on a $\partial_t\vec{u}=\vec{\nabla}(\partial_t\varphi)$. Après division par $\rho$, l'équation devient

$$\vec{\nabla}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho}\right)=\vec{0}$$

À chaque instant, la quantité entre parenthèses est donc constante dans tout le domaine fluide connexe. Cette constante peut dépendre du temps.

$$\boxed{\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho} = f(t)}$$

En régime stationnaire, on peut choisir un potentiel indépendant du temps car $\partial_t\vec{u}=\vec{0}$. On retrouve le **théorème de Bernoulli** dans tout le fluide.

$$p+\frac{1}{2}\rho u^2+\rho g z = \text{constante}$$

### Q19
> [!INDICATION]
> Un point de la surface libre $z=\eta(x,t)$ y reste : écrire $\frac{D}{Dt}(z-\eta)=0$ avec la dérivée particulaire.

#### Solution
La surface libre est matérielle. La quantité $z-\eta(x,t)$ reste nulle le long de la trajectoire d'une particule de surface.

$$\frac{D}{Dt}(z-\eta) = u_z-\frac{\partial\eta}{\partial t}-u_x\frac{\partial\eta}{\partial x}=0.$$

Avec $\vec{u}=\vec{\nabla}\varphi$, on retrouve en $z=\eta(x,t)$ la condition (8).

$$\boxed{\frac{\partial\varphi}{\partial z}=\frac{\partial\eta}{\partial t}+\frac{\partial\varphi}{\partial x}\frac{\partial\eta}{\partial x}}$$

### Q20
> [!INDICATION]
> Quelle condition la pression vérifie-t-elle à l'interface avec l'air si l'on néglige la tension superficielle ? Appliquer le résultat de Q18 en $z=\eta$.

#### Solution
En négligeant la tension superficielle, la pression est continue à l'interface avec l'air.

$$p(x,z=\eta,t)=p_0$$

Avec $f_0=p_0/\rho$, la relation de Q18 s'écrit à cette altitude

$$\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+g\eta+\frac{p_0}{\rho}=\frac{p_0}{\rho}$$

$$\boxed{\eta = -\frac{1}{g}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}\right)_{z=\eta}}$$

> [!PIEGE]
> Les deux signes moins proviennent du passage de $\partial_t\varphi$ et $u^2/2$ dans le membre de droite. La positivité de $\omega^2$ en Q24 permettra de contrôler le signe du terme linéaire.

### Q21
> [!INDICATION]
> Remplacer $\varphi$ par $X(x,t)Z(z)$ dans l'équation de Laplace et séparer les variables.

> [!INDICATION]
> Comment une fonction de $x,t$ peut-elle être égale à une fonction de $z$ pour tout triplet $(x,z,t)$ ?

#### Solution
Pour une solution non identiquement nulle $\varphi=X(x,t)Z(z)$, l'équation de Laplace donne

$$Z\,\frac{\partial^2 X}{\partial x^2}+X\,Z''=0.$$

Là où $XZ\neq 0$, on a $-\dfrac{\partial^2 X/\partial x^2}{X}=\dfrac{Z''}{Z}$. Le premier membre ne dépend que de $x,t$ et le second que de $z$. Leur valeur commune est donc une constante $\mu$.

En fixant dans l'équation initiale un $z$ tel que $Z(z)\ne0$, puis un couple $(x,t)$ tel que $X(x,t)\ne0$, on obtient les deux équations partout, y compris aux zéros des facteurs.

$$\boxed{\begin{aligned}\frac{\partial^2 X}{\partial x^2}&=-\mu X\\ Z''&=\mu Z\end{aligned}}$$

Le sujet admet $\mu>0$. On pose alors $\mu=k^2$ avec $k>0$.

### Q22
> [!INDICATION]
> Utiliser la condition cinématique linéarisée en $z=0$ avec $\eta=A\cos(kx-\omega t)$.

#### Solution
$$X\,Z'(0) = \frac{\partial\eta}{\partial t} = A\omega\sin(kx-\omega t)$$

$$\boxed{\begin{aligned}X(x,t)&=\sin(kx-\omega t)\\ \gamma=Z'(0)&=A\omega\end{aligned}}$$

### Q23
> [!INDICATION]
> Résoudre $Z''=k^2Z$ avec la condition au fond $Z'(-H)=0$, puis utiliser $Z'(0)=A\omega$.

#### Solution
La solution générale de $Z''=k^2Z$ s'écrit $Z(z)=C\cosh[k(z+H)]+D\sinh[k(z+H)]$. Au fond, $Z'(-H)=kD=0$ impose $D=0$. La condition de Q22 donne alors $kC\sinh(kH)=A\omega$, d'où

$$\boxed{\begin{aligned}Z(z)&=\zeta\,\frac{\cosh[k(z+H)]}{\sinh(kH)}\\ \zeta&=\frac{A\omega}{k}\end{aligned}}$$

### Q24
> [!INDICATION]
> Utiliser la condition dynamique linéarisée en $z=0$ avec $\eta=A\cos(kx-\omega t)$ et le potentiel de Q23.

#### Solution
La condition $g\eta=-\partial_t\varphi(x,0,t)$ et la relation $\partial_t X=-\omega\cos(kx-\omega t)$ donnent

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
$$2\omega\frac{d\omega}{dk}=g\tanh(kH)+\frac{gkH}{\cosh^2(kH)}$$

Avec $\sinh(2s)=2\sinh s\cosh s$ et $g\tanh(kH)=\omega^2/k$, on reconnaît la forme demandée pour **$n=2$**.

$$\boxed{v_g = \frac{v_\varphi}{2}\left[1+\frac{2kH}{\sinh(2kH)}\right]}$$

Pour $s>0$, $\sinh s>s$ car $\cosh s>1$ et $\sinh 0=0$. Ainsi $0<2kH/\sinh(2kH)<1$ et

$$\boxed{\frac12<\frac{v_g}{v_\varphi}<1}$$

Ces bornes sont atteintes en limite. Quand $kH\to0$, $\sinh(2kH)\sim 2kH$ et $v_g/v_\varphi\to1$. Quand $kH\to\infty$, $2kH/\sinh(2kH)\to0$ et $v_g/v_\varphi\to1/2$.

### Q27
> [!INDICATION]
> Utiliser l'identité trigonométrique $\cos a+\cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$.

> [!INDICATION]
> Identifier la porteuse et la modulation. Représenter sur un même axe les périodes spatiales de ces deux facteurs.

#### Solution
La superposition des deux ondes donne

$$\eta=2A\cos\left(\frac{k_1+k_2}{2}x-\frac{\omega_1+\omega_2}{2}t\right)\cos\left(\frac{k_1-k_2}{2}x-\frac{\omega_1-\omega_2}{2}t\right)$$

Quitte à échanger les indices, on suppose $0<k_1<k_2$. D'après Q26, $d\omega/dk>0$, donc $\omega_1<\omega_2$. Par parité du cosinus,

$$\boxed{\eta(x,t)=2A\cos(kx-\omega t)\cos(k'x-\omega't)}$$

où

$$\begin{aligned}k&=\frac{k_2-k_1}{2}, & k'&=\frac{k_1+k_2}{2},\\ \omega&=\frac{\omega_2-\omega_1}{2}, & \omega'&=\frac{\omega_1+\omega_2}{2}.\end{aligned}$$

On a bien $k<k'$ et $\omega<\omega'$. La **porteuse** de longueur d'onde $\lambda'=2\pi/k'$ est modulée par le facteur $2A\cos(kx-\omega t)$, de période spatiale $\lambda=2\pi/k$.

Par exemple, à $t=0$ avec $k'=4k$, le profil est $\eta(x,0)=2A\cos(kx)\cos(4kx)$. Les pointillés indiquent les deux courbes $\pm 2A\cos(kx)$. Les flèches partent de $x=0$.

```text
    η
 2A |*...                       .......                       ...*
    | \  ...                 ...       ...                 ...  /
    |  \    ...           ./*\           /*\.           ...    /
    |  \       .         ./   \         /   \.         .       /
    |   \       ..     ../    \         /    \..     ..       /
    |   \        /*\ ..  /     \       /     \  .. /*\        /
  0 |----\------/---\---/------\-------/------\---/---\------/-------> x
    |    \     /  .. \*/        \     /        \*/ ..  \     /
    |     \    /..     ..       \     /       ..     ..\    /
    |     \   /.         .       \   /       .         .\   /
    |      \*/.           ...    \   /    ...           .\*/
    |    ...                 ...  \ /  ...                 ...
-2A |....                       ...*...                       ....
     <----- λ′ ----->
     <---------------------------- λ ---------------------------->
```

> [!METHODE]
> Deux ondes de fréquences proches donnent des battements. La modulation se déplace à la vitesse $\omega/k=(\omega_2-\omega_1)/(k_2-k_1)$, qui tend vers la vitesse de groupe quand les deux nombres d'onde se rapprochent. Les nœuds successifs de la modulation sont distants de $\lambda/2$.

## Partie II.B — De l'influence du fond

Cette partie étudie le changement brutal de profondeur en $x=0$ (figure 4) : réfraction par continuité du profil à l'interface (Q28–Q29), puis variation d'amplitude par conservation du flux d'énergie (Q30). **Rappels de cours** : en eau peu profonde, $v_\varphi=v_g=\sqrt{gH}$ et la relation de Snell s'écrit $\sin i/v_\varphi=\text{cste}$ ; l'énergie moyenne d'une vague par unité de surface horizontale vaut $E_m=\frac12\rho g A^2$ et se propage à la vitesse de groupe. On étudiera en Q30 la conservation du flux à incidence normale.

### Q28
> [!INDICATION]
> Examiner la phase de l'onde le long d'une droite perpendiculaire à $\vec{k}$.

> [!INDICATION]
> À $x=0$, comparer les deux profils au point $O$, puis tout le long de l'interface. Utiliser ensuite la relation de dispersion en eau peu profonde.

#### Solution
Les pointillés de la figure 4 sont des **fronts d'onde**. À un instant fixé, la phase est constante sur chaque droite perpendiculaire à $\vec{k}$. Les crêtes correspondent à une phase nulle modulo $2\pi$.

Dans la définition de la position horizontale, on lit $\vec{R}=x\vec{e}_x+y\vec{e}_y$ conformément aux axes de la figure 4. La continuité du profil à l'interface $x=0$ impose pour tout $y$ et tout $t$

$$A_1\cos(k_1 y\sin i_1-\omega t) = A_2\cos(k_2 y\sin i_2-\omega t).$$

En $y=t=0$, on obtient $\boxed{A_1=A_2}$. En dérivant ensuite par rapport à $y$ en $y=0$ à l'instant $\omega t=\pi/2$, on trouve pour une amplitude non nulle

$$\boxed{k_1\sin i_1 = k_2\sin i_2}.$$

En eau peu profonde, la pulsation commune donne $k_j\simeq\omega/\sqrt{gH_j}$ pour $j=1,2$. En incidence oblique, on en déduit

$$\boxed{\frac{\sin i_1}{\sin i_2} = \frac{k_2}{k_1} \simeq \sqrt{\frac{H_1}{H_2}}}$$

Ainsi, dans l'approximation du sujet, $\boxed{f(x)=\sqrt{x}}$. En incidence normale, la relation sans quotient donne directement $i_2=i_1=0$.

### Q29
> [!INDICATION]
> Si $H$ diminue continûment vers le rivage, comment varie $\sin i$ ? Interpréter géométriquement.

#### Solution
En incidence oblique, $\sin i_2 = \sin i_1\sqrt{H_2/H_1} < \sin i_1$ quand $H_2<H_1$. **Le vecteur d'onde se rapproche de la normale au rivage.** Pour une variation continue de la profondeur, les crêtes deviennent de plus en plus parallèles à la côte. Une onde en incidence normale garde sa direction.

### Q30
> [!INDICATION]
> Dans quelle direction l'onde se propage-t-elle ici ? Écrire le flux d'énergie par unité de largeur de chaque côté de la marche.

> [!INDICATION]
> Utiliser $E_m=\frac12\rho g A^2$ et la vitesse de groupe en eau peu profonde. Comparer la prédiction du bilan énergétique à celle de Q28. Quelle hypothèse commune faut-il réexaminer ?

#### Solution
La propagation se fait selon $x$, donc à incidence normale. En régime établi, sans dissipation ni réflexion, le flux moyen $E_m v_g$ par unité de largeur se conserve.

$$\frac{1}{2}\rho g A_1^2\,v_{g1} = \frac{1}{2}\rho g A_2^2\,v_{g2}$$

$$\boxed{\frac{A_2}{A_1} = \sqrt{\frac{v_{g1}}{v_{g2}}}}$$

En eau peu profonde, $v_g\simeq\sqrt{gH}$. Quand $H_2<H_1$, la vague ralentit et **son amplitude augmente** pour transporter la même puissance par unité de largeur.

$$\boxed{\frac{A_2}{A_1}\simeq\left(\frac{H_1}{H_2}\right)^{1/4}>1}$$

**Ce résultat contredit l'égalité $A_1=A_2$ de Q28** dès que les vitesses de groupe diffèrent. Sur une marche de profondeur, il faut tenir compte d'une onde réfléchie. La continuité porte alors sur la somme des ondes incidente et réfléchie du côté 1 et sur l'onde transmise du côté 2.

La loi $A\propto H^{-1/4}$ s'applique à une profondeur variant progressivement, lorsque la réflexion est négligeable et que les hypothèses de la théorie linéaire restent valables.

#### Compléments de cours — Partie II (vagues de gravité)

**Équations d'un fluide parfait incompressible et homogène (Q15–Q18).** Conservation de la masse : $\partial_t\rho+\vec{\nabla}\cdot(\rho\vec{u})=0$, qui se réduit à $\vec{\nabla}\cdot\vec{u}=0$ en incompressible. Si de plus l'écoulement est irrotationnel, $\vec{u}=\vec{\nabla}\varphi$ et $\Delta\varphi=0$. L'équation d'Euler donnée dans le sujet $\rho\frac{D\vec{u}}{Dt}=-\vec{\nabla}p+\rho\vec{g}$ s'intègre alors en $\partial_t\varphi+\frac{u^2}{2}+gz+\frac{p}{\rho}=f(t)$. En régime stationnaire, on retrouve la relation de Bernoulli.

**Conditions de surface libre (Q19–Q20).** Condition cinématique : une particule de surface y reste, $u_z = \partial_t\eta+u_x\partial_x\eta$ en $z=\eta$. Condition dynamique : $p=p_0$ en $z=\eta$, d'où $g\eta = -(\partial_t\varphi+\frac{u^2}{2})_{z=\eta}$.

En linéarisant (petites amplitudes, petites vitesses) en $z=0$ : $\partial_z\varphi = \partial_t\eta$ et $g\eta = -\partial_t\varphi$.

**Vague linéaire (Q21–Q26).** Avec $\varphi = X(x,t)Z(z)$, Laplace donne $\partial_x^2 X=-k^2X$ et $Z''=k^2Z$. La condition au fond $Z'(-H)=0$ sélectionne $Z\propto\cosh[k(z+H)]$.

La dispersion $\omega^2 = gk\tanh(kH)$ redonne les limites classiques : eau profonde $\omega^2=gk$ ($v_\varphi=\sqrt{g/k}$, $v_g=v_\varphi/2$), eau peu profonde $\omega^2=gk^2H$ ($v_\varphi=v_g=\sqrt{gH}$, non dispersif).

En profondeur quelconque, $v_g=(v_\varphi/2)[1+2kH/\sinh(2kH)]$.

**Réfraction et amplitude (Q28–Q30).** À un changement de profondeur, la continuité des phases à l'interface donne la loi de Snell $\sin i/v_\varphi=\text{cste}$. En eau peu profonde, $\sin i_1/\sin i_2=\sqrt{H_1/H_2}$ en incidence oblique. Les crêtes s'orientent parallèlement au rivage.

En incidence normale sans réflexion ni dissipation, la conservation du flux d'énergie $E_m v_g$ donne $A_2/A_1=\sqrt{v_{g1}/v_{g2}}$. En eau peu profonde sur un fond de profondeur lentement variable, on obtient la loi de Green $A\propto H^{-1/4}$. L'absence de réflexion devient incompatible avec la continuité du profil sur une marche lorsque $v_{g1}\ne v_{g2}$.

## Bilan

**Méthodes à retenir** :

- Choc élémentaire : compter les particules dans le cylindre balayé ($N=\rho S v\tau/m$), force = impulsion/durée (Q1–Q3).
- Vent apparent : $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$ ; mouvement uniforme = résultante nulle (Q5, Q6, Q8).
- Bilan vectoriel avec décompositions orthogonales : égaler les normes au carré (Q10) ; inégalité $\sigma_1>1$ (Q11) ; optimisation de $v_p$ en $\beta_0$ et $\sigma_1$ (Q12–Q14).
- Vague linéaire : $\Delta\varphi=0$, conditions de surface linéarisées en $z=0$, $Z\propto\cosh[k(z+H)]$, dispersion $\omega^2=gk\tanh(kH)$, $v_g=(v_\varphi/2)[1+2kH/\sinh(2kH)]$ (Q15–Q26).
- En eau peu profonde, utiliser la loi de Snell pour la réfraction. À incidence normale, la conservation du flux $E_m v_g$ sans réflexion ni dissipation donne $A\propto H^{-1/4}$ pour une variation lente de profondeur (Q28–Q30).

**Prérequis à revoir** : dérivée particulaire et conditions de surface libre, mise sous forme de gradient de l'équation (6) et relation de Bernoulli, séparation des variables pour l'équation de Laplace, vitesse de phase/groupe, loi de Snell pour les ondes, conservation de l'énergie d'une onde.

**Questions classiques transposables** : Q6 (vitesse limite vent arrière), Q10 (norme d'une résultante à deux composantes orthogonales), Q24–Q26 (dispersion des vagues de gravité, limites peu profonde/profonde), Q27 (battements), Q28 (réfraction des vagues), Q30 (loi de Green).
