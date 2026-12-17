# Mines-Ponts PSI — Physique 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment savoir si un arbre résistera au manque d'eau ou à un coup de vent ? Dans les deux cas, l'épreuve demande de construire un modèle mécanique, puis d'identifier un seuil que l'on pourrait mesurer.

- **Cavitron, Q1 à Q15.** L'hydrostatique explique la mise en tension de la sève ; l'énergie d'interface explique pourquoi une bulle n'apparaît pas dès que la pression devient négative. On établit ensuite la loi débit–pression d'un tube, avant de placer le tube dans un référentiel tournant.
- **Chute d'arbres, Q16 à Q30.** Les actions de contact, les bras de levier et l'énergie de pesanteur suffisent pour l'arbre mort. Pour l'arbre vivant, la difficulté est de passer d'une courbe de moment résistant à une prédiction de mouvement depuis le repos.

**Organisation possible des quatre heures, sans calculatrice :** 1 h 45 pour le cavitron, 50 min pour l'arbre mort, 1 h 10 pour l'arbre vivant et 15 min de relecture. Q1–Q3, Q6, Q11 et les bilans de forces Q16–Q19 sont de bons points d'entrée. Garder du temps pour Q28–Q30 : chercher un zéro du moment et chercher un point d'arrêt du mouvement sont deux calculs différents.

Les figures 3 et 5 ne conservent pas leurs courbes ou points dans le texte fourni. Les solutions indiquent quelles coordonnées lire et comment les convertir en résultats, sans attribuer aux graduations la valeur d'une mesure.

## Partie I — Physique du cavitron

On distingue trois grandeurs : la pression locale qui met le liquide en tension, la différence de pression qui entraîne un débit et la conductance qui relie ce débit à cette différence.

### I.A. — Pressions négatives

### Q1
> [!INDICATION]
> Isoler une tranche d'eau entre deux plans horizontaux voisins. Quelle face doit exercer la plus grande force pour soutenir le poids de la tranche ?

#### Solution

Sur une tranche de section $S$ et d'épaisseur $\mathrm dz$, la force du liquide inférieur est dirigée vers le haut ; celle du liquide supérieur vers le bas. L'équilibre vertical s'écrit

$$p(z)S-p(z+\mathrm dz)S-\rho_e gS\,\mathrm dz=0$$

On obtient $\mathrm dp/\mathrm dz=-\rho_e g$. La pression imposée n'est pas celle du sommet, fermé, mais celle du pied de la colonne. D'où

$$\boxed{p(z)=p_0-\rho_e gz}$$

La pression change de signe lorsque la chute hydrostatique égale $p_0$ :

$$z_m=\frac{p_0}{\rho_e g}$$

Avec les données, **$z_m=10\,\mathrm m$**. Une colonne d'eau de plusieurs dizaines de mètres ne reste donc continue, dans ces hypothèses, que si sa partie haute résiste à la traction. C'est la cohésion du liquide qui le permet.

### Q2
> [!INDICATION]
> Isoler le piston, non l'eau. Utiliser les hypothèses sur la masse du piston et sur ce qui agit au-dessus de lui.

#### Solution

En comptant les forces vers le haut positivement, l'opérateur exerce $+F$. L'action de l'eau sur la face inférieure a pour composante algébrique $+pS$. Le mouvement imposé étant quasi statique, $F+pS=0$. Ainsi

$$\boxed{p=-F/S}$$

Ici on a supprimé l'action de l'atmosphère : il ne faut pas ajouter $p_0$. Le signe négatif signifie que le liquide exerce effectivement sur le piston une action orientée **vers le bas**.

### Q3
> [!INDICATION]
> Suivre la frontière de la bulle qui s'agrandit. Écrire le travail reçu par le système délimité par cette frontière.

> [!INDICATION]
> Quelle grandeur l'opérateur maintient-il constante ? En déduire si la pression peut sortir de l'intégrale du travail.

#### Solution

Sur la surface sphérique, de normale $\hat u_r$ orientée de la bulle vers l'eau, la traction de pression exercée par le liquide vaut $-p\hat u_r$. L'interface se déplace de $\mathrm dr\,\hat u_r$. On obtient donc

$$\delta W_p=-p(4\pi r^2)\,\mathrm dr$$

C'est le travail $-p\,\mathrm dV_b$ reçu lors de la variation du volume de la cavité. Puisque $p<0$, ce travail est **positif** pour une expansion : le liquide en tension favorise l'agrandissement d'une cavité.

À force imposée, la pression est constante par Q2. On intègre l'opposé du travail pour obtenir l'énergie potentielle, choisie nulle pour la bulle de volume nul :

$$\boxed{E_{p,\mathrm{press}}=\frac{4\pi}{3}pr^3}$$

> [!PIEGE]
> Le travail reçu et la variation d'énergie potentielle correspondante ont des signes opposés. Un terme de pression positif dans l'énergie pour $p<0$ prédirait, à tort, que la traction s'oppose à toute expansion.

### Q4
> [!INDICATION]
> Écrire séparément le coût de création de l'interface et le terme dû à l'augmentation du volume.

> [!INDICATION]
> Après avoir trouvé l'extremum, utiliser la relation entre $p$, $\gamma_e$ et $r_c$ pour simplifier le passage aux variables réduites.

#### Solution

Créer une interface coûte $\gamma_e$ par unité de surface. En reprenant l'origine d'énergie de Q3,

$$E_p(r)=4\pi\gamma_e r^2+\frac{4\pi}{3}pr^3$$

Les coefficients constant et linéaire sont nuls. La dérivée se factorise :

$$E'_p(r)=4\pi r(2\gamma_e+pr)$$

Pour les rayons strictement positifs, elle est positive d'abord, négative ensuite. Le rayon critique est donc bien celui d'un **maximum** :

$$\boxed{r_c=-\frac{2\gamma_e}{p}}$$

Au sommet, $pr_c=-2\gamma_e$. Le terme de volume efface alors les deux tiers du terme de surface, d'où

$$\boxed{E_a=\frac{4\pi}{3}\gamma_e r_c^2}$$

En utilisant des pascals pour $p$, on trouve **$r_c=7{,}0\times10^{-8}\,\mathrm m$** et **$E_a\simeq1{,}4\times10^{-15}\,\mathrm J$**. On vérifie l'unité : une tension superficielle en $\mathrm{N\,m^{-1}}$ multipliée par une aire donne un joule.

Dans les variables de l'énoncé, la courbe est universelle :

$$\boxed{\epsilon(x)=3x^2-2x^3}$$

| $x$ | $0$ | $1/2$ | $1$ | $3/2$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $\epsilon(x)$ | $0$ | $1/2$ | $1$ | $0$ | $-4$ |

```text
 ε
 1 │              ╭───●───╮
   │        ╭─────╯       ╰──╮
 0 ●────────╯─────────────────●─────────→ x
   │                           ╲
   │                             ╲
   │                               ╲
−4 │                                 ●
   0                  1       3/2    2
```

Pour construire le tracé, partir horizontalement de l'origine, changer de concavité en $x=1/2$, passer par le sommet à tangente horizontale en $x=1$, puis descendre jusqu'à la valeur $-4$.

### Q5
> [!INDICATION]
> Un état qui résiste aux petites perturbations est-il nécessairement le meilleur de tous les états accessibles ? Comparer trois énergies : au départ, au sommet et à la borne du domaine.

#### Solution

À partir de zéro, une petite bulle coûte de l'énergie : le terme de surface en $r^2$ domine le gain en $r^3$. L'état liquide sans bulle est donc **localement stable**. Mais la courbe redescend en dessous de son niveau initial dès $r>3r_c/2$ : le liquide sans bulle n'est pas le minimum global.

Pour atteindre la région de croissance spontanée, il faut franchir la barrière

$$\boxed{E_p(r_c)-E_p(0)=E_a}$$

Un système posé exactement au sommet sans vitesse y serait en équilibre instable. Une fois du côté $r>r_c$, il abaisse son énergie en formant une **bulle développée**. L'état le plus favorable sur l'intervalle fermé par la borne prescrite est $r=r_b=2r_c$. Si l'on s'en tient au domaine ouvert $r<r_b$, il s'agit d'une évolution *vers* cette borne : le polynôme ne prédit pas de rayon final d'équilibre à l'intérieur du domaine.

La valeur de Q4, petite à l'échelle d'un travail macroscopique, est considérable à l'échelle d'une fluctuation thermique. À titre de comparaison, à température ambiante, $k_BT$ est de l'ordre de $4\times10^{-21}\,\mathrm J$, soit plusieurs centaines de milliers de fois moins que $E_a$. À la pression étudiée, l'agitation thermique seule ne rend donc pas vraisemblable la nucléation homogène. Cela n'exclut pas l'activation par une perturbation, notamment en présence d'un germe de cavitation.

### I.B. — Conductance hydraulique

### Q6
> [!INDICATION]
> Utiliser l'équation de conservation locale de la masse avec le champ de vitesse donné, sans supposer d'emblée le profil parabolique.

#### Solution

La masse volumique est constante, d'où $\operatorname{div}\vec v=0$. Les composantes radiale et orthoradiale sont nulles. Dans la formule de la divergence fournie en fin d'énoncé, seul subsiste le terme axial :

$$\frac{\partial v}{\partial x}=0$$

L'indépendance par rapport à $\theta$ étant donnée, **la vitesse ne dépend que du rayon**. Une particule avance en ligne droite, à rayon constant.

### Q7
> [!INDICATION]
> Pour choisir le signe, imaginer une couche intérieure qui avance plus vite que sa voisine extérieure. Dans quel sens cette voisine exerce-t-elle un effort ?

> [!INDICATION]
> Distinguer l'aire sur laquelle s'exerce la pression axiale de celle sur laquelle s'exerce le cisaillement. Suivre les particules pour justifier le bilan de quantité de mouvement.

#### Solution

Si la vitesse décroît vers la paroi, la couche extérieure, plus lente, freine la couche intérieure. La traction axiale et $v'(r)$ sont alors toutes deux négatives. C'est donc le signe **$\epsilon=+1$** qui décrit le transfert visqueux de quantité de mouvement.

Sur le cylindre matériel de rayon $r$, la force visqueuse résultante est celle de la surface latérale ; les actions visqueuses des deux faces opposées se compensent. Ainsi

$$\vec F_\eta=2\pi r\,\mathrm dx\,\eta_e v'(r)\hat u_x$$

Le système est fermé : ce sont les mêmes masses que l'on suit. Chacune avance à un rayon où sa vitesse ne change ni avec le temps ni avec $x$. Même si les sections matérielles se déforment, la quantité de mouvement totale ne change pas. À l'instant considéré, le bilan axial s'écrit donc

$$[p(x)-p(x+\mathrm dx)]\pi r^2+2\pi r\,\mathrm dx\,\eta_e v'(r)=0$$

Après division et passage à la limite :

$$p'(x)=\frac{2\eta_e}{r}v'(r)$$

À rayon fixé, le membre de droite est le même à toute abscisse. La pente de la pression est donc constante et se calcule sur toute la longueur $2R$. Finalement,

$$\boxed{p(x)=p_1+\frac{p_2-p_1}{2R}(x+R)}$$

> [!PIEGE]
> La stationnarité seule n'implique pas une accélération nulle : une particule dans un écoulement stationnaire peut rencontrer des vitesses différentes le long de sa trajectoire. Ici, Q6 et l'absence de vitesse radiale excluent précisément cet effet.

### Q8
> [!INDICATION]
> Intégrer d'abord l'équation du cisaillement en $r$. Pour fixer la constante, chercher l'endroit où la vitesse du fluide est imposée par le solide.

> [!INDICATION]
> Pour le débit, additionner les débits traversant des couronnes concentriques.

#### Solution

La pente $p'(x)=(p_2-p_1)/(2R)$ est négative. Par Q7, la dérivée radiale de la vitesse vaut

$$v'(r)=\frac{p_2-p_1}{4R\eta_e}r$$

La condition d'adhérence $v(a)=0$ fixe la constante après intégration :

$$\boxed{v(r)=\frac{p_1-p_2}{8\eta_e R}(a^2-r^2)}$$

La vitesse est positive au centre et décroît jusqu'à la paroi, en accord avec le choix du signe de la viscosité. Pour le débit, chaque couronne apporte $v(r)\,2\pi r\,\mathrm dr$, soit

$$\begin{aligned}
D_V&=\frac{\pi(p_1-p_2)}{4\eta_e R}\int_0^a(a^2-r^2)r\,\mathrm dr\\
&=\frac{\pi a^4}{16\eta_e R}(p_1-p_2).
\end{aligned}$$

On divise par la différence de pression motrice :

$$\boxed{G_H=\frac{\pi a^4}{16\eta_e R}}$$

> [!METHODE]
> Dans la loi de Poiseuille, la conductance est proportionnelle à la quatrième puissance du rayon et inversement proportionnelle à la longueur **totale**. Ici cette longueur n'est pas $R$.

### Q9
> [!INDICATION]
> La vitesse moyenne est une moyenne sur l'aire, non sur le rayon. Pour l'effort total, utiliser ensuite le gradient de vitesse au contact de la paroi.

#### Solution

Diviser le débit de Q8 par $\pi a^2$ donne

$$\boxed{\bar v=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

On peut alors réécrire le profil sous la forme $v(r)=2\bar v(1-r^2/a^2)$. La vitesse maximale est ainsi le double de la vitesse moyenne. À la paroi, $v'(a)=-4\bar v/a$. Le cisaillement qui agit sur toute la tranche vaut ce gradient multiplié par la viscosité, puis par la surface latérale :

$$\boxed{\mathrm d\vec F=-8\pi\eta_e\bar v\,\mathrm dx\,\hat u_x}$$

Le signe indique une force opposée au débit. C'est **cette force intégrée**, et non un profil de vitesse uniforme jusque sur la paroi, qui sera reprise dans la modélisation du cavitron.

### Q10
> [!INDICATION]
> Convertir le rayon en mètres avant de l'élever au carré. Préciser la longueur caractéristique choisie pour le Reynolds de conduite.

#### Solution

Le rayon $0{,}02\,\mathrm{mm}$ vaut $2\times10^{-5}\,\mathrm m$. Dans l'expression de $\bar v$, le numérateur vaut alors $4\times10^{-5}$ en unités SI et le dénominateur $6{,}4\times10^{-3}$. D'où

$$\boxed{\bar v\simeq6{,}3\times10^{-3}\,\mathrm{m\,s^{-1}}}$$

En conduite circulaire, on utilise habituellement le diamètre $2a$ :

$$\boxed{\mathrm{Re}=\frac{\rho_e(2a)\bar v}{\eta_e}\simeq0{,}25}$$

On est très loin des Reynolds de transition en conduite, de l'ordre de quelques milliers. Le modèle **laminaire** est cohérent ; la très petite dimension transversale explique la faiblesse de ce Reynolds même avec une chute de pression de $10^5\,\mathrm{Pa}$.

### I.C. — Le cavitron

### Q11
> [!INDICATION]
> Pour comparer deux particules symétriques, changer le signe de leur abscisse sans changer le sens de l'écoulement dans la branche.

#### Solution

Une accélération centrifuge a l'unité de $\omega^2 x$, et une accélération de Coriolis celle de $\omega v$ : dans les deux cas, des $\mathrm{m\,s^{-2}}$. Après multiplication par $\rho_e$, on obtient des $\mathrm{kg\,m^{-2}\,s^{-2}}$, autrement dit des **newtons par mètre cube**. Il faudrait multiplier par $\mathrm d\tau$ pour obtenir la force sur une particule de volume $\mathrm d\tau$.

Dans le plan horizontal, pour $\vec\omega=\omega\hat u_z$, on a $\hat u_z\wedge\hat u_x=\hat u_y$. Avec une vitesse relative positive selon $x$, le schéma en vue de dessus est donc le suivant :

```text
                      +y ↑
             x = −X        O        x = +X
       f_i,1  ←  ●                      ●  →  f_i,1       x →
                 ↓                      ↓
               f_i,2                  f_i,2
```

La force centrifuge change de sens, car elle est dirigée vers l'extérieur. La force de Coriolis, elle, est la même aux deux points si les vitesses relatives sont les mêmes. Dans une voiture en virage, le déport ressenti vers l'extérieur s'interprète par la force centrifuge dans le référentiel de la voiture.

### Q12
> [!INDICATION]
> Faire le bilan de Q9 dans le référentiel solidaire de la branche, avec les forces d'inertie. Ne garder que la projection sur l'axe du canal.

> [!INDICATION]
> Dans la moitié droite, à quelle extrémité la constante d'intégration est-elle directement connue ?

#### Solution

Notons $S=\pi a^2$. La tranche reçoit la force de pression $-Sp'(x)\,\mathrm dx\,\hat u_x$, la force de paroi de Q9 et les forces d'inertie. La force de Coriolis n'a pas de composante axiale ; la force centrifuge en a une qui vaut $\rho_e\omega^2xS\,\mathrm dx$. L'accélération axiale relative est nulle dans le modèle stationnaire à vitesse uniforme. Il reste

$$\frac{\mathrm dp}{\mathrm dx}=\rho_e\omega^2x-\frac{8\eta_e\bar v}{a^2}$$

L'intégrale du terme centrifuge entre $R$ et $x$ est proportionnelle à $x^2-R^2$, tandis que le terme visqueux est constant sous l'intégrale. Avec $p(R)=p_2$, il vient

$$\boxed{p(x)=p_2-\frac{\rho_e\omega^2}{2}(R^2-x^2)-\frac{8\eta_e\bar v}{a^2}(x-R)}$$

Comme contrôle, à débit nul, la pression est plus faible près de l'axe de rotation que près de l'extrémité.

### Q13
> [!INDICATION]
> Écrire $p(0)$ une fois depuis chaque extrémité. Repérer le terme qui garde le même signe et celui qui change de signe.

#### Solution

Les deux expressions de l'énoncé et de Q12 donnent, par continuité,

$$\begin{aligned}
p(0)&=p_2-\frac{\rho_e\omega^2R^2}{2}+\frac{8\eta_e\bar v R}{a^2},\\
p(0)&=p_1-\frac{\rho_e\omega^2R^2}{2}-\frac{8\eta_e\bar v R}{a^2}.
\end{aligned}$$

En additionnant les équations, on élimine le terme visqueux. En les soustrayant, on élimine le terme centrifuge. D'où

$$\boxed{p(0)=\frac{p_1+p_2}{2}-\frac{\rho_e\omega^2R^2}{2}}$$

$$\boxed{\bar v=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

Le paramètre $a$ reste bien nécessaire à l'expression de la vitesse, même s'il manque dans la liste de la question. Puisque le débit est $\pi a^2\bar v$, la conductance est inchangée :

$$\boxed{G_H=\frac{\pi a^4}{16\eta_e R}}$$

> [!METHODE]
> La contribution centrifuge au gradient de pression est impaire en $x$. Son intégrale de $-R$ à $R$ est nulle, mais son intégrale d'une extrémité au centre ne l'est pas. On peut ainsi mettre le liquide en tension sans créer de résistance hydraulique supplémentaire.

### Q14
> [!INDICATION]
> Dans les réservoirs, l'eau est presque immobile relativement à la branche. Partir de chaque surface libre, non du milieu de la branche.

#### Solution

En l'absence d'écoulement appréciable dans le réservoir, le bilan axial ne retient que pression et force centrifuge. Entre une abscisse $x_i$ à pression $p_0$ et une abscisse $x$ de la même masse d'eau,

$$p(x)-p_0=\frac{\rho_e\omega^2}{2}(x^2-x_i^2)$$

À gauche, il faut intégrer de $-L+d$ à $-R$ ; à droite, de $L$ à $R$. Ainsi

$$\boxed{p_1=p_0+\frac{\rho_e\omega^2}{2}\big[R^2-(L-d)^2\big]}$$

$$\boxed{p_2=p_0+\frac{\rho_e\omega^2}{2}(R^2-L^2)}$$

La soustraction élimine à la fois $p_0$ et $R$. Le résultat exact est $\rho_e\omega^2(Ld-d^2/2)$. Le second terme est plus petit que le premier d'un facteur $d/(2L)$ ; par conséquent

$$\boxed{p_1-p_2\simeq\rho_e\omega^2Ld>0}$$

Le signe est cohérent : à gauche, la surface libre est plus proche de l'axe et la remontée de pression jusqu'à l'extrémité est plus importante.

### Q15
> [!INDICATION]
> Sur la figure 3, partir de la perte **relative** demandée, puis revenir sur l'axe des abscisses. Identifier précisément la pression portée par cet axe.

#### Solution

Il faut couper la courbe par l'horizontale $\delta G=0{,}50$ et relever l'abscisse négative $\Delta p_{50}$. Cette abscisse est définie par le sujet comme $-\rho_e\omega^2L^2$. Ce n'est ni la pression centrale ni la différence de pression motrice $p_1-p_2$. On a

$$\boxed{\omega_{50}=\sqrt{\frac{|\Delta p_{50}|}{\rho_e L^2}}}$$

En reportant cette vitesse angulaire dans Q14, au premier ordre en $d/L$ :

$$\boxed{p_1-p_2\simeq|\Delta p_{50}|\frac dL}$$

Les conversions numériques peuvent être effectuées avant même de disposer du graphe. Si $s$ est la valeur absolue de la lecture en mégapascals, $|\Delta p_{50}|=10^6s\,\mathrm{Pa}$ et $d/L=1/30$. On en déduit

$$\omega_{50}\simeq1{,}1\times10^2\sqrt{s}\,\mathrm{rad\,s^{-1}}$$

$$p_1-p_2\simeq3{,}3\times10^4 s\,\mathrm{Pa}$$

La figure extraite a gardé ses graduations, mais pas l'intersection : on ne peut pas fixer $s$. Le mécanisme physique de la baisse est en revanche identifiable. Des bulles interrompent des colonnes d'eau et rendent certains canaux peu ou pas conducteurs. À différence de pression motrice identique, le débit de la branche est plus faible que celui du réseau entièrement liquide.

## Partie II — Chute d'arbres

Deux modèles se succèdent. Sur l'arbre mort, le poids joue un rôle décisif et les racines n'en jouent aucun. Sur l'arbre vivant, on néglige au contraire le poids devant le moment du vent et celui des racines.

### II.A. — Chute d'un arbre mort

### Q16
> [!INDICATION]
> Isoler le bûcheron. La corde le tire à la fois vers l'arbre et vers le haut : quelle conséquence cela a-t-il sur l'effort normal disponible pour l'adhérence ?

#### Solution

Orientons $\hat u_x$ de $O$ vers $B$ et $\hat u_z$ vers le haut. Sur le bûcheron agissent son poids, le sol et la traction dirigée de $B$ vers $C$. Les deux équations d'équilibre sont

$$\begin{aligned}
T_2-F\cos\alpha&=0,\\
N_2+F\sin\alpha-mg&=0.
\end{aligned}$$

Ainsi $T_2=F\cos\alpha$ et $N_2=mg-F\sin\alpha$. Le frottement nécessaire augmente avec $F$, tandis que le frottement maximal disponible diminue parce que la corde soulage le contact. À la limite, $T_2=fN_2$, soit

$$\boxed{F_{\max}=\frac{fmg}{\cos\alpha+f\sin\alpha}}$$

> [!PIEGE]
> Avant le seuil, la loi de Coulomb est une inégalité. Poser d'emblée $T_2=fmg$ ferait deux erreurs : supposer le seuil atteint et confondre la réaction normale avec le poids.

### Q17
> [!INDICATION]
> Passer au système « arbre ». Comparer les frottements nécessaires aux deux contacts, puis comparer séparément les réactions normales disponibles.

#### Solution

Sur l'arbre, le câble exerce $F\cos\alpha\,\hat u_x-F\sin\alpha\,\hat u_z$. L'équilibre des forces impose donc

$$\boxed{T_1=-F\cos\alpha}$$

$$\boxed{N_1=Mg+F\sin\alpha}$$

Le câble exerce la même traction aux deux extrémités, mais sa composante verticale **charge** le contact de l'arbre et **décharge** celui du bûcheron. De plus, l'arbre est plus lourd. Ainsi $|T_1|=|T_2|$ tandis que $N_1>N_2$. Tant que le bûcheron tient, même à sa limite de glissement, $|T_1|\leq fN_2<fN_1$. Le pivotement envisagé n'est donc pas précédé d'un glissement de la base.

### Q18
> [!INDICATION]
> Pour le moment du poids, chercher la distance du pivot à la verticale passant par le centre de masse, et non la distance du pivot au centre de masse.

#### Solution

Le centre de masse du tronc homogène est au centre de sa section, soit à $x_G=-a$ par rapport à l'arête $O$ du côté du bûcheron. Le moment selon $\hat u_y$ d'une force dans le plan $xz$ est $zF_x-xF_z$. Pour le poids, il reste $Mg\,x_G$. D'où

$$\boxed{\Gamma_g=-Mga}$$

Le signe négatif traduit le fait que le poids s'oppose au début du basculement. La hauteur $H/2$ du centre de masse n'est pas le bras de levier d'une force verticale.

### Q19
> [!INDICATION]
> Parmi les forces extérieures sur l'arbre, laquelle peut-on éliminer en prenant le moment autour de l'arête de basculement ?

#### Solution

La réaction de contact est appliquée en $O$ au seuil : elle n'exerce aucun moment selon l'axe passant par $O$. Le moment résultant est donc $\Gamma_B-Mga$. Le seuil demandé est

$$\boxed{\Gamma_{B,\min}=Mga}$$

À l'égalité, le câble compense juste le moment du poids. Pour communiquer une accélération angulaire positive en partant exactement du repos, le moment moteur doit devenir supérieur à cette valeur.

### Q20
> [!INDICATION]
> L'angle agit sur deux facteurs du moment : la hauteur du point d'attache et la composante utile de la tension. Les exprimer à longueur de câble fixée.

#### Solution

Le triangle $BOC$ est rectangle en $O$. La hauteur de $C$ vaut $\ell\sin\alpha$ et la ligne d'action de la composante verticale de la force passe par $O$. Le moment du câble est donc

$$\Gamma_B=F\ell\sin\alpha\cos\alpha$$

Pour un câble presque horizontal, le point d'attache est trop bas ; pour un câble presque vertical, la composante horizontale devient trop faible. Plus précisément, le produit trigonométrique vaut $\sin(2\alpha)/2$. À force et longueur fixées, il est maximal pour **$\alpha_m=\pi/4$** sur $[0,\pi/2]$. Si la hauteur de l'arbre restreint l'intervalle des angles, l'optimum est celui du même produit sous la contrainte $\ell\sin\alpha\leq H$.

### Q21
> [!INDICATION]
> Cette fois, changer l'angle change aussi la tension. Introduire la limite de Q16 avant de dériver.

> [!INDICATION]
> Pour optimiser le quotient, minimiser son dénominateur positif. Vérifier que le point stationnaire donne bien l'optimum global.

#### Solution

À la limite de glissement du bûcheron, Q16 et Q20 donnent

$$\Gamma_B=\frac{fmg\ell\sin\alpha\cos\alpha}{\cos\alpha+f\sin\alpha}$$

En divisant numérateur et dénominateur par $f\sin\alpha\cos\alpha$, il vient $\Gamma_B=mg\ell/\varphi(\alpha)$, avec

$$\varphi(\alpha)=\frac{1}{f\sin\alpha}+\frac{1}{\cos\alpha}$$

Pour $0<\alpha<\pi/2$, la dérivée est

$$\varphi'(\alpha)=-\frac{\cos\alpha}{f\sin^2\alpha}+\frac{\sin\alpha}{\cos^2\alpha}$$

En multipliant par le dénominateur commun positif, on trouve le signe de $f\sin^3\alpha-\cos^3\alpha$. Ce signe change de négatif à positif au seul point où $\tan^3\alpha=1/f$. C'est donc le minimum global de $\varphi$ et le maximum du moment :

$$\boxed{\alpha_m=\arctan(f^{-1/3})}$$

Le cas $f=1$ donne $\pi/4$. La coïncidence avec Q20 est particulière : en général, l'angle optimal à tension imposée n'est pas l'angle optimal à la limite d'adhérence.

### Q22
> [!INDICATION]
> Utiliser l'angle qui optimise le moment lorsque le bûcheron est à la limite du glissement. Comparer ensuite le moment disponible au seuil de Q19.

#### Solution

Pour $\alpha=\pi/4$ et $f=1$, la formule de la traction limite se réduit à $F_{\max}=mg/\sqrt{2}$. Avec $mg=10^3\,\mathrm N$,

$$\boxed{F_{\max}\simeq7{,}1\times10^2\,\mathrm N}$$

À cet angle, $\sin\alpha\cos\alpha=1/2$. Le moment produit est $mg\ell/(2\sqrt{2})$. La plus petite longueur permettant d'atteindre le seuil vérifie

$$\frac{mg\ell_{\min}}{2\sqrt{2}}=Mga$$

D'où

$$\boxed{\ell_{\min}=\frac{2\sqrt{2}Ma}{m}\simeq14\,\mathrm m}$$

Le triangle est rectangle isocèle : ses deux côtés $OC$ et $OB$ valent $10\,\mathrm m$. L'attache est à mi-hauteur, donc compatible avec l'angle optimal. La traction représente une fraction importante du poids du bûcheron ; surtout, sa distance au pivot est inférieure à la hauteur de l'arbre qui tombe vers lui.

### Q23
> [!INDICATION]
> Le centre de masse n'est pas sur le bord passant par le pivot. Le placer à partir de deux segments solidaires du tronc, l'un parallèle à ce bord et l'autre perpendiculaire.

> [!INDICATION]
> À vitesse initiale nulle, de quel côté du maximum d'énergie le poids entraîne-t-il la chute plutôt que le retour ?

#### Solution

Le point $D$, projeté de $G$ sur la droite $(OC)$, reste à distance $H/2$ de $O$. Le vecteur $\overrightarrow{DG}$, de longueur $a$, est dirigé vers l'intérieur du tronc.

```text
          z ↑             ↗ bord du tronc, direction OC
            │            /
            │     G ●   /
            │        ╲ /         DG perpendiculaire à OC
            │         ● D
            │       /
            │  θ  /
            O──────────────────→ x
```

La projection verticale de $\overrightarrow{OD}$ est $(H/2)\cos\theta$. Celle de $\overrightarrow{DG}$ est **positive** et vaut $a\sin\theta$ : au début du mouvement, il faut effectivement soulever le centre de masse. Avec le sol comme niveau de référence,

$$\boxed{E_p(\theta)=Mg\left(\frac H2\cos\theta+a\sin\theta\right)}$$

L'énergie est maximale lorsque sa dérivée s'annule, donc lorsque $(H/2)\sin\theta_s=a\cos\theta_s$. Le seuil est

$$\boxed{\theta_s=\arctan(2a/H)\simeq2{,}9^\circ}$$

Géométriquement, la verticale du poids passe alors par le pivot. Avant ce seuil, le poids ramène l'arbre en arrière ; juste après, il a un moment moteur. Comme la manœuvre est quasi statique, on ne peut pas compter sur une vitesse acquise pour franchir le sommet : il faut le dépasser, ne serait-ce qu'infiniment peu dans le modèle.

### II.B. — Chute d'un arbre vivant sous l'effet du vent

### Q24
> [!INDICATION]
> Choisir une vitesse caractéristique d'une forte rafale et comparer l'inertie de l'air à sa viscosité à l'échelle de la largeur de l'obstacle.

#### Solution

Un vent de l'ordre de $10^2\,\mathrm{km\,h^{-1}}$ est violent ; prenons $U\sim30\,\mathrm{m\,s^{-1}}$. Pour une largeur $2a=1\,\mathrm m$, le Reynolds est

$$\mathrm{Re}=\frac{\rho_a U(2a)}{\eta_a}\sim1{,}5\times10^6$$

Il s'agit d'un grand Reynolds, tout à fait différent de celui de la sève en Q10. On modélise alors la traînée par une pression d'ordre $\rho_aU^2$ multipliée par l'aire que l'obstacle présente au vent. Pour une tranche verticale, celle-ci vaut $2a\,\mathrm dz$. Le vent poussant vers $+\hat u_x$, on obtient

$$\boxed{\mathrm d\vec F_v=2aC_x\rho_a U^2\,\mathrm dz\,\hat u_x}$$

Le coefficient aérodynamique utilisé ici inclut le facteur $1/2$ que l'on écrit souvent explicitement dans la définition de la pression dynamique.

### Q25
> [!INDICATION]
> Deux tranches soumises à la même force élémentaire n'ont pas forcément le même moment. Quelle coordonnée mesure leur bras de levier ?

#### Solution

La force est horizontale. Sa ligne d'action passe à la hauteur $z$ au-dessus du pivot, donc son moment élémentaire selon $+\hat u_y$ vaut $z\,\mathrm dF_v$. Avec $C=C_x$,

$$\Gamma_v=2aC\rho_aU^2\int_0^H z\,\mathrm dz$$

D'où

$$\boxed{\Gamma_v=aC\rho_a H^2U^2}$$

On peut contrôler le facteur numérique en remplaçant la répartition uniforme par sa résultante, de norme $2aHC\rho_a U^2$, appliquée à mi-hauteur.

### Q26
> [!INDICATION]
> Suivre un même élément de tronc pendant l'inclinaison. Examiner séparément son aire vue du vent et la hauteur de son point d'application.

#### Solution

Repérons une tranche par sa distance $s$ au pivot mesurée sur le tronc. Sa longueur $\mathrm ds$ ne change pas lorsque l'arbre penche ; c'est sa projection verticale qui devient $\cos\theta\,\mathrm ds$. En décrivant toujours l'action du vent par une force horizontale sur l'aire frontale, cette force élémentaire est multipliée par $\cos\theta$.

La ligne d'action est désormais à la cote $s\cos\theta$, au lieu de $s$. Le moment acquiert donc un **second** facteur de projection. Avec un coefficient aérodynamique inchangé et en négligeant les faces d'extrémité, le modèle proposé est

$$\boxed{\Gamma_v(\theta)=aC\rho_a H^2 U^2\cos^2\theta}$$

Ainsi **$n=2$**. La suite traite ce moment comme constant sur les petits angles considérés.

### Q27
> [!INDICATION]
> Pour fixer le terme constant du polynôme, faire tendre l'angle vers zéro du côté où la formule est valable. Ne pas utiliser sa valeur au point isolé $\theta=0$.

> [!INDICATION]
> Identifier sur une courbe de moment les trois lectures utiles : limite à droite, sommet de la parabole et retour à l'axe horizontal.

#### Solution

Avec $u=\theta/\theta_c$, la limite à droite du modèle vaut $\beta\Gamma_0$. La mesure idéalisée impose $\Gamma_r(0^+)=\Gamma_0$ : on a **$\beta=1$**. Le polynôme se factorise alors :

$$1+4u-5u^2=(1-u)(1+5u)$$

Son seul zéro positif est $u=1$. Pour étalonner l'échelle des angles, il faut donc lire **$\theta_c$ à l'endroit où le moment remonte à zéro** après être devenu négatif. La condition $\Gamma_r(\theta_c)=0$ ne permet pas à elle seule de donner une valeur en degrés.

La dérivée du facteur par rapport à $u$ vaut $4-10u$. Ce facteur est maximal en $u=2/5$. Comme il est multiplié par une constante négative, c'est un *minimum* du moment algébrique :

$$\boxed{\frac{\theta_m}{\theta_c}=\frac25}$$

$$\boxed{\frac{\Gamma_m}{\Gamma_0}=\frac95}$$

Sur la figure complète, on relèverait les coordonnées du point le plus bas et on vérifierait, compte tenu de la taille des carrés d'incertitude, que son abscisse vaut environ $40\,\%$ de l'angle critique et que son ordonnée est environ $1{,}8$ fois la limite $\Gamma_0$. Les graduations seules, sans les carrés de mesure, ne permettent ni d'attribuer une valeur à $\theta_c$ ni de conclure à un accord expérimental chiffré.

### Q28
> [!INDICATION]
> Représenter la résistance par une quantité positive, en unités de $|\Gamma_0|$. Le vent est alors représenté par une horizontale. Étudier séparément le saut à l'origine.

> [!INDICATION]
> Pour une intersection, déplacer légèrement l'arbre vers la droite : le moment résultant le ramène-t-il vers l'intersection ? Examiner ensuite ce que change une arrivée avec de la vitesse.

#### Solution

Pour $0<u\leq1$, la résistance normalisée est

$$q(u)=-\frac{\Gamma_r}{|\Gamma_0|}=1+4u-5u^2$$

Le moment total vaut $|\Gamma_0|[p-q(u)]$. Si l'horizontale du vent est **au-dessus** de la courbe $q$, l'accélération angulaire est positive. Si elle est en dessous, elle est négative. La courbe part de la limite $1$, monte jusqu'à $9/5$ en $u=2/5$, puis redescend jusqu'à zéro en $u=1$.

**Au voisinage de la verticale.** Pour $p<1$, un déplacement positif même très petit rencontre déjà une résistance supérieure au vent. Pour $p=1$, la résistance l'emporte encore juste à droite, car $q$ y est croissante. Dans la lecture physique du saut comme une branche très raide ramenée en $\theta=0$, le moment résistant peut équilibrer le vent sur ce saut. **La verticale est alors un équilibre stable, du côté étudié, pour $0\leq p\leq1$.** Pour $p>1$, le vent dépasse la résistance initiale et l'arbre démarre.

Il y a une précision de modélisation : l'énoncé assigne $\Gamma_r(0)=0$ au point isolé. Si l'on exige littéralement l'égalité des moments à ce point, sans admettre de réaction intermédiaire sur le saut, le moment total y vaut $\Gamma_v$ ; seul le cas sans vent est alors un équilibre exact en zéro. Le seuil $p=1$ décrit la possibilité physique de rester vertical sans s'engager sur la branche $\theta>0$.

**Aux angles strictement positifs avant déracinement.** Une intersection sur la branche montante de $q$ est stable : un petit déplacement vers la droite augmente la résistance, et un petit déplacement vers la gauche la diminue. Les signes sont inverses sur la branche descendante. La lecture graphique donne :

| Vent | Intersections pour $0<u<1$ | Stabilité |
|---|---|---|
| $0<p\leq1$ | Une sur la branche descendante | Instable |
| $1<p<9/5$ | Deux, de part et d'autre du maximum | Stable à gauche, instable à droite |
| $p=9/5$ | Tangence au maximum | Non stable : une perturbation vers la droite est amplifiée |
| $p>9/5$ | Aucune | Le moment total reste moteur |

Pour $p=0$, il n'y a pas d'intersection intérieure ; à partir de $u=1$ l'arbre est déjà déraciné et, sans vent, les deux moments sont nuls.

Enfin, lors d'un départ de la verticale avec $p>1$, l'arbre prend de la vitesse. Au passage par l'équilibre stable, c'est **l'accélération** qui s'annule, pas nécessairement la vitesse. L'arbre peut dépasser cet équilibre, puis même l'équilibre instable si le freinage est insuffisant. La seule étude statique ne tranche pas.

### Q29
> [!INDICATION]
> Utiliser le théorème de l'énergie cinétique pour une rotation. Quelle aire sous une courbe de moment mesure l'énergie gagnée depuis le départ ?

> [!INDICATION]
> Un angle final autorisé ne suffit pas : tous les angles intermédiaires doivent être accessibles. Examiner aussi le cas où la vitesse s'annule sur une racine double.

#### Solution

Sur la branche inclinée, l'équation dynamique est $J\ddot\theta=|\Gamma_0|(p-1-4u+5u^2)$. Le travail entre $0$ et $\theta$ se calcule en intégrant le moment par rapport à **l'angle en radians**. La valeur du moment en un unique point n'affecte pas cette intégrale. Puisque la vitesse initiale est nulle,

$$\frac12J\dot\theta^2=|\Gamma_0|\int_0^\theta\left(p-1-4\frac{t}{\theta_c}+5\frac{t^2}{\theta_c^2}\right)\mathrm dt$$

Après intégration et mise en facteur de $\theta$, on obtient bien $\tfrac12J\dot\theta^2=|\Gamma_0|\theta P(u)$, avec

$$\boxed{P(u)=p-1-2u+\frac53u^2}$$

Pour que l'arbre puisse aller de l'état initial à l'état déraciné, il faut que son énergie cinétique ne devienne négative nulle part sur le trajet. Écrivons le trinôme sous la forme

$$P(u)=\frac53\left(u-\frac35\right)^2+p-\frac85$$

Son minimum appartient à l'intervalle à traverser. Trois cas en résultent :

- Si $p<8/5$, une région autour de $u=3/5$ est interdite. Le vent ne peut pas déraciner l'arbre depuis le repos.
- Si $p>8/5$, le moment initial sur la branche est moteur et $P$ reste strictement positif. Une fois parti, l'arbre ne rencontre aucun point d'arrêt avant $\theta_c$.
- Si $p=8/5$, l'énergie cinétique a un zéro double à $u_*=3/5$. Au voisinage de cet angle non nul, $\dot\theta$ est proportionnelle à $|u-u_*|$. Le temps d'approche comporte donc une intégrale de la forme $\int \mathrm du/|u-u_*|$, divergente : l'arbre ne franchit pas l'obstacle en temps fini.

Le **seuil critique** est ainsi $\boxed{p_c=8/5}$, à dépasser strictement pour un déracinement en temps fini dans ce modèle idéal. Il est inférieur à $9/5$ : de l'énergie cinétique emmagasinée peut servir à traverser une zone où le vent exerce un moment inférieur à la résistance.

Par Q25, $p=aC\rho_a H^2U^2/|\Gamma_0|$. La vitesse critique associée est donc

$$\boxed{U_c=\sqrt{\frac{8|\Gamma_0|}{5aC\rho_a H^2}}}$$

Les données donnent $aC\rho_a H^2=1{,}0\times10^2\,\mathrm{kg}$. Comme l'axe de la figure 5 est gradué en milliers de newtons-mètres, la formule pratique est

$$U_c=4{,}0\sqrt{\frac{|\Gamma_0|}{10^3\,\mathrm{N\,m}}}\;\mathrm{m\,s^{-1}}$$

Il faudrait prendre la valeur absolue de l'ordonnée **juste à droite de zéro**, et non celle du minimum de la courbe. Cette lecture manque dans le texte extrait.

### Q30
> [!INDICATION]
> Factoriser le trinôme pour la valeur de $p$ imposée. Parmi les domaines où l'énergie cinétique est positive ou nulle, retenir celui qu'on peut atteindre continûment depuis le repos initial.

#### Solution

En reportant $p=4/3$ dans le trinôme :

$$P(u)=\frac13(1-u)(1-5u)$$

Juste à droite de zéro, $P>0$ et le mouvement démarre. L'énergie cinétique s'annule ensuite en $u=1/5$. Elle serait négative sur $]1/5,1[$ : la seconde racine, $u=1$, ne peut donc pas être atteinte depuis l'état initial. Le premier zéro est un point de rebroussement ; au retour, l'énergie cinétique redevient nulle à l'origine à cause du facteur $\theta$ de Q29. Ainsi

$$\boxed{0\leq\theta\leq\theta_c/5}$$

Dans le modèle, le travail sur un aller-retour est nul puisque le moment est fonction du seul angle : les oscillations se répètent. Un sol réel et des racines déformées dissipent au contraire de l'énergie, par frottement et déformations irréversibles. Les oscillations s'amortissent. Si l'on ajoute l'amortissement sans changer la courbe d'équilibre, l'angle final est la petite solution de $q(u)=4/3$, sur la branche stable :

$$\theta_\infty=\frac{2-\sqrt{7/3}}{5}\,\theta_c$$

> [!METHODE]
> Le point d'arrêt d'une oscillation se trouve en annulant l'énergie cinétique. La position de repos après amortissement se trouve en annulant le moment total et en vérifiant la stabilité. Les deux angles ne coïncident généralement pas.

## Bilan

- **Énergie d'une bulle :** le coût de surface varie comme $r^2$, le gain de volume comme $r^3$. L'existence d'un état plus favorable ne supprime pas la barrière de nucléation.
- **Écoulement en conduite :** préciser la surface du bilan de forces, la condition à la paroi et la longueur totale du canal. Dans le cavitron, la rotation abaisse la pression au centre sans modifier le rapport débit–différence de pression d'un canal intact.
- **Basculement :** isoler successivement les deux solides pour l'adhérence ; prendre les moments au pivot pour éliminer la réaction inconnue. Le lâcher quasi statique est possible dès que le poids devient moteur.
- **Déracinement :** lire le signe du moment pour la stabilité locale, puis intégrer le moment pour tester l'accessibilité depuis le repos. Le minimum du trinôme de travail fixe le seuil dynamique, pas le maximum de la courbe de résistance.
