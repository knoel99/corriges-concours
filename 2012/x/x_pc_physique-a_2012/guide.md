# X PC — Physique A 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/591ac69ab5f12d4e08f0bc17d9528896ab3da100#diff-4d39e8e1a7211f0dc2b77a1a9819d937ce64f61f1ee6de6900cc992d2b3330e0) |

## Présentation du sujet

L'épreuve « Oscillations d'une bulle » dure quatre heures, sans calculatrice, et demande des applications numériques à un seul chiffre significatif. Le fil directeur est simple : une bulle d'air dans l'eau est un oscillateur harmonique, dont le ressort est le gaz comprimé et la masse l'eau mise en mouvement autour d'elle. Le sujet construit ce modèle par deux méthodes, puis l'enrichit d'un amortissement et le confronte à une expérience publiée (V. Leroy, M. Devaud, J.-C. Bacri, *Am. J. Phys.* 70, 1012, 2002).

- **Partie I (I.1 à I.8, repères Q1 à Q8)** : oscillations libres par une méthode énergétique. Loi de Laplace linéarisée, travail des forces de pression, énergie potentielle, champ de vitesse d'un écoulement incompressible à symétrie sphérique, énergie cinétique de l'eau, pulsation propre (pulsation de Minnaert), ordres de grandeur.
- **Partie II (II.1 à II.8, Q9 à Q16)** : la même pulsation par l'équation d'Euler linéarisée, puis les oscillations forcées par une surpression lointaine et le signal d'un microphone placé près de la bulle, avec un tracé soigné.
- **Partie III (III.1 à III.9, Q17 à Q25)** : l'eau devient compressible. Équation de d'Alembert, ondes sphériques, choix de l'onde divergente, et apparition d'un terme d'amortissement : la bulle perd de l'énergie en rayonnant du son.
- **Partie IV (IV.1 à IV.10, Q26 à Q35)** : oscillations forcées par une onde plane, amplitudes complexes, puis exploitation de courbes expérimentales et questions de culture physique (effets thermiques, analogie avec l'électron élastiquement lié).

**Notions mobilisées** : premier principe et loi de Laplace, théorème de l'énergie cinétique, cinématique des fluides incompressibles, équation d'Euler et linéarisation acoustique, équation de d'Alembert et ondes sphériques, oscillateur amorti en régime sinusoïdal forcé (résonance, facteur de qualité), lecture de courbes de résonance.

**Difficulté et gestion du temps.** Le sujet est progressif et très guidé ; chaque partie redonne les résultats utiles. Les calculs sont courts, mais les approximations au premier ordre doivent être justifiées proprement. Les questions I.1, I.4 à I.7, II.1 à II.3, III.1, III.2, IV.1 et IV.2 sont des points de cours à ne pas laisser passer. II.7 (tracé) et IV.6 (lecture de la figure) demandent du soin et du temps : comptez environ 50 minutes par partie et gardez une demi-heure pour la fin de la partie IV, riche en commentaires physiques.

**Conventions du corrigé** : pas de tension superficielle (l'énoncé n'en parle pas), donc pression continue à la paroi ; conditions à la paroi écrites en $r=R_0$ au premier ordre ; en régime sinusoïdal, $x(t)=\operatorname{Re}\left(\underline{x}\,e^{i\omega t}\right)$. Les titres suivent une numérotation continue, et chaque solution rappelle le repère de l'énoncé.

**Mode d'emploi** : cherchez chaque question seul, ouvrez la première indication en cas de blocage, réessayez, puis seulement ensuite lisez la solution.

## Partie I — Oscillations libres d'une bulle d'air

La partie écrit l'énergie mécanique de l'eau comme celle d'un oscillateur masse-ressort : énergie potentielle $\frac12Kr_1^2$ venue du gaz, énergie cinétique $\frac12M\dot r_1^2$ portée par l'eau. Tout se fait au premier ordre en $r_1/R_0$.

**Rappel de cours.**

- **Loi de Laplace** : pour un gaz parfait de rapport $\gamma$ constant subissant une transformation adiabatique réversible, $PV^{\gamma}$ reste constant.
- **Linéarisation** : pour $|u|\ll 1$, $(1+u)^{n}\simeq 1+nu$ ; une grandeur du second ordre (produit de deux petites quantités) est négligée devant une grandeur du premier ordre.
- **Écoulement incompressible** : $\operatorname{div}\vec v=0$ ; le débit volumique est le même à travers toutes les surfaces fermées qui entourent la même source, car rien ne s'accumule dans le fluide compris entre elles.
- **Divergence en sphériques** pour un champ radial $v(r)\,\vec u_r$ : $\operatorname{div}\vec v=\frac{1}{r^2}\frac{\partial\left(r^2v\right)}{\partial r}$.
- **Théorème de l'énergie cinétique** pour un système fermé : $dE_c=\delta W_{\text{ext}}+\delta W_{\text{int}}$ ; pour un fluide parfait incompressible, les forces intérieures ne travaillent pas.

### Q1

> [!INDICATION]
> Quelle loi relie pression et volume d'un gaz parfait en transformation adiabatique réversible ? Exprimez le volume de la bulle en fonction de son rayon.

> [!INDICATION]
> Écrivez la loi entre l'état d'équilibre $(P_0,R_0)$ et l'état $(P_0+p_a,R_0+r_1)$. Divisez par la valeur d'équilibre, puis développez au premier ordre en $r_1/R_0$.

#### Solution

**I.1** — L'air, gaz parfait de pression homogène $P_0+p_a$, subit une transformation adiabatique réversible : la loi de Laplace s'applique au volume $V_a$ de la bulle.

$$P\,V_a^{\gamma} = \text{cte}$$

Avec $V_a=\frac43\pi R^3$, la loi s'écrit entre l'équilibre et l'instant $t$ :

$$\left(P_0+p_a\right)\left(R_0+r_1\right)^{3\gamma} = P_0\,R_0^{3\gamma}$$

$$1+\frac{p_a}{P_0} = \left(1+\frac{r_1}{R_0}\right)^{-3\gamma}$$

Au premier ordre, le membre de droite vaut $1-3\gamma r_1/R_0$ :

$$\boxed{p_a(t) = -\frac{3\gamma P_0}{R_0}\,r_1(t)}$$

Le signe moins traduit le rappel : quand la bulle gonfle ($r_1>0$), sa pression baisse et l'eau extérieure la repousse.

> [!METHODE]
> Pour linéariser une loi de puissance, divisez d'abord par l'état d'équilibre pour faire apparaître des rapports $1+u$, puis utilisez $(1+u)^n\simeq 1+nu$. La différentiation logarithmique donne le même résultat : $dP/P=-3\gamma\,dR/R$.

> [!PIEGE]
> L'exposant porte sur le volume, donc sur $R^3$ : le facteur est $3\gamma$, pas $\gamma$. Oublier le 3 fausse toute la suite, en particulier la valeur de $c$.

### Q2

> [!INDICATION]
> Choisissez comme système toute l'eau. Sur quelles frontières s'exercent des forces de pression extérieures ?

> [!INDICATION]
> L'eau est incompressible : si la bulle gagne le volume $dV_a$, de combien se déplace la frontière lointaine de l'eau, où règne la pression $P_0$ ?

#### Solution

**I.2** — Le système est toute l'eau, comprise entre la paroi de la bulle et une surface lointaine où la pression vaut $P_0$. Les forces de pression extérieures s'exercent sur ces deux frontières.

- Sur la paroi, l'air exerce la pression $P_0+p_a$ : sans tension superficielle, la pression est continue. Quand la paroi balaie le volume $dV_a$ vers l'extérieur, ces forces sont motrices et fournissent $(P_0+p_a)\,dV_a$.
- L'eau garde un volume constant : la frontière lointaine recule donc du même volume $dV_a$, contre la pression $P_0$ qui s'y oppose. Le travail correspondant vaut $-P_0\,dV_a$.

$$\delta W = \left(P_0+p_a\right)dV_a-P_0\,dV_a$$

$$\boxed{\delta W = p_a\,dV_a}$$

La pression uniforme $P_0$ ne fournit aucun travail net à l'eau incompressible : seule compte la surpression du gaz.

> [!PIEGE]
> Ne comptez pas seulement le travail sur la paroi de la bulle : vous obtiendriez $(P_0+p_a)\,dV_a$, et une énergie potentielle linéaire en $r_1$ en plus du terme quadratique. Le travail de $P_0$ à la frontière lointaine compense ce terme.

### Q3

> [!INDICATION]
> Exprimez $dV_a$ au premier ordre en fonction de $dr_1$, et remplacez $p_a$ par le résultat de Q1.

> [!INDICATION]
> Une force dérive d'une énergie potentielle si son travail élémentaire s'écrit $-dU$, avec $U$ fonction de la seule position.

#### Solution

**I.3** — Au premier ordre, $dV_a=4\pi R_0^2\,dr_1$. Avec Q1 :

$$\delta W = -\frac{3\gamma P_0}{R_0}\,r_1\times 4\pi R_0^2\,dr_1$$

$$\delta W = -12\pi\gamma P_0R_0\,r_1\,dr_1$$

$$\delta W = -d\left(6\pi\gamma P_0R_0\,r_1^2\right)$$

Le travail élémentaire est l'opposé de la différentielle d'une fonction de $r_1$ seule : les forces de pression qui s'exercent sur l'eau dérivent de l'énergie potentielle $U(r_1)=\frac12Kr_1^2$, nulle à l'équilibre, avec

$$\boxed{K = 12\pi\gamma P_0R_0}$$

> [!METHODE]
> Le produit $p_a\,dV_a$ est déjà du second ordre, en $r_1\,dr_1$. Il suffit donc d'évaluer $dV_a$ au premier ordre, sur le rayon d'équilibre. C'est le même principe que pour l'énergie d'un ressort, quadratique en l'allongement.

### Q4

> [!INDICATION]
> Que vaut la divergence de la vitesse d'un fluide incompressible ? Écrivez-la pour un champ radial qui ne dépend que de $r$ et $t$.

> [!INDICATION]
> Pour fixer la fonction du temps, écrivez que l'eau au contact de la bulle a la vitesse de la paroi.

#### Solution

**I.4** — L'eau est incompressible, donc $\operatorname{div}\vec v=0$. Pour le champ radial $\vec v=v_1(r,t)\,\vec u_r$ :

$$\frac{1}{r^2}\,\frac{\partial\left(r^2v_1\right)}{\partial r} = 0$$

Ainsi $r^2v_1(r,t)$ ne dépend que de $t$. On peut aussi le voir sur un bilan : entre deux sphères de rayons $r$ et $r'$, l'eau incompressible ne s'accumule pas, donc le débit volumique $4\pi r^2v_1$ est le même à travers toutes les sphères.

À la paroi, la vitesse normale de l'eau est celle de l'interface, $v_1(R(t),t)=\dot r_1$, soit au premier ordre $v_1(R_0,t)=\dot r_1$. D'où

$$\boxed{v_1(r,t) = \frac{R_0^2}{r^2}\,\dot r_1(t)}$$

> [!PIEGE]
> La vitesse décroît en $1/r^2$, pas en $1/r$ : c'est le débit qui se conserve, et la surface d'une sphère croît en $r^2$.

### Q5

> [!INDICATION]
> Découpez l'eau en couches sphériques d'épaisseur $dr$, de volume $4\pi r^2\,dr$, et sommez leurs énergies cinétiques de $R_0$ à l'infini.

#### Solution

**I.5** — On somme sur l'eau ($r>R_0$ au premier ordre) :

$$E_c = \int_{R_0}^{+\infty}\frac12\,\rho_0\left(\frac{R_0^2\,\dot r_1}{r^2}\right)^2 4\pi r^2\,dr$$

$$E_c = 2\pi\rho_0R_0^4\,\dot r_1^2\int_{R_0}^{+\infty}\frac{dr}{r^2}$$

$$E_c = 2\pi\rho_0R_0^3\,\dot r_1^2$$

On a bien $E_c=\frac12M\dot r_1^2$, avec

$$\boxed{M = 4\pi\rho_0R_0^3}$$

L'intégrale converge parce que $v_1^2$ décroît en $1/r^4$ : l'essentiel de l'énergie cinétique est dans une couche d'eau de quelques rayons autour de la bulle. $M$ vaut trois fois la masse d'eau que la bulle déplace : c'est une **masse ajoutée**, et l'inertie de l'oscillateur est celle de l'eau, l'air étant beaucoup trop léger pour compter.

> [!METHODE]
> Pour une intégrale sur tout l'espace à symétrie sphérique, prenez l'élément de volume $4\pi r^2\,dr$ et vérifiez la convergence à l'infini avant de calculer.

### Q6

> [!INDICATION]
> Appliquez le théorème de l'énergie cinétique à l'eau. Quels travaux interviennent pour un fluide parfait incompressible, sans pesanteur ?

> [!INDICATION]
> Vous devez obtenir la conservation de $\frac12M\dot r_1^2+\frac12Kr_1^2$ ; dérivez par rapport au temps et identifiez un oscillateur harmonique.

#### Solution

**I.6** — On applique le théorème de l'énergie cinétique à l'eau, système fermé. Le fluide est parfait et incompressible : les forces intérieures ne travaillent pas. La pesanteur est négligée. Seules travaillent les forces de pression aux frontières (Q2, Q3) :

$$dE_c = p_a\,dV_a$$

$$dE_c = -dU$$

L'énergie mécanique $\frac12M\dot r_1^2+\frac12Kr_1^2$ est donc constante. En dérivant par rapport au temps et en simplifiant par $\dot r_1$ :

$$\boxed{M\,\ddot r_1+K\,r_1 = 0}$$

Le rayon oscille sinusoïdalement à la pulsation $\omega_0=\sqrt{K/M}$ :

$$\omega_0^2 = \frac{12\pi\gamma P_0R_0}{4\pi\rho_0R_0^3}$$

$$\omega_0^2 = \frac{3\gamma P_0}{\rho_0R_0^2}$$

Donc $\omega_0=c/R_0$, avec

$$\boxed{c = \sqrt{\frac{3\gamma P_0}{\rho_0}}}$$

C'est la pulsation de Minnaert. Le produit $f_0R_0$ ne dépend que du gaz et du liquide : plus la bulle est petite, plus elle chante aigu.

> [!METHODE]
> Pour un système conservatif à un degré de liberté, $E=\frac12M\dot x^2+\frac12Kx^2$ constant donne directement $\omega_0=\sqrt{K/M}$, sans écrire de force. Le « ressort » et la « masse » peuvent appartenir à deux milieux différents, ici le gaz et l'eau.

> [!PIEGE]
> L'énergie cinétique est celle de l'eau, pas de l'air. Une masse fondée sur l'air donnerait une fréquence plusieurs dizaines de fois trop élevée.

### Q7

> [!INDICATION]
> Exprimez $3\gamma P_0$ à l'aide de $\omega_0$ grâce à Q6.

#### Solution

**I.7** — D'après Q6, $3\gamma P_0=\rho_0\,\omega_0^2R_0^2$. Reporté dans Q1 :

$$\boxed{p_a(t) = -\rho_0R_0\,\omega_0^2\,r_1(t)}$$

Cette forme ne contient plus les propriétés du gaz : elles sont cachées dans $\omega_0$. Elle resservira dans les parties II à IV.

### Q8

> [!INDICATION]
> Calculez $c$ ; la vitesse du son dans l'air est une donnée de culture générale (quelques centaines de m·s⁻¹).

> [!INDICATION]
> Pour juger l'homogénéité de la pression dans la bulle, comparez le temps que met le son pour traverser la bulle à la période d'oscillation. Remarquez que le rapport ne dépend pas de $R_0$.

#### Solution

**I.8** — Application numérique :

$$c = \sqrt{\frac{3\times 1{,}4\times 1{,}0\times 10^5}{1{,}0\times 10^3}}\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{c \approx 2\times 10^1\ \text{m}\cdot\text{s}^{-1}}$$

(plus précisément $\sqrt{420}\approx 20{,}5$ m·s⁻¹). La vitesse du son dans l'air vaut environ $3\times 10^2$ m·s⁻¹ (340 m·s⁻¹ à 20 °C) : $c$ est environ quinze fois plus petite. Ce n'est pas une vitesse de propagation : $c$ mesure le rapport entre la raideur du gaz et l'inertie de l'eau.

**Pression homogène.** La durée de traversée de la bulle par le son dans l'air, $R_0/c_{\text{air}}$, se compare à la période $T_0=2\pi R_0/c$ :

$$\frac{R_0/c_{\text{air}}}{T_0} = \frac{c}{2\pi\,c_{\text{air}}}$$

$$\frac{c}{2\pi\,c_{\text{air}}} \approx 10^{-2}$$

La pression s'égalise dans la bulle bien plus vite qu'elle ne varie : elle y est homogène. De façon équivalente, la longueur d'onde dans l'air à la fréquence d'oscillation vaut environ $10^2R_0$. Ce rapport ne dépend pas de $R_0$ : l'approximation vaut quelle que soit la taille de la bulle.

**Bulle millimétrique** ($R_0\approx 1$ mm) :

$$f_0 = \frac{c}{2\pi R_0}$$

$$\boxed{f_0 \approx 3\times 10^3\ \text{Hz}}$$

L'ordre de grandeur est le kilohertz, au milieu du domaine audible (de 20 Hz à 20 kHz) et dans la zone où l'oreille est la plus sensible : les bulles s'entendent, c'est le glouglou de l'eau qui coule.

> [!METHODE]
> Pour justifier une approximation quasi statique (pression homogène, état uniforme), comparez un temps de propagation ou de relaxation au temps caractéristique d'évolution. Le rapport doit être petit devant 1.

> [!PIEGE]
> Avec un seul chiffre significatif, gardez des puissances de dix cohérentes : $2\pi\approx 6$ et $\sqrt{420}\approx 20$ suffisent. Confondre $f_0$ et $\omega_0$, soit un facteur $2\pi$, est une erreur classique ici.

## Partie II — Oscillations forcées

On retrouve $\omega_0$ par une méthode locale, l'équation d'Euler, qui donne en plus le champ de pression autour de la bulle. On peut alors imposer une surpression lointaine et calculer ce que mesure un microphone.

**Rappel de cours.**

- **Équation d'Euler** (fluide parfait) : $\rho\left(\frac{\partial\vec v}{\partial t}+\left(\vec v\cdot\overrightarrow{\operatorname{grad}}\right)\vec v\right)=-\overrightarrow{\operatorname{grad}}\,P+\rho\vec g$.
- **Approximation linéaire** : pour des perturbations infinitésimales, le terme convectif, quadratique en vitesse, est négligé.
- **Régime sinusoïdal forcé** d'un oscillateur non amorti $\ddot x+\omega_0^2x=F\cos(\omega t)$ : $\underline{x}=F/(\omega_0^2-\omega^2)$, réel, positif sous la résonance et négatif au-dessus.

### Q9

> [!INDICATION]
> Partez de l'équation d'Euler complète, puis dites quels termes disparaissent : pesanteur, terme convectif, gradient de $P_0$.

#### Solution

**II.1** — L'équation d'Euler s'applique à l'eau, fluide parfait de masse volumique uniforme $\rho_0$, la pesanteur étant négligée :

$$\rho_0\left(\frac{\partial\vec v}{\partial t}+\left(\vec v\cdot\overrightarrow{\operatorname{grad}}\right)\vec v\right) = -\overrightarrow{\operatorname{grad}}\,P$$

Le terme convectif est du second ordre en $v_1$, quantité infinitésimale : on le néglige. $P_0$ est uniforme et la vitesse est radiale, $\vec v=v_1\,\vec u_r$. La projection sur $\vec u_r$ donne

$$\boxed{\rho_0\,\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial r}}$$

> [!METHODE]
> Justifiez toujours la linéarisation par l'ordre des termes : le terme convectif vaut ici $v_1\,\partial v_1/\partial r$, produit de deux quantités infinitésimales.

### Q10

> [!INDICATION]
> Le champ de vitesse de I.4 reste-t-il valable ? Dérivez-le par rapport au temps et intégrez l'équation (2) en $r$.

> [!INDICATION]
> La constante d'intégration se fixe à l'infini, où $p_1$ tend vers $p_e(t)$.

#### Solution

**II.2** — Le résultat de I.4, $v_1=R_0^2\dot r_1/r^2$, ne repose que sur l'incompressibilité et la symétrie sphérique : il reste valable. Donc

$$\frac{\partial p_1}{\partial r} = -\frac{\rho_0R_0^2\,\ddot r_1(t)}{r^2}$$

On intègre de $r$ à l'infini, où $p_1$ tend vers $p_e(t)$ :

$$p_e(t)-p_1(r,t) = -\frac{\rho_0R_0^2\,\ddot r_1(t)}{r}$$

$$\boxed{p_1(r,t) = p_e(t)+\frac{\rho_0R_0^2\,\ddot r_1(t)}{r}}$$

La perturbation due à la bulle décroît en $1/r$ : c'est déjà la forme d'une onde sphérique, mais sans retard, puisque l'eau incompressible transmet instantanément la pression.

### Q11

> [!INDICATION]
> Évaluez $p_1$ en $r=R_0$. Quelle condition relie la pression de l'eau à la paroi et celle de l'air ?

#### Solution

**II.3** — À la surface de la bulle ($r=R_0$ au premier ordre) :

$$p_1(R_0,t) = p_e(t)+\rho_0R_0\,\ddot r_1(t)$$

La pression est continue à la paroi : $p_1(R_0,t)=p_a(t)$, et $p_a=-\rho_0R_0\,\omega_0^2r_1$ d'après I.7. En divisant par $\rho_0R_0$ :

$$\boxed{\ddot r_1+\omega_0^2\,r_1 = -\frac{p_e(t)}{\rho_0R_0}}$$

Pour $p_e=0$, on retrouve $\ddot r_1+\omega_0^2r_1=0$, l'équation de I.6 : oscillations libres à la pulsation $\omega_0=c/R_0$. La surpression lointaine agit comme une force excitatrice.

> [!METHODE]
> Deux méthodes, une seule physique : l'énergie (partie I) donne vite la pulsation ; l'équation locale (partie II) donne en plus le champ de pression, indispensable pour introduire un forçage et une mesure.

### Q12

> [!INDICATION]
> Passez en notation complexe. L'amplitude complexe obtenue est réelle : son signe donne la phase.

> [!INDICATION]
> Distinguez $\omega<\omega_0$ et $\omega>\omega_0$, et choisissez une amplitude positive.

#### Solution

**II.4** — En notation complexe, $\underline{p_e}=p_{e0}$ et $\ddot r_1$ devient $-\omega^2\underline{r_1}$ :

$$\left(\omega_0^2-\omega^2\right)\underline{r_1} = -\frac{p_{e0}}{\rho_0R_0}$$

$$\underline{r_1} = -\frac{p_{e0}}{\rho_0R_0\left(\omega_0^2-\omega^2\right)}$$

On écrit $r_1(t)=r_{10}\cos(\omega t+\alpha)$ avec $r_{10}\geq 0$. L'amplitude vaut

$$\boxed{r_{10} = \frac{p_{e0}}{\rho_0R_0\left|\omega_0^2-\omega^2\right|}}$$

et la phase :

- pour $\omega<\omega_0$, $\alpha=\pi$ : le rayon est en opposition de phase avec la surpression imposée, la bulle est comprimée quand $p_e>0$, comme en statique ;
- pour $\omega>\omega_0$, $\alpha=0$ : le rayon est en phase avec la surpression, car l'inertie de l'eau domine la raideur du gaz.

En $\omega=\omega_0$, l'amplitude diverge : ce modèle sans amortissement prédit une résonance infinie, que la partie III régularise.

> [!PIEGE]
> Sans amortissement, la phase saute de $\pi$ à la résonance : ne dessinez pas de variation continue de la phase dans ce modèle. Elle n'apparaîtra qu'avec l'amortissement (partie IV).

### Q13

> [!INDICATION]
> Le microphone mesure la pression locale à la distance $d$ : il suffit d'appliquer II.2.

#### Solution

**II.5** — Le microphone mesure $p_m(t)=p_1(d,t)$. D'après II.2 :

$$\boxed{p_m(t) = p_e(t)+\frac{\rho_0R_0^2}{d}\,\ddot r_1(t)}$$

Comme $\rho_0R_0\ddot r_1=p_a-p_e$ (II.3), on peut aussi écrire

$$p_m(t) = p_e(t)+\frac{R_0}{d}\left(p_a(t)-p_e(t)\right)$$

Le microphone reçoit la surpression imposée plus la contribution de la bulle, atténuée en $R_0/d$.

### Q14

> [!INDICATION]
> Remplacez $\ddot r_1$ par $-\omega^2\underline{r_1}$ avec l'amplitude complexe de II.4, puis réduisez au même dénominateur.

#### Solution

**II.6** — En régime forcé, $\ddot r_1$ devient $-\omega^2\underline{r_1}$, avec $\underline{r_1}$ obtenu en II.4 :

$$\frac{\rho_0R_0^2}{d}\left(-\omega^2\,\underline{r_1}\right) = \frac{R_0}{d}\,\frac{\omega^2}{\omega_0^2-\omega^2}\,p_{e0}$$

$$\underline{p_m} = p_{e0}\left(1+\frac{R_0}{d}\,\frac{\omega^2}{\omega_0^2-\omega^2}\right)$$

$$\underline{p_m} = p_{e0}\,\frac{\omega_0^2-\left(1-\dfrac{R_0}{d}\right)\omega^2}{\omega_0^2-\omega^2}$$

Cette amplitude complexe est réelle. Son module vaut

$$\boxed{p_{m0} = p_{e0}\,\frac{\left|\omega_0^2-\left(1-\dfrac{R_0}{d}\right)\omega^2\right|}{\left|\omega_0^2-\omega^2\right|}}$$

> [!PIEGE]
> On demande un module : gardez les valeurs absolues. L'expression sans valeur absolue devient négative entre la résonance et l'antirésonance.

### Q15

> [!INDICATION]
> Reportez $d=2R_0$ dans le résultat de II.6 et posez $x=\omega/\omega_0$ : la fonction à tracer ne dépend plus que de $x$. Cherchez sa valeur en 0, sa limite à l'infini, puis les zéros de son numérateur et de son dénominateur.

> [!INDICATION]
> Ces zéros découpent l'axe en trois intervalles : écrivez la fonction sans valeur absolue sur chacun pour obtenir son sens de variation.

#### Solution

**II.7** — Pour $d=2R_0$, en posant $x=\omega/\omega_0$ :

$$\frac{p_{m0}}{p_{e0}} = \frac{\left|1-x^2/2\right|}{\left|1-x^2\right|}$$

Étude de la fonction :

- en $x=0$, elle vaut 1, avec une tangente horizontale (développement $1+x^2/2$) ;
- pour $0<x<1$, elle vaut $1+\frac{x^2/2}{1-x^2}$ : elle croît, et tend vers l'infini quand $x$ tend vers 1 (asymptote verticale, résonance) ;
- pour $1<x<\sqrt2$, elle vaut $\frac{1-x^2/2}{x^2-1}$ et décroît de $+\infty$ à 0 ;
- en $x=\sqrt2$, elle s'annule (antirésonance) : au point du microphone, l'onde émise par la bulle compense exactement la surpression imposée ; la courbe touche l'axe en formant un point anguleux ;
- pour $x>\sqrt2$, elle vaut $\frac12-\frac{1}{2\left(x^2-1\right)}$ : elle croît vers l'asymptote horizontale d'ordonnée $\frac12$, atteinte par valeurs inférieures.

Valeurs pour le tracé :

| $x=\omega/\omega_0$ | $p_{m0}/p_{e0}$ |
|---|---|
| 0 | 1 |
| 0,5 | 1,17 |
| 0,8 | 1,89 |
| 0,9 | 3,13 |
| 1 | asymptote verticale |
| 1,1 | 1,88 |
| 1,2 | 0,64 |
| 1,3 | 0,22 |
| $\sqrt2\approx 1{,}41$ | 0 |
| 1,5 | 0,10 |
| 2 | 0,33 |
| 3 | 0,44 |
| $x\to+\infty$ | limite 0,5 |

La courbe monte doucement de 1, part à l'infini en $x=1$, redescend jusqu'à s'annuler en $x=\sqrt2$, puis remonte lentement vers $\frac12$.

Interprétation : à haute fréquence, la bulle est en phase avec la surpression imposée, son rayon augmente quand la pression extérieure augmente ; la surpression qu'elle rayonne s'oppose à celle du haut-parleur. En $x=\sqrt2$, les deux se compensent exactement au microphone.

> [!METHODE]
> Pour un « tracé soigné », donnez au correcteur tous les éléments repérables : valeurs en 0 et à l'infini, asymptotes, zéros et leur nature, sens de variation, quelques points calculés.

> [!PIEGE]
> L'antirésonance dépend de $d$ : elle est en $x=1/\sqrt{1-R_0/d}$. Ne la placez pas en $x=\sqrt2$ pour une autre distance que $d=2R_0$.

### Q16

> [!INDICATION]
> Quelle hypothèse générale, posée dès l'introduction du sujet, est fausse pour une vraie bulle dans une cuve d'eau ?

#### Solution

**II.8** — C'est la pesanteur, négligée dans tout le problème : la poussée d'Archimède, très supérieure au poids de l'air, ferait monter la bulle jusqu'à la surface. Le filet de tulle la maintient immobile, à distance fixe du microphone.

## Partie III — Modélisation de l'amortissement

L'eau devient compressible : la pression se propage à la vitesse finie $c_s$. La bulle émet alors une onde sphérique divergente, et le retard de propagation fait apparaître un terme en $\dot r_1$ dans l'équation du mouvement, donc un amortissement.

**Rappel de cours.**

- **Équations de l'acoustique linéaire** : conservation de la masse $\frac{\partial\rho_1}{\partial t}+\rho_0\operatorname{div}\vec v_1=0$, Euler linéarisée $\rho_0\frac{\partial\vec v_1}{\partial t}=-\overrightarrow{\operatorname{grad}}\,p_1$, et une loi d'état $p_1=c_s^2\rho_1$.
- **Équation de d'Alembert** : $\Delta p-\frac{1}{c^2}\frac{\partial^2p}{\partial t^2}=0$ ; à une dimension, ses solutions sont $f(t-x/c)+g(t+x/c)$.
- **Ondes sphériques** : la quantité $rp$ obéit à l'équation de d'Alembert à une dimension ; $\frac1rf(t-r/c)$ est une onde divergente, $\frac1rg(t+r/c)$ une onde convergente.
- **Oscillateur amorti** : $\ddot x+\frac{\omega_0}{Q}\dot x+\omega_0^2x=0$ ; pour $Q\gg 1$, l'amplitude décroît en $e^{-\omega_0t/(2Q)}$.

### Q17

> [!INDICATION]
> Écrivez la conservation de la masse et l'équation d'Euler, puis ne gardez que les termes du premier ordre.

> [!INDICATION]
> Dérivez la première équation par rapport au temps, prenez la divergence de la seconde et éliminez la vitesse.

#### Solution

**III.1** — On linéarise au premier ordre en $\rho_1$, $p_1$ et $\vec v_1$, la pesanteur étant négligée.

Conservation de la masse, $\frac{\partial\rho}{\partial t}+\operatorname{div}\left(\rho\vec v\right)=0$, en négligeant le terme $\rho_1\vec v_1$ du second ordre :

$$\frac{\partial\rho_1}{\partial t}+\rho_0\operatorname{div}\vec v_1 = 0$$

Équation d'Euler, en négligeant le terme convectif et $\rho_1\,\partial\vec v_1/\partial t$ :

$$\rho_0\,\frac{\partial\vec v_1}{\partial t} = -\overrightarrow{\operatorname{grad}}\,p_1$$

Avec $\rho_1=p_1/c_s^2$, on dérive la première par rapport au temps et on y reporte la divergence de la seconde :

$$\frac{1}{c_s^2}\,\frac{\partial^2p_1}{\partial t^2}+\operatorname{div}\left(\rho_0\,\frac{\partial\vec v_1}{\partial t}\right) = 0$$

$$\boxed{\Delta p_1-\frac{1}{c_s^2}\,\frac{\partial^2p_1}{\partial t^2} = 0}$$

> [!PIEGE]
> Le terme $\operatorname{div}\left(\rho\vec v\right)$ ne se réduit pas à $\rho\operatorname{div}\vec v$ en général ; c'est la linéarisation, et elle seule, qui donne $\rho_0\operatorname{div}\vec v_1$.

### Q18

> [!INDICATION]
> Avec l'expression (3) du laplacien, il suffit de travailler sur la fonction $rp_1$ : calculez sa dérivée seconde par rapport à $r$, puis la dérivée seconde de $p_1$ par rapport au temps.

#### Solution

**III.2** — On pose $u=t-\frac{r-R_0}{c_s}$ et $w=t+\frac{r-R_0}{c_s}$, de sorte que $r\,p_1=\varphi(u)+\psi(w)$. Comme $\partial u/\partial r=-1/c_s$ et $\partial w/\partial r=1/c_s$ :

$$\frac{\partial^2\left(r\,p_1\right)}{\partial r^2} = \frac{1}{c_s^2}\left(\ddot\varphi(u)+\ddot\psi(w)\right)$$

et, $r$ étant indépendant de $t$ :

$$\frac{\partial^2p_1}{\partial t^2} = \frac1r\left(\ddot\varphi(u)+\ddot\psi(w)\right)$$

Avec l'expression (3) du laplacien :

$$\Delta p_1 = \frac{1}{r\,c_s^2}\left(\ddot\varphi(u)+\ddot\psi(w)\right)$$

$$\Delta p_1 = \frac{1}{c_s^2}\,\frac{\partial^2p_1}{\partial t^2}$$

La forme (4) vérifie donc l'équation de d'Alembert pour $r\neq 0$, en particulier dans toute l'eau, quelles que soient les fonctions $\varphi$ et $\psi$ deux fois dérivables. Le décalage $R_0$ dans l'argument n'est qu'un choix d'origine des temps : $\varphi(t)$ est la valeur de $rp_1$ sur la paroi.

> [!METHODE]
> Pour une onde sphérique, travaillez sur $rp$ : elle obéit à l'équation de d'Alembert à une dimension, dont on connaît les solutions. Le facteur $1/r$ traduit la conservation de l'énergie sur des sphères de plus en plus grandes.

### Q19

> [!INDICATION]
> Dans quel sens se propage chacun des deux termes ? D'où viendrait l'onde décrite par $\psi$ ?

#### Solution

**III.3** — Le terme en $\varphi$ est une onde sphérique divergente : émise par la bulle, elle s'en éloigne à la célérité $c_s$. Le terme en $\psi$ est une onde convergente qui viendrait de l'infini vers la bulle. Pour des oscillations libres, la bulle est la seule source : aucune onde ne vient de l'infini (causalité, condition de rayonnement). On pose donc $\psi=0$ :

$$\boxed{p_1(r,t) = \frac1r\,\varphi\left(t-\frac{r-R_0}{c_s}\right)}$$

> [!METHODE]
> Le choix de l'onde sortante est la condition de rayonnement : une source isolée dans un milieu infini n'émet que des ondes qui s'en éloignent. Il revient à refuser une onde qui serait « prévue » à l'infini avant d'être émise.

### Q20

> [!INDICATION]
> L'équation d'Euler linéarisée vaut en tout point de l'eau. Écrivez-la à la paroi, en utilisant la vitesse de l'eau à cet endroit.

#### Solution

**III.4** — L'équation d'Euler linéarisée de III.1, projetée sur $\vec u_r$ pour l'écoulement radial, s'écrit

$$\rho_0\,\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial r}$$

À la paroi, la vitesse de l'eau est celle de l'interface : $v_1(R_0,t)=\dot r_1(t)$ au premier ordre. En dérivant à $r=R_0$ fixé, $\frac{\partial v_1}{\partial t}(R_0,t)=\ddot r_1(t)$, d'où

$$\boxed{\rho_0\,\ddot r_1(t) = -\left(\frac{\partial p_1}{\partial r}\right)_{r=R_0}}$$

Écrire la condition en $R_0$ au lieu de $R(t)$ ne néglige que des termes du second ordre.

> [!PIEGE]
> En eau compressible, $r^2v_1$ ne se conserve plus : le champ $v_1=R_0^2\dot r_1/r^2$ de I.4 n'est plus valable loin de la bulle. Seule la condition à la paroi sert ici.

### Q21

> [!INDICATION]
> Dérivez un produit : $\frac1r$ dépend de $r$, et l'argument de $\varphi$ aussi.

#### Solution

**III.5** — On dérive la forme de III.3, $\dot\varphi$ désignant la dérivée de $\varphi$ par rapport à son argument :

$$\frac{\partial p_1}{\partial r} = -\frac{1}{r^2}\,\varphi\left(t-\frac{r-R_0}{c_s}\right)-\frac{1}{r\,c_s}\,\dot\varphi\left(t-\frac{r-R_0}{c_s}\right)$$

En $r=R_0$, l'argument vaut $t$ :

$$\boxed{-\left(\frac{\partial p_1}{\partial r}\right)_{r=R_0} = \frac{\varphi(t)}{R_0^2}+\frac{\dot\varphi(t)}{R_0\,c_s}}$$

Le premier terme est celui de l'eau incompressible ; le second, en $1/c_s$, vient du retard de propagation et produira l'amortissement.

### Q22

> [!INDICATION]
> Écrivez la continuité de la pression à la paroi avec la forme de III.3, puis utilisez I.7.

#### Solution

**III.6** — La pression est continue à la paroi : $p_1(R_0,t)=p_a(t)$. Or $p_1(R_0,t)=\varphi(t)/R_0$, donc

$$\boxed{\varphi(t) = R_0\,p_a(t)}$$

La relation de I.7 ne fait intervenir que le gaz : elle reste valable quand l'eau est compressible. D'où

$$\boxed{\varphi(t) = -\rho_0R_0^2\,\omega_0^2\,r_1(t)}$$

### Q23

> [!INDICATION]
> Reportez III.5 et III.6 dans (5) et divisez par $\rho_0$ : vous obtenez une équation différentielle linéaire du second ordre en $r_1$.

> [!INDICATION]
> Identifiez le coefficient de $\dot r_1$ à $\omega_0/Q$, puis utilisez $\omega_0R_0=c$.

#### Solution

**III.7** — On reporte III.5 puis III.6 dans l'équation (5) :

$$\rho_0\,\ddot r_1 = \frac{\varphi}{R_0^2}+\frac{\dot\varphi}{R_0\,c_s}$$

$$\rho_0\,\ddot r_1 = -\rho_0\,\omega_0^2\,r_1-\frac{\rho_0\,\omega_0^2R_0}{c_s}\,\dot r_1$$

$$\ddot r_1+\frac{\omega_0^2R_0}{c_s}\,\dot r_1+\omega_0^2\,r_1 = 0$$

C'est la forme (6) si $\frac{\omega_0}{Q}=\frac{\omega_0^2R_0}{c_s}$, soit $Q=\frac{c_s}{\omega_0R_0}$. Comme $\omega_0R_0=c$ :

$$\boxed{Q = \frac{c_s}{c}}$$

Application numérique :

$$Q = \frac{1{,}5\times 10^3}{20}$$

$$\boxed{Q \approx 7\times 10^1}$$

(avec $c=20{,}5$ m·s⁻¹, $Q\approx 73$). Comme $Q\gg 1$, l'amortissement est faible : l'amplitude est divisée par $e$ en $Q/\pi\approx 20$ périodes.

Remarque : $1/Q=\omega_0R_0/c_s$ est le produit du nombre d'onde dans l'eau à la résonance par le rayon de la bulle. Plus la bulle est petite devant la longueur d'onde, moins elle rayonne.

> [!METHODE]
> Pour identifier un facteur de qualité, mettez l'équation sous forme canonique, coefficient 1 devant la dérivée seconde, et lisez le coefficient de la dérivée première.

### Q24

> [!INDICATION]
> Que vaut $c_s$ pour un fluide incompressible ? Regardez la relation $p_1=c_s^2\rho_1$.

#### Solution

**III.8** — L'eau est incompressible si $\rho_1=p_1/c_s^2$ est nul à surpression finie, c'est-à-dire dans la limite $c_s\to+\infty$. Alors $Q=c_s/c\to+\infty$ et le terme d'amortissement disparaît de (6) :

$$\ddot r_1+\omega_0^2\,r_1 = 0$$

C'est l'équation de I.6. Dans cette limite, $p_1=\varphi(t)/r$ n'a plus de retard. Comme $\ddot r_1=-\omega_0^2r_1$, la relation de III.6 s'écrit $\varphi=\rho_0R_0^2\,\ddot r_1$ : on retrouve aussi le champ de pression de II.2 pour $p_e=0$.

### Q25

> [!INDICATION]
> L'eau est un fluide parfait et l'air évolue de façon réversible : où peut partir l'énergie de la bulle ?

#### Solution

**III.9** — L'eau reste un fluide parfait et l'air subit des transformations réversibles : aucune dissipation locale n'est modélisée. L'amortissement vient du **rayonnement acoustique** : la bulle qui pulse émet dans l'eau une onde sphérique divergente, qui emporte de l'énergie jusqu'à l'infini. C'est un amortissement par rayonnement, qui n'existe que parce que l'eau est compressible.

On peut le vérifier par un bilan d'énergie. Loin de la bulle, l'équation d'Euler donne $v_1\simeq p_1/(\rho_0c_s)$ pour l'onde divergente. La puissance qui traverse une grande sphère vaut alors

$$\mathcal{P} = 4\pi r^2\,p_1\,v_1$$

$$\mathcal{P} = \frac{4\pi\,\varphi^2}{\rho_0\,c_s}$$

Avec $\varphi=-\rho_0R_0^2\omega_0^2r_1$, sa moyenne vaut $4\pi\rho_0R_0^4\omega_0^4\langle r_1^2\rangle/c_s$. La puissance dissipée par le terme d'amortissement de l'oscillateur, $\frac{\omega_0}{Q}M\langle\dot r_1^2\rangle$, avec $\langle\dot r_1^2\rangle=\omega_0^2\langle r_1^2\rangle$, donne exactement la même valeur. L'énergie perdue par la bulle est bien celle qu'emporte l'onde.

> [!METHODE]
> Un amortissement sans frottement signale presque toujours un rayonnement : l'énergie n'est pas dissipée sur place, elle est transportée au loin par une onde. C'est le même mécanisme que la réaction de rayonnement d'une charge accélérée.

## Partie IV — Étude expérimentale des oscillations forcées

La bulle est maintenant forcée par une onde plane, et l'on combine les résultats de III (amortissement) et de II (microphone). Les dernières questions demandent de lire des courbes expérimentales et de commenter le modèle.

**Rappel de cours.**

- **Onde plane progressive harmonique** : $p=p_0\cos(\omega t-\vec k\cdot\vec r)$ ; pour l'équation de d'Alembert, la relation de dispersion est $|\vec k|=\omega/c_s$.
- **Superposition** : toute combinaison linéaire de solutions d'une équation linéaire en est une solution.
- **Résonance d'un oscillateur amorti** : pour $Q\gg 1$, la courbe de réponse en amplitude a une largeur $\Delta\omega=\omega_0/Q$ à $1/\sqrt2$ du maximum (bande passante). La phase tourne de $\pi$ dans une bande de quelques $\omega_0/Q$ autour de la résonance.

### Q26

> [!INDICATION]
> Reportez l'onde plane dans l'équation de d'Alembert de III.1.

#### Solution

**IV.1** — On reporte $p_e=p_{e0}\cos(\omega t-\vec k\cdot\vec r)$ dans l'équation de d'Alembert : $\Delta p_e=-|\vec k|^2p_e$ et $\partial^2p_e/\partial t^2=-\omega^2p_e$. L'onde plane est solution si et seulement si

$$\boxed{|\vec k| = \frac{\omega}{c_s}}$$

### Q27

> [!INDICATION]
> Quelle propriété de l'équation de d'Alembert permet d'additionner des solutions ? Vérifiez que chaque terme en est une.

#### Solution

**IV.2** — L'équation de d'Alembert est linéaire. L'onde plane en est solution grâce à la relation de IV.1. Le terme $\frac1r\,\varphi\left(t-\frac{r-R_0}{c_s}\right)$ en est solution pour $r\neq 0$ (III.2), donc dans toute l'eau. Par superposition, leur somme (7) est solution : c'est l'onde incidente plus l'onde diffusée par la bulle.

### Q28

> [!INDICATION]
> Avec l'approximation proposée, que vaut le gradient du terme incident près de la bulle ? Qu'est-ce qui change, en revanche, dans la condition de continuité de la pression à la paroi ?

> [!INDICATION]
> Gardez deux équations : (5) multipliée par $R_0^2$ avec III.5, et la nouvelle condition de continuité de la pression à la paroi. Remplacez $c_s$ par $Q\omega_0R_0$.

#### Solution

**IV.3** — Au voisinage de la bulle, l'approximation $\cos(\omega t-\vec k\cdot\vec r)\simeq\cos(\omega t)$ rend le terme incident uniforme, donc de dérivée radiale nulle.

- L'équation (5) est l'équation d'Euler linéarisée écrite à la paroi ; elle ne dépend pas de la forme de $p_1$ : III.4 est inchangé.
- La dérivée radiale de $p_1$ en $R_0$ ne provient que du terme diffusé : III.5 est inchangé.

La correction suivante du terme incident est d'ordre $|\vec k|R_0$. Elle est proportionnelle au cosinus de l'angle entre le vecteur d'onde et la position : de moyenne nulle sur la sphère, elle n'excite pas le mode radial.

Le haut-parleur modifie la continuité de la pression à la paroi, qui s'écrit maintenant

$$p_{e0}\cos(\omega t)+\frac{\varphi(t)}{R_0} = p_a(t)$$

$$\boxed{\varphi(t) = R_0\left(p_a(t)-p_{e0}\cos(\omega t)\right)}$$

On utilise $p_a=-\rho_0R_0\,\omega_0^2r_1$ (I.7) et $c_s=Q\,\omega_0R_0$ (III.7). L'équation (5) multipliée par $R_0^2$ et la relation précédente forment le système

$$\boxed{\rho_0R_0^2\,\ddot r_1 = \varphi+\frac{\dot\varphi}{Q\,\omega_0}}$$

$$\boxed{\varphi = -\rho_0R_0^2\,\omega_0^2\,r_1-R_0\,p_{e0}\cos(\omega t)}$$

Seule la première est différentielle ; la seconde relie $\varphi$ et $r_1$ au même instant. En éliminant $\varphi$, on obtient un oscillateur amorti forcé :

$$\ddot r_1+\frac{\omega_0}{Q}\,\dot r_1+\omega_0^2\,r_1 = -\frac{p_{e0}}{\rho_0R_0}\left(\cos(\omega t)-\frac{\omega}{Q\,\omega_0}\sin(\omega t)\right)$$

> [!PIEGE]
> Ne remplacez pas $\varphi$ par $R_0p_a$ comme en III.6 : la pression de l'eau à la paroi est maintenant la somme du terme incident et du terme diffusé. C'est le seul endroit où le haut-parleur entre dans le calcul.

### Q29

> [!INDICATION]
> En notation complexe, la seconde équation est algébrique : reportez-la dans la première pour obtenir $\underline{r_1}$, puis revenez à $\underline{\varphi}$.

#### Solution

**IV.4** — Avec $\underline{p_e}=p_{e0}$, le système devient

$$-\rho_0R_0^2\,\omega^2\,\underline{r_1} = \left(1+\frac{i\omega}{Q\,\omega_0}\right)\underline{\varphi}$$

$$\underline{\varphi} = -\rho_0R_0^2\,\omega_0^2\,\underline{r_1}-R_0\,p_{e0}$$

En reportant la seconde équation dans la première :

$$\rho_0R_0^2\left(\omega_0^2-\omega^2+\frac{i\omega\omega_0}{Q}\right)\underline{r_1} = -R_0\,p_{e0}\left(1+\frac{i\omega}{Q\,\omega_0}\right)$$

$$\boxed{\underline{r_1} = -\frac{p_{e0}}{\rho_0R_0}\;\frac{1+\dfrac{i\omega}{Q\,\omega_0}}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}}$$

puis, par la première équation :

$$\boxed{\underline{\varphi} = \frac{R_0\,p_{e0}\,\omega^2}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}}$$

Les amplitudes restent finies à la résonance : en $\omega=\omega_0$, $\underline{\varphi}=-iQR_0\,p_{e0}$. L'onde diffusée est alors en quadrature avec l'onde incidente, et à la paroi son amplitude $\left|\underline{\varphi}\right|/R_0$ vaut $Q$ fois celle de l'onde incidente.

> [!METHODE]
> Vérifiez un résultat complexe par ses limites : à basse fréquence, $\underline{r_1}\simeq-p_{e0}/(\rho_0R_0\omega_0^2)$, la réponse quasi statique de II.4 ; pour $Q\to\infty$, on retrouve exactement II.4.

### Q30

> [!INDICATION]
> Écrivez $p_1$ à la position du microphone. Que deviennent les déphasages de propagation quand $|\vec k|d\ll 1$ ?

#### Solution

**IV.5** — Au microphone, à la position $\vec d$ :

$$p_m(t) = p_{e0}\cos\left(\omega t-\vec k\cdot\vec d\right)+\frac1d\,\varphi\left(t-\frac{d-R_0}{c_s}\right)$$

Comme $|\vec k|d\ll 1$, les déphasages $\vec k\cdot\vec d$ et $\omega(d-R_0)/c_s=|\vec k|(d-R_0)$ sont négligeables :

$$\underline{p_m} = p_{e0}+\frac{\underline{\varphi}}{d}$$

$$\boxed{\underline{p_m} = p_{e0}\left(1+\frac{R_0}{d}\;\frac{\omega^2}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}\right)}$$

soit encore

$$\underline{p_m} = p_{e0}\;\frac{\omega_0^2-\left(1-\dfrac{R_0}{d}\right)\omega^2+\dfrac{i\omega\omega_0}{Q}}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}$$

Dans la limite incompressible, $c_s\to+\infty$ donc $Q\to+\infty$ (III.8). Les termes imaginaires disparaissent, et le module de $\underline{p_m}$ redonne exactement le $p_{m0}$ de II.6.

> [!PIEGE]
> Le terme $i\omega\omega_0/Q$ est lui aussi d'ordre $|\vec k|R_0$, puisque $1/Q=\omega_0R_0/c_s$. On le garde pourtant au dénominateur, car il y fixe la hauteur du pic là où $\omega_0^2-\omega^2$ s'annule ; le facteur de retard au numérateur, lui, ne fait que tourner légèrement la phase de l'onde diffusée.

### Q31

> [!INDICATION]
> Trois mesures, trois repères : la position du pic (et l'annulation du cosinus de la phase), la largeur du pic, la hauteur du pic rapportée au signal du haut-parleur seul.

> [!INDICATION]
> Près de la résonance, le terme de la bulle domine. Exprimez le module de $\underline{p_m}$ en fonction de l'écart relatif $\varepsilon=(\omega-\omega_0)/\omega_0$ et de $Q$. Évaluez aussi $\underline{p_m}/p_{e0}$ à la résonance.

#### Solution

**IV.6** — Lecture de la figure 1 (à un chiffre significatif ; le module est en unité arbitraire, seuls les rapports comptent).

**Pulsation propre.** Le module passe par un maximum vers 990 Hz, et le cosinus de la phase s'annule à la même fréquence en passant de $+1$ à $-1$. C'est attendu : en $\omega=\omega_0$, $\underline{p_m}/p_{e0}=1-iQR_0/d$ est presque imaginaire pur. Donc $f_0\approx 1{,}0\times 10^3$ Hz et

$$\omega_0 = 2\pi f_0$$

$$\boxed{\omega_0 \approx 6\times 10^3\ \text{rad}\cdot\text{s}^{-1}}$$

**Facteur de qualité.** Près de la résonance, $\omega^2\simeq\omega_0^2$ et $\omega_0^2-\omega^2\simeq-2\varepsilon\,\omega_0^2$, donc le terme de la bulle vaut

$$\frac{R_0}{d}\;\frac{\omega^2}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}} \simeq \frac{R_0}{d}\;\frac{1}{-2\varepsilon+i/Q}$$

Son module est proportionnel à $1/\sqrt{4\varepsilon^2+1/Q^2}$ : il tombe à $1/\sqrt2$ de son maximum pour $2|\varepsilon|=1/Q$. La largeur du pic à $1/\sqrt2$ du maximum vaut donc $\Delta f=f_0/Q$. Le maximum vaut environ 0,083 ; le niveau $0{,}083/\sqrt2\approx 0{,}06$ est atteint vers 975 Hz et vers 1005 Hz, soit $\Delta f\approx 30$ Hz :

$$Q = \frac{f_0}{\Delta f}$$

$$\boxed{Q \approx 3\times 10^1}$$

**Rapport $d/R_0$.** À la résonance, $p_{m0}/p_{e0}=\sqrt{1+\left(QR_0/d\right)^2}$, voisin de $QR_0/d$. La courbe « haut-parleur seul » donne $p_{e0}\approx 0{,}009$, et le maximum avec bulle vaut environ 0,083, soit un rapport voisin de 9 :

$$\frac{Q\,R_0}{d} \approx 9$$

$$\boxed{\frac{d}{R_0} \approx 3}$$

Les ailes de la courbe le confirment. À 900 Hz, le modèle avec $d/R_0=3$ donne $p_{m0}/p_{e0}\approx 2{,}6$, pour environ 2 mesuré. À 1100 Hz, il donne environ 0,8 avec un cosinus de la phase voisin de $-0{,}9$, pour environ 0,6 et $-0{,}9$ mesurés. L'antirésonance, en $\omega_0/\sqrt{1-R_0/d}\approx 1{,}2\,\omega_0$, est hors de la figure.

L'asymétrie du pic, plus haut du côté des basses fréquences, est elle aussi prévue : sous la résonance, l'onde diffusée s'ajoute à l'onde incidente ; au-dessus, elle s'en retranche.

> [!METHODE]
> Pour exploiter une courbe de résonance : la position du maximum, ou le passage de la phase par $\pm\pi/2$, donne la pulsation propre ; la largeur à $1/\sqrt2$ donne $Q$ ; la hauteur relative donne le couplage. Contrôlez ensuite le résultat sur un point éloigné du pic.

> [!PIEGE]
> La largeur à mi-hauteur du module n'est pas $f_0/Q$ : elle vaut $\sqrt3\,f_0/Q$. Prendre la mi-hauteur au lieu du niveau $1/\sqrt2$ surestime la largeur d'un facteur 1,7 et sous-estime $Q$ d'autant.

### Q32

> [!INDICATION]
> Inversez $\omega_0=c/R_0$. Pour l'uniformité, comparez $R_0$ à la longueur d'onde dans l'eau, c'est-à-dire calculez $|\vec k|R_0$.

#### Solution

**IV.7** — D'après I.6, $R_0=c/\omega_0$ :

$$R_0 \approx \frac{20}{6\times 10^3}\ \text{m}$$

$$\boxed{R_0 \approx 3\times 10^{-3}\ \text{m}}$$

La bulle a un rayon de 3 mm environ, et le microphone est à $d\approx 3R_0\approx 1$ cm de son centre.

La longueur d'onde dans l'eau vaut $\lambda=c_s/f_0\approx 1{,}5$ m, très grande devant $R_0$ :

$$|\vec k|\,R_0 = \frac{\omega_0R_0}{c_s}$$

$$|\vec k|\,R_0 = \frac{c}{c_s}$$

$$|\vec k|\,R_0 \approx 1\times 10^{-2}$$

La phase de l'onde incidente varie d'environ $10^{-2}$ rad sur la bulle : la surpression imposée est uniforme à sa surface, l'hypothèse est légitime. De même, $|\vec k|\,d\approx 4\times 10^{-2}\ll 1$ justifie l'approximation de IV.5.

> [!METHODE]
> À la résonance, $|\vec k|R_0$ vaut $c/c_s$, c'est-à-dire $1/Q_{\text{ray}}$, et ne dépend pas de la taille de la bulle. Toute bulle résonante est environ 70 fois plus petite que $\lambda/(2\pi)$. Une même petite quantité règle à la fois l'uniformité du forçage et la faiblesse de l'amortissement par rayonnement.

### Q33

> [!INDICATION]
> Comparez les deux valeurs de $Q$, puis les inverses $1/Q$, qui s'additionnent quand plusieurs mécanismes de pertes agissent ensemble.

#### Solution

**IV.8** — Le modèle de III.7 prédit $Q=c_s/c\approx 7\times 10^1$, et l'expérience donne $Q\approx 3\times 10^1$. L'ordre de grandeur est correct, mais l'amortissement mesuré est deux à trois fois plus fort :

$$\frac{1}{Q_{\text{exp}}} \approx 3\times 10^{-2}$$

$$\frac{1}{Q_{\text{ray}}} \approx 1{,}4\times 10^{-2}$$

Le rayonnement acoustique n'explique qu'environ la moitié des pertes. D'autres mécanismes dissipent l'énergie : les échanges thermiques entre l'air et l'eau (IV.9), la viscosité de l'eau, le contact avec le filet. Le modèle, qui ne retient qu'une voie de pertes, fournit une borne supérieure de $Q$.

> [!METHODE]
> Quand plusieurs pertes indépendantes et faibles s'ajoutent, leurs puissances s'additionnent, donc les $1/Q$ aussi : $1/Q_{\text{tot}}=\sum_k 1/Q_k$. Un modèle à une seule voie de pertes surestime toujours $Q$.

### Q34

> [!INDICATION]
> Une transformation adiabatique suppose qu'aucune chaleur ne traverse la paroi. Est-ce plausible pour un gaz au contact d'une grande masse d'eau ? Quel phénomène de transport intervient ?

> [!INDICATION]
> Comparez au rayon de la bulle la longueur sur laquelle la chaleur diffuse dans l'air pendant une oscillation, de l'ordre de $\sqrt{D/\omega_0}$ où $D$ est la diffusivité thermique de l'air, puis dites ce qu'un échange de chaleur irréversible fait à l'énergie mécanique et à la raideur du gaz.

#### Solution

**IV.9** — La **conduction thermique** entre l'air de la bulle et l'eau. L'eau, de capacité thermique bien plus grande, garde une température quasi constante à la paroi. Pendant une oscillation, la chaleur diffuse dans une couche limite thermique d'épaisseur $\delta\approx\sqrt{2D/\omega_0}$, où $D\approx 2\times 10^{-5}$ m²·s⁻¹ est la diffusivité thermique de l'air. On trouve $\delta\approx 10^{-4}$ m, petit mais non négligeable devant $R_0\approx 3$ mm. Dans cette couche, la transformation n'est pas adiabatique, et l'échange de chaleur sous un écart de température fini est irréversible.

Conséquences sur la dynamique :

- l'entropie créée dissipe de l'énergie mécanique : l'amortissement augmente et $Q$ diminue, ce qui contribue à l'écart observé en IV.8 ;
- la transformation se situe entre l'adiabatique et l'isotherme : la raideur effective du gaz est un peu plus faible que $K=12\pi\gamma P_0R_0$, donc la fréquence de résonance est légèrement plus basse que $c/(2\pi R_0)$.

> [!METHODE]
> Pour juger si une transformation rapide est adiabatique, comparez la longueur de diffusion thermique pendant le temps caractéristique, $\sqrt{D\tau}$, à la taille du système. Le même raisonnement vaut pour l'effet de peau électromagnétique.

### Q35

> [!INDICATION]
> Rappelez le modèle de l'électron élastiquement lié : équation du mouvement sous l'action du champ d'une onde, puis rayonnement du dipôle induit. Mettez en regard chaque élément du problème de la bulle.

> [!INDICATION]
> Pour les différences, pensez à la nature des ondes (scalaire ou vectorielle), à la géométrie de l'émission (monopôle ou dipôle), à l'origine de la masse et de la force de rappel, et à l'ordre de grandeur du facteur de qualité radiatif.

#### Solution

**IV.10** — **Points communs.**

- Dans les deux cas, un oscillateur harmonique faiblement amorti, de pulsation propre $\omega_0$, est forcé par une onde plane incidente. Sa réponse obéit à la même loi de résonance, de dénominateur $\omega_0^2-\omega^2+i\omega\omega_0/Q$.
- Le diffuseur est beaucoup plus petit que la longueur d'onde : $|\vec k|R_0\ll 1$ pour la bulle, comme la taille de l'atome devant la longueur d'onde lumineuse.
- L'oscillateur réémet une onde sphérique divergente, qui se superpose à l'onde incidente : le champ mesuré est la somme des deux, d'où les interférences observées au microphone.
- Le champ réémis est proportionnel à l'« accélération » de la source : la surpression diffusée $\rho_0R_0^2\ddot r_1/r$ est proportionnelle à l'accélération volumique de la bulle, comme le champ dipolaire est proportionnel à $\ddot p$. L'amplitude diffusée a donc la même dépendance en fréquence, $\omega^2/(\omega_0^2-\omega^2+i\omega\omega_0/Q)$ : en $\omega^2$ à basse fréquence (comme la diffusion Rayleigh), constante à haute fréquence (comme la diffusion Thomson), résonante en $\omega_0$.
- L'énergie emportée par l'onde réémise amortit l'oscillateur : c'est l'analogue de l'amortissement par rayonnement de l'électron.

**Différences.**

- L'onde acoustique est scalaire et longitudinale, et se propage dans un milieu matériel ; l'onde électromagnétique est vectorielle et transverse, et se propage aussi dans le vide.
- La bulle qui pulse est une source monopolaire : elle rayonne de façon isotrope. L'électron est un dipôle oscillant : son rayonnement est anisotrope, en $\sin\theta$, nul dans l'axe du dipôle, et polarisé. Un rayonnement électromagnétique monopolaire n'existe pas, car la charge se conserve.
- La force de rappel de la bulle vient de la compressibilité du gaz, et son inertie est celle de l'eau mise en mouvement (masse ajoutée $M$), c'est-à-dire du milieu même où se propage l'onde. L'électron porte sa propre masse et subit une force de rappel élastique.
- Le couplage au milieu est fort pour la bulle ($Q\approx 70$ par rayonnement seul) et très faible pour l'électron (facteur de qualité radiatif de l'ordre de $10^7$ dans le visible). Dans les deux cas, d'autres pertes s'ajoutent au rayonnement : échanges thermiques pour la bulle, collisions pour l'électron.

> [!METHODE]
> Pour une question d'analogie, construisez un tableau de correspondance (excitation, oscillateur, rappel, inertie, champ rayonné, pertes), puis séparez ce qui est structurel (même équation) de ce qui est propre à chaque système (nature et géométrie des ondes, ordres de grandeur).

## Bilan

**Méthodes à retenir.**

- Modéliser un oscillateur par son énergie : une énergie potentielle quadratique (le gaz) et une énergie cinétique quadratique (l'eau) donnent $\omega_0=\sqrt{K/M}$ sans écrire de force (I.3 à I.6).
- Linéariser proprement : diviser par l'état d'équilibre, développer au premier ordre, écrire les conditions aux limites sur la position d'équilibre de la paroi (I.1, II.1, III.4).
- Obtenir un champ de pression en intégrant l'équation d'Euler linéarisée avec une condition à l'infini (II.2), puis le raccorder par la continuité de la pression (II.3, III.6, IV.3).
- Établir l'équation de d'Alembert à partir de la conservation de la masse, de l'équation d'Euler et d'une loi d'état (III.1) ; choisir l'onde sphérique divergente (III.3).
- Reconnaître un amortissement par rayonnement et le vérifier par un bilan de puissance (III.7, III.9).
- Lire une courbe de résonance : position, largeur à $1/\sqrt2$, hauteur relative, puis contrôle sur les ailes (IV.6).

**Prérequis à revoir.** Loi de Laplace ; théorème de l'énergie cinétique pour un fluide ; divergence en coordonnées sphériques ; équation d'Euler et approximation acoustique ; ondes sphériques ; oscillateur amorti en régime forcé (notation complexe, bande passante) ; ordres de grandeur de la vitesse du son dans l'air et dans l'eau ; modèle de l'électron élastiquement lié.

**Questions classiques transposables.**

- La pulsation de Minnaert (I.6) et son ordre de grandeur, de l'ordre du kilohertz pour une bulle millimétrique (I.8).
- Le champ de vitesse en $1/r^2$ et la masse ajoutée d'une sphère qui pulse (I.4, I.5).
- Le facteur de qualité radiatif $Q=c_s/c$ (III.7) et le bilan d'énergie qui l'accompagne.
- La superposition onde incidente plus onde diffusée, qui donne résonance et antirésonance au point de mesure (II.7, IV.5).
- L'analogie avec la diffusion Rayleigh et Thomson par l'électron élastiquement lié (IV.10).

**Limite de lecture.** Les valeurs de IV.6 viennent d'une lecture graphique de la figure 1 : $f_0\approx 1$ kHz, $Q\approx 30$ et $d/R_0\approx 3$ sont des ordres de grandeur, cohérents entre eux et avec les ailes de la courbe.
