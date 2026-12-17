# Mines-Ponts PSI — Physique 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Comment une pression qui oscille peut-elle soutenir un poids constant ?** C'est la difficulté centrale de la première partie. Il faut distinguer trois pressions : la pression hydrostatique, la surpression sonore linéaire et une correction dont la moyenne dépend de la hauteur. Une fois cette distinction faite, l'étude de la bille se ramène à un problème de mécanique à une dimension.

- **Partie I, Q1 à Q17.** Bilans locaux du fluide, propagation isentropique, conditions aux limites d'une onde stationnaire, comparaison de temps caractéristiques, force de pression, stabilité et petites oscillations.
- **Partie II, Q18 à Q25.** Conversion continu-alternatif, états d'un pont en H, symétries de Fourier, valeurs efficaces et action d'un filtre du premier ordre sur un signal périodique. Cette partie peut être commencée sans avoir terminé la première.

**Organisation possible des 4 h, sans calculatrice :** 10 min pour repérer les deux chaînes de questions, 2 h 15 pour la partie I, 1 h 20 pour la partie II et 15 min pour contrôler signes, unités et ordres de grandeur. Les Q6–Q8 se traitent sans avoir résolu le problème d'onde stationnaire. En fin d'épreuve, la série de Fourier fournie et le modèle $r$–$L$ suffisent pour aborder les Q21–Q25, même en cas de difficulté sur la commande des interrupteurs.

## Partie I — La lévitation grâce à une onde sonore

On prend l'axe vertical orienté vers le haut ; le poids est dirigé selon $-\hat e_z$. On cherchera d'abord le champ sonore à position fixée, puis le mouvement, beaucoup plus lent, d'une bille soumise à la force moyenne.

### Q1
> [!INDICATION]
> Pour chaque grandeur perturbée, chercher une grandeur de référence de même dimension. Quelle vitesse du problème peut servir de référence alors que l'air au repos a une vitesse nulle ?

#### Solution

La pression et la masse volumique s'écartent peu de leurs valeurs de repos : $|p_1|\ll P_0$ et $|\mu_1|\ll\mu_0$. Pour la vitesse, la comparaison pertinente est avec la célérité du son : **le nombre de Mach acoustique $|v_1|/c$ est petit**. Sur une durée de l'ordre de $1/\omega$, la particule se déplace donc peu devant la longueur caractéristique $c/\omega$ sur laquelle le champ varie.

On développe les équations autour de l'état de repos et l'on conserve l'ordre un. Ainsi, $\mu_0v_1$ est du premier ordre, mais $\mu_1v_1$ est du deuxième et sera écarté. On utilise ici, en plus, un modèle d'onde plane unidimensionnelle et une évolution adiabatique réversible. Ces hypothèses ne découlent pas de la seule petitesse des amplitudes.

### Q2
> [!INDICATION]
> Écrire la vitesse de la particule comme la valeur du champ au point où elle se trouve, puis dériver cette fonction composée.

#### Solution

Si $z_p(t)$ est la trajectoire de la particule, sa vitesse verticale est $v_1(z_p(t),t)$. Sa dérivée vaut

$$a_z=\partial_t v_1+\dot z_p\,\partial_z v_1.$$

Or $\dot z_p=v_1(z_p(t),t)$. Pour une vitesse caractéristique $V$, le terme local est de l'ordre de $\omega V$, tandis que le terme convectif est de l'ordre de $kV^2$, avec $k=\omega/c$. Le rapport des ordres de grandeur est $V/c$. On retrouve ainsi, par un calcul d'échelles, le classement du produit $v_1\partial_zv_1$ à l'ordre deux. Au premier ordre,

$$\boxed{\vec a=\frac{\partial\vec v}{\partial t}}.$$

> [!METHODE]
> La dérivée particulaire et la dérivée locale ne sont pas identiques par définition. C'est la linéarisation autour d'une vitesse de repos nulle qui permet ici de les confondre.

### Q3
> [!INDICATION]
> Faire le bilan vertical sur une tranche d'air, en distinguant la pression sur sa face inférieure de celle sur sa face supérieure.

> [!INDICATION]
> Écrire le même bilan en l'absence de son avant de chercher une équation pour la perturbation.

#### Solution

Dans une tranche de hauteur $\mathrm dz$, la différence entre la pression en bas et en haut est $-(\partial_zP)\,\mathrm dz$. La force de pression projetée sur la verticale est donc $-(\partial_zP)\,\mathrm d\tau$. On y ajoute le poids de la masse $\mu_0\,\mathrm d\tau$ indiquée dans la question. Après division par le volume,

$$\mu_0\partial_t v_1=-\partial_z(P_0+p_1)-\mu_0g.$$

L'air immobile est déjà en équilibre malgré la pesanteur. Son équation est

$$\frac{\mathrm dP_0}{\mathrm dz}=-\mu_0g.$$

En retranchant cet équilibre, il reste **l'accélération due au son** :

$$\boxed{\mu_0\partial_t v_1=-\partial_zp_1}.$$

Le modèle de propagation utilise la masse volumique de repos pour le poids de la tranche. Si l'on estimait la correction de pesanteur $|\mu_1|g$, elle serait très petite devant le gradient acoustique à cette fréquence : avec $p_1$ de l'ordre de $c^2\mu_1$, le rapport caractéristique est $g/(\omega c)$.

> [!PIEGE]
> Le gradient de $P_0$ ne doit pas être ajouté au gradient sonore après élimination du poids : on compterait deux fois l'effet de la pesanteur. Il faudra néanmoins le reprendre pour calculer la force de pression **totale** sur la bille.

### Q4
> [!INDICATION]
> Partir du flux de masse $\mu v$. Pour fermer le système, traduire ensuite la compressibilité isentropique en termes de masse volumique plutôt que de volume.

#### Solution

La conservation de la masse s'écrit $\partial_t\mu+\partial_z(\mu v)=0$. La masse volumique de repos est constante et le produit $\mu_1v_1$ n'intervient pas au premier ordre. Il vient

$$\boxed{\partial_t\mu_1+\mu_0\partial_zv_1=0}.$$

Pour une masse donnée, une réduction relative de volume est égale, au premier ordre, à l'augmentation relative de masse volumique. La compressibilité isentropique, définie avec un signe moins à partir du volume, s'écrit donc avec un signe plus à partir de la masse volumique :

$$\chi_S=\frac{1}{\mu}\left(\frac{\partial\mu}{\partial P}\right)_S.$$

En appliquant cette relation aux petites perturbations de l'état local de repos, à l'échelle acoustique où l'on néglige les variations de l'état de fond pendant le déplacement d'une particule, on obtient

$$\boxed{\mu_1=\mu_0\chi_S p_1}.$$

Le signe est cohérent : une compression correspond à une surpression et à une augmentation de masse volumique.

### Q5
> [!INDICATION]
> Éliminer d'abord la masse volumique entre les deux relations de Q4. Choisir ensuite les dérivations qui feront apparaître la même dérivée croisée de la pression.

#### Solution

En substituant la loi isentropique dans la conservation de la masse, on trouve

$$\partial_t p_1=-\frac{1}{\chi_S}\partial_zv_1.$$

La dérivée temporelle de l'équation du mouvement de Q3 donne alors

$$\begin{aligned}
\mu_0\partial_t^2v_1&=-\partial_z\partial_t p_1,\\
&=\frac{1}{\chi_S}\partial_z^2v_1.
\end{aligned}$$

On reconnaît **l'équation de d'Alembert** :

$$\boxed{\partial_z^2v_1-\frac{1}{c^2}\partial_t^2v_1=0}.$$

La célérité est

$$\boxed{c=(\mu_0\chi_S)^{-1/2}}.$$

À masse volumique fixée, un fluide moins compressible a une plus grande célérité : la force de rappel de pression est plus grande pour une même compression.

### Q6
> [!INDICATION]
> De combien de temps la chaleur dispose-t-elle avant que compression et détente ne s'échangent ? Comparer ce temps à une durée de diffusion.

> [!INDICATION]
> La longueur sur laquelle on estime la diffusion dépend elle-même de la fréquence sonore. Ne pas la tenir fixe en faisant varier $f$.

#### Solution

La diffusivité thermique de l'air, en $\mathrm{m^2\,s^{-1}}$, vaut

$$D=\frac{\kappa}{\mu_0c_p}.$$

L'équation de diffusion associe à une distance $\lambda$ une durée $\tau_{\rm diff}\sim\lambda^2/D$. Pour que les zones comprimées ne puissent pas échanger sensiblement de chaleur avec les zones dilatées au cours d'un cycle, il faut $\tau_{\rm diff}\gg 1/f$. En remplaçant $\lambda$ par $c/f$, on obtient

$$\frac{\tau_{\rm diff}}{1/f}\sim\frac{c^2}{Df}.$$

La condition est donc $f\ll f_{\max}$ avec

$$\boxed{f_{\max}\sim\frac{\mu_0c_pc^2}{\kappa}}.$$

Numériquement, $D=2{,}5\times10^{-5}\ \mathrm{m^2\,s^{-1}}$ et $f_{\max}\sim4{,}6\times10^9\ \mathrm{Hz}$. À la fréquence de l'expérience, la distance diffusée en une période, de l'ordre de $\sqrt{D/f}$, n'est que de $35\ \mathrm{\mu m}$, contre une longueur d'onde de $17\ \mathrm{mm}$. **Les échanges sont négligeables sur l'échelle d'une longueur d'onde.**

> [!PIEGE]
> Une fréquence plus élevée laisse moins de temps à la chaleur, mais elle raccourcit aussi la longueur d'onde. Ici la durée de diffusion décroît comme $1/f^2$, plus vite que la période. Le seuil est un ordre de grandeur, pas une fréquence de coupure précisément définie.

### Q7
> [!INDICATION]
> La donnée en $\mathrm{cm\,s^{-1}}$ est une amplitude de vitesse. Retrouver une longueur en intégrant et utiliser $h$ pour fixer la constante.

#### Solution

On projette la vitesse imposée sur $\hat e_z$ : $\dot z_m=U_m\sin(\omega t)$. Une primitive de moyenne $h$ est

$$z_m(t)=h-\frac{U_m}{\omega}\cos(\omega t).$$

L'amplitude est la distance maximale à la position moyenne, et non la course entre les deux positions extrêmes :

$$\boxed{Z_m=\frac{U_m}{2\pi f}}.$$

Avec $U_m=0{,}10\ \mathrm{m\,s^{-1}}$ et $f=2{,}0\times10^4\ \mathrm{Hz}$, cela donne **$Z_m\simeq0{,}80\ \mathrm{\mu m}$**. Une vitesse de membrane non négligeable peut donc correspondre à une excursion inférieure au micromètre.

### Q8
> [!INDICATION]
> Où s'applique exactement la condition d'imperméabilité ? Estimer la correction faite lorsqu'on déplace son point d'application jusqu'à la position moyenne.

#### Solution

Le fluide ne traverse pas la membrane : sa vitesse normale à l'interface mobile est celle de la membrane. En dimension un, cela s'écrit $v(z_m(t),t)=u_m(t)$. Pour la partie du premier ordre, le développement spatial est

$$v_1(z_m,t)=v_1(h,t)+(z_m-h)\partial_zv_1(h,t)+\cdots.$$

La correction est le produit d'un déplacement et d'un gradient tous deux du premier ordre. Par ailleurs, la phase spatiale ne change que de $kZ_m=U_m/c$, soit environ $2{,}9\times10^{-4}$, sur l'amplitude du déplacement. La condition sur le plan moyen est donc

$$\boxed{v_1(h,t)\simeq U_m\sin(\omega t)}.$$

> [!METHODE]
> Une condition à une frontière mobile s'écrit d'abord au vrai point de contact. C'est après développement, et non par identification géométrique de $z_m$ et de $h$, que la frontière est ramenée à un plan fixe.

### Q9
> [!INDICATION]
> L'onde incidente n'est pas seule dans la cavité. Chercher le champ harmonique total sans lui imposer un sens de propagation.

> [!INDICATION]
> Utiliser la paroi fixe en premier : elle élimine l'une des deux fonctions spatiales indépendantes. La membrane fixe alors la normalisation.

#### Solution

À pulsation imposée, l'équation de propagation donne pour l'amplitude spatiale $X$ l'équation $X''+k^2X=0$, avec $k=\omega/c$. Les deux fonctions indépendantes sont $\sin(kz)$ et $\cos(kz)$. La vitesse normale à la paroi rigide est nulle ; comme $\cos(0)=1$, le terme en cosinus doit disparaître.

Il reste à ajuster le sinus spatial pour que le signal temporel en $h$ soit précisément celui de la Q8. Hors résonance,

$$\boxed{v_1(z,t)=\frac{U_m\sin(kz)}{\sin(kh)}\sin(\omega t)}.$$

Pour la suite, on note $A=U_m/\sin(kh)$ le coefficient **signé**. L'amplitude de la vitesse à une cote $z$ est $|A\sin(kz)|$. À un ventre, elle vaut

$$\boxed{V_1=|A|=\frac{U_m}{|\sin(kh)|}}.$$

Dans une cavité assez haute pour contenir au moins le premier ventre, il s'agit bien du maximum atteint. Si $0<h<\lambda/4$, le sinus spatial croît sur tout le segment occupé par l'air et le maximum sur ce segment est simplement $U_m$.

### Q10
> [!INDICATION]
> Séparer deux recherches : maximiser l'amplitude en faisant varier la position à fréquence fixée ; puis étudier sa valeur en faisant varier la fréquence à hauteur fixée.

#### Solution

Un ventre est un maximum de l'**amplitude temporelle**. Ses cotes satisfont $kz=\pi/2+n\pi$. Ainsi,

$$\boxed{z_n=(2n+1)\frac{\lambda}{4}},\qquad 0\le z_n\le h.$$

Les ventres ne se déplacent pas avec le temps : c'est la signature d'une onde stationnaire. Le premier est à un quart de longueur d'onde du nœud de vitesse situé sur la paroi. Deux ventres voisins sont séparés de $\lambda/2$ et vibrent en opposition de phase.

À $h$ fixé, le dénominateur de $A$ tend vers zéro quand $kh$ tend vers $n\pi$. Les pulsations correspondantes sont

$$\boxed{\omega_n=\frac{n\pi c}{h}},\qquad n\ge1.$$

À la résonance idéale, le profil spatial qui s'annule au réflecteur s'annule aussi en $h$ : aucune amplitude finie de ce profil ne satisfait la vitesse non nulle imposée par la membrane. La divergence signale la limite du modèle harmonique sans pertes. Dissipation thermovisqueuse, fuite de l'onde par les bords du dispositif, réflexion non parfaite et non-linéarités empêchent une amplification infinie.

### Q11
> [!INDICATION]
> Pour obtenir la pression, utiliser l'équation du mouvement, et non le rapport pression/vitesse d'une seule onde progressive.

> [!INDICATION]
> La pression agit sur toute la surface de la bille. Quelle serait la résultante si cette pression avait partout exactement la même valeur ?

#### Solution

Avec $v_1=A\sin(kz)\sin(\omega t)$, l'équation du mouvement impose

$$\partial_zp_1=-\mu_0\omega A\sin(kz)\cos(\omega t).$$

Une intégration en $z$ fournit un cosinus spatial et le facteur $\omega/k=c$. La relation $\partial_t p_1=-\chi_S^{-1}\partial_zv_1$ impose que la constante d'intégration spatiale soit aussi indépendante du temps. Elle est nulle pour une perturbation de moyenne nulle. Finalement,

$$\boxed{p_1=\mu_0cA\cos(kz)\cos(\omega t)}.$$

Le réflecteur, nœud de vitesse, est donc un ventre de pression.

La force de pression sur la bille s'écrit $-\int_{\partial\mathcal V}P\vec n\,\mathrm dS$, où $\vec n$ est la normale sortante de la bille. C'est aussi $-\int_{\mathcal V}\vec\nabla P\,\mathrm d\tau$ pour le champ de pression ambiant prolongé dans le volume. La bille est supposée ne pas le perturber. Comme $a\ll\lambda$, le gradient varie peu dans son volume $\mathcal V=4\pi a^3/3$ ; on le prend égal à sa valeur au centre :

$$\vec F\simeq-\mathcal V\big[P_0'(z)+\partial_zp_1(z,t)\big]\hat e_z.$$

Il en résulte

$$\boxed{\vec F\simeq\mu_0\mathcal V\big[g+\omega A\sin(kz)\cos(\omega t)\big]\hat e_z}.$$

À cote fixée, le cosinus temporel a une moyenne nulle. **La force acoustique moyenne est nulle ; la force de pression moyenne totale est $\mu_0g\mathcal V\,\hat e_z$.** Cette dernière est la poussée d'Archimède, insuffisante pour soutenir une bille plus dense que l'air et indépendante du fonctionnement du transducteur.

> [!PIEGE]
> Multiplier la surpression au centre par la section de la bille ne donne pas la résultante. Même une pression uniforme très élevée a une résultante nulle sur une surface fermée : c'est le gradient qui intervient.

### Q12
> [!INDICATION]
> Reprendre le critère de Q1 au point où la vitesse est la plus forte. La vitesse pertinente est-elle encore celle de la membrane ?

#### Solution

Au ventre de l'onde stationnaire, on obtient désormais

$$\frac{V_1}{c}=\frac{50}{340}\simeq0{,}15.$$

L'amplification dans la cavité change donc l'appréciation des ordres de grandeur : le nombre de Mach à la membrane était bien plus petit. La pression acoustique de crête calculée à l'ordre un est $\mu_0cV_1\simeq2{,}0\times10^4\ \mathrm{Pa}$. En utilisant $\mu_1=p_1/c^2$, on trouve une perturbation relative de masse volumique pouvant atteindre $0{,}15$.

**Le premier ordre seul n'est plus une description suffisante.** Surtout, pour l'observable recherchée, la force acoustique moyenne, ce premier ordre ne fournit rien. Il faut calculer ou utiliser le premier terme dont la moyenne n'est pas nulle. Il ne s'agit pas de prétendre que la vitesse du son est atteinte.

### Q13
> [!INDICATION]
> Identifier les exposants en comparant les puissances de la masse et du temps dans la surpression proposée.

> [!INDICATION]
> À position fixée, moyenner avant de dériver en espace. On peut ainsi éviter tout calcul sur la fonction inconnue.

#### Solution

Une pression a pour dimension $M L^{-1}T^{-2}$. La dimension de $\mu_0^\ell V_1^q$ est $M^\ell L^{-3\ell+q}T^{-q}$. La puissance de $M$ fixe $\ell=1$ ; la puissance de $T$ fixe $q=2$. La puissance de $L$ vaut alors $-1$, comme attendu. C'est bien une **pression quadratique en vitesse**.

Le terme $f(z)\cos(2\omega t)$ s'annule en moyenne. Avec $k=\omega/c$, la pression totale moyenne est donc

$$\langle P\rangle=P_0(z)+\frac{\mu_0V_1^2}{4}\cos(2kz).$$

Pour la petite bille, la force moyenne s'obtient à nouveau en multipliant l'opposé du gradient par le volume. Posons

$$B=\frac{\mu_0kV_1^2}{2}.$$

On trouve

$$\boxed{\langle F_z\rangle=\mathcal V\big[\mu_0g+B\sin(2kz)\big]}.$$

La contribution de radiation est la partie sinusoïdale. Le signe plus devant le sinus vient des **deux** signes moins : celui de la force de pression et celui de la dérivée du cosinus. Si la pression de repos est traitée comme spatialement constante, la force calculée est seulement la contribution acoustique et le terme hydrostatique est à omettre.

### Q14
> [!INDICATION]
> Tracer sur les mêmes axes la force moyenne de pression et le poids en valeur absolue. L'existence d'une intersection se décide sans en calculer l'abscisse.

> [!INDICATION]
> Déplacer fictivement la bille un peu vers le haut à partir de chaque intersection. De quel côté la force totale la ramène-t-elle ?

#### Solution

La pression doit fournir vers le haut le poids $\mu_b\mathcal Vg$. Après division par le volume, l'équilibre revient à comparer une sinusoïde à un niveau horizontal :

$$B\sin(2kz_e)=(\mu_b-\mu_0)g.$$

Le membre de droite fait apparaître le **poids apparent par unité de volume**. Posons $\eta=(\mu_b-\mu_0)g/B$. Il existe des intersections sur une cellule spatiale complète si $|\eta|\le1$. Pour les billes plus denses que l'air, la limite supérieure est

$$\boxed{\mu_{b,\max}=\mu_0+\frac{B}{g}}.$$

Ici $B/g=\mu_0\omega V_1^2/(2cg)$. Dans l'approximation où l'on néglige la poussée d'Archimède, la limite se réduit à $B/g$.

Pour lire la stabilité, voici les variations de la pression moyenne **convertie en force par unité de volume**, sur une cellule. La ligne de comparaison a pour ordonnée constante $\mu_b g$.

| Hauteur | $0$ | | $\lambda/8$ | | $\lambda/4$ | | $3\lambda/8$ | | $\lambda/2$ |
|---|---|---|---|---|---|---|---|---|---|
| $\langle F_z\rangle/\mathcal V$ | $\mu_0g$ | ↗ | $\mu_0g+B$ | ↘ | $\mu_0g$ | ↘ | $\mu_0g-B$ | ↗ | $\mu_0g$ |

Pour $0<\eta<1$, le niveau horizontal est entre la valeur centrale et le maximum. À la première intersection, la courbe monte : un déplacement vers le haut augmente encore la force ascendante et éloigne la bille. À la seconde, la courbe descend : le même déplacement rend le poids prépondérant et ramène la bille. **La branche montante est instable, la branche descendante est stable.** Au seuil, les deux intersections se confondent au sommet ; l'équilibre tangent ne rappelle pas la bille des deux côtés.

> [!METHODE]
> La valeur de la force détermine où est l'équilibre ; sa dérivée détermine ce qu'il se passe quand on le quitte. Un maximum de force n'est pas, en général, la position d'un équilibre stable.

### Q15
> [!INDICATION]
> Remplacer le nombre d'onde par une expression utilisant la fréquence fournie. Vérifier l'unité de $B/g$ avant le calcul.

> [!INDICATION]
> L'équilibre a fixé une masse volumique. Quelle dimension de l'objet manque encore pour convertir cette limite en masse ?

#### Solution

La longueur d'onde vaut $\lambda=c/f\simeq1{,}7\times10^{-2}\ \mathrm m$, d'où $k\simeq3{,}7\times10^2\ \mathrm{m^{-1}}$. La quantité $B$ est le produit d'une pression par un nombre d'onde ; son unité est $\mathrm{N\,m^{-3}}$. En la divisant par $g$, on obtient bien des $\mathrm{kg\,m^{-3}}$. Avec la pesanteur terrestre usuelle $g=9{,}81\ \mathrm{m\,s^{-2}}$,

$$\boxed{\mu_{b,\max}=\mu_0+\frac{\pi\mu_0 f V_1^2}{cg}\simeq5{,}7\times10^4\ \mathrm{kg\,m^{-3}}}.$$

L'ajout de $\mu_0$ n'affecte pas les deux chiffres significatifs. Le seuil dépasse les masses volumiques des métaux usuels. Il s'agit d'une prédiction du modèle, qui suppose notamment le champ sonore non perturbé.

Les deux forces en concurrence sont proportionnelles au volume : **la condition d'équilibre n'a donc pas, à elle seule, fixé de rayon maximal**. À rayon $a$ donné, la masse limite vaut

$$m_{b,\max}(a)=\frac{4\pi}{3}a^3\mu_{b,\max}.$$

Une écriture numérique qui laisse visible le choix de taille est

$$m_{b,\max}(a)\simeq1{,}2\ \mathrm{kg}\left(\frac{a}{\lambda}\right)^3.$$

Si l'on prend, pour chiffrer un ordre de grandeur, $a$ de l'ordre du dixième de la longueur d'onde, on trouve **une masse limite de l'ordre du gramme** ($1{,}2\ \mathrm g$ pour $a=\lambda/10$). Ce dixième est un choix d'estimation, pas une donnée du sujet ; diviser le rayon par deux diviserait la masse par huit. Un objet de polystyrène expansé de même taille est beaucoup plus léger que cette masse limite.

### Q16
> [!INDICATION]
> Pour passer d'un équilibre stable au suivant, il faut retrouver à la fois la même force et le même sens de variation de la force.

> [!INDICATION]
> Pour compter les niveaux jusqu'à la membrane, vérifier où se trouve $h$ par rapport aux demi-longueurs d'onde avec le réglage imposé en Q12.

#### Solution

La force de radiation est proportionnelle à $\sin(2kz)$. Deux intersections consécutives avec le niveau du poids ne conviennent pas toutes deux : l'une est stable et l'autre instable. En revanche, après **une période spatiale entière de la force**, l'intersection se reproduit avec la même pente. Pour des objets identiques sur des niveaux stables voisins, l'écart est donc

$$\boxed{d=\frac{\lambda}{2}\simeq8{,}5\ \mathrm{mm}}.$$

S'il y a des niveaux inoccupés, l'écart est un multiple de $d$. Dans le modèle en colonne, on compte au maximum un objet par niveau.

Précisons l'effet des bords. Si $z_s$ est la première cote stable au-dessus du réflecteur, la suite des niveaux est $z_s,z_s+d,z_s+2d,\ldots$ Le nombre accessible, hors coïncidence avec une paroi, vaut zéro si $h<z_s$ et sinon

$$N=1+\left\lfloor\frac{h-z_s}{d}\right\rfloor.$$

Pour une hauteur quelconque, la dernière fraction de cellule peut donc compter ou non. **Dans cette expérience**, on connaît en plus $|\sin(kh)|=0{,}10/50=0{,}0020$. Ainsi $h/d$ diffère d'un entier $n$ de seulement $\arcsin(0{,}0020)/\pi$, en valeur absolue. Or, pour une bille plus dense que l'air, le diagramme de Q14 place $z_s$ entre $\lambda/8$ et $\lambda/4$, loin des extrémités de la cellule. La membrane est si près de $nd$ qu'aucun niveau ne se trouve entre $h$ et $nd$. Le décompte maximal est donc

$$\boxed{N_{\max}=\left\lfloor\frac{2h}{\lambda}+\frac12\right\rfloor}$$

pour le réglage considéré : **c'est $2h/\lambda$ arrondi à l'entier le plus proche**. Il n'est pas nécessaire de lire un nombre d'objets sur la photographie.

### Q17
> [!INDICATION]
> Introduire l'écart à la cote d'équilibre et développer la force totale au premier ordre en cet écart, non au premier ordre en amplitude sonore.

> [!INDICATION]
> Si l'on veut éliminer la cote d'équilibre, la condition de stabilité permet de choisir le signe de son cosinus.

#### Solution

On travaille avec la force moyennée sur la période ultrasonore. Soit $\xi=z-z_s$ un petit déplacement autour d'une position stable. Le terme constant du développement de $\langle F_z\rangle-\mu_b\mathcal V g$ est nul par définition de $z_s$. Le terme linéaire provient de la pente de la force de pression :

$$\mu_b\mathcal V\ddot\xi=2kB\mathcal V\cos(2kz_s)\,\xi.$$

La pente négative joue le rôle d'une raideur de rappel avec un signe moins. En écrivant $\ddot\xi+\widetilde\omega^2\xi=0$, on identifie

$$\boxed{\widetilde\omega^2=-\frac{\mu_0}{\mu_b}k^2V_1^2\cos(2kz_s)}.$$

Avec $\sin(2kz_s)=\eta$ et la pente descendante, le cosinus vaut $-\sqrt{1-\eta^2}$. L'expression ne dépendant plus de l'altitude est

$$\boxed{\widetilde\omega=kV_1\sqrt{\frac{\mu_0}{\mu_b}}\,(1-\eta^2)^{1/4}},\qquad \eta=\frac{(\mu_b-\mu_0)g}{B}.$$

Le facteur $kV_1$ a la dimension d'une pulsation. Lorsque $\eta$ tend vers 1, la pente s'annule et $\widetilde\omega$ tend vers zéro, conformément au diagramme de Q14.

## Partie II — Alimentation du transducteur

On va agir sur la forme de la tension de deux façons distinctes : choisir les instants de commutation pour annuler un coefficient de Fourier, puis exploiter un filtre dont le gain décroît avec le rang harmonique. Il faudra distinguer coefficient signé, amplitude de crête et valeur efficace.

### Q18
> [!INDICATION]
> Classer le convertisseur d'après la nature de la tension disponible et de celle que l'on veut produire, puis préciser la topologie à quatre interrupteurs.

#### Solution

L'entrée fournit la tension continue $E$. La commande des interrupteurs doit appliquer à la charge une tension alternativement positive et négative. La conversion continu-alternatif est celle d'un **onduleur**, ici un **onduleur de tension monophasé en pont complet**.

Une alimentation sans interruption utilise ce type de conversion pour alimenter des appareils en alternatif à partir d'une batterie. Autre exemple : dans un variateur de vitesse pour moteur alternatif, l'étage onduleur produit, à partir d'un bus continu, une alimentation dont on règle notamment la fréquence.

### Q19
> [!INDICATION]
> Représenter chaque bras comme un sélecteur : à quel rail son point milieu est-il relié ? Raisonner sur les deux potentiels avant de dresser la table des interrupteurs.

> [!INDICATION]
> Il existe plusieurs manières d'obtenir une différence de potentiel nulle. Utiliser la durée de fermeture imposée pour répartir ces états sur la période.

#### Solution

On appelle gauche et droite les points milieux des bras 1 et 2 ; les interrupteurs primés sont en bas. Prenons le rail inférieur pour référence et le supérieur au potentiel $E$. Avec $u=V_{\rm gauche}-V_{\rm droite}$, obtenir $+E$ impose de relier la gauche au haut et la droite au bas. Pour $-E$, il faut l'autre diagonale. Pour obtenir zéro, on relie les **deux points au même rail**, et non pas nécessairement au rail de potentiel zéro.

Les paliers nuls, centrés sur $0$ et $T/2$, ont chacun la durée $2t_0$. Les paliers actifs ont chacun la durée $T/2-2t_0$. Le tableau donne les deux possibilités sans commutation interne aux paliers. L'ordre des chiffres est celui demandé, **$(K_1,K_2,K'_1,K'_2)$**.

| Intervalle, prolongé périodiquement | Tension | Commande A | Commande B |
|---|---:|---|---|
| $[-t_0,t_0[$ | $0$ | $(1,1,0,0)$ | $(0,0,1,1)$ |
| $[t_0,T/2-t_0[$ | $+E$ | $(1,0,0,1)$ | $(1,0,0,1)$ |
| $[T/2-t_0,T/2+t_0[$ | $0$ | $(0,0,1,1)$ | $(1,1,0,0)$ |
| $[T/2+t_0,T-t_0[$ | $-E$ | $(0,1,1,0)$ | $(0,1,1,0)$ |

La lecture avec $u=V_{\rm droite}-V_{\rm gauche}$ échange les commandes des deux lignes actives ; les commandes de tension nulle sont inchangées. Chaque interrupteur est fermé pendant un palier actif et un palier nul, soit en tout $T/2$. Si l'on autorisait des commutations supplémentaires pendant les paliers nuls, il faudrait encore y consacrer au total $2t_0$ à chacun des deux états nuls.

Dans un même bras, fermer les deux interrupteurs relierait directement les bornes de la source idéale de tension. Leurs fermetures sont donc disjointes. Chacune occupant une demi-période, il y en a nécessairement un fermé et un ouvert, hors instants de commutation : **ils sont complémentaires**. Cette commande évite également d'interrompre le chemin du courant lorsque la charge comporte une inductance.

> [!PIEGE]
> Un palier de tension nulle n'est pas un palier de courant nécessairement nul. Un état qui débrancherait complètement une charge inductive n'est pas équivalent à l'un des états nuls du tableau.

### Q20
> [!INDICATION]
> Comparer le signal d'abord à son image par renversement du temps, ensuite à sa translation d'une demi-période. Les deux symétries ne suppriment pas les mêmes coefficients.

#### Solution

L'origine se trouve au milieu du palier nul qui sépare l'alternance négative de l'alternance positive. En renversant le temps autour de cette origine, on change le signe de la tension : le signal est **impair**. Sur une période centrée en zéro, son intégrale est donc nulle ; il en va de même de son produit par tout cosinus. Il reste seulement des sinus.

D'autre part, la seconde moitié de la période est l'opposée de la première :

$$u(t+T/2)=-u(t).$$

Un sinus de rang $n$ acquiert le facteur $(-1)^n$ lors de cette translation. Dans l'intégrale donnant son coefficient, les contributions des deux demi-périodes se combinent donc avec le facteur $1-(-1)^n$. Pour $n$ pair, elles s'annulent. **L'absence de rangs pairs découle de l'antisymétrie de demi-période, pas de la seule imparité.**

### Q21
> [!INDICATION]
> Chercher à annuler le plus gênant des premiers rangs parasites plutôt qu'à rendre tous les coefficients petits en réduisant toute la tension.

> [!INDICATION]
> La série donnée permet de retrouver les zéros de la figure 4. Écarter le choix qui supprimerait aussi le fondamental.

#### Solution

La série comporte les rangs $1,3,5,\ldots$ Avec des coefficients contenant le facteur $1/n$, le rang 3 est le premier parasite important à éliminer. Il faut $\cos(3\alpha)=0$. Le choix $3\alpha=\pi/2$ conserve un fondamental important, contrairement au cas extrême $\alpha=\pi/2$ où la durée active disparaît. Comme $\alpha=2\pi t_0/T$, le réglage retenu est

$$\boxed{t_0=T/12}.$$

Pour $\alpha=\pi/6$, les cosinus aux rangs 1, 5 et 7 valent respectivement $\sqrt3/2$, $-\sqrt3/2$ et $-\sqrt3/2$. On peut donc dresser la comparaison suivante :

| Rang $n$ | Coefficient $b_n$ | Amplitude rapportée au fondamental |
|---|---:|---:|
| $1$ | $2\sqrt3 E/\pi$ | $1$ |
| $3$ | $0$ | $0$ |
| $5$ | $-b_1/5$ | $1/5$ |
| $7$ | $-b_1/7$ | $1/7$ |

Le rang 3 est absent, mais les deux premiers parasites restants atteignent encore **20 % et 14 %** du fondamental. Le critère employé ici est la suppression sélective du rang 3 ; ce n'est pas une démonstration de minimisation de n'importe quelle mesure globale de distorsion.

> [!PIEGE]
> $p$ est l'indice de sommation, pas le rang harmonique. Après annulation du terme $p=1$, les deux premiers parasites sont à $5f$ et $7f$. Le signe moins du coefficient est une information de phase, non une amplitude négative.

### Q22
> [!INDICATION]
> Pour la valeur efficace totale, travailler dans le domaine temporel : le carré du signal n'y prend que deux valeurs.

> [!INDICATION]
> Pour la valeur efficace du fondamental, utiliser au contraire le premier terme de Fourier. Ne pas comparer une valeur efficace à une amplitude de crête.

#### Solution

Par définition, $U^2$ est la moyenne de $u^2$. Sur chaque demi-période, le signal vaut en module $E$ pendant $T/2-2t_0$. Le reste du temps, il est nul. Par conséquent,

$$\boxed{U=E\sqrt{1-\frac{4t_0}{T}}}.$$

Le premier terme de la série est $b_1\sin(\omega t)$. Sa valeur efficace est $|b_1|/\sqrt2$. Comme $\cos\alpha$ est positif pour $0\le t_0<T/4$,

$$\boxed{U_f=\frac{2\sqrt2 E}{\pi}\cos(2\pi t_0/T)}.$$

L'orthogonalité des harmoniques explique la soustraction des **carrés** dans le taux de distorsion : $U^2-U_f^2$ est la somme des carrés des valeurs efficaces des parasites. Il n'est pas nécessaire de calculer cette somme harmonique terme par terme. On utilise $\tau=\sqrt{U^2/U_f^2-1}$.

| Réglage | $U^2/E^2$ | $U_f^2/E^2$ | Taux de distorsion |
|---|---:|---:|---:|
| $t_0=T/12$ | $2/3$ | $6/\pi^2$ | $\sqrt{\pi^2/9-1}\simeq0{,}31$ |
| $t_0=0$ | $1$ | $8/\pi^2$ | $\sqrt{\pi^2/8-1}\simeq0{,}48$ |

**Le gain est réel, de 48 % à 31 %, mais le signal n'est pas suffisamment pur.** Le taux de 31 % tient compte de tous les rangs restants, et pas seulement de ceux représentés sur la figure.

### Q23
> [!INDICATION]
> Identifier le dipôle aux bornes duquel est prise la sortie. Aux très hautes fréquences, où se retrouve l'essentiel de la tension appliquée ?

#### Solution

La même intensité $i$ traverse la résistance $r$ et l'inductance $L$. La loi des mailles et la loi d'Ohm donnent $u=u_r+L\,\mathrm di/\mathrm dt$ avec $u_r=ri$. En éliminant le courant,

$$\frac{L}{r}\frac{\mathrm du_r}{\mathrm dt}+u_r=u.$$

Pour une excitation sinusoïdale à une pulsation quelconque $\Omega$, la dérivation correspond en notation complexe au facteur $j\Omega$. Il en résulte

$$\underline H(j\Omega)=\frac{1}{1+j\Omega L/r}.$$

Le gain tend vers 1 à basse fréquence : la bobine idéale se comporte alors comme un court-circuit. Il tend vers zéro à haute fréquence, où la tension se retrouve principalement aux bornes de la bobine. C'est donc un **passe-bas du premier ordre**. Sa pulsation de coupure, pour laquelle le gain est divisé par $\sqrt2$ par rapport à sa valeur statique, est

$$\boxed{\omega_c=\frac rL}.$$

> [!METHODE]
> Spécifier la sortie avant de nommer le filtre. Le même circuit série, avec la tension mesurée sur la bobine et non sur la résistance, n'aurait pas la même nature.

### Q24
> [!INDICATION]
> La superposition permet de traiter un seul rang à la fois. Identifier la pulsation à laquelle il faut lire le module et l'argument de la fonction de transfert pour ce rang.

#### Solution

Le filtre est linéaire et invariant dans le temps. En régime établi, un terme sinusoïdal ressort à la même fréquence ; seules changent son amplitude et sa phase. Au rang $n=2p+1$, la pulsation est $n\omega$. Le module du transfert est $1/\sqrt{1+(n\omega/\omega_c)^2}$ et son argument est $-\arctan(n\omega/\omega_c)$.

En conservant les coefficients $b_n$ **avec leur signe**, on peut superposer directement les réponses :

$$\boxed{u_r(t)=\sum_{p=0}^{\infty}\frac{b_n}{\sqrt{1+(n\omega/\omega_c)^2}}\,\sin\!\left(n\omega t-\arctan\frac{n\omega}{\omega_c}\right),\quad n=2p+1}.$$

Un terme transitoire proportionnel à $\exp(-rt/L)$ serait à considérer pour une mise sous tension avec condition initiale imposée. Il ne fait pas partie de la réponse périodique demandée.

### Q25
> [!INDICATION]
> Pour comparer une sortie parasite à la sortie fondamentale, appliquer le gain du filtre aux deux composantes, y compris au fondamental.

> [!INDICATION]
> Pour le tracé, prendre le centre du palier nul comme origine, comme dans la série fournie. Convertir le déphasage du fondamental en retard temporel.

#### Solution

À $\omega_c=\omega$, le gain en module au rang $n$ est $1/\sqrt{1+n^2}$. Ainsi, les amplitudes d'entrée de Q21 sont divisées par $\sqrt2$, $\sqrt{26}$ et $\sqrt{50}$ aux rangs respectifs 1, 5 et 7. Si $A_n$ désigne l'amplitude en sortie,

$$A_1=\frac{b_1}{\sqrt2}=\frac{\sqrt6 E}{\pi}.$$

Les rapports sont donc

$$\begin{aligned}
\frac{A_5}{A_1}&=\frac{1}{5}\frac{\sqrt2}{\sqrt{26}}=\frac{1}{5\sqrt{13}},\\
\frac{A_7}{A_1}&=\frac{1}{7}\frac{\sqrt2}{\sqrt{50}}=\frac{1}{35}.
\end{aligned}$$

On passe respectivement de 20 % à **5,5 %** et de 14 % à **2,9 %**. Les rangs encore supérieurs sont davantage atténués. Le fondamental, situé à la coupure, est déphasé de $-\pi/4$. Une bonne première représentation est donc

$$\boxed{u_r(t)\simeq\frac{\sqrt6 E}{\pi}\sin\!\left(\omega t-\frac{\pi}{4}\right)}.$$

Cette sinusoïde a une amplitude d'environ $0{,}78E$. Son zéro montant est retardé de $T/8$ par rapport au zéro montant de $\sin(\omega t)$, **et non** de $T/8$ par rapport au front du créneau situé en $t_0$.

Voici le tracé sous forme de chronogramme de variations. On part d'un front montant de l'entrée et on finit au même front une période plus tard :

| Abscisse $t/T$ | $1/12$ à $5/12$ | $5/12$ à $7/12$ | $7/12$ à $11/12$ | $11/12$ à $13/12$ |
|---|---|---|---|---|
| Entrée $u$ | Palier $+E$ | Palier $0$ | Palier $-E$ | Palier $0$ |
| Sortie : sinusoïde approchée | Passe par $0$ à $1/8$, atteint $+A_1$ à $3/8$, puis redescend | Positive et décroissante | Passe par $0$ à $5/8$, atteint $-A_1$ à $7/8$, puis remonte | Négative et croissante |
| Sortie exacte : sens de variation | Croît vers $+E$ | Décroît vers $0$ | Décroît vers $-E$ | Croît vers $0$ |

La dernière ligne se vérifie directement par Q23. Sur un palier de tension $U_j$ commençant à $t_j$, la sortie exacte suit l'arc d'exponentielle

$$u_r(t)=U_j+\big[u_r(t_j)-U_j\big]e^{-\omega_c(t-t_j)}.$$

Elle est continue aux commutations car le courant de la bobine est continu. Ses extrema réels sont aux fins des paliers actifs ; les dates $3T/8$ et $7T/8$ sont les extrema de **l'approximation fondamentale**. Les petites harmoniques résiduelles expliquent la différence entre les deux allures.

## Bilan

- **Linéariser un fluide :** soustraire l'équilibre statique, classer les termes selon leur ordre, puis combiner dynamique, conservation de la masse et loi d'état. Vérifier séparément les hypothèses thermiques par une comparaison de durées.
- **Résoudre une cavité :** travailler sur le champ total, imposer les deux conditions de vitesse et distinguer la position des ventres de la condition de résonance. La pression d'une onde stationnaire ne se déduit pas d'une proportionnalité locale avec sa vitesse.
- **Étudier un piège :** moyenner la pression, prendre son gradient, comparer la force au poids, puis linéariser la force autour d'un équilibre stable. La valeur, la pente et la période spatiale de la force répondent à trois questions différentes : lévitation, oscillations et espacement des objets.
- **Évaluer la qualité d'une tension :** utiliser la symétrie pour identifier les rangs absents, la forme temporelle pour la valeur efficace totale et le spectre pour l'action du filtre. Le gain et la phase se lisent à la pulsation de chaque rang, pas une fois pour tout le signal.
