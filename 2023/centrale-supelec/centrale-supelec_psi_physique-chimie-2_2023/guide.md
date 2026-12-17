# Centrale-Supélec PSI — Physique-chimie 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ae1969ae6213862c3383a8e7daeb51632b01f5cb#diff-9704c6c7f3376c896f7eaf2b0eb4b854ed253d26c6b7fda26d3518b71880e832) |

## Présentation du sujet

**Quatre heures, 39 questions, calculatrice autorisée.** L'unité du sujet est la conversion d'une propriété locale du matériau en une mesure électrique. Comment passer de la conductivité d'une piste à une résistance entre deux bornes ? D'une contrainte à une tension ? D'une aimantation saturable à une information sur un champ extérieur constant ?

- **I, Q1–Q19.** Le transformateur miniaturisé demande de savoir lire un oscillogramme à deux calibres, appliquer les lois du transformateur idéal et relier le champ dans un tore à son impédance. La perméabilité complexe fournit deux descriptions d'une même perte : une résistance équivalente et une aire de cycle.
- **II, Q20–Q30.** Les relations piézoélectriques utiles sont données. La difficulté principale est celle d'un problème d'ondes : écrire la condition mécanique au bout libre, puis distinguer la phase de réflexion du déphasage de propagation.
- **III, Q31–Q39.** Le fluxgate combine théorème d'Ampère, induction et analyse de Fourier. Il faut dériver une loi $B(H)$ **par morceaux**, puis comprendre ce que change le décalage de $H(t)$ par un champ constant.

Un partage possible est de consacrer 1 h 40 à la première partie, 1 h 05 à la seconde, 1 h à la troisième, et 15 min aux lectures et contrôles. Q1, Q10–Q12, Q23–Q24 et Q38 peuvent se traiter même si une question expérimentale précédente résiste.

## Partie I — Le transformateur miniaturisé

On étudie d'abord le cuivre, puis un couplage capacitif entre pistes, enfin le noyau magnétique. **Rappel :** avec des amplitudes complexes de crête et une dépendance en $e^{j\omega t}$, dériver revient à multiplier par $j\omega$. Pour une impédance en convention récepteur, la puissance active s'obtient avec sa partie réelle et le carré du courant **efficace**.

**I.A – Les enroulements**

### Q1

> [!INDICATION]
> Partir de la loi d'Ohm locale. Identifier ce qu'il faut intégrer sur une section pour obtenir un courant et sur une longueur pour obtenir une tension.

#### Solution

Le courant est axial et uniforme, donc $J=I/S$. Le champ électrique de conduction est $E=J/\gamma$. Comme il est uniforme sur la longueur étudiée, la tension de la borne amont à la borne aval est $U=EL$. En prenant le rapport $U/I$,

$$\boxed{R=\frac{L}{\gamma S}}$$

Le sens des variations constitue un contrôle : allonger le chemin augmente la résistance, élargir le passage la diminue.

### Q2

> [!INDICATION]
> Sur la vue de dessus, suivre le chemin qui serait parcouru par une charge. Sur la vue de profil, chercher la dimension perpendiculaire au plan qui complète la section conductrice.

> [!INDICATION]
> Sur la figure 1, repérer les lignes médianes reliées par la cote de $25\,\mu\mathrm m$. Utiliser ce pas pour déduire les longueurs successives à partir des deux cotes de $100\,\mu\mathrm m$.

#### Solution

Les différents segments du chemin $AB$ sont **en série**. Avec la largeur $w=10\,\mu\mathrm m$ et l'épaisseur $e_{\mathrm{Cu}}=3\,\mu\mathrm m$, la section normale au courant vaut $30\,\mu\mathrm m^2$, soit $3{,}0\times10^{-11}\,\mathrm{m^2}$. La résistance linéique est

$$\frac{1}{\gamma_{\mathrm{Cu}}we_{\mathrm{Cu}}}\simeq565\,\Omega\,\mathrm{m^{-1}}.$$

On suit l'axe médian de la piste jusqu'à la borne intérieure $B$, en prolongeant les segments rectilignes jusqu'à leur intersection aux angles arrondis. Les longueurs successives sont 100, 100, 87,5, 75, 62,5, 50, 37,5 et 25 micromètres.

Leur somme vaut $537{,}5\,\mu\mathrm m$. Chaque tranche de $100\,\mu\mathrm m$ ajoute $0{,}0565\,\Omega$, d'où

$$\boxed{R_e=(0{,}0565\,\Omega)\frac{L_{AB}}{100\,\mu\mathrm m}\simeq0{,}30\,\Omega}$$

Deux conséquences distinctes sont la **puissance perdue par effet Joule**, qui chauffe le composant et abaisse son rendement, et la **perte de tension utile** quand le courant débité augmente.

> [!PIEGE]
> L'aire du carré de côté $100\,\mu\mathrm m$ est une emprise sur la carte. Ce n'est pas la section à introduire au dénominateur de la résistance.

### Q3

> [!INDICATION]
> Identifier l'entrée sur laquelle revient la sortie. Écrire la loi des nœuds à cette entrée, plutôt qu'une loi faisant intervenir le gain infini de l'amplificateur.

#### Solution

L'entrée non inverseuse est à la masse. La contre-réaction sur l'entrée inverseuse permet, **en régime linéaire**, d'imposer $v_-=v_+=0$. Les courants d'entrée de l'ALI idéal sont nuls. La loi des nœuds en complexes s'écrit donc

$$\frac{\underline U_e}{\underline Z}+\frac{\underline U_s}{R_{\mathrm{ref}}}=0.$$

Il vient

$$\boxed{\underline U_s=-\frac{R_{\mathrm{ref}}}{\underline Z}\,\underline U_e}$$

La résistance connue est au numérateur : à tension d'entrée donnée, une petite impédance inconnue fait demander une grande tension de sortie.

### Q4

> [!INDICATION]
> Il faut trois lectures indépendantes : un rapport de hauteurs, une période et un décalage horizontal signé. Les calibres verticaux ne sont pas les mêmes.

> [!INDICATION]
> Pour éviter une erreur de phase de $\pi$, calculer l'impédance complexe à partir du gain **avec** son signe moins, avant de séparer réel et imaginaire.

#### Solution

Prendre pour $a_e$ et $a_s$ les hauteurs du zéro à la crête, respectivement sur la courbe épaisse et la courbe fine de 3a. La période est $T=p\times200\,\mathrm{ns}$ si un motif complet occupe $p$ divisions. En prenant un maximum de chaque sinusoïde, la phase de sortie **moins** la phase d'entrée vaut

$$\delta=2\pi\frac{t_e-t_s}{T}\pmod{2\pi}.$$

En effet, une sinusoïde **en avance** atteint son maximum plus tôt. Comme la sortie est en volts par division et l'entrée en millivolts par division, on trouve ici la simplification

$$
|\underline Z|=(1000{,}0\,\Omega)\frac{2a_e\,\mathrm{mV}}{2a_s\,\mathrm V}
=\frac{a_e}{a_s}\,\Omega.
$$

À cause de l'inversion, l'impédance est $-|\underline Z|(\cos\delta-j\sin\delta)$. Finalement,

$$
\begin{aligned}
\boxed{R_e=Z_r}&=-\frac{a_e}{a_s}\cos\delta\ \Omega,\\
Z_i&=\frac{a_e}{a_s}\sin\delta\ \Omega,\\
\boxed{L}&=\frac{T}{2\pi}Z_i .
\end{aligned}
$$

Sur la figure 3a, on lit trois carreaux pour l'entrée et environ 2,65 carreaux pour la sortie, soit respectivement $6\,\mathrm{mV}$ et $5{,}3\,\mathrm V$.

Cinq carreaux séparent deux maxima successifs d'une même courbe, donc $T=1{,}00\,\mu\mathrm s$. Le maximum de sortie précède le maximum d'entrée d'environ 1,45 carreau, d'où $\delta\simeq1{,}82\,\mathrm{rad}$. Ainsi,

$$
\begin{aligned}
|\underline Z|&\simeq1{,}13\,\Omega,\\
R_e=Z_r&\simeq0{,}3\,\Omega,\\
Z_i&\simeq1{,}1\,\Omega,\\
L&\simeq0{,}17\,\mu\mathrm H .
\end{aligned}
$$

La composante résistive est sensible à l'incertitude sur le décalage horizontal. Elle est compatible avec l'estimation géométrique de Q2.

> [!METHODE]
> Une bobine passive modélisée en série doit donner $R_e>0$ et $L>0$. Avec la convention de phase choisie ici, le gain inverseur d'une telle bobine a une phase comprise entre $\pi/2$ et $\pi$. C'est un contrôle du signe du décalage lu.

### Q5

> [!INDICATION]
> Distinguer l'intérêt de l'augmentation pour la mesure d'entrée et sa conséquence sur l'amplitude exigée de l'étage de sortie.

#### Solution

À bruit et incertitude absolue comparables, l'incertitude **relative** sur une entrée plus grande est plus faible. Mais, avec le même $R_{\mathrm{ref}}$, la sortie doit grandir dans le même rapport. Sa crête théorique est

$$U_{s,\mathrm{dem}}=R_{\mathrm{ref}}\frac{U_0}{|\underline Z|}.$$

À $30\,\mathrm{mV}$ et $1000\,\Omega$, cette crête vaut environ $26{,}5\,\mathrm V$ avec la valeur de $|\underline Z|$ mesurée en Q4. On prévoit donc **une sortie écrêtée** : deux portions de la sinusoïde demanderaient des tensions au-delà des rails $\pm15\,\mathrm V$.

Pour garder l'entrée de $30\,\mathrm{mV}$ tout en évitant l'écrêtage aux rails, il faut choisir

$$R_{\mathrm{ref}}<\frac{15\,\mathrm V}{U_0}|\underline Z|.$$

**Réduire la résistance de retour agit sur le gain en tension**, ce qui répond au problème de l'excursion de sortie.

### Q6

> [!INDICATION]
> Après le changement de résistance, recalculer séparément la tension requise et le courant que la sortie doit absorber ou débiter.

> [!INDICATION]
> Sur un oscillogramme déformé, un plateau à une tension inférieure au rail et une portion rectiligne en pente ne s'exploitent pas avec la même loi.

#### Solution

En régime linéaire, le courant de la piste et de la contre-réaction a pour amplitude $U_0/|\underline Z|$. Changer $R_{\mathrm{ref}}$ ne change donc **rien** à ce courant demandé. En revanche, la tension nécessaire pour le faire passer dans $R'_{\mathrm{ref}}$ est dix fois plus faible qu'en Q5 :

$$
\begin{aligned}
I_{\mathrm{dem}}&=\frac{30\,\mathrm{mA}}{|\underline Z|/(1\,\Omega)},\\
U_{s,\mathrm{dem}}&=\frac{3\,\mathrm V}{|\underline Z|/(1\,\Omega)} .
\end{aligned}
$$

L'impédance mesurée en Q4 conduit à une sortie linéaire de $2{,}65\,\mathrm V$ et à un courant de $26{,}5\,\mathrm{mA}$. Sur la figure 3b, le signal mesuré est écrêté à environ $1{,}9$ division du zéro, soit $\pm1{,}9\,\mathrm V$. Ces plateaux se trouvent bien en deçà des rails et, aux abords de l'écrêtage, l'entrée inverseuse est pratiquement à zéro. La tension de sortie donne alors la limite de courant dans la résistance de retour :

$$
I_{\mathrm{lim}}\simeq\frac{1{,}9\,\mathrm V}{100\,\Omega}=19\,\mathrm{mA}.
$$

La crête de courant demandée dépasse cette valeur. Les sommets aplatis s'expliquent par une **saturation du courant de sortie de l'ALI réel**.

### Q7

> [!INDICATION]
> Chercher les deux surfaces de cuivre qui se font face à travers l'isolant. Pour des pistes côte à côte, ne pas regarder seulement leur empreinte en vue de dessus.

> [!INDICATION]
> Une portion rectiligne fournit une capacité élémentaire. Dans le modèle à une seule capacité entre bobinages, comment additionner les contributions des différents vis-à-vis ?

#### Solution

Pour une paire de surfaces d'aire $A_j$, séparées par un intervalle $g_j$ rempli du milieu indiqué, la valeur estimée est $\varepsilon_0\varepsilon_r A_j/g_j$. Dans l'approximation où l'on regroupe les couplages entre les mêmes deux conducteurs, ces capacités s'additionnent :

$$\boxed{C_p\simeq\varepsilon_0\varepsilon_r\sum_j A_j/g_j}$$

Pour deux segments coplanaires parallèles, de longueur commune $\ell_j$, il faut prendre leur **hauteur** $e_{\mathrm{Cu}}$ multipliée par $\ell_j$. Si les deux flancs d'une piste voient chacun l'autre enroulement, il y a deux vis-à-vis distincts. En revanche un même intervalle ne compte pas deux fois sous prétexte qu'il a deux armatures. Le calcul est préparé numériquement par

$$
\varepsilon_0\varepsilon_r e_{\mathrm{Cu}}
=(8{,}85\times10^{-12})(5\times10^4)(3\times10^{-6})\,\mathrm F
\simeq1{,}33\,\mathrm{pF}.
$$

Sur la figure 4a, le secondaire s'intercale à mi-pas entre les pistes du primaire. Les axes voisins sont donc espacés d'environ $12{,}5\,\mu\mathrm m$. En estimant les deux largeurs à $10\,\mu\mathrm m$, il reste environ $2{,}5\,\mu\mathrm m$ de diélectrique entre les bords.

En négligeant les arrondis et en estimant chaque vis-à-vis par la longueur commune des segments médians, les cinq vis-à-vis horizontaux totalisent environ $288\,\mu\mathrm m$ et les cinq verticaux $225\,\mu\mathrm m$. Le rapport longueur sur écart vaut donc environ $512{,}5/2{,}5=205$, d'où

$$\boxed{C_p\simeq2{,}7\times10^{-10}\,\mathrm F}$$

La précision est limitée par la géométrie schématique, l'estimation du jeu entre pistes et les effets de bord négligés.

**$5\times10^4$ est une permittivité relative très élevée** : l'air est proche de l'unité, bon nombre d'isolants sont entre quelques unités et une dizaine. C'est bien la réponse **électrique** du milieu qui intervient ici, même si ce milieu a aussi un rôle magnétique.

### Q8

> [!INDICATION]
> Écrire d'abord la tension aux bornes du condensateur. Ensuite distinguer le courant au port secondaire et le courant dans l'enroulement secondaire idéal.

#### Solution

Choisissons $i$ de la borne haute primaire vers la borne haute secondaire, et mesurons les tensions à partir du retour commun. Le transformateur idéal impose $u_2=mu_1$. La différence de potentiel appliquée au condensateur est donc $(1-m)u_1$. D'où

$$i=C_p(1-m)\frac{\mathrm du_1}{\mathrm dt}.$$

L'absence de charge impose $i_2=0$ **au port**. Le courant venant du condensateur doit alors entrer dans le bobinage secondaire. Notons $i_p^{(b)}$ le courant entrant dans le bobinage primaire proprement dit. La loi des courants du transformateur idéal, avec les deux courants entrants aux bornes homologues, donne $i_p^{(b)}=-mi$. Le générateur, lui, fournit la somme $i+i_p^{(b)}$. Ainsi,

$$\boxed{i_1=(1-m)i=C_p(1-m)^2\frac{\mathrm du_1}{\mathrm dt}}$$

À vide et sans le condensateur, le modèle idéal ne demande **aucun courant primaire**. Un courant magnétisant non nul appartiendrait à un modèle plus complet.

> [!METHODE]
> Contrôle par l'énergie : le condensateur stocke $C_p[(1-m)u_1]^2/2$. La dérivée de cette énergie doit être $u_1 i_1$ puisque la charge ne reçoit aucune puissance. On retrouve ainsi les deux facteurs $1-m$.

### Q9

> [!INDICATION]
> Lire la durée du **front**, non la période. Se demander à quels instants le courant peut être nul alors même que la tension est élevée.

#### Solution

Sur un palier, $\mathrm du_1/\mathrm dt=0$ et la capacité ne prélève pas de courant. Le front linéaire dure $1{,}05-1{,}00=0{,}05\,\mu\mathrm s$. Une excursion de $9\,\mathrm V$ en $50\,\mathrm{ns}$ donne une pente maximale en valeur absolue de $1{,}8\times10^8\,\mathrm{V\,s^{-1}}$. Comme $(1-m)^2=0{,}01$,

$$\boxed{|i_1|_{\max}=(1{,}8\times10^6\,\mathrm{V\,s^{-1}})\,C_p}$$

La capacité estimée en Q7 donne **$|i_1|_{\max}\simeq0{,}49\,\mathrm{mA}$**.

Le courant change de signe sur le front opposé. Sur une période, un condensateur idéal restitue l'énergie reçue ; en revanche les courants de charge et de décharge imposent des pointes au circuit de commande et dissipent de l'énergie dans ses résistances. C'est pourquoi le défaut est sensible aux **temps de commutation courts**, pas seulement à la valeur maximale de la tension.

**I.B – Le matériau magnétique**

### Q10

> [!INDICATION]
> Remplacer l'électron qui tourne par une spire parcourue par un courant. Éliminer ensuite le rayon et la vitesse à l'aide du moment cinétique.

#### Solution

Une charge de valeur absolue $e$ passe en un point de l'orbite une fois par période $T=2\pi r/v$. La spire équivalente porte donc un courant de norme $e/T$.

Son moment magnétique est le produit du courant par l'aire $\pi r^2$, soit $erv/2$. Le produit $rv$ est connu puisque $m_e rv=\hbar$. Il vient

$$\boxed{\mu_e=\frac{e\hbar}{2m_e}\simeq9{,}4\times10^{-24}\,\mathrm{A\,m^2}}$$

Cette valeur est le magnéton de Bohr avec les constantes arrondies du document réponse. Vectoriellement le rapport du moment magnétique au moment cinétique est **négatif** : le courant conventionnel tourne en sens opposé à l'électron.

### Q11

> [!INDICATION]
> L'aimantation est un moment **par unité de volume**. Compter d'abord les moles, puis les atomes, dans un mètre cube.

#### Solution

La masse d'un volume $V$ est $\rho V$. Il contient $(\rho V/M)\mathcal N_a$ atomes. À saturation, il n'y a aucune compensation entre leurs moments : la norme de la somme est le nombre d'atomes multiplié par $z\mu_e$. En divisant par $V$,

$$\boxed{M_{\mathrm{sat}}=z\mu_e\frac{\rho\mathcal N_a}{M}}$$

Dans le fer, on obtient environ $8{,}5\times10^{28}$ atomes par mètre cube en utilisant la masse molaire **en kilogrammes par mole**. Chaque atome apporte ici $4\mu_e$, d'où $M_{\mathrm{sat}}\simeq3{,}2\times10^6\,\mathrm{A\,m^{-1}}$. C'est la valeur du modèle atomique donné, non une valeur tabulée à substituer au calcul.

### Q12

> [!INDICATION]
> Deux géométries différentes interviennent : un volume pour passer de l'aimantation du fer à son moment, une aire pour passer du moment de la boucle à son courant.

#### Solution

Notons $a=150\,\mu\mathrm m$. Pour le cube uniformément aimanté,

$$m_a=M_{\mathrm{sat}}a^3\simeq1{,}1\times10^{-5}\,\mathrm{A\,m^2}.$$

La boucle a pour **diamètre** $a$, donc pour aire $\pi a^2/4$. Son courant doit vérifier

$$\boxed{I=\frac{4m_a}{\pi a^2}=\frac{4M_{\mathrm{sat}}a}{\pi}\simeq6{,}1\times10^2\,\mathrm A}$$

Cette comparaison met en évidence ce qu'apporte le matériau : un très grand nombre de moments alignés donnent, dans un petit volume, un moment qu'il serait impraticable de produire avec une seule microspire de même diamètre.

### Q13

> [!INDICATION]
> Comparer deux cercles d'Ampère, l'un près du bord interne du tore, l'autre près de son bord externe. Enlacent-ils le même courant ? Ont-ils la même longueur ?

#### Solution

Les deux cercles enlacent les mêmes $N_t$ passages de courant. Leur circulation de $\vec H$ est donc la même, mais leur circonférence est $2\pi r$. La norme varie comme $1/r$.

Si le tore a pour rayon moyen $R_t=\ell_t/(2\pi)$ et pour épaisseur radiale $\Delta r$, la variation relative de norme est de l'ordre de $\Delta r/R_t$.

La condition cherchée est **$\Delta r\ll R_t$**. Elle s'applique aussi à $B$ pour un matériau homogène linéaire. Il s'agit d'uniformité de la **norme** : la direction du champ tourne quand on se déplace autour du tore.

### Q14

> [!INDICATION]
> Une invariance par rotation élimine une dépendance en angle mais pas, à elle seule, les composantes radiale et axiale. Utiliser un plan de symétrie des courants passant par le point étudié.

#### Solution

Dans le modèle d'un bobinage uniformément réparti qui enserre la section du tore, le plan méridien contenant le point considéré et l'axe est un plan de symétrie de la distribution de courant. Au point considéré, un champ magnétique, qui est axial, est normal à ce plan. Sa seule direction possible est celle de $\vec e_\theta$.

L'invariance par rotation assure ensuite que la valeur de la composante azimutale ne dépend pas de $\theta$. Avec une perméabilité scalaire, excitation et induction sont colinéaires :

$$
\begin{aligned}
\vec H&=H\vec e_\theta,\\
\vec B&=B\vec e_\theta .
\end{aligned}
$$

Cette description néglige le détail du champ au voisinage d'un fil discret.

### Q15

> [!INDICATION]
> Orienter le contour selon la règle de la main droite avant de compter les traversées de courant libre.

#### Solution

Choisissons $\vec e_\theta$ tel que le courant $i>0$ traverse positivement la surface bordée par le cercle moyen. Chaque spire compte une fois dans le théorème d'Ampère pour $\vec H$. La circulation $H\ell_t$ vaut donc $N_t i$. On applique ensuite, et seulement ensuite, la loi du matériau :

$$\boxed{H=\frac{N_t i}{\ell_t}}$$

$$\boxed{B=\mu_0\mu_r\frac{N_t i}{\ell_t}}$$

Le premier résultat est en $\mathrm{A\,m^{-1}}$, le second en teslas. Un changement de signe de $i$ retourne les deux champs.

### Q16

> [!INDICATION]
> Une spire enlace le flux du tore à travers sa section. Combien de fois ce flux intervient-il dans la tension de la bobine ?

#### Solution

Pour une spire, le flux vaut $S_t B$, dans l'approximation de norme uniforme. Pour l'ensemble, le flux lié est $\lambda=N_t S_t B$. Il contient un facteur $N_t$ dû à la mesure du flux et un autre dû à sa création. On obtient l'inductance $\lambda/i=\mu_0\mu_r N_t^2 S_t/\ell_t$.

La tension aux bornes d'une inductance en convention récepteur est $\mathrm d\lambda/\mathrm dt$. Avec $L_0=\mu_0 N_t^2 S_t/\ell_t$, l'impédance est donc

$$\boxed{\underline Z=j\omega L_0\mu_r}$$

**Une perméabilité réelle ne donne ici aucune perte.** Le tore et la bobine idéale échangent de l'énergie avec le générateur, mais la partie réelle de l'impédance est nulle.

### Q17

> [!INDICATION]
> Remplacer la perméabilité par sa valeur complexe dans l'impédance, puis prendre la partie qui contribue à la puissance active.

#### Solution

Le calcul est inchangé pour les amplitudes complexes. Le produit de $j$ par $-j\mu''_r$ est **réel positif** :

$$\underline Z=\omega L_0\mu''_r+j\omega L_0\mu'_r.$$

La puissance moyenne est $\operatorname{Re}(\underline Z)\,I_{\mathrm{eff}}^2$, donc

$$\boxed{P_c=\omega\mu_0\mu''_r\frac{N_t^2 S_t}{\ell_t}\,I_{\mathrm{eff}}^2}$$

La partie $\mu'_r$ fixe l'inductance équivalente, la partie $\mu''_r$ une résistance équivalente **à la fréquence considérée**.

> [!PIEGE]
> Il n'y a pas de facteur $1/2$ supplémentaire avec $I_{\mathrm{eff}}^2$. Ce facteur n'intervient que si l'on utilise le carré d'une amplitude de crête.

### Q18

> [!INDICATION]
> Prendre l'origine du temps au maximum de $H$. Écrire le champ $B$ réel en séparant les termes en sinus et en cosinus.

> [!INDICATION]
> La rémanence se lit à excitation nulle et le champ coercitif à induction nulle. Il ne faut pas chercher les extrema de l'ellipse pour trouver ses intersections avec les axes.

#### Solution

L'amplitude de $H$ est $H_m=N_t I_{\max}/\ell_t=4{,}8\times10^4\,\mathrm{A\,m^{-1}}$. En posant $\theta=\omega t$ et en prenant la partie réelle de $\mu_0(\mu'_r-j\mu''_r)H_m e^{j\theta}$, on a

$$
\begin{aligned}
H&=H_m\cos\theta,\\
B&=\mu_0H_m(\mu'_r\cos\theta+\mu''_r\sin\theta).
\end{aligned}
$$

Pour tracer, partir du point de droite $(H_m,\mu_0\mu'_rH_m)$. Quand $\theta$ augmente depuis zéro, $H$ commence à diminuer alors que $B$ augmente encore. On passe ensuite par $(0,+\mu_0\mu''_rH_m)$, puis par le point de gauche opposé au point de départ. La seconde demi-période complète la courbe par symétrie centrale. C'est **une ellipse inclinée parcourue dans le sens trigonométrique** ; en effet, l'élimination du temps donne

$$\frac{H^2}{H_m^2}+\frac{(B/\mu_0-\mu'_rH)^2}{(\mu''_rH_m)^2}=1.$$

La première intersection avec l'axe vertical donne directement $B_r$. Pour celle avec l'axe horizontal, mettre $B=0$ dans l'équation de l'ellipse et résoudre en $|H|$. Avec $\mu'_r=10^3$ et $\mu''_r=4$ :

$$
\begin{aligned}
B_r&=\mu_0\mu''_r H_m\simeq0{,}24\,\mathrm T,\\
H_c&=H_m\frac{\mu''_r}{\sqrt{(\mu'_r)^2+(\mu''_r)^2}}\simeq192\,\mathrm{A\,m^{-1}} .
\end{aligned}
$$

**Sur la branche descendante, les intersections signées sont $+B_r$ puis $-H_c$.** Ce cycle est celui du modèle harmonique à perméabilité complexe constante, pas une description de la saturation d'un ferromagnétique réel.

L'ouverture du cycle est accentuée sur le tracé. La branche supérieure est parcourue de droite à gauche.

```text
                   ↑ B
                   │        ••••••
                   │   ••••••    •
                   │••••       •••
                ••••         •••
              •••  │       •••
───────────•••─────┼─────•••──────────→ H
         •••       │  •••
       •••         ••••
     •••       ••••│
     •    ••••••   │
     ••••••        │
                   │
```

### Q19

> [!INDICATION]
> Il y a deux voies : la résistance équivalente vue des bornes, ou l'énergie perdue par cycle et par unité de volume. Contrôler la conversion de la section du tore.

#### Solution

On a $S_t=0{,}6\,\mathrm{cm^2}=6{,}0\times10^{-5}\,\mathrm{m^2}$ et $\ell_t=0{,}125\,\mathrm m$. On en déduit $L_0\simeq1{,}51\times10^{-4}\,\mathrm H$. À $50\,\mathrm{Hz}$, la partie réelle de l'impédance vaut environ $0{,}190\,\Omega$. Le courant efficace au carré vaut $12^2/2=72\,\mathrm{A^2}$. Ainsi,

$$\boxed{P_{\mathrm{diss}}=\omega L_0\mu''_r I_{\mathrm{eff}}^2\simeq13{,}7\,\mathrm W}$$

Pour identifier la perte, on peut repartir de la puissance instantanée $ui$. Les lois du tore donnent $ui=S_t\ell_t H\,\mathrm dB/\mathrm dt$. Sur une période, l'énergie dissipée est le volume du tore multiplié par l'aire orientée du cycle :

$$\oint H\,\mathrm dB=\pi\mu_0\mu''_r H_m^2.$$

En multipliant cette aire par $S_t\ell_t f_0$, on retrouve la puissance précédente. Il s'agit de **pertes fer décrites par le cycle dynamique**. Une mesure de $\mu''_r$ à une seule fréquence ne sépare pas différents mécanismes microscopiques de pertes dans le matériau.

## Partie II — Le transformateur piézoélectrique

Le primaire convertit une tension en déformation ; le secondaire effectue la conversion inverse. Entre les deux, la vibration doit se transmettre dans un solide fini. On sépare ainsi un **gain géométrique** d'un problème de **propagation et de résonance**.

**II.A – L'effet piézoélectrique**

### Q20

> [!INDICATION]
> Examiner quel réseau ionique est le plus bas **après** compression. Ne pas attribuer un signe à la contrainte mécanique elle-même.

> [!INDICATION]
> Une fois les charges des deux faces identifiées, modéliser l'échantillon par deux plans chargés opposés. Déterminer la direction du champ avant d'appliquer le théorème de Gauss.

#### Solution

Dans la figure 7b, les anions sont décalés vers le bas par rapport aux cations. La face inférieure est donc **chargée négativement**. On note $\sigma<0$ la densité de charge algébrique du bas et $-\sigma$ celle du haut.

Les translations parallèles aux faces laissent la distribution inchangée. La symétrie par rapport aux plans verticaux exclut une composante du champ parallèle aux faces. Le champ est donc normal aux faces et uniforme entre elles. À l'extérieur, les effets des deux nappes opposées se compensent en l'absence de champ appliqué.

La densité $\sigma$ représente la charge source due à la déformation. Le modèle du condensateur plan, avec une aire $\mathcal A$ et une épaisseur $d$, inclut la réponse diélectrique dans la capacité $C=\varepsilon_0\varepsilon_r\mathcal A/d$. La différence de potentiel entre le bas et le haut vaut

$$
V_{\mathrm{bas}}-V_{\mathrm{haut}}=\frac{\sigma\mathcal A}{C}.
$$

Pour $z$ croissant du bas vers le haut, cette différence vaut $E_z d$. Le champ entre les faces est donc

$$\boxed{\vec E=\frac{\sigma}{\varepsilon_0\varepsilon_r}\vec u_z}$$

Puisque $\sigma<0$, le champ est dirigé vers le bas, de la face positive vers la face négative.

### Q21

> [!INDICATION]
> Les couches sont empilées mécaniquement. Vérifier sur le principe du câblage si elles se partagent la tension ou si chacune reçoit la tension du générateur.

#### Solution

Le système d'électrodes porte chaque couche entre les deux potentiels du générateur. Électriquement, les couches sont donc en parallèle. Pour une couche d'épaisseur $d$, le module du champ est $|U|/d$. Pour une demi-épaisseur à laquelle on applique **la même tension**, il double. Avec les polarités homologues,

$$\boxed{\vec E_2=2\vec E_{\mathrm{ext}}}$$

Pour $N$ couches, la distance entre les électrodes d'une couche est $d/N$. Sur la figure 8, l'électrode supérieure de chacune est au potentiel le plus élevé pour $U>0$. Avec $\vec u_z$ dirigé vers le haut,

$$\boxed{\vec E_N=N\vec E_{\mathrm{ext}}=-\frac{NU}{d}\,\vec u_z}$$

Le sens local est toujours de l'électrode de potentiel supérieur vers celle de potentiel inférieur. À champ, donc à déformation, fixés, **on divise la tension d'alimentation par $N$**. L'empilement sans électrodes intermédiaires câblées n'aurait pas cet effet.

**II.B – Propagation de la déformation**

### Q22

> [!INDICATION]
> Faire apparaître successivement les trois grandeurs transmises : champ au primaire, déformation, tension au secondaire. Préciser si l'on compare des amplitudes ou des valeurs instantanées.

#### Solution

Pour les amplitudes au primaire, la relation fournie donne $\delta_p=|\beta|N|U_p|/d$. L'hypothèse de transmission parfaite en amplitude donne $\delta_s=\delta_p$. Au secondaire monocouche, le champ vaut en norme $\delta_s/|\beta|$ et il s'établit sur l'épaisseur **entière** $d$. Par conséquent,

$$|U_s|=d\,\frac{\delta_p}{|\beta|}=N|U_p|.$$

Le **rapport de transformation en tension est $m=N$**. Cette conclusion ne fixe pas la phase de la tension secondaire.

Une tension constante peut provoquer une déformation statique locale et un transitoire à la mise sous tension. Elle n'alimente pas en permanence une vibration qui transporterait de la puissance vers la charge. **Ce n'est pas un transformateur de signaux continus en régime établi.** Cela n'interdit pas à un matériau piézoélectrique sous contrainte de présenter une tension statique en circuit ouvert.

### Q23

> [!INDICATION]
> Dans la loi de force donnée, identifier la déformation relative. Pour la force à droite, imaginer la force que la tranche exerce elle-même sur son voisin de droite.

#### Solution

Le déplacement $\xi$ et la coordonnée $x$ sont des longueurs ; $\partial_x\xi$ est donc sans dimension. Puisque $SK\partial_x\xi$ est une force, $K$ est une force par unité d'aire :

$$[K]=\mathrm M\,\mathrm L^{-1}\mathrm T^{-2}.$$

Son unité SI est le **pascal**. Au bord droit la tranche est le matériau « en deçà » pour le voisin situé « au-delà ». Il faut prendre l'opposée de la force qu'elle exerce sur ce voisin :

$$\vec F^+(x+\mathrm dx,t)=+SK\,\partial_x\xi(x+\mathrm dx,t)\vec u_x.$$

La résultante est donc proportionnelle à la **différence** des déformations relatives sur les deux faces. En développant la valeur de droite autour de $x$,

$$\boxed{\mathrm d\vec F_r=SK\,\partial_{xx}\xi(x,t)\,\mathrm dx\,\vec u_x}$$

à l'ordre un. Une déformation relative uniforme maintient la tranche sous contrainte mais lui donne une résultante nulle : c'est un contrôle du signe.

### Q24

> [!INDICATION]
> Appliquer la quantité de mouvement à la même tranche **matérielle** à tous les instants. Sa masse se calcule à partir de la géométrie au repos.

#### Solution

La petite tranche a pour masse constante $\rho S\,\mathrm dx$ et son accélération axiale vaut, à l'ordre retenu, $\partial_{tt}\xi(x,t)$. En égalant la masse fois l'accélération à la force de Q23 puis en supprimant le facteur commun $S\,\mathrm dx$, on obtient

$$\rho\,\partial_{tt}\xi=K\,\partial_{xx}\xi.$$

C'est l'**équation de d'Alembert à une dimension**, que l'on écrit $\partial_{xx}\xi-c^{-2}\partial_{tt}\xi=0$ avec

$$\boxed{c=\sqrt{\frac{K}{\rho}}}$$

La célérité augmente avec la raideur et diminue avec l'inertie volumique. Un contrôle dimensionnel donne bien des $\mathrm{m\,s^{-1}}$.

### Q25

> [!INDICATION]
> Au bout libre, est-ce le déplacement, la vitesse ou la force qui est nulle ? Traduire la réponse en une condition sur l'amplitude complexe.

> [!INDICATION]
> Comparer les deux ondes **au point $L$** pour déterminer la phase propre à la réflexion ; les comparer au point $0$ ferait aussi intervenir la propagation aller-retour.

#### Solution

L'amplitude complexe du déplacement est $A e^{-jkx}+B e^{jkx}$. À gauche, $A+B=\xi_0$. À droite, il n'y a pas de traction sur l'extrémité ; la loi de Q23 impose donc $\partial_x\underline\xi(L,t)=0$. En dérivant les deux exponentielles, il vient

$$-jk A e^{-jkL}+jk B e^{jkL}=0.$$

L'onde de retour a ainsi le coefficient $B=Ae^{-2jkL}$ lorsqu'on rapporte les phases à l'origine. Pour $D=1+e^{-2jkL}\ne0$, les coefficients sont

$$
\begin{aligned}
A&=\xi_0/D,\\
B&=\xi_0e^{-2jkL}/D .
\end{aligned}
$$

En remplaçant dans le déplacement,

$$
\boxed{\underline\xi_p(x,t)=\frac{\xi_0 e^{j\omega t}}{D}
\left[e^{-jkx}+e^{-jk(2L-x)}\right]}
$$

Le terme en $x$ a parcouru la distance de l'origine au point d'étude ; le terme en $2L-x$ a parcouru $L$ à l'aller et $L-x$ au retour. Pour $x=L$, les deux exponentielles sont identiques : **la réflexion au bout libre se fait sans déphasage du déplacement**.

> [!METHODE]
> La même réponse s'écrit $\underline\xi_p=\xi_0 e^{j\omega t}\cos[k(L-x)]/\cos(kL)$. Cette forme fait voir l'onde stationnaire et permet de vérifier immédiatement le déplacement à gauche et sa dérivée à droite.

### Q26

> [!INDICATION]
> Chercher les fréquences pour lesquelles le déplacement imposé non nul ne peut plus être satisfait par une solution harmonique bornée. Identifier la plus petite valeur de la phase $kL$ correspondante.

#### Solution

Avec la forme précédente, l'amplitude complexe au bout libre est $\xi_0/\cos(kL)$. Le dénominateur s'annule pour les multiples impairs de $\pi/2$. En utilisant $k=2\pi f/c$, on obtient la série des résonances, indexées par $n=1,2,\ldots$ :

$$\boxed{f_n=(2n-1)\frac{c}{4L}}$$

Le premier mode correspond donc à un **quart de longueur d'onde**, non à une demi-longueur d'onde. Pour le barreau proposé,

$$
\begin{aligned}
c&=\sqrt{\frac{2\times10^{11}}{7{,}8\times10^3}}\ \mathrm{m\,s^{-1}}
\simeq5{,}1\times10^3\,\mathrm{m\,s^{-1}},\\
f_{\min}&=\frac{c}{4\times0{,}020\,\mathrm m}\simeq6{,}3\times10^4\,\mathrm{Hz}.
\end{aligned}
$$

C'est la fréquence minimale appelée $f_0$ par l'énoncé. Dans le modèle idéal, la divergence signifie qu'il n'y a **pas de régime forcé harmonique borné** à cette fréquence, et non que le déplacement imposé en $x=0$ devient infini. Dans le solide réel, les grandes déformations aux ventres peuvent faire sortir du régime linéaire, fatiguer ou rompre le matériau.

### Q27

> [!INDICATION]
> Ajouter le terme de frottement dans le bilan de Newton avant d'identifier les coefficients de la nouvelle équation.

#### Solution

Dans la direction axiale, la force dissipative vaut $-(\rho S\,\mathrm dx/\tau)\partial_t\xi$. Son signe s'oppose à la vitesse. Avec la force élastique, le bilan projeté est

$$
\rho S\,\mathrm dx\,\partial_{tt}\xi
=SK\,\mathrm dx\,\partial_{xx}\xi-\frac{\rho S\,\mathrm dx}{\tau}\partial_t\xi.
$$

D'où l'équation des ondes amorties :

$$\boxed{\partial_{tt}\xi+\tau^{-1}\partial_t\xi-c^2\partial_{xx}\xi=0}$$

Le terme ajouté est une dérivée **première en temps** : la force donnée est proportionnelle à la vitesse, pas au déplacement.

### Q28

> [!INDICATION]
> Dériver l'exponentielle avec les conventions précises du sujet. Développer ensuite le carré du nombre d'onde complexe, en gardant le signe de sa partie imaginaire.

#### Solution

La dérivée seconde en espace donne le facteur $-k^2$, la dérivée première en temps le facteur $j\omega$. La relation de dispersion s'écrit donc

$$\boxed{c^2 k^2=\omega^2-j\omega/\tau}$$

Avec $k=k'-jk''$, l'identification des deux parties donne

$$
\begin{aligned}
k'^2-k''^2&=\omega^2/c^2,\\
2k'k''&=\omega/(c^2\tau).
\end{aligned}
$$

La première équation justifie $k'\simeq\omega/c$ pour une onde vers $+x$ et un faible amortissement. La seconde fournit alors **$k''\simeq1/(2c\tau)$**.

> [!PIEGE]
> Dans $e^{j(\omega t-kx)}$, cette convention pour $k$ produit le facteur réel $e^{-k''x}$. Un signe donnant une croissance vers $+x$ pour l'onde incidente serait incompatible avec le frottement.

### Q29

> [!INDICATION]
> Examiner séparément la phase acquise et l'amplitude conservée par l'onde après un aller-retour. Laquelle de ces deux quantités règle surtout la position du pic ?

#### Solution

Dans le dénominateur de Q25, le terme de retour a maintenant pour module $e^{-2k''L}<1$. Il ne peut donc plus annuler exactement le terme 1, même si les deux termes sont en opposition de phase. **Le pic de vibration reste fini** et la résonance est moins sélective, donc plus large.

La phase d'aller-retour est $2k'L$. Puisque $k'\simeq\omega/c$, les fréquences sont **inchangées à la précision du premier ordre en faible amortissement**. Des décalages faibles sont possibles à meilleure précision : par exemple, $k'^2=\omega^2/c^2+k''^2$ montre que la même phase de trajet s'atteint à une fréquence légèrement plus basse. Il ne faut pas confondre ce petit effet de position avec l'effet très important sur la hauteur des pics.

### Q30

> [!INDICATION]
> Fixer d'abord une abscisse unique : celle qui maximise la puissance utile. Les maxima des autres courbes ne correspondent pas forcément à cette charge.

> [!INDICATION]
> L'abscisse est un logarithme, l'ordonnée de tension est une valeur efficace, et les résistances sont graduées en kilohms. Choisir des unités qui rendent la vérification de puissance directe.

#### Solution

**a. Bilan au maximum de puissance.** La figure A(a) donne un maximum $P_*\simeq4{,}5\,\mathrm{mW}$ à $x_*\simeq1{,}70$. Comme $x=\log_{10}(R_c/(1\,\mathrm{k}\Omega))$, cela correspond à une charge d'environ $50\,\mathrm{k}\Omega$. On reporte la **même abscisse** sur A(c) et on lit un rendement de $16\,\%$, soit $\eta_*\simeq0{,}16$ dans le bilan actif :

$$
\begin{aligned}
P_e&=P_*/\eta_*\simeq28\,\mathrm{mW},\\
P_{\mathrm{perdue}}&=P_e-P_*\simeq24\,\mathrm{mW}.
\end{aligned}
$$

Environ $84\,\%$ de la puissance d'entrée est perdue à cette charge. Avec $20\,\mathrm V$ efficaces et les quelque $2{,}2\,\mathrm{mA}$ lus sur A(d), on calcule une puissance apparente d'environ $44\,\mathrm{mVA}$. Le facteur de puissance relie cette valeur à la puissance active de $28\,\mathrm{mW}$.

**b. Test de cohérence.** La résistance de charge est purement résistive. À chaque abscisse $x$, prendre $R_c=10^x\,\mathrm{k}\Omega$ et lire la tension sur A(b). Puis calculer

$$\boxed{\frac{P_{s,\text{calculée}}}{1\,\mathrm{mW}}=\frac{[U_{s,\mathrm{eff}}/(1\,\mathrm V)]^2}{10^x}}$$

Au maximum de puissance, A(b) donne environ $15\,\mathrm V$ et le calcul donne $15^2/50\simeq4{,}5\,\mathrm{mW}$. Pour un second contrôle, à $x=2$, on lit environ $19\,\mathrm V$ et la charge vaut $100\,\mathrm{k}\Omega$. On obtient $3{,}6\,\mathrm{mW}$, en accord avec A(a) **à la même abscisse**. L'emploi de la tension efficace tient déjà compte de la moyenne temporelle.

## Partie III — Mesures de champs magnétiques avec un capteur Fluxgate

Un champ extérieur **constant** n'induit pas à lui seul de tension dans une bobine immobile. Ici, il change les instants auxquels le noyau excité périodiquement passe en saturation. La tension induite dans la deuxième bobine contient alors une information sur ce champ constant.

**III.A – Sans champ extérieur**

### Q31

> [!INDICATION]
> Utiliser le modèle d'un solénoïde long. Le champ dont la circulation compte directement le courant libre est l'excitation magnétique.

#### Solution

La répartition régulière des spires et le modèle sans effets de bord donnent un champ intérieur axial et uniforme. Le champ extérieur du solénoïde long est négligé. Orientons $z$ suivant la règle de la main droite pour un courant positif. Sur un rectangle d'Ampère, un grand côté de longueur $a$ est à l'intérieur, parallèle à $z$, l'autre à l'extérieur. Les petits côtés transverses ne contribuent pas à la circulation.

Le contour enlace $na$ spires parcourues par $I_e$ ; le bobinage de mesure ne porte pas de courant notable. L'égalité $Ha=naI_e$ donne

$$\boxed{\vec H=nI_e(t)\vec u_z=nI_{0e}\cos(\omega t)\vec u_z}$$

La perméabilité n'intervient pas encore. Ce premier calcul reporte la correction de longueur finie à Q38.

### Q32

> [!INDICATION]
> Passer de l'excitation au champ magnétique, puis du champ au flux totalisé dans le bobinage de mesure. Identifier à quelle étape intervient le nombre de spires de mesure.

#### Solution

En régime linéaire, $\vec B=\mu_0\mu_r\vec H$. Le champ dans le barreau est donc

$$\vec B=\mu_0\mu_r n I_e\,\vec u_z.$$

La section interceptée est $S_f=\pi D^2/4$. Sur la figure 11, parcourons le fil de mesure de gauche à droite. Le sens des spires est alors le même que pour le courant d'excitation et le flux orienté vaut $N_fS_fB$. On referme le contour de droite à gauche entre les bornes. En circuit ouvert, la circulation du champ électrique le long du fil est nulle et celle sur le segment de fermeture vaut $V_{\mathrm{droite}}-V_{\mathrm{gauche}}=-u_s$. La loi de Faraday donne donc $u_s=+N_f S_f\,\mathrm dB/\mathrm dt$, d'où

$$\boxed{u_s=-\mu_0\mu_r nN_f S_f I_{0e}\omega\sin(\omega t)}$$

Le facteur $n$ vient de l'excitation par unité de longueur, le facteur $N_f$ du nombre de flux additionnés en sortie. Une inversion des fils du voltmètre change le signe de toute la trace, pas sa forme.

### Q33

> [!INDICATION]
> C'est $M$ qui sature. Écrire $B$ en fonction de $M$ et de $H$ avant de dériver la loi d'induction.

> [!INDICATION]
> Convertir la condition de régime sur $|H|$ en condition sur la phase du courant imposé.

#### Solution

Au centre, $M=(\mu_r-1)H$, donc $B=\mu_0\mu_r H$. Sur chaque branche saturée, l'aimantation est fixée à $+M_{\mathrm{sat}}$ ou à $-M_{\mathrm{sat}}$. La dérivée de $B$ par rapport au temps est alors $\mu_0\dot H$.

Le gain entre $\dot H$ et la tension change brutalement à $|H|=H_0$.

Ici $H=2H_0\cos\theta$, où $\theta=\omega t$. En posant $C=2\mu_0N_fS_f H_0\omega$, la loi de Faraday avec la convention de Q32 donne

$$
u_s=
\begin{cases}
-C\mu_r\sin\theta,&|\cos\theta|<1/2\quad\text{(linéaire)},\\
-C\sin\theta,&|\cos\theta|>1/2\quad\text{(saturé)} .
\end{cases}
$$

Les limites gauche et droite diffèrent au passage d'un seuil. **Le petit signal en saturation subsiste**, mais son facteur d'échelle est 4000 fois plus petit. Ces sauts de tension ne sont pas des sauts de $B$ : c'est la pente de $B(t)$ qui change.

### Q34

> [!INDICATION]
> Marquer tous les franchissements de seuil sur l'axe des phases, puis remplir les intervalles un par un. Placer aussi les passages à zéro du courant.

#### Solution

Lorsque $H$ décroît, il coupe le seuil positif en $\pi/3$, puis le seuil négatif en $2\pi/3$. À la remontée, les passages sont en $4\pi/3$ et $5\pi/3$.

Pour construire quantitativement la figure B, on utilise $b=B/(\mu_0 H_0)$ et $v=u_s/C$ :

| Phase $\theta$ | État | Ordonnée $b$ | Ordonnée $v$ |
|---|---|---|---|
| $0$ à $\pi/3$ | saturé positif | $2\cos\theta+\mu_r-1$ | $-\sin\theta$ |
| $\pi/3$ à $2\pi/3$ | linéaire | $2\mu_r\cos\theta$ | $-\mu_r\sin\theta$ |
| $2\pi/3$ à $4\pi/3$ | saturé négatif | $2\cos\theta-(\mu_r-1)$ | $-\sin\theta$ |
| $4\pi/3$ à $5\pi/3$ | linéaire | $2\mu_r\cos\theta$ | $-\mu_r\sin\theta$ |
| $5\pi/3$ à $2\pi$ | saturé positif | $2\cos\theta+\mu_r-1$ | $-\sin\theta$ |

**Tracé de $B$.** Partir de $b=\mu_r+1$. Le premier arc varie très peu jusqu'à $b=\mu_r$. L'arc suivant traverse zéro en $\pi/2$ et atteint $-\mu_r$.

Le quasi-palier négatif a son minimum $-(\mu_r+1)$ en $\pi$. Raccorder sans discontinuité et achever par symétrie.

**Tracé de $u_s$.** Sur le premier intervalle linéaire, dessiner une impulsion négative, de minimum $-C\mu_r$ en $\pi/2$. L'impulsion positive est centrée en $3\pi/2$. Sur les intervalles saturés, suivre la faible composante sinusoïdale. Les quatre commutations correspondent à des sauts de tension.

Les pointillés verticaux marquent les sauts de tension. Les faibles variations en saturation sont imperceptibles à cette échelle.

```text
B   •••••••••                               •••••••••
             •                             •
              •                           •
               •                         •
0   ────────────•───────────────────────•────────────
                 •                     •
                  •                   •
                   •                 •
                    •••••••••••••••••
    0      π/3    2π/3      π      4π/3    5π/3     2π   θ

uₛ                                   •••••••
                                    •       •
                                    ┆       ┆
                                    ┆       ┆
0   ••••••••┆───────┆•••••••••••••••┆───────┆••••••••
            ┆       ┆
            ┆       ┆
            •       •
             •••••••
    0      π/3    2π/3      π      4π/3    5π/3     2π   θ
```

> [!METHODE]
> Les deux tracés ont la symétrie de demi-période $g(t+T/2)=-g(t)$. En particulier, une décomposition de Fourier idéale de $u_s$ sans champ extérieur ne doit pas contenir d'harmoniques paires. Ce contrôle prépare Q37.

**III.B – Avec un champ d'excitation extérieur**

### Q35

> [!INDICATION]
> Ajouter le champ constant au champ créé par les spires. Examiner d'abord si chacune des saturations est encore atteinte, puis comparer leurs durées.

#### Solution

Dans le modèle précédant la correction de démagnétisation, le champ appliqué se superpose à celui du bobinage :

$$\boxed{\vec H=(H_{\mathrm{ext}}+nI_{0e}\cos\theta)\vec u_z}$$

Posons $h=H_{\mathrm{ext}}/H_0$. Les valeurs extrêmes de $H/H_0$ sont $h+2$ et $h-2$. Ce ne sont donc pas les seuils du matériau qui bougent mais les instants auxquels on les atteint.

- **a : $h>1$.** Le minimum reste au-dessus de $-1$ ; la saturation négative disparaît.
- **b : $0<h<1$.** On conserve les deux saturations, mais la durée du quasi-palier positif de $B$ est plus grande que celle du négatif.
- **c : $-1<h<0$.** On conserve les deux saturations, avec un quasi-palier négatif plus long.
- **d : $h<-1$.** Le maximum reste en dessous de $+1$ ; la saturation positive disparaît.

La figure C montre deux quasi-paliers de $B$, avec un palier positif plus long que le négatif. Cela donne **la réponse b, $0<H_{\mathrm{ext}}<H_0$**. Sur la première demi-période, les deux sauts de tension se produisent après les repères $\pi/3$ et $2\pi/3$ de la figure B, ce qui confirme un décalage positif du champ.

### Q36

> [!INDICATION]
> Lire une phase à laquelle la valeur de $H$ est connue sans étalonnage de l'axe vertical : un changement de pente ou un passage de $B$ par zéro convient.

#### Solution

À une discontinuité de $u_s$, repérer sur $B$ s'il s'agit du seuil **positif** ($s=+1$) ou **négatif** ($s=-1$). Si la phase lue est $\theta_s$, l'égalité $sH_0=H_{\mathrm{ext}}+2H_0\cos\theta_s$ donne

$$\boxed{h=s-2\cos\theta_s}$$

Autre lecture possible : la loi d'aimantation considérée est sans hystérésis et passe par l'origine. Quand $B=0$, on a donc $H=0$ et $h=-2\cos\theta$ à cet instant. Avec plusieurs événements repérables, ces déterminations doivent être compatibles à l'incertitude de lecture près.

Sur la première demi-période de C, le premier saut se lit vers $\theta_s\simeq1{,}45\,\mathrm{rad}$ pour $s=+1$. Le rapport vaut alors environ $1-2\cos(1{,}45)\simeq0{,}76$. Au deuxième saut, vers $2{,}64\,\mathrm{rad}$ pour $s=-1$, on trouve $-1-2\cos(2{,}64)\simeq0{,}75$.

Le passage de $B$ par zéro vers $1{,}96\,\mathrm{rad}$ donne une estimation voisine. On retient **$H_{\mathrm{ext}}/H_0\simeq0{,}75$**.

### Q37

> [!INDICATION]
> Comparer les **variations** des coefficients quand le champ change, non leur taille à champ nul. Chercher ensuite quelle information disparaît si l'on ne garde que leur module.

> [!INDICATION]
> Pour tester une proportionnalité, retrancher le petit résidu à champ nul puis comparer l'effet d'un doublement du champ.

#### Solution

Entre le champ nul et $+H_0/10$, la partie imaginaire du fondamental passe de $-25{,}506$ à $-25{,}409$. Celle de **l'harmonique 2**, presque absente à champ nul par symétrie, passe de $0{,}006$ à $2{,}787$.

Pour ce changement de champ, le module de la variation du coefficient complexe vaut environ 2,78 pour l'harmonique 2. Parmi les autres coefficients, la variation la plus forte est d'environ 0,46 pour l'harmonique 5. Il faut donc mesurer **$A_2$ à la fréquence $2f_1$**.

La phase de cette composante est inversée à peu près de $\pi$ entre $+H_0/10$ et $-H_0/10$ : la partie imaginaire prend alors la valeur $-2{,}775$ au lieu de $+2{,}787$. **Le signe du champ est accessible** avec une référence temporelle prise sur l'excitation. Un affichage du module du spectre ne fournirait pratiquement que $|H_{\mathrm{ext}}|$.

Enfin, en notant $h=H_{\mathrm{ext}}/H_0$, le taux de variation de la partie imaginaire corrigée du résidu à zéro est

$$
\begin{aligned}
\frac{2{,}787-0{,}006}{0{,}1}&=27{,}81,\\
\frac{5{,}458-0{,}006}{0{,}2}&=27{,}26 .
\end{aligned}
$$

Ces deux sensibilités, dans les unités du tableau par unité de $h$, diffèrent d'environ 2 %. **Un étalonnage linéaire local est pertinent, la proportionnalité exacte ne l'est pas.**

### Q38

> [!INDICATION]
> Le champ qui aimante effectivement le barreau n'est pas le champ qui existerait sans lui. Écrire la loi linéaire avec le bon champ, puis résoudre une équation en $H_r$.

#### Solution

Le modèle de barreau fini introduit un champ de démagnétisation $-4\pi\alpha M$. L'aimantation répond au champ résultant dans le matériau, donc $M=(\mu_r-1)H_r$. En remplaçant dans $H_r=H_{\mathrm{ext}}-4\pi\alpha M$ et en regroupant les termes dépendant de $H_r$,

$$\boxed{H_r=\frac{H_{\mathrm{ext}}}{1+4\pi\alpha(\mu_r-1)}}$$

Pour un champ appliqué mesuré en teslas dans l'air, la conversion est $H_{\mathrm{ext}}=B_{\mathrm{ext}}/\mu_0$. D'où

$$\boxed{H_r=\frac{B_{\mathrm{ext}}}{\mu_0[1+4\pi\alpha(\mu_r-1)]}}$$

Le signe « plus » du dénominateur est important : **le champ démagnétisant réduit le champ interne**. Lorsque $\alpha$ tend vers zéro, on retrouve le modèle sans correction.

### Q39

> [!INDICATION]
> Calculer le bruit en unités de champ d'excitation. Appliquer la marge de détection dans ces unités, puis utiliser Q38 en sens inverse.

> [!INDICATION]
> L'abscisse à chercher sur l'abaque est un rapport de dimensions ; l'ordonnée à introduire dans la formule est $\alpha$, pas son logarithme.

#### Solution

Avec les caractéristiques de l'excitation, la densité de spires est $n=646/(13{,}0\times10^{-3}\,\mathrm m)\simeq4{,}97\times10^4\,\mathrm{m^{-1}}$. Le bruit donné correspond donc à

$$H_b=n i_b\simeq2{,}73\times10^{-3}\,\mathrm{A\,m^{-1}}.$$

« Dépasse de 10 % » place la valeur seuil de $|H_r|$ à **$1{,}10H_b$**, non à $0{,}10H_b$. Il faut ensuite remonter au champ extérieur :

$$B_{\min}=1{,}10\,\mu_0H_b[1+4\pi\alpha(\eta)(\mu_r-1)].$$

Les unités de longueur s'annulent dans $\eta=13{,}0/2{,}25\simeq5{,}78$. Sur la figure 13, cette abscisse est à environ 76 % du chemin de 1 à 10 sur l'échelle logarithmique. On lit $\alpha\simeq3{,}8\times10^{-3}$ sur la courbe.

Le facteur de correction vaut alors environ $192$. En prenant $1{,}10\,\mu_0H_b\simeq3{,}79\,\mathrm{nT}$, on obtient

$$\boxed{B_{\min}\simeq7{,}3\times10^{-7}\,\mathrm T}$$

Le seuil est de l'ordre de **$0{,}7\,\mu\mathrm T$**. La correction est importante malgré la petite valeur d'$\alpha$, car elle est multipliée par la forte susceptibilité $\mu_r-1$.

## Bilan

Trois vérifications sont transposables à d'autres sujets :

1. **Identifier ce qui est imposé et ce qui est mesuré.** Dans l'impédancemètre, abaisser la résistance de référence diminue la tension demandée à l'ALI, pas le courant dans l'impédance. À vide, un courant de port nul n'implique pas non plus un courant nul dans chaque branche interne.
2. **Traduire les mots en conditions physiques.** Un bout libre impose une contrainte nulle ; une aimantation saturée impose $\dot M=0$, pas $\dot B=0$. Ces deux distinctions suffisent à retrouver respectivement la phase de réflexion et la faible tension résiduelle du fluxgate.
3. **Contrôler une interprétation par une seconde grandeur.** L'aire du cycle retrouve la puissance déduite de l'impédance ; $U_{\mathrm{eff}}^2/R$ teste la puissance de sortie piézoélectrique ; la phase de la deuxième harmonique distingue deux champs que son module ferait confondre.

Pour reprendre l'épreuve, les points de cours les plus utiles sont les conventions de phase et de puissance, les théorèmes d'Ampère et de Faraday, et les conditions aux limites d'une onde longitudinale.
