# Mines-Ponts PC — Physique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a0c12380b0a6cbc4aadf72b74957450ff4b597f7#diff-6ccf1a90382e1bdd26f71f25afedd224332a3b702b22424979e1f5713f3b42ce) |

## Présentation du sujet

Comment le vent peut-il faire avancer une planche vers l’amont ? Pourquoi les crêtes des vagues arrivent-elles souvent presque parallèles à la plage ? Les deux parties de **Planche à voile et vagues** traitent ces questions indépendamment. Dans les deux cas, la difficulté tient au choix du bilan : additionner des forces n’est pas additionner leurs intensités ; raccorder des phases n’est pas raccorder des flux d’énergie.

- **Q1 à Q14 — Planche à voile.** Le flux de quantité de mouvement donne d’abord un ordre de grandeur de la poussée. On passe ensuite à des lois de force mesurées, quadratiques en vitesse relative. Au près, les bases dans lesquelles s’expriment les actions de l’air et de l’eau sont différentes.
- **Q15 à Q30 — Vagues.** Les bilans de masse et de quantité de mouvement conduisent à un problème pour le potentiel des vitesses. Sa résolution demande de distinguer le fond, la surface mobile et la surface au repos. On utilise ensuite la relation de dispersion sans avoir à recalculer l’écoulement.

**Organisation possible des 4 heures, sans calculatrice :** réserver environ 1 h 30 à la planche, 2 h 10 aux vagues et 20 min à la lecture et aux vérifications. Les bilans de Q1–Q3 et Q15–Q17, le changement de référentiel de Q5 et les limites de Q25 constituent des entrées accessibles. Les calculs les plus sensibles aux signes sont Q4, Q7 et Q19–Q24.

## Partie I — Étude de la planche à voile

Le référentiel de l’eau sert à décrire la route de la planche. Pour calculer l’action d’un fluide sur un obstacle, il faut en revanche connaître la vitesse de ce fluide **par rapport à l’obstacle**.

### I.A — Navigation par vent arrière

### Q1
> [!INDICATION]
> Représenter, juste avant les impacts, la région de l’air qui pourra atteindre la voile pendant la durée considérée.

#### Solution

On commence par l’expérience sur une voile immobile. Le vent est uniforme, normal à la voile, et toutes les molécules ont la même vitesse. Une molécule située devant la surface $S$ peut la rejoindre pendant $\tau$ si sa distance initiale à la voile ne dépasse pas $v_v\tau$. Les effets de bord étant écartés, le volume à considérer vaut $S v_v\tau$.

La masse d’air qu’il contient vaut $\rho_a S v_v\tau$ ; chaque molécule contribue pour $m$ à cette masse. Ainsi,

$$\boxed{N=\frac{\rho_a}{m}S v_v\tau}$$

> [!PIEGE]
> Si $v_v$ désigne la vitesse dans le référentiel de l’eau et que la voile avance déjà, ce n’est plus $v_v\tau$ qui mesure la distance rattrapée. Le calcul demandé en Q1–Q3 utilise la vitesse incidente sur une voile fixe ; Q5 fera la substitution pour la voile mobile.

### Q2
> [!INDICATION]
> Choisir d’abord la molécule comme système. Relier l’impulsion reçue à ses quantités de mouvement avant et après le choc, puis changer de système.

#### Solution

Dans le référentiel galiléen où la voile est fixe, la quantité de mouvement incidente est $m v_v\hat e_x$. Le modèle suppose qu’elle est entièrement cédée à la voile : il ne s’agit pas d’une réflexion élastique. L’impulsion de la voile sur la molécule est donc $-m v_v\hat e_x$, si l’on néglige les actions extérieures sur la molécule pendant le choc.

L’impulsion réciproque a le signe opposé. En divisant cette impulsion par la durée du transfert, on trouve la force moyenne **de la molécule sur la voile** :

$$\boxed{\vec f=\frac{m v_v}{\tau}\hat e_x}$$

On n’a besoin ni de supposer une décélération uniforme ni de connaître la valeur maximale de la force. Une hypothèse de force constante ne serait nécessaire que pour identifier cette moyenne à une valeur instantanée.

### Q3
> [!INDICATION]
> Faire le bilan de toute la quantité de mouvement transférée pendant un même intervalle de temps.

#### Solution

Le nombre d’impacts par unité de temps vaut $N/\tau$. Chaque impact apporte à la voile une impulsion $m v_v\hat e_x$. En multipliant le débit de molécules par l’impulsion apportée par chacune, on obtient

$$\vec F=\frac{N}{\tau}\,m v_v\hat e_x.$$

D’après Q1 :

$$\boxed{\vec F=\rho_a S v_v^2\hat e_x}$$

Une puissance de la vitesse vient du débit d’air intercepté ; l’autre vient de la quantité de mouvement de cet air. La durée microscopique $\tau$ a disparu. Ce calcul explique la dépendance quadratique, sans déterminer le coefficient aérodynamique d’une voile réelle.

### Q4
> [!INDICATION]
> Nommer le point où la verticale du pied de mât coupe le côté opposé. Quelles aires peut-on comparer sans calculer deux hauteurs ?

> [!INDICATION]
> Dans le petit triangle contenant le mât, deux angles sont connus. Chercher, par la loi des sinus, la longueur découpée sur le côté opposé à $O$.

#### Solution

Appelons $T$ la tête de mât et $B$ le sommet libre de la voile. Le triangle complet possède deux côtés $TO=TB=a$ encadrant l’angle $\alpha$. En prenant $TO$ pour base, la hauteur correspondante vaut $a\sin\alpha$, d’où

$$\boxed{S=\tfrac12 a^2\sin\alpha}$$

La verticale issue de $O$ rencontre $TB$ en $I$. Le morceau grisé à droite sur la figure 1 est le triangle $OTI$, qui contient le mât.

Ses angles en $O$ et en $T$ sont $\theta$ et $\alpha$. L’angle restant vaut $\pi-(\alpha+\theta)$. La loi des sinus s’écrit

$$\frac{TI}{\sin\theta}=\frac{a}{\sin(\alpha+\theta)}.$$

Pour comparer les aires, changeons de base : les bases $TI$ et $TB$ sont portées par la même droite et le sommet $O$ est commun. Le rapport des aires vaut donc $TI/TB$, d’où

$$\boxed{S'=\frac{a^2\sin\alpha}{2}\frac{\sin\theta}{\sin(\alpha+\theta)}}$$

La force par unité d’aire est la même sur toute la voile. Pour partager la poussée en deux, $I$ doit être **le milieu de $TB$**. On obtient successivement

$$\begin{aligned}
2\sin\theta_d&=\sin(\alpha+\theta_d),\\
(2-\cos\alpha)\sin\theta_d&=\sin\alpha\cos\theta_d.
\end{aligned}$$

Ainsi,

$$\boxed{\tan\theta_d=\frac{\sin\alpha}{2-\cos\alpha}}$$

Pour $\alpha=60^\circ$, le triangle est équilatéral : la médiane issue de $O$ y est aussi bissectrice. On retrouve, sans calculatrice, **$\theta_d=30^\circ$**, soit $0{,}52\ \mathrm{rad}$.

> [!METHODE]
> Une droite issue d’un sommet partage un triangle en deux aires égales si elle passe par le milieu du côté opposé. Elle ne partage pas pour autant l’angle en deux angles égaux dans un triangle quelconque.

### Q5
> [!INDICATION]
> Écrire la composition des vitesses de l’air, de la planche et de l’eau avant de projeter sur l’axe du vent.

#### Solution

La vitesse de l’air par rapport à l’eau est la somme de sa vitesse par rapport à la planche et de la vitesse de la planche par rapport à l’eau. Le vent apparent est donc

$$\boxed{\vec v_{\rm va}=\vec v_v-\vec v_p}$$

Dans cette sous-partie seulement, les deux mouvements sont colinéaires et de même sens. On a $\vec v_{\rm va}=(v_v-v_p)\hat e_x$. La vitesse incidente à utiliser dans la loi de soufflerie est la norme de ce vecteur ; le sens de la force dépend de son orientation.

### Q6
> [!INDICATION]
> Quelle vitesse relative intervient côté air ? Et côté eau ? Avant d’extraire une racine carrée, déterminer de quel côté de la voile le vent doit arriver pour entretenir le mouvement.

#### Solution

L’eau est au repos dans le référentiel d’étude : la résistance de l’eau a pour norme $\rho_e C_pS_pv_p^2/2$ et tire la planche vers l’arrière. Pour l’équilibrer, l’air doit pousser vers l’avant. Il faut donc $v_v-v_p>0$. À vitesse uniforme, les deux normes sont égales :

$$\tfrac12\rho_a C_v S(v_v-v_p)^2=\tfrac12\rho_e C_p S_p v_p^2.$$

Avec $\sigma=\sqrt{\rho_e C_p S_p/(\rho_a C_v S)}$, la racine positive donne $v_v-v_p=\sigma v_p$, puis

$$\boxed{v_p=\frac{v_v}{1+\sigma}}$$

Pour une résistance non nulle, $\sigma>0$ : **la vitesse est strictement inférieure à celle du vent**. L’essai $v_p=v_v$ le confirme immédiatement : il resterait de la résistance dans l’eau, mais il n’y aurait plus de vent dans la voile.

### I.B — Navigation « au près »

### Q7
> [!INDICATION]
> Calculer le carré de la norme d’une différence vectorielle. Le signe du produit scalaire est donné par l’allure « au près », indépendamment du dessin.

#### Solution

La composition de Q5 reste valable, mais pas la soustraction des normes. Par définition de la remontée au vent, $\vec v_v\cdot\vec v_p<0$. Pour concilier ce signe avec l’angle aigu de l’énoncé, notons $\beta_0$ l’angle de $\vec v_p$ avec la direction **d’où vient** le vent, c’est-à-dire avec $-\vec v_v$. L’angle entre les deux vecteurs vitesses est $\pi-\beta_0$.

$$\begin{aligned}
v_{\rm va}^2&=v_v^2+v_p^2-2\vec v_v\cdot\vec v_p,\\
&=v_v^2+v_p^2+2v_vv_p\cos\beta_0.
\end{aligned}$$

Le déplacement de la planche ajoute donc un terme strictement positif à $v_v^2$ : **le vent apparent est plus fort que le vent réel**. La même expression montre qu’il est également plus fort que $v_p$.

### Q8
> [!INDICATION]
> Distinguer deux constructions : le polygone des forces horizontales et le triangle de composition des vitesses. Ils n’utilisent pas la même échelle.

#### Solution

La vitesse étant constante en norme **et** en direction, l’accélération du centre d’inertie est nulle. Les seules actions horizontales du modèle sont les résultantes de l’air et de l’eau. Il vient

$$\boxed{\vec F_{\rm res}=-\vec F_{\rm pro}}$$

Leur intensité est la même. Cela ne dit pas que leurs points d’application coïncident. Pour compléter la vue de dessus :

1. Au centre des efforts de la voile, additionner la portance normale au vent apparent et la traînée parallèle à ce vent. La diagonale issue de ce centre est $\vec F_{\rm pro}$.
2. Au niveau de la planche et de sa dérive, tracer $\vec F_{\rm res}$ parallèle à cette diagonale, en sens contraire et de même longueur à l’échelle des forces.
3. Tracer $\overrightarrow{AB}=\vec v_p$ de longueur arbitraire selon la flèche qui indique la **route**, vers l’avant.
4. Le vent réel est dirigé selon $+\hat e_x$, vers le bas sur la figure 2. Depuis $A$, tracer une demi-droite dans cette direction. Depuis $B$, tracer une demi-droite parallèle au vent apparent indiqué en figure 3 et de même sens. Leur intersection donne $C$.

La flèche $\overrightarrow{BC}$ représente le vent apparent. La flèche $\overrightarrow{AC}$ représente le vent réel puisque $\vec v_v=\vec v_p+\vec v_{\rm va}$. La projection de $\vec v_v$ sur la route est négative, comme attendu au près.

```text
                                  ● B
                              ↗  ╱
                        v_p ╱   ╱
                           ╱   ╱
                        A ●   ↙ v_va
                          │  ╱
                      v_v ↓ ╱
                          │╱
                        C ●

   ↖ F_res (planche et dérive)     ↘ F_pro (voile, en C_E)
```

> [!PIEGE]
> La résultante de l’eau n’est pas une simple force de frottement tangentielle à la route. La dérive permet aussi une force latérale. Par ailleurs, le bilan de translation n’est pas un bilan des moments des forces.

### Q9
> [!INDICATION]
> Raisonner par l’absurde : si l’angle de dérive s’annule, quelle orientation devrait prendre la force totale de la voile pour que le mouvement reste uniforme ?

> [!INDICATION]
> Pour exclure cette orientation sans mesurer d’angle sur la figure, comparer des projections sur le vent apparent.

#### Solution

Notons $\beta_e$ l’angle entre l’axe de la planche et sa vitesse. Si $\beta_e=0$, le coefficient de portance hydrodynamique s’annule. L’eau ne fournit plus qu’une traînée dirigée selon $-\vec v_p$. Pour satisfaire Q8, la force de la voile, non nulle, devrait donc pointer selon $+\vec v_p$.

Testons cette hypothèse sur la direction du vent apparent. Au près,

$$\vec v_p\cdot\vec v_{\rm va}=\vec v_p\cdot\vec v_v-v_p^2<0.$$

En revanche, en projetant la force de la voile, on élimine sa portance par orthogonalité. Il reste

$$\vec F_{\rm pro}\cdot\vec v_{\rm va}=\tfrac12\rho_a S C_{v,\parallel}v_{\rm va}^3\geq0.$$

Ces deux projections ne peuvent être celles de vecteurs positivement colinéaires. Une traînée hydrodynamique axiale seule ne peut donc équilibrer la force de la voile. On en déduit **$\beta_e\ne0$**. C’est une condition nécessaire, pas une condition suffisante d’équilibre.

### Q10
> [!INDICATION]
> Les composantes portant les noms « parallèle » et « perpendiculaire » sont-elles définies par rapport au même vecteur dans l’air et dans l’eau ?

> [!INDICATION]
> Chercher une quantité calculable dans chacune des deux bases et qui ne change pas lorsqu’on change de base.

#### Solution

D’après Q8, les deux résultantes ont même norme. Du côté de la voile, portance et traînée sont orthogonales ; le théorème de Pythagore donne

$$\|\vec F_{\rm pro}\|=\tfrac12\rho_a S v_{\rm va}^2\sqrt{C_{v,\perp}^2+C_{v,\parallel}^2}.$$

Du côté de l’eau, la base est différente mais également orthonormée :

$$\|\vec F_{\rm res}\|=\tfrac12\rho_e S_p v_p^2\sqrt{C_{p,\perp}^2+C_{p,\parallel}^2}.$$

Les coefficients de voile sont pris à l’angle d’attaque de la voile ; ceux de planche à l’angle de dérive. En isolant le rapport $v_{\rm va}^2/v_p^2$, on obtient le paramètre sans dimension

$$\boxed{\sigma_1=\frac{\rho_e S_p}{\rho_a S}\frac{\sqrt{C_{p,\parallel}^2+C_{p,\perp}^2}}{\sqrt{C_{v,\parallel}^2+C_{v,\perp}^2}}}$$

Enfin, l’expression géométrique de $v_{\rm va}^2$ obtenue en Q7 fournit la relation (5) :

$$\boxed{v_p^2+v_v^2+2v_pv_v\cos\beta_0=\sigma_1 v_p^2}$$

> [!PIEGE]
> Égaler les deux traînées entre elles et les deux portances entre elles serait injustifié : la direction du vent apparent n’est pas la direction de la route. L’égalité des normes est nécessaire ; elle ne dispense pas du réglage des directions pour réaliser effectivement l’équilibre.

### Q11
> [!INDICATION]
> Diviser l’équation (5) par la seule vitesse au carré figurant dans son membre de droite. Examiner le signe de chaque terme restant.

#### Solution

Introduisons deux nombres sans dimension : le rapport $r=v_v/v_p$ et le cosinus $c=\cos\beta_0$. Le premier est strictement positif pour la navigation envisagée ; le second appartient à $]0,1[$. L’équation se réduit à

$$\sigma_1=1+r^2+2rc.$$

Les deux termes dépendant de $r$ sont positifs. Ainsi **$\sigma_1>1$**. On retrouve l’interprétation de Q7 : $\sigma_1$ est le rapport du carré du vent apparent au carré de la vitesse de la planche.

### Q12
> [!INDICATION]
> Repérer dans la variable $r$ la valeur correspondant à l’égalité des vitesses. Est-il nécessaire de résoudre l’équation du second degré pour se situer d’un côté ou de l’autre de cette valeur ?

#### Solution

Pour une direction donnée, la fonction $h(r)=1+r^2+2rc$ a pour dérivée $2(r+c)>0$. Le régime uniforme impose $h(r)=\sigma_1$ et le seuil $v_p=v_v$ correspond à $r=1$. Il suffit donc d’évaluer la fonction au seuil : $h(1)=2+2c$.

La planche est plus rapide que le vent si $r$ est **inférieur** à $1$, soit si $\sigma_1<h(1)$. On trouve bien

$$\boxed{\cos\beta_0>\frac{\sigma_1-2}{2}}$$

L’égalité caractérise des vitesses égales. À titre de contrôle, si $\sigma_1\geq4$, aucun angle aigu ne vérifie le critère ; pour $1<\sigma_1\leq2$, tout angle du domaine le vérifie dans l’équation scalaire.

### Q13
> [!INDICATION]
> Garder le vent réel et le réglage $\sigma_1$ fixes. Étudier comment doit varier $r$ quand le cosinus de l’angle augmente.

#### Solution

La solution positive de $r^2+2cr+1-\sigma_1=0$ est

$$r=\sqrt{c^2+\sigma_1-1}-c.$$

L’autre solution est négative et ne peut pas être un rapport de normes. À réglage fixé,

$$\frac{\mathrm dr}{\mathrm dc}=\frac{c}{\sqrt{c^2+\sigma_1-1}}-1<0.$$

Quand $c$ croît, $r$ diminue et la vitesse $v_v/r$ augmente. Or le cosinus est décroissant en $\beta_0$ dans le domaine étudié. **Il faut donc choisir l’angle $\beta_0$ le plus petit possible.**

L’intervalle étant ouvert, il s’agit mathématiquement d’une borne supérieure, obtenue en faisant tendre $c$ vers $1$ :

$$\boxed{\lim_{\beta_0\to0^+}v_p=\frac{v_v}{\sqrt{\sigma_1}-1}}$$

Cette optimisation porte sur (5) à coefficient constant. Elle ne constitue pas une démonstration qu’une voile réelle, dont les coefficients et la direction de poussée dépendent du réglage, puisse propulser directement face au vent.

### Q14
> [!INDICATION]
> Cette fois, garder l’angle fixe. Dans l’expression de Q11, comparer deux valeurs du paramètre de réglage et les rapports de vitesses qui leur correspondent.

#### Solution

À $c$ constant, $1+r^2+2rc$ augmente avec $r$. Un réglage qui diminue $\sigma_1$ diminue donc $r$ et augmente la vitesse de la planche.

Il faut **réaliser le plus petit $\sigma_1$ compatible avec le matériel et l’équilibre vectoriel**, en respectant $\sigma_1>1$.

On peut contrôler ce résultat sur la racine de Q13. Pour $\sigma_1\to1^+$ et $c>0$, le radical tend vers $c$ et $r$ tend vers zéro. La vitesse formelle divergerait. Le sujet ne donne pas de plage expérimentale des coefficients qui permettrait d’en déduire un maximum numérique ou un angle d’attaque optimal.

## Partie II — Physique des vagues

On adopte une verticale $z$ ascendante : le fond est en $-H$ et la surface au repos en $0$. La surface en mouvement est inconnue ; il faudra déterminer simultanément sa hauteur $\eta$ et le potentiel $\Phi$ de l’écoulement.

### II.A — Les équations de la vague linéaire

### Q15
> [!INDICATION]
> Considérer une boîte immobile. Sur les deux faces normales à $x$, comparer les masses traversant les faces pendant le même temps ; faire ensuite de même selon $z$.

#### Solution

La masse contenue dans le petit volume fixe $\mathrm d\tau=\mathrm dx\,\mathrm dy\,\mathrm dz$ augmente de $\partial_t\rho\,\mathrm d\tau\,\mathrm dt$. Le débit massique algébrique vers les $x$ croissants est $\rho u_x\,\mathrm dy\,\mathrm dz$. Le gain par les deux faces normales à $x$ est donc, au premier ordre,

$$\begin{aligned}
\mathrm dm_x&=\big[(\rho u_x)(x,z,t)-(\rho u_x)(x+\mathrm dx,z,t)\big]\,\mathrm dy\,\mathrm dz\,\mathrm dt,\\
&=-\partial_x(\rho u_x)\,\mathrm d\tau\,\mathrm dt.
\end{aligned}$$

Les faces normales à $z$ donnent $-\partial_z(\rho u_z)\,\mathrm d\tau\,\mathrm dt$. Il n’y a pas de flux par les faces normales à $y$. En égalant l’accumulation à la somme des gains, puis en divisant par le volume et par le temps, on trouve la loi locale de conservation de la masse :

$$\boxed{\partial_t\rho+\partial_x(\rho u_x)+\partial_z(\rho u_z)=0}$$

> [!METHODE]
> L’accumulation dans un volume **fixe** utilise la dérivée partielle en temps. Le mouvement du fluide est déjà pris en compte par les flux aux faces.

### Q16
> [!INDICATION]
> Développer les dérivées des produits dans Q15 et regrouper les termes contenant une dérivée de la masse volumique.

#### Solution

En développant, on reconnaît la dérivée de la masse volumique **le long du mouvement** :

$$\underbrace{\partial_t\rho+u_x\partial_x\rho+u_z\partial_z\rho}_{\mathrm D\rho/\mathrm Dt}+\rho(\partial_xu_x+\partial_zu_z)=0.$$

L’incompressibilité signifie que chaque particule matérielle conserve son volume. Comme elle conserve aussi sa masse, $\mathrm D\rho/\mathrm Dt=0$. En divisant le terme restant par $\rho$ :

$$\boxed{\partial_xu_x+\partial_zu_z=0}$$

Cette démonstration n’exige pas que toutes les particules aient initialement la même masse volumique. L’hypothèse supplémentaire d’un liquide homogène interviendra pour intégrer le terme de pression en Q18.

### Q17
> [!INDICATION]
> Les hypothèses d’irrotationnalité et d’incompressibilité ont deux rôles distincts. Utiliser l’une pour introduire le potentiel, puis l’autre pour obtenir son équation.

#### Solution

L’irrotationnalité permet de représenter la vitesse par le gradient du potentiel : $u_x=\partial_x\Phi$ et $u_z=\partial_z\Phi$. La divergence nulle trouvée en Q16 devient alors

$$\boxed{\partial_{xx}\Phi+\partial_{zz}\Phi=\Delta\Phi=0}$$

Il s’agit d’une équation spatiale valable **à chaque instant**. L’absence de dérivée en temps dans cette équation n’impose pas une surface stationnaire : le temps interviendra par les conditions aux limites.

### Q18
> [!INDICATION]
> Dans l’équation d’Euler donnée, remplacer la vitesse par son expression en fonction du potentiel. Chercher alors le gradient d’une quantité scalaire.

> [!INDICATION]
> Lorsqu’un gradient spatial est nul, par rapport à quelles variables sa primitive est-elle constante ?

#### Solution

La pesanteur est $-g\hat e_z$ et le terme de pression est $-\nabla p$. Pour un liquide homogène de masse volumique constante, $\nabla p/\rho=\nabla(p/\rho)$. De plus, $\partial_t\vec u=\nabla(\partial_t\Phi)$. Dans l’écoulement irrotationnel, l’accélération convective est déjà écrite dans (6) sous la forme $\nabla(|\vec u|^2/2)$. En ramenant tous les termes à gauche, il vient

$$\nabla\left(\partial_t\Phi+\frac{|\vec u|^2}{2}+gz+\frac{p}{\rho}\right)=\vec0.$$

À tout instant, la parenthèse est la même en tous les points du domaine connexe. Cette valeur peut encore dépendre du temps :

$$\boxed{\partial_t\Phi+\frac{|\vec u|^2}{2}+gz+\frac{p}{\rho}=f(t)}$$

En régime stationnaire, un potentiel indépendant du temps peut être choisi. On retrouve **Bernoulli** : la somme de l’énergie cinétique massique, de l’énergie potentielle massique et de $p/\rho$ est constante. Ici la constante est commune à toutes les lignes de courant grâce à l’irrotationnalité.

> [!METHODE]
> Ajouter à $\Phi$ une fonction du temps ne modifie pas le champ de vitesse. Sa dérivée s’ajoute en revanche à $f(t)$. Cela explique la liberté utilisée ensuite pour prendre $f=p_0/\rho$.

### Q19
> [!INDICATION]
> Suivre une particule située à la surface et écrire son altitude de deux manières. En dérivant, ne pas oublier son déplacement horizontal.

#### Solution

Pour la particule de coordonnées $x(t),z(t)$ qui appartient à la surface, on a constamment $z(t)=\eta(x(t),t)$. La règle de dérivation d’une fonction composée donne

$$\dot z(t)=\partial_t\eta+\dot x(t)\,\partial_x\eta.$$

Les vitesses $\dot z$ et $\dot x$ sont celles du fluide **à la surface effective**. En les exprimant à l’aide du potentiel, la condition cinématique exacte est

$$\boxed{\left.\partial_z\Phi\right|_{z=\eta}=\partial_t\eta+\left.\partial_x\Phi\right|_{z=\eta}\partial_x\eta}$$

Le terme en $\partial_x\eta$ a un sens géométrique : se déplacer horizontalement sur un profil incliné contribue au changement d’altitude, même si le profil est momentanément indépendant du temps.

### Q20
> [!INDICATION]
> Identifier la pression exercée de l’autre côté de la surface. Utiliser ensuite l’intégrale d’Euler avec la constante choisie dans l’énoncé.

#### Solution

La pression de l’air est $p_0$. Le modèle néglige la tension superficielle, donc tout saut de pression associé à la courbure de la surface. La continuité des contraintes normales dans ce modèle impose

$$\boxed{p(x,\eta(x,t),t)=p_0}$$

À l’altitude $\eta$, les termes $p/\rho$ et $f(t)=p_0/\rho$ se compensent dans Q18. Il reste la condition dynamique exacte

$$\boxed{\eta=-\frac{1}{g}\left.\partial_t\Phi\right|_{z=\eta}-\frac{1}{2g}\left.|\nabla\Phi|^2\right|_{z=\eta}}$$

**Passage à la vague linéaire.** La perturbation de vitesse et la déformation de surface sont du premier ordre. Le carré de la vitesse dans Q20 et le produit $u_x\partial_x\eta$ dans Q19 sont du deuxième ordre. En outre, évaluer une dérivée de la perturbation $\Phi$ en $z=\eta$ plutôt qu’en $0$ introduit une correction proportionnelle à $\eta$ fois une dérivée de cette perturbation, elle aussi du deuxième ordre. Il reste donc

$$\begin{aligned}
\partial_t\eta&=\partial_z\Phi(x,0,t),\\
-g\eta&=\partial_t\Phi(x,0,t).
\end{aligned}$$

> [!PIEGE]
> Dans la condition exacte, on dérive $\Phi$ par rapport à $t$ à position fixée, puis on évalue en $z=\eta$. Ce n’est pas la dérivée temporelle de la fonction composée $\Phi(x,\eta(x,t),t)$.

### Q21
> [!INDICATION]
> Substituer le produit de fonctions dans l’équation de Laplace. Isoler d’un côté tout ce qui dépend de la profondeur.

#### Solution

Avec $\Phi=X(x,t)Z(z)$, les deux termes du laplacien deviennent $Z\partial_{xx}X$ et $XZ''$. Là où $XZ$ est non nul, l’annulation de leur somme équivaut à

$$\frac{Z''(z)}{Z(z)}=-\frac{\partial_{xx}X(x,t)}{X(x,t)}.$$

Varier $z$ à $x,t$ fixés ne peut pas changer le membre de droite. Varier $x$ ou $t$ à $z$ fixé ne peut pas changer le membre de gauche. Leur valeur commune $\mu$ ne dépend donc d’aucune des trois variables. On revient aux équations sans quotient, qui restent valables aux nœuds :

$$\begin{aligned}
\partial_{xx}X&=-\mu X,\\
Z''&=\mu Z.
\end{aligned}$$

Le choix $\mu>0$ admis par l’énoncé est cohérent avec une oscillation spatiale en $x$ et conduit à des fonctions hyperboliques en $z$. Les deux signes doivent être opposés pour que le laplacien soit nul.

### Q22
> [!INDICATION]
> Utiliser la condition de surface qui porte sur la vitesse verticale. Quelle dépendance en phase obtient-on en dérivant la hauteur imposée ?

#### Solution

À la surface au repos, la condition cinématique porte sur $\partial_t\eta$. Pour $\eta=A\cos(kx-\omega t)$, la dérivation du cosinus et celle de son argument introduisent chacune un signe moins. On a donc

$$X(x,t)Z'(0)=A\omega\sin(kx-\omega t).$$

La séparation définit $X$ et $Z$ à un facteur multiplicatif réciproque près. On choisit de placer toute l’amplitude dans le facteur vertical, ce qui donne

$$\boxed{X(x,t)=\sin(kx-\omega t)}$$

$$\boxed{\gamma=Z'(0)=A\omega}$$

Ce choix satisfait l’équation horizontale pour $\mu=k^2$. La dimension de $Z'(0)$ est bien celle d’une vitesse : c’est l’amplitude de la vitesse verticale en surface.

### Q23
> [!INDICATION]
> Dans la solution de l’équation verticale, choisir l’origine de l’argument des fonctions hyperboliques au fond. Quelle condition impose une paroi imperméable sur le potentiel ?

#### Solution

L’équation verticale devient $Z''=k^2 Z$. Une base de solutions adaptée au fond est $\cosh[k(z+H)]$, $\sinh[k(z+H)]$. Écrivons

$$Z(z)=D\cosh[k(z+H)]+E\sinh[k(z+H)].$$

Au fond, la vitesse verticale est nulle pour tout $x,t$, donc $Z'(-H)=0$. Or la dérivée du premier terme y est nulle, et celle du deuxième vaut $kE$. Il reste seulement le cosinus hyperbolique. La condition de Q22 donne alors

$$Dk\sinh(kH)=A\omega.$$

Par suite,

$$\boxed{\zeta=\frac{A\omega}{k}}$$

et la solution complète est

$$\boxed{\Phi(x,z,t)=\sin(kx-\omega t)\,\frac{A\omega}{k}\frac{\cosh[k(z+H)]}{\sinh(kH)}}$$

Le facteur qui multiplie le sinus est le $Z(z)$ demandé. Le potentiel a pour dimension $\mathrm{m^2\,s^{-1}}$ ; prendre son gradient redonne bien une vitesse.

> [!PIEGE]
> Une paroi imperméable impose la nullité de la vitesse **normale**, pas celle du potentiel. Une vitesse horizontale au fond est compatible avec le fluide parfait de l’énoncé.

### Q24
> [!INDICATION]
> Recenser les conditions aux limites déjà satisfaites. Dans la dernière condition, identifier les amplitudes de deux fonctions de même phase.

#### Solution

Le fond et la condition cinématique sont déjà pris en compte. Il reste la condition dynamique linéaire $\partial_t\Phi(x,0,t)=-g\eta(x,t)$. À $z=0$, le potentiel a pour coefficient vertical

$$Z(0)=\frac{A\omega}{k}\frac{\cosh(kH)}{\sinh(kH)}.$$

La dérivée temporelle du potentiel en surface vaut $-\omega Z(0)\cos(kx-\omega t)$. L’identité doit être vraie pour toute phase : $\omega Z(0)=gA$. Après simplification par l’amplitude non nulle,

$$\boxed{\omega^2=gk\tanh(kH)}$$

La condition dynamique ne fixe pas une nouvelle amplitude : elle indique **quels couples $(k,\omega)$ sont possibles**. Le signe est vérifiable puisque le membre de droite doit être positif pour décrire une oscillation.

### Q25
> [!INDICATION]
> Suivre un point de phase constante. Pour les limites, identifier le paramètre sans dimension qui figure dans la relation de dispersion.

#### Solution

Une crête de phase déterminée vérifie $kx(t)-\omega t=\mathrm{cste}$. Sa vitesse est $\dot x=\omega/k$, d’où

$$\boxed{v_\varphi=\sqrt{\frac{g}{k}\tanh(kH)}}$$

Comme $k=2\pi/\lambda$, le critère précis de faible profondeur est $kH\ll1$. La tangente hyperbolique est alors équivalente à son argument :

$$\boxed{v_\varphi\simeq\sqrt{gH}\qquad(kH\ll1)}$$

La profondeur règle la vitesse ; les différentes longueurs d’onde de ce régime se propagent à la même vitesse au premier ordre.

Pour $kH\gg1$, la tangente hyperbolique tend vers l’unité :

$$\boxed{v_\varphi\simeq\sqrt{\frac{g}{k}}\qquad(kH\gg1)}$$

La vitesse ne dépend plus de $H$, mais varie comme la racine carrée de la longueur d’onde. L’onde est **dispersive** : une grande longueur d’onde, encore petite devant l’échelle de la profondeur, a une vitesse de phase plus élevée qu’une petite longueur d’onde.

### Q26
> [!INDICATION]
> Différencier la relation de dispersion en gardant la profondeur fixe. Ne remplacer la tangente hyperbolique par une expression limite qu’après la dérivation générale.

> [!INDICATION]
> Pour comparer les deux vitesses, former leur rapport et utiliser une formule d’angle double hyperbolique.

#### Solution

La vitesse de groupe est la dérivée de $\omega(k)$, et non celle du quotient $\omega/k$. En dérivant Q24 à $H$ fixé, on trouve

$$2\omega v_g=g\left[\tanh(kH)+\frac{kH}{\cosh^2(kH)}\right].$$

C’est déjà l’expression de $v_g$ à profondeur arbitraire après division par $2\omega$.

Pour faire apparaître $v_\varphi$, divisons par $\omega/k$ et remplaçons $\omega^2$ par $gk\tanh(kH)$. Avec $s=kH$, il vient

$$\frac{v_g}{v_\varphi}=\frac12\left(1+\frac{s}{\sinh s\cosh s}\right).$$

D’où **$n=2$** et

$$\boxed{v_g=\frac{v_\varphi}{2}\left(1+\frac{2kH}{\sinh(2kH)}\right)}$$

Pour $s>0$, $\sinh(2s)>2s$ ; le terme correctif est compris strictement entre $0$ et $1$.

En faible profondeur, il tend vers $1$ : la vitesse de groupe rejoint la vitesse de phase, comme on l’attend d’une onde non dispersive. En grande profondeur, il tend vers $0$ : **$v_g/v_\varphi$ tend vers $1/2$**. Ce sont des bornes limites ; pour $kH$ fini et non nul, $1/2<v_g/v_\varphi<1$.

### Q27
> [!INDICATION]
> Appliquer l’identité trigonométrique de somme de deux cosinus, puis repérer la phase qui varie le plus lentement dans l’espace.

> [!INDICATION]
> Pour tracer, choisir $t=0$. Commencer par les enveloppes, placer leurs intersections, puis faire osciller la porteuse entre elles.

#### Solution

Les conditions et équations linéarisées permettent de superposer les deux solutions : la hauteur est $\eta_1+\eta_2$. Prenons $k_2>k_1>0$. La relation de dispersion est croissante puisque $v_g>0$, donc le même ordre vaut pour les pulsations. L’identité trigonométrique utilise la **demi-différence** et la **demi-somme** des phases. Avec l’ordre des notations demandé, cela donne

$$\begin{aligned}
k&=\tfrac12(k_2-k_1),\\
\omega&=\tfrac12(\omega_2-\omega_1),\\
k'&=\tfrac12(k_2+k_1),\\
\omega'&=\tfrac12(\omega_2+\omega_1).
\end{aligned}$$

Ainsi $k<k'$ et $\omega<\omega'$. La résultante est

$$\boxed{\eta(x,t)=2A\cos(kx-\omega t)\cos(k'x-\omega't)}$$

À $t=0$, les courbes $+2A\cos(kx)$ et $-2A\cos(kx)$ bornent le profil. Elles se croisent en $\lambda/4$, $3\lambda/4$, etc., où la vague est nécessairement nulle. Entre elles oscille la porteuse de longueur d’onde $\lambda'$. Voici les hauteurs du profil tracées par points ; on a choisi huit périodes de porteuse par période de modulation **pour le dessin seulement** :

```text
η(x,0)
 2A |*                           *       *                           *
    | *      *                    *     *                    *      *
    |       * *          *      *         *      *          * *
    |                   * *                     * *
  0 |--*---*---*---*****---*---*---*---*---*---*---*****---*---*---*--> x
    |           * *                                     * *
    |     *      *          * *             * *          *      *
    |   *                    *      * *      *                    *
-2A |    *                           *                           *
     |<- λ'->|
     |<----------------------------- λ ----------------------------->|
```

La période spatiale du **facteur signé** $\cos(kx)$ est $\lambda=2\pi/k$. Deux renflements successifs de l’amplitude en valeur absolue sont séparés de $\lambda/2$, et non de $\lambda$. La petite longueur $\lambda'=2\pi/k'$ repère deux points en phase de la porteuse.

> [!METHODE]
> Lorsque les deux nombres d’onde se rapprochent, la vitesse du facteur de modulation est le quotient de la différence des pulsations par celle des nombres d’onde. Sa limite est la dérivée calculée en Q26 : c’est le lien entre battements et vitesse de groupe.

### II.B — De l’influence du fond

### Q28
> [!INDICATION]
> Écrire la phase des deux ondes sur la ligne de raccordement, pas dans tout le plan. Quelle coordonnée reste libre sur cette ligne ?

> [!INDICATION]
> Distinguer ce que donne l’observation en un point de l’interface pendant une période et ce que donne la comparaison de deux points différents de l’interface.

#### Solution

Un front d’onde est un ensemble de points de même phase à un instant fixé. Pour une onde plane, $\vec k\cdot\vec R=\mathrm{cste}$ définit une droite orthogonale à $\vec k$ dans le plan horizontal : c’est la signification des pointillés. Les lignes de crêtes sont un exemple de tels fronts.

La profondeur change à $x=0$ ; la coordonnée le long du raccord est **$y$**. La continuité de la surface pour tout $y$ et à tout instant impose, avec les phases de l’énoncé,

$$A_1\cos(k_{1y}y-\omega t)=A_2\cos(k_{2y}y-\omega t).$$

À $y$ fixé, les deux signaux temporels sont identiques : leurs amplitudes positives sont égales. Leurs phases doivent aussi coïncider modulo $2\pi$. En faisant varier $y$ continûment, on en déduit l’égalité des coefficients de $y$. Ainsi,

$$\boxed{A_1=A_2}$$

$$\boxed{k_1\sin i_1=k_2\sin i_2}$$

Ce n’est pas $k_x$ qui est conservé : $x$ est précisément la direction dans laquelle le fond change. Dans chaque zone peu profonde, Q25 donne $v_{\varphi j}\simeq\sqrt{gH_j}$. La pulsation étant commune, le rapport $k_2/k_1$ est celui des vitesses de phase $v_{\varphi1}/v_{\varphi2}$. La loi de réfraction s’écrit donc, dans cette limite,

$$\boxed{\frac{\sin i_1}{\sin i_2}=\sqrt{\frac{H_1}{H_2}}}$$

La fonction demandée est la racine carrée. À incidence normale les deux sinus sont nuls ; on utilise alors la forme sans division.

### Q29
> [!INDICATION]
> Considérer une succession de profondeurs décroissantes, avec des lignes d’égale profondeur parallèles au rivage. Suivre l’angle mesuré à partir de la normale, et non à partir du rivage.

#### Solution

Si la profondeur varie peu sur une longueur d’onde, on peut appliquer Q28 à une succession de zones de profondeur presque constante. Pour un fond ne variant qu’en $x$, leurs raccords sont parallèles et la composante du vecteur d’onde le long de ces raccords se conserve. En régime peu profond, cela revient à conserver $\sin i/\sqrt H$.

Lorsque la vague entre dans une zone moins profonde, elle ralentit et sa longueur d’onde diminue à pulsation inchangée. Puisque $\sin i$ diminue lui aussi, **le vecteur d’onde se rapproche de la normale aux lignes d’égale profondeur**. Les crêtes, qui lui sont perpendiculaires, deviennent de plus en plus parallèles à ces lignes, donc à la côte si elles suivent le rivage. Une onde arrivant déjà à incidence normale ne change pas de direction.

### Q30
> [!INDICATION]
> À incidence normale, comparer les puissances moyennes qui traversent deux segments de même largeur, de part et d’autre de la transition.

> [!INDICATION]
> Confronter les deux prévisions d’amplitude sur une marche brutale. Une condition de continuité est-elle à abandonner, ou bien manque-t-il une onde dans le modèle ?

#### Solution

En régime établi, en l’absence de dissipation et d’onde réfléchie, toute la puissance incidente traverse la deuxième section. La largeur $\mathrm dy$ est la même à l’entrée et à la sortie ; aucune projection angulaire n’intervient ici. Il faut donc égaler les produits de l’énergie moyenne surfacique par la **vitesse de groupe** :

$$\tfrac12\rho g A_1^2 v_{g1}\,\mathrm dy=\tfrac12\rho g A_2^2 v_{g2}\,\mathrm dy.$$

En prenant la racine positive,

$$\boxed{\frac{A_2}{A_1}=\sqrt{\frac{v_{g1}}{v_{g2}}}}$$

En eau peu profonde, $v_g\simeq v_\varphi\simeq\sqrt{gH}$. On obtient ainsi

$$\boxed{\frac{A_2}{A_1}\simeq\left(\frac{H_1}{H_2}\right)^{1/4}}$$

**Vers le rivage, l’amplitude augmente** dans ce régime : lorsque l’énergie est transportée moins vite, il faut davantage d’énergie par unité de surface pour transmettre le même débit d’énergie.

**Pourquoi Q28 donnait-elle des amplitudes égales ?** On y raccordait directement deux sinusoïdes, l’une incidente et l’autre transmise, sur une marche abrupte. Si leurs amplitudes sont égales alors que leurs vitesses de groupe diffèrent, leurs flux diffèrent. Ce n’est pas la continuité de la surface qui est en défaut : c’est l’hypothèse d’un raccord brutal **sans réflexion**. En présence de réflexion, la hauteur du côté amont est la somme des hauteurs incidente et réfléchie, et le flux net est le flux incident moins le flux réfléchi. L’égalité des seules amplitudes incidente et transmise ne s’impose plus.

Pour un fond qui varie lentement à l’échelle de la longueur d’onde et une propagation normale, on peut au contraire négliger la réflexion et suivre une amplitude qui évolue progressivement avec $H$. On ne doit pas prolonger la croissance en $H^{-1/4}$ jusqu’à une divergence sur la plage : l’hypothèse de vague de petite amplitude cesse d’être valable.

## Bilan

- **Pour une force fluide**, identifier d’abord la vitesse relative. Une norme quadratique ne suffit jamais à décider du sens de la force.
- **Pour un mouvement uniforme**, commencer par une égalité vectorielle. Le passage aux normes est efficace lorsque les bases diffèrent, mais il perd une information de direction.
- **Pour une onde de surface**, écrire séparément l’imperméabilité du fond, le mouvement matériel de la surface et la pression à la surface. La condition cinématique fixe ici l’amplitude de vitesse verticale ; la condition dynamique fixe la dispersion.
- **Pour une propagation vers la côte**, poser deux questions différentes : quelle phase faut-il raccorder le long du rivage, et quelle énergie doit le traverser ? La première fait intervenir le vecteur d’onde ; la seconde, la vitesse de groupe.
