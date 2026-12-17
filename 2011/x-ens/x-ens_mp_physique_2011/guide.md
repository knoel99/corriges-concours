# X-ENS MP — Physique 2011 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Un champ magnétique de quelques dizaines de microteslas peut faire basculer l’aimantation d’un échantillon placé dans un champ de plus d’un tesla. Le problème d’**imagerie par résonance magnétique** explique comment s’accumulent les effets de cette faible excitation et comment on mesure ensuite la perte de l’aimantation transversale.

L’épreuve dure **quatre heures, sans calculatrice**. Elle comporte 36 questions. Les titres Q1 à Q36 permettent de passer d’une version à l’autre, et chaque solution reprend son numéro dans l’énoncé. Les durées suivantes réservent un quart d’heure à la relecture.

- **I · Q1 à Q10 (55 min)** — Exploiter les symétries, calculer les pertes et corriger les effets de bord.
- **II · Q11 à Q16 (35 min)** — Relier la dynamique des électrons aux équations de Maxwell.
- **III · Q17 à Q25 (55 min)** — Calculer une moyenne d’orientation et identifier deux mouvements de rotation.
- **IV · Q26 à Q36 (80 min)** — Changer de repère, suivre les impulsions et interpréter la relaxation.

**Pour organiser la recherche.** Les questions I.10 et IV.9 demandent le plus de soin. En cas de difficulté à la fin de I, reprendre directement à II.1. Les questions III.1 à III.4, IV.5 et IV.6 sont accessibles indépendamment de la plupart des calculs longs. Garder les valeurs littérales avant d’arrondir les résultats à un chiffre significatif.

**Pour vérifier le sens des rotations.** Le repère est direct. On travaille avec une pulsation algébrique autour de $Oz$ et une fréquence positive. Au début de chaque impulsion, déterminer le sens de la dérivée de l’aimantation avant de dessiner sa trajectoire.

## I. Production de champs magnétiques intenses et homogènes

Le premier objectif est de déterminer ce qu’imposent les symétries seules. Il faut ensuite distinguer les résultats du solénoïde infini de ceux qui restent valables près du centre d’une bobine courte.

**Rappel de cours.** En magnétostatique, la circulation de $\vec B$ sur un contour orienté vaut $\mu_0$ fois le courant enlacé. Le flux à travers une surface fermée est toujours nul. On peut utiliser ces deux lois sous forme locale, y compris dans le trou de la bobine où le champ existe en l’absence de courant.

### Q1
> [!INDICATION]
> Fixer un point hors de l’axe et considérer le plan qui contient ce point et l’axe. Comment la réflexion traite-t-elle les composantes tangentielle et normale du courant ?

> [!INDICATION]
> Composer ensuite deux réflexions dans deux plans méridiens différents.

#### Solution

**I.1 — Courant.** Soit $s$ la réflexion par rapport à un plan méridien. L’antisymétrie s’écrit $\vec j(sM)=-s(\vec j(M))$. En un point de ce plan, le courant lui est donc normal. De plus, deux réflexions successives donnent une rotation quelconque autour de $Oz$, sous laquelle la distribution est invariante. Ainsi, pour $r>0$,

$$\boxed{\vec j(M)=j_\theta(r,z)\,\vec e_\theta}.$$

Les composantes radiale et axiale sont nulles. Sur l’axe, le courant doit être nul puisqu’il est normal à tous les plans méridiens. Réciproquement, une telle distribution vérifie l’antisymétrie demandée, car la réflexion inverse l’orientation azimutale.

**Vérification de la réciproque.** La réflexion envoie le vecteur radial sur celui du point image et conserve $\vec e_z$. Puisque $\vec e_\theta=\vec e_z\wedge\vec e_r$, le vecteur azimutal réfléchi vaut l’opposé de celui du point image. Le coefficient $j_\theta(r,z)$ n’a pas changé. On retrouve bien le signe moins exigé pour le courant.

> [!METHODE]
> Une condition portant sur tous les plans donne deux informations distinctes. Le plan passant par le point fixe la direction locale. La composition des réflexions permet de comparer deux points.

### Q2
> [!INDICATION]
> Pour trouver la parité du champ, se rappeler comment se transforme un produit vectoriel dans une réflexion.

#### Solution

**I.2 — Champ.** Le champ magnétique est un vecteur axial. Le changement de signe associé à la réflexion compense celui de l’antisymétrie des courants. On a donc $\vec B(sM)=s(\vec B(M))$. Le champ appartient au plan méridien du point considéré et ses composantes sont indépendantes de $\theta$ par invariance de révolution.

$$\boxed{\vec B(M)=B_r(r,z)\,\vec e_r+B_z(r,z)\,\vec e_z}.$$

Sur l’axe, le champ est parallèle à $Oz$.

Pour une réflexion $s$, le produit vectoriel de deux vecteurs polaires vérifie

$$s(\vec a)\wedge s(\vec b)=-s(\vec a\wedge\vec b).$$

C’est l’origine du signe supplémentaire pour un vecteur axial. En particulier, si le champ avait une composante azimutale au point fixe du plan, la réflexion devrait à la fois l’inverser et la conserver.

> [!PIEGE]
> L’invariance par rotation autour de l’axe autorise une composante radiale hors de l’axe. Il faudra une hypothèse de plus pour l’éliminer dans l’alésage.

### Q3
> [!INDICATION]
> Quelle invariance supplémentaire acquiert-on si l’on néglige les deux extrémités ?

> [!INDICATION]
> Fermer une surface cylindrique coaxiale pour traiter la composante radiale. Pour la composante axiale, utiliser un rectangle dans un plan méridien.

#### Solution

**I.3 — Solénoïde long.** Loin des extrémités, on néglige les variations en $z$. Le flux à travers un cylindre coaxial est nul et les flux des bases se compensent, donc $B_r=0$. La projection azimutale de l’équation de Maxwell-Ampère donne

$$-\frac{\mathrm d B_z}{\mathrm dr}=\mu_0 j_\theta(r).$$

Le champ est constant dans chaque région sans courant. À l’extérieur, cette constante est nulle puisque le champ créé par la bobine tend vers zéro à grande distance radiale. En intégrant de $r$ à $R_2$ dans le bobinage, on trouve $B_z(r)=\mu_0j_\theta(R_2-r)$. Dans tout l’alésage $r<R_1$, le champ est **axial et uniforme**, de valeur algébrique au centre

$$\boxed{B_0=\mu_0j_\theta(R_2-R_1)}.$$

**Autre lecture par la circulation.** Prenons un rectangle de hauteur $h$, avec un grand côté dans l’alésage parcouru vers $+z$ et l’autre à l’extérieur. Sa normale orientée est $\vec e_\theta$. Les côtés radiaux ne contribuent pas. Le courant traverse une bande de hauteur $h$ et de largeur $R_2-R_1$, d’où

$$h(B_0-B_{\mathrm{ext}})=\mu_0j_\theta h(R_2-R_1).$$

La hauteur arbitraire disparaît. Le calcul montre aussi pourquoi seule l’épaisseur radiale du cuivre intervient dans le champ.

> [!PIEGE]
> Dans un solénoïde épais, préciser où l’on étudie le champ. Dans la région parcourue par le courant, il varie avec le rayon.

### Q4
> [!INDICATION]
> Partir de la puissance reçue par les charges d’un petit volume. Quel est le volume effectivement occupé par le cuivre ?

#### Solution

**I.4 — Effet Joule.** La puissance volumique vaut $\vec j\cdot\vec E=j_\theta^2/\sigma$. Elle est constante dans le volume conducteur $V=\pi L(R_2^2-R_1^2)$. Ainsi

$$P_J=\frac{\pi L}{\sigma}(R_2^2-R_1^2)j_\theta^2.$$

À champ fixé, le carré de la densité de courant fait intervenir le carré de l’épaisseur au dénominateur. Une puissance de l’épaisseur se simplifie grâce à la factorisation

$$R_2^2-R_1^2=(R_2-R_1)(R_2+R_1).$$

En éliminant $j_\theta$ à l’aide de I.3, on obtient

$$\boxed{P_J=\frac{\pi L B_0^2}{\sigma\mu_0^2}\,\frac{R_2+R_1}{R_2-R_1}}.$$

### Q5
> [!INDICATION]
> Repérer ce qui doit rester constant lorsque l’on modifie l’alésage. Étudier ensuite un seul facteur de la puissance.

#### Solution

**I.5 — Rayon intérieur.** À $R_2$ fixé, le facteur géométrique a pour dérivée

$$\frac{\partial}{\partial R_1}\left(\frac{R_2+R_1}{R_2-R_1}\right)=\frac{2R_2}{(R_2-R_1)^2}.$$

Elle est strictement positive. Il faut **choisir le plus petit rayon intérieur compatible avec le passage de l’échantillon**. Pour un cylindre creux, la borne inférieure correspond à la limite $R_1\to0$.

Si l’alésage s’approche du bord extérieur, le volume conducteur tend vers zéro. Pour garder le champ fixé, la densité de courant diverge comme l’inverse de l’épaisseur. Son carré croît assez vite pour que la puissance totale diverge elle aussi.

> [!PIEGE]
> Garder la même densité de courant quand on retire du cuivre reviendrait à diminuer le champ produit.

### Q6
> [!INDICATION]
> Passer à la limite géométrique de I.5. Dans les données, repérer un quotient où les mantisses se simplifient.

#### Solution

**I.6 — Ordre de grandeur des pertes.** Le facteur géométrique est au moins égal à l’unité, d’où

$$P_J\geqslant P_{\mathrm{inf}}.$$

$$P_{\mathrm{inf}}=\frac{\pi L}{\sigma}\left(\frac{B_0}{\mu_0}\right)^2.$$

Avec le cuivre et le champ de $1{,}3\,\mathrm T$, le rapport $B_0/\mu_0$ vaut $10^6\,\mathrm{A\,m^{-1}}$. Pour une longueur de $1\,\mathrm m$,

$$\boxed{P_{\mathrm{inf}}\simeq 5\times10^4\,\mathrm W}.$$

C’est la puissance d’environ **cinquante radiateurs de 1 kW**, avant même de ménager un alésage utile.

**Calcul sans calculatrice.** Le carré du rapport champ sur perméabilité fournit $10^{12}$ en unités SI. En divisant par la conductivité, il reste un facteur $10^5/6$ à multiplier par $\pi$. Prendre $\pi$ voisin de 3 suffit pour l’arrondi demandé.

> [!METHODE]
> La comparaison à un appareil familier doit préciser la puissance choisie pour cet appareil. Ici le kilowatt sert de référence.

### Q7
> [!INDICATION]
> Si l’on double la masse d’un conducteur et qu’on lui fournit la même énergie, comment varie sa température ?

> [!INDICATION]
> Écrire un bilan d’énergie sur un temps assez court pour négliger les échanges avec l’extérieur.

#### Solution

**I.7 — Échauffement.** À champ et rayon intérieur fixés, la puissance dissipée par unité de volume est

$$\frac{P_J}{V}=\frac{B_0^2}{\sigma\mu_0^2(R_2-R_1)^2}.$$

Pour une capacité thermique volumique $c_V$, en négligeant les pertes thermiques pendant une durée $\Delta t$ et en gardant les propriétés du cuivre constantes,

$$\Delta T\simeq\frac{P_J\,\Delta t}{Vc_V}.$$

Il faut donc **choisir le plus grand rayon extérieur possible** à $R_1$ fixé. Doubler l’épaisseur du bobinage divise l’échauffement initial par quatre. Le coût et la masse de cuivre augmentent et l’approximation du solénoïde long exige $R_2\ll L$. Même en augmentant le volume, la puissance totale reste au-dessus de la borne de I.6. La température en régime permanent dépend du refroidissement.

**Rappel de cours.** La capacité thermique du bobinage homogène est $Vc_V$. Pour une élévation de température uniforme et de faibles variations des propriétés du matériau, le premier principe s’écrit

$$Vc_V\,\frac{\mathrm d T}{\mathrm dt}=P_J-P_{\text{évacuée}}.$$

Au départ, si le bobinage est à la température du milieu extérieur, le flux thermique échangé est négligeable. En régime permanent, le membre de gauche s’annule et il faudrait connaître la puissance évacuée en fonction de la température.

> [!METHODE]
> Distinguer la chaleur produite dans tout l’objet de la chaleur reçue par unité de volume. Dans la limite formelle où les deux rayons augmentent à rapport fixé, la première reste constante à durée fixée et la seconde diminue.

### Q8
> [!INDICATION]
> Décomposer la tangente à une hélice. Pour ajouter une seconde couche, réfléchir séparément au sens de progression axiale et au sens d’enroulement.

#### Solution

**I.8 — Réalisation du bobinage.** Le fil décrit une hélice de pas non nul. Le courant a une composante axiale, et la position des fils à $z$ fixé dépend de l’azimut. Les raccordements rompent aussi la symétrie.

On utilise **beaucoup de spires fines et jointives**, de pas très petit devant leur circonférence. On bobine les couches successives en aller-retour, en conservant le même sens de circulation autour de l’axe. Les courants axiaux se compensent alors en moyenne et les contributions azimutales s’ajoutent. On rapproche les fils d’alimentation et de retour.

Sur une spire de rayon $r$ et de pas axial signé $h$, le fil avance de $h$ pendant que sa projection sur le plan transverse parcourt $2\pi r$. L’angle $\alpha$ de la tangente avec le plan transverse vérifie

$$\tan\alpha=\frac{h}{2\pi r}.$$

La petitesse de cette quantité justifie localement le modèle de courants circulaires. Le lissage des spires discrètes est pertinent si le point d’observation est éloigné du fil à l’échelle du pas.

### Q9
> [!INDICATION]
> Déplacer le point d’observation du centre vers l’un des bouts. Comparer les distances aux spires, puis utiliser la symétrie par rapport au milieu.

> [!INDICATION]
> Quel est le premier terme non constant du développement d’une fonction paire au voisinage de zéro ?

#### Solution

**I.9 — Effets de bord.** On place l’origine au milieu du solénoïde et on prend $B_0>0$. À chaque rayon, le champ axial d’une spire décroît avec la distance à son plan. Au centre d’un empilement uniforme, les spires proches contribuent des deux côtés. En allant vers un bout, on perd une partie de ces contributions au profit de spires plus éloignées. Le profil axial est **pair, maximal au centre, puis décroissant vers zéro de chaque côté**.

```text
    Bobinage uniforme             Bobinage compensé
 Bz ↑                          Bz ↑
    │        ╭───╮                │      ╭───────╮
    │      ╭─╯   ╰─╮              │     ╭╯       ╰╮
    │   ╭──╯       ╰──╮           │  ╭──╯         ╰──╮
    │───╯             ╰───        │──╯               ╰──
    └─────────0──────────→ z      └─────────0──────────→ z
    spires ▒▒▒▒▒▒▒▒               spires █▓▒▒▒▒▓█
```

On **renforce symétriquement les spires vers les deux bouts**, à distance suffisante du centre, ou on allège le bobinage central. La pente en zéro est déjà nulle par parité. On règle les enroulements de correction pour annuler aussi la courbure en zéro.

**Lecture du croquis.** Les zones plus foncées figurent une densité de spires plus élevée. Deux bobines auxiliaires symétriques peuvent apporter relativement plus de champ hors du centre qu’au centre. Il faut choisir leur espacement pour que leur courbure axiale au milieu soit de signe opposé à celle de la bobine initiale. Si le terme quadratique est annulé, le premier écart permis par la parité est d’ordre quatre.

### Q10
> [!INDICATION]
> Écrire les équations de Maxwell dans le volume occupé par l’échantillon. Quelles composantes restent après I.2 ?

> [!INDICATION]
> Suivre un diamètre de part et d’autre de l’axe. Utiliser la parité des composantes dans une base cartésienne fixe avant de développer en puissances de $r$.

#### Solution

**I.10 — Champ au voisinage de l’axe.** Posons $b(z)=B_z(0,z)$. Dans l’alésage, sans courant, la divergence et le rotationnel du champ sont nuls. Compte tenu de I.2,

$$\partial_r(r B_r)=-r\,\partial_z B_z,$$

$$\partial_r B_z=\partial_z B_r.$$

Le champ est régulier sur l’axe. En traversant l’axe selon un diamètre, la composante axiale est paire et la composante portée par le diamètre est impaire. Écrivons donc

$$B_r(r,z)=a(z)r+O(r^3),$$

$$B_z(r,z)=b(z)+c(z)r^2+O(r^4).$$

L’identification des termes en $r$ dans la première équation donne $2a=-b'$. Dans la seconde, elle donne $2c=a'$. Par suite,

$$\boxed{B_r(r,z)=-\frac r2 b'(z)+O(r^3)},$$

$$\boxed{B_z(r,z)=b(z)-\frac{r^2}{4}b''(z)+O(r^4)}.$$

Sur un segment intérieur à l’intervalle étudié, les dérivées sont bornées. L’écart transversal tend donc uniformément vers zéro avec $r$, et la correction axiale est d’ordre $r^2$. Le champ reste **quasiment uniforme dans un tube suffisamment étroit** autour du segment. Si le profil axial est constant, les deux premiers termes correctifs s’annulent.

**Contrôle sur un segment entier.** La quasi-constance de $b$ ne donne à elle seule aucune valeur numérique pour ses dérivées. On peut quantifier le raisonnement sans hypothèse sur leur petitesse. Intégrons la première équation de Maxwell depuis l’axe, en utilisant la régularité de $B_r$,

$$B_r(r,z)=-\frac1r\int_0^r u\,\partial_z B_z(u,z)\,\mathrm du.$$

Sur un petit cylindre fermé sans courant, notons $K_1$ et $K_2$ des majorants respectifs de $|\partial_z B_z|$ et $|\partial_z^2 B_z|$. L’intégrale donne $|B_r|\leq K_1 r/2$. En la dérivant en $z$, on obtient de même $|\partial_z B_r|\leq K_2 r/2$. Intégrons alors la seconde équation sur le rayon,

$$|B_z(r,z)-b(z)|\leq\frac{K_2 r^2}{4}.$$

Pour garantir une tolérance donnée, on retranche d’abord l’écart déjà présent sur l’axe. On peut rendre les deux erreurs supplémentaires inférieures à la marge restante en réduisant le rayon du tube.

> [!PIEGE]
> Connaître le champ sur l’axe ne fixe aucune taille chiffrée pour le volume homogène si l’on ignore la tolérance admise et les variations spatiales du champ.

## II. Utilisation de supraconducteurs

La question centrale est de savoir ce que la disparition des pertes permet d’affirmer sur le champ à l’intérieur d’un matériau. Les trois premières questions portent sur son évolution. La question II.5 introduit une hypothèse supplémentaire sur le champ lui-même.

**Rappel de cours.** Pour des porteurs identiques de charge $q$, de densité $n$ et de vitesse moyenne $\vec v$, la densité de courant vaut $nq\vec v$. Le signe de la charge intervient à la fois dans le courant et dans la force électrique.

### Q11
> [!INDICATION]
> Écrire la deuxième loi de Newton pour un seul porteur. Quel terme usuel du modèle d’un conducteur résistif serait incompatible avec l’absence de dissipation ?

#### Solution

**II.1 — Électron libre.** Dans le modèle proposé, la seule force est la force électrique. Pour un électron initialement au repos,

$$\boxed{m_e\frac{\mathrm d\vec v}{\mathrm dt}=-e\vec E}.$$

Le champ étant constant, l’intégration donne

$$\vec v(t)=-\frac{et}{m_e}\vec E.$$

La vitesse initiale fixe la constante d’intégration. Le signe obtenu signifie que la vitesse acquise par un électron est opposée au champ électrique. Dans ce modèle idéal, la mise en mouvement se poursuit tant que le champ est appliqué.

### Q12
> [!INDICATION]
> Relier le courant à la vitesse de l’électron avant de dériver. Tenir compte de la charge des porteurs dans chacune des deux relations.

#### Solution

**II.2 — Courant.** La densité volumique de charge mobile est $-ne$. En dérivant $\vec j=-ne\vec v$ à densité constante, on trouve

$$\boxed{\frac{\partial\vec j}{\partial t}=\frac{ne^2}{m_e}\vec E}.$$

Un courant déjà établi persiste lorsque le champ électrique s’annule.

**Bilan d’énergie.** En multipliant l’équation de II.1 par $n\vec v$ au sens du produit scalaire, on obtient

$$\vec j\cdot\vec E=\frac{\partial}{\partial t}\left(\frac{nm_e v^2}{2}\right).$$

La puissance électrique fournie pendant la mise en mouvement accroît l’énergie cinétique collective des porteurs. Cela explique comment un courant peut subsister sans apport d’énergie une fois le champ électrique coupé.

### Q13
> [!INDICATION]
> Partir de l’équation de Maxwell qui relie le champ magnétique au courant. Comment faire apparaître la grandeur calculée en II.2 ?

> [!INDICATION]
> Choisir l’opérateur spatial qui permet ensuite d’éliminer le champ électrique à l’aide de la loi de Faraday.

#### Solution

**II.3 — Évolution du champ.** Dans l’approximation des régimes quasi-stationnaires magnétiques, on néglige le courant de déplacement. Les équations de Maxwell-Ampère et de Maxwell-Faraday s’écrivent

$$\vec\nabla\times\vec B=\mu_0\vec j,$$

$$\vec\nabla\times\vec E=-\partial_t\vec B.$$

Prenons le rotationnel de la première, puis dérivons par rapport au temps. En appliquant localement II.2 avec $n$ uniforme, il vient

$$\partial_t\bigl(\vec\nabla\times(\vec\nabla\times\vec B)\bigr)=\frac{\mu_0ne^2}{m_e}\,\vec\nabla\times\vec E.$$

La seconde équation donne finalement

$$\boxed{\partial_t\left(\vec\nabla\times(\vec\nabla\times\vec B)+\frac{\vec B}{\lambda^2}\right)=\vec 0},$$

$$\boxed{\lambda=\sqrt{\frac{m_e}{\mu_0ne^2}}}.$$

La quantité entre parenthèses est indépendante du temps. Sa valeur peut dépendre du point.

**Contrôle des dimensions.** Un rotationnel apporte l’inverse d’une longueur. Après deux rotationnels, le coefficient multiplicatif de $\vec B$ dans la parenthèse doit donc avoir la dimension de l’inverse d’une longueur au carré. Cela identifie sans ambiguïté le sens du quotient dans $\lambda$.

> [!PIEGE]
> Une dérivée temporelle nulle laisse libre une constante d’intégration en chaque point. Prendre cette constante nulle exige une condition supplémentaire.

### Q14
> [!INDICATION]
> Mettre au carré la charge en traitant séparément la mantisse et la puissance de dix. Écrire ensuite le quotient sous la racine avec une puissance de dix paire.

#### Solution

**II.4 — Longueur caractéristique.** Pour $n=10^{28}\,\mathrm{m^{-3}}$, l’expression précédente donne, en unités SI,

$$\lambda=\sqrt{\frac{9{,}1\times10^{-31}}{1{,}3\times10^{-6}\times10^{28}\times(1{,}6\times10^{-19})^2}}\ \mathrm m.$$

Le produit $\mu_0ne^2$ est de l’ordre de $3{,}3\times10^{-16}$ en unités SI. La division donne environ $0{,}27\times10^{-14}\,\mathrm{m^2}$ pour $\lambda^2$. La racine de $0{,}27$ est voisine de $1/2$.

$$\boxed{\lambda\simeq 5\times10^{-8}\,\mathrm m}.$$

La longueur de pénétration est de l’ordre de 50 nm.

### Q15
> [!INDICATION]
> Le formulaire simplifie le double rotationnel grâce à l’une des équations de Maxwell. Combien de variables spatiales subsistent ici ?

> [!INDICATION]
> Utiliser deux informations différentes pour fixer les constantes d’intégration, l’une à la surface et l’autre en profondeur.

#### Solution

**II.5 — Effet Meissner.** L’équation (2) impose que la quantité indépendante du temps de II.3 soit nulle. Comme $\vec\nabla\cdot\vec B=0$, l’identité du formulaire ramène le double rotationnel à $-\Delta\vec B$. Dans le demi-espace $x>0$,

$$\frac{\mathrm d^2\vec B}{\mathrm dx^2}=\frac{\vec B}{\lambda^2}.$$

La solution générale est la somme d’un terme en $e^{x/\lambda}$ et d’un terme en $e^{-x/\lambda}$. La condition de champ borné à l’infini élimine le premier. Les courants étant répartis en volume, sans nappe singulière en $x=0$, le champ y est continu. La valeur extérieure fixe donc

$$\boxed{\vec B(x)=B_0 e^{-x/\lambda}\vec e_z}.$$

Le champ ne pénètre de façon appréciable que sur quelques longueurs $\lambda$. À l’échelle d’un échantillon macroscopique, **le cœur du supraconducteur est pratiquement dépourvu de champ**, ce qui rend compte de l’effet Meissner.

**Raccordement à l’interface.** La composante normale du champ magnétique est continue par conservation du flux. Pour une composante tangentielle, on applique le théorème d’Ampère à un rectangle qui chevauche la surface. Quand sa hauteur selon $x$ tend vers zéro, un courant volumique borné donne un courant enlacé tendant vers zéro. Les deux circulations tangentielles se compensent donc. Cela justifie l’utilisation de $B_0$ à l’intérieur, juste après l’interface.

> [!METHODE]
> La figure 1 montre des lignes qui traversent la boule au-dessus de la température critique, puis la contournent en dessous. Le calcul dans un demi-espace décrit localement la pénétration du champ près d’une surface plane. Il ne donne pas la forme extérieure des lignes autour d’une sphère.

### Q16
> [!INDICATION]
> Écrire la composante du rotationnel contenant la dérivée de $B_z$ par rapport à $x$. Vérifier son signe dans la base directe.

#### Solution

**II.6 — Courant d’écrantage.** Pour un champ suivant $Oz$ ne dépendant que de $x$, l’équation de Maxwell-Ampère donne

$$\mu_0\vec j=-\frac{\mathrm d B_z}{\mathrm dx}\vec e_y.$$

On obtient donc

$$\boxed{\vec j(x)=\frac{B_0}{\mu_0\lambda}e^{-x/\lambda}\vec e_y}.$$

Ce courant parallèle à la surface se concentre sur la même épaisseur que le champ.

**Vérification intégrale.** Additionner les courants sur toute l’épaisseur donne le courant par unité de largeur qui serait porté par une nappe équivalente à l’échelle macroscopique,

$$\int_0^{+\infty}\vec j(x)\,\mathrm dx=\frac{B_0}{\mu_0}\vec e_y.$$

Ce résultat, exprimé en ampères par mètre, est indépendant de $\lambda$. Si la profondeur de pénétration est divisée par deux, la densité de courant en surface double.

## III. Moments magnétiques et aimantation

Cette partie pose deux questions différentes. Comment les orientations se répartissent-elles à l’équilibre ? Comment évolue ensuite un moment individuel soumis à un couple ? Le premier calcul porte sur une population, le second sur un mouvement.

**Rappel de cours.** Une densité de probabilité sur les directions s’intègre sur la sphère unité. Pour calculer une moyenne vectorielle, choisir d’abord l’axe qui rend la loi invariante par rotation. Les composantes moyennes perpendiculaires à cet axe s’annulent alors par symétrie.

### Q17
> [!INDICATION]
> Retrouver l’énergie d’un dipôle dans un champ uniforme. Quelle orientation correspond à la position stable ?

#### Solution

**III.1 — Énergie d’interaction.** En choisissant l’énergie nulle lorsque le dipôle est perpendiculaire au champ, on a

$$\boxed{U=-\vec\mu\cdot\vec B_0}.$$

Le minimum $U_{\min}=-\mu B_0$ correspond au moment parallèle au champ, de même sens. Le maximum $U_{\max}=+\mu B_0$ correspond au sens opposé. Pour $B_0=1{,}5\,\mathrm T$,

$$\boxed{U_{\min}\simeq-2\times10^{-26}\,\mathrm J},$$

$$\boxed{U_{\max}\simeq+2\times10^{-26}\,\mathrm J}.$$

Le produit $\mu B_0$ a bien la dimension d’une énergie puisque le moment est donné en joules par tesla. L’énergie minimale doit être atteinte pour l’orientation favorisée par le champ. Ce contrôle fixe le signe du produit scalaire.

### Q18
> [!INDICATION]
> Repérer le rôle du quotient de l’énergie par l’énergie thermique. Chercher un autre système dont les états sont pondérés par le même facteur.

#### Solution

**III.2 — Distribution des orientations.** Il s’agit de la **loi de Boltzmann**, rencontrée par exemple pour la répartition des molécules d’une atmosphère isotherme dans le champ de pesanteur. À angle solide élémentaire fixé, la probabilité est maximale lorsque l’énergie est minimale. La direction la plus probable est donc **celle de $+\vec e_z$**.

Dans l’exemple de l’atmosphère, l’énergie potentielle d’une molécule de masse $m$ à l’altitude $z$ vaut $mgz$. À température uniforme, le facteur de pondération est $e^{-mgz/(k_BT)}$. L’altitude est ici remplacée par une direction et l’énergie de pesanteur par l’énergie magnétique.

> [!PIEGE]
> On compare deux petites portions de sphère de même aire. Une direction exacte a une probabilité nulle dans une loi continue. Le maximum porte sur la densité par unité d’angle solide.

### Q19
> [!INDICATION]
> Sur la sphère unité, dessiner un petit rectangle limité par deux méridiens et deux parallèles. Quel est le rayon du parallèle à la colatitude choisie ?

#### Solution

**III.3 — Coordonnées sphériques.** Soient $\theta$ l’angle de $\vec\mu$ avec $+\vec e_z$ et $\varphi$ son azimut. La projection sur l’axe polaire donne

$$\boxed{U=-\mu B_0\cos\theta}.$$

L’angle solide est l’aire correspondante sur la sphère unité. Les côtés élémentaires ont pour longueurs $\mathrm d\theta$ et $\sin\theta\,\mathrm d\varphi$, d’où

$$\boxed{\mathrm d^2\Omega=\sin\theta\,\mathrm d\theta\,\mathrm d\varphi}.$$

La colatitude varie de $0$ à $\pi$ et l’azimut de $0$ à $2\pi$.

En intégrant sur tous les azimuts, une bande de largeur $\mathrm d\theta$ a pour aire $2\pi\sin\theta\,\mathrm d\theta$. On retrouve l’aire totale de la sphère unité,

$$2\pi\int_0^\pi\sin\theta\,\mathrm d\theta=4\pi.$$

Les bandes proches de l’équateur occupent plus d’angle solide que celles proches des pôles. C’est la raison pour laquelle la loi de l’angle $\theta$ seul contient le facteur $\sin\theta$ même pour des orientations isotropes.

### Q20
> [!INDICATION]
> Quelle est la plus grande valeur de la quantité à négliger ? Utiliser la température absolue pour obtenir une borne indépendante de la direction.

#### Solution

**III.4 — Agitation thermique.** Pour toute orientation, $|U|/(k_BT)$ est majoré par

$$a=\frac{\mu B_0}{k_BT}.$$

Prenons $T=3\times10^2\,\mathrm K$ et le champ de III.1. Les mantisses de $\mu$ et $k_B$ sont identiques dans les données. En unités SI, il reste à multiplier $10^{-3}$ par le quotient de $1{,}5$ par $300$. On en déduit

$$\boxed{a\simeq5\times10^{-6}}.$$

L’approximation $|U|\ll k_BT$ est donc **excellente pour toutes les directions**.

### Q21
> [!INDICATION]
> Chaque composante de l’aimantation est une somme de variables aléatoires. Quel résultat probabiliste compare la moyenne de mesures indépendantes à leur espérance ?

#### Solution

**III.5 — Moyenne sur l’échantillon.** Dans le modèle de protons indépendants à l’équilibre, les moments ont tous la loi (3). La loi des grands nombres appliquée à chaque composante assure que la moyenne empirique $\vec M/N$ est proche de l’espérance d’un moment. Ainsi

$$\boxed{\vec M\simeq N\langle\vec\mu\rangle}.$$

Les écarts types des composantes de la somme sont au plus de l’ordre de $\mu\sqrt N$. Pour une bonne précision relative, ce terme doit être petit devant $N\|\langle\vec\mu\rangle\|$.

Pour le voir quantitativement, prenons la composante suivant $Oz$. Les variances de variables indépendantes s’ajoutent. Pour la moyenne empirique, il vient

$$\operatorname{Var}\left(\frac{M_z}{N}\right)=\frac{\operatorname{Var}(\mu_z)}{N}.$$

La valeur absolue de $\mu_z$ étant au plus $\mu$, l’écart type de la moyenne est au plus $\mu/\sqrt N$. Le même raisonnement s’applique aux deux autres composantes.

> [!PIEGE]
> Dans cet énoncé, l’aimantation désigne le moment magnétique total de l’échantillon. Une aimantation par unité de volume introduirait un facteur supplémentaire.

### Q22
> [!INDICATION]
> Développer séparément le poids d’une direction et la constante de normalisation. Quel terme change de signe si l’on inverse la direction du moment ?

> [!INDICATION]
> Pour la projection longitudinale, distinguer la moyenne du cosinus de celle de son carré. Laquelle peut subsister pour une répartition isotrope ?

#### Solution

**III.6 — Loi de Curie.** Avec le paramètre $a$ de III.4, le poids de Boltzmann se développe sous la forme

$$e^{a\cos\theta}=1+a\cos\theta+O(a^2).$$

L’intégrale du terme linéaire sur la sphère est nulle par symétrie entre hémisphères. Il vient $Z=4\pi+O(a^2)$ et, au premier ordre,

$$\boxed{\mathrm dp\simeq\frac{1+a\cos\theta}{4\pi}\,\mathrm d^2\Omega}.$$

La moyenne des composantes transversales est nulle par invariance en $\varphi$. La partie isotrope ne contribue pas non plus à la moyenne longitudinale. Il reste

$$\langle\mu_z\rangle\simeq\frac{\mu a}{2}\int_0^\pi\cos^2\theta\sin\theta\,\mathrm d\theta.$$

Le changement de variable $u=\cos\theta$ ramène le calcul à une intégrale élémentaire,

$$\int_{-1}^1 u^2\,\mathrm du=\frac{2}{3}.$$

Par conséquent,

$$\boxed{\langle\vec\mu\rangle\simeq\frac{\mu^2}{3k_BT}\vec B_0}.$$

Avec la définition de l’aimantation comme somme des moments, la loi de Curie s’écrit à cet ordre

$$\boxed{\vec M\simeq\frac{C}{T}\vec B_0},$$

$$\boxed{C=\frac{N\mu^2}{3k_B}}.$$

**Retrouver le facteur géométrique par symétrie.** Soit $\vec u=\vec\mu/\mu$. Dans la loi isotrope, les moyennes de $u_x^2$, $u_y^2$ et $u_z^2$ sont égales. Leur somme vaut 1 puisque le vecteur est unitaire. Chacune vaut donc $1/3$. Or le terme linéaire du poids apporte un facteur $a u_z$, à multiplier par la projection $\mu u_z$. C’est exactement la moyenne isotrope du carré qui intervient.

**Ordre de grandeur.** À la température de III.4, la polarisation moyenne $\langle\mu_z\rangle/\mu$ vaut environ $2\times10^{-6}$. La réponse mesurable vient du grand nombre de protons.

> [!METHODE]
> Quand une loi est donnée à un facteur près, développer aussi son intégrale. Ici l’annulation du terme impair explique pourquoi la normalisation garde sa valeur isotrope au premier ordre.

### Q23
> [!INDICATION]
> Le couple s’annule pour un dipôle aligné. Quel ordre des facteurs donne un couple de rappel pour une petite inclinaison depuis l’équilibre stable ?

#### Solution

**III.7 — Couple magnétique.** Le champ exerce sur le dipôle le couple

$$\boxed{\vec\Gamma=\vec\mu\wedge\vec B_0}.$$

Il est nul pour les deux orientations colinéaires au champ.

En coordonnées angulaires, la composante du couple associée à une augmentation de $\theta$ vaut $-\mathrm dU/\mathrm d\theta$. On trouve $-\mu B_0\sin\theta$, ce qui confirme le signe du couple pour une petite inclinaison positive.

### Q24
> [!INDICATION]
> Sur quel vecteur le théorème du moment cinétique porte-t-il ? Utiliser ensuite la proportionnalité donnée dans l’énoncé.

> [!INDICATION]
> Comparer l’équation à la dérivée d’un vecteur entraîné en rotation. Dans quel ordre doit-on écrire le produit vectoriel ?

#### Solution

**III.8 — Précession de Larmor.** Le théorème du moment cinétique impose $\mathrm d\vec S/\mathrm dt=\vec\Gamma$. Comme $\vec\mu=\gamma\vec S$ et $\gamma=2\mu/\hbar$, il vient

$$\frac{\mathrm d\vec\mu}{\mathrm dt}=\gamma\vec\mu\wedge\vec B_0.$$

En inversant l’ordre du produit vectoriel, on reconnaît l’équation d’une rotation uniforme,

$$\frac{\mathrm d\vec\mu}{\mathrm dt}=\vec\omega_0\wedge\vec\mu,$$

$$\vec\omega_0=-\gamma\vec B_0.$$

La norme et la projection de $\vec\mu$ sur $Oz$ sont constantes. Son extrémité décrit donc un cercle autour de l’axe, réduit à un point en cas d’alignement. La pulsation algébrique est

$$\boxed{\omega_0=-\gamma B_0}.$$

Pour $B_0=1{,}5\,\mathrm T$,

$$\boxed{\omega_0\simeq-4\times10^8\,\mathrm{rad\,s^{-1}}}.$$

**Contrôle du sens.** Imaginons qu’à un instant le moment pointe vers $+\vec e_x$. Son couple est alors dirigé comme $\vec e_x\wedge\vec e_z$, donc vers $-\vec e_y$. Vue depuis $+z$, la précession s’effectue dans le sens horaire. La fréquence d’une mesure périodique sera positive, mais ce sens doit être conservé pour choisir la rotation du repère de la partie IV.

> [!PIEGE]
> La valeur de $S$ est donnée en fonction de la constante de Planck réduite. Le facteur deux dans $\gamma$ vient de la valeur du spin.

### Q25
> [!INDICATION]
> Écrire la force sur un proton mobile, puis reprendre l’identification de la question précédente pour un vecteur différent. Quel facteur disparaît dans le rapport des deux pulsations ?

#### Solution

**III.9 — Mouvement cyclotron.** Pour un proton de charge $+e$, la force de Lorentz donne

$$\frac{\mathrm d\vec v}{\mathrm dt}=\left(-\frac{e}{m_p}\vec B_0\right)\wedge\vec v.$$

La vitesse, initialement perpendiculaire au champ, reste dans le plan transverse et garde sa norme. La trajectoire est circulaire, de pulsation algébrique

$$\boxed{\omega_c=-\frac{eB_0}{m_p}}.$$

Au même champ, $\omega_c\simeq-10^8\,\mathrm{rad\,s^{-1}}$. En effectuant le rapport avant arrondi,

$$\frac{\omega_0}{\omega_c}=\frac{2\mu m_p}{e\hbar},$$

$$\boxed{\frac{\omega_0}{\omega_c}\simeq 3}.$$

Les deux rotations ont **le même sens**. La précession du moment intrinsèque est environ trois fois plus rapide que la rotation orbitale.

On peut aussi retrouver la valeur absolue de la pulsation à partir de l’accélération normale. Si $R_c$ désigne le rayon du cercle, alors $m_p v^2/R_c=evB_0$. Le quotient $v/R_c$ est indépendant de la vitesse initiale. Il faut revenir au produit vectoriel pour obtenir le sens du mouvement.

> [!PIEGE]
> Dans le rapport de deux résultats, utiliser les expressions littérales. Diviser les deux valeurs déjà arrondies à un chiffre significatif donnerait ici un rapport trompeur.

## IV. Résonance magnétique

Jusqu’à IV.9, chaque groupe de protons soumis au même champ conserve la norme de son aimantation. En IV.10, la relaxation peut modifier cette norme. Le repère $R'$ tourne avec le champ auxiliaire. On conserve sa vitesse de rotation pendant les intervalles où ce champ est coupé.

**Rappel de cours.** Si un vecteur $\vec V$ vérifie $\dot{\vec V}=\vec\Omega\wedge\vec V$ avec $\vec\Omega$ constant, sa dérivée est orthogonale à $\vec V$ et à $\vec\Omega$. Sa norme et sa projection sur l’axe de rotation sont donc constantes. Pour construire le cercle décrit par sa pointe, on projette la position initiale sur cet axe. Le point projeté est le centre du cercle.

### Q26
> [!INDICATION]
> Reprendre l’équation dynamique d’un moment. À quelles conditions la somme sur les protons conserve-t-elle cette forme ?

#### Solution

**IV.1 — Équation collective.** Chaque moment obéit à l’équation de III.8 dans le champ total. Comme le champ et le rapport gyromagnétique sont communs à tous les protons, on peut sommer ces équations et factoriser le produit vectoriel.

$$\boxed{\frac{\mathrm d\vec M}{\mathrm dt}=(\vec\omega_0+\vec\omega_1(t))\wedge\vec M},$$

$$\boxed{\vec\omega_1(t)=-\gamma\vec B_1(t)}.$$

Le produit scalaire de la dérivée avec $\vec M$ est nul. La norme de l’aimantation est donc constante dans ce modèle.

Pour une région où tous les protons ressentent la même rotation $\vec\omega(t)$, la distributivité donne

$$\sum_i\vec\omega(t)\wedge\vec\mu_i=\vec\omega(t)\wedge\sum_i\vec\mu_i.$$

Lorsque le champ varie dans l’espace, en IV.8, ce calcul sera à refaire pour chaque région de champ uniforme. La somme des aimantations locales pourra alors changer de norme.

### Q27
> [!INDICATION]
> Écrire la dérivée d’un vecteur fixe dans le repère tournant, vue du laboratoire. En déduire le terme d’entraînement pour un vecteur quelconque.

> [!INDICATION]
> Exprimer ensuite les deux vecteurs de rotation dans la base mobile, en gardant le signe de la pulsation de Larmor.

#### Solution

**IV.2 — Repère tournant.** Les dérivées dans les repères $R$ et $R'$ vérifient

$$\left(\frac{\mathrm d\vec M}{\mathrm dt}\right)_R=\left(\frac{\mathrm d\vec M}{\mathrm dt}\right)_{R'}+\omega\vec u_Z\wedge\vec M.$$

Notons $\omega_1=\gamma B_1$ la norme de la vitesse angulaire due au champ auxiliaire et $\delta\omega=\omega-\omega_0$ le désaccord. Dans $R'$, le champ auxiliaire est porté par $\vec u_X$. L’équation devient

$$\boxed{\left(\frac{\mathrm d\vec M}{\mathrm dt}\right)_{R'}=\vec\Omega\wedge\vec M},$$

$$\boxed{\vec\Omega=-\omega_1\vec u_X-\delta\omega\,\vec u_Z}.$$

Le vecteur de rotation est constant dans ce repère tant que l’amplitude et la pulsation du champ tournant sont fixes.

**Contrôle par un cas simple.** Coupons l’excitation en gardant le repère en rotation. Vu du laboratoire, un moment précesse à $\omega_0$. Dans le repère tournant, son azimut est celui du laboratoire diminué de $\omega t$. Il doit donc précesser à $\omega_0-\omega$, ce qui vérifie le signe du terme longitudinal.

> [!PIEGE]
> La grandeur positive $\omega_1$ mesure la vitesse de rotation. Le vecteur associé au champ auxiliaire pointe dans le sens opposé à ce champ puisque le rapport gyromagnétique du proton est positif.

### Q28
> [!INDICATION]
> Tracer l’axe de rotation effective dans le plan $XZ$. Où se trouve le centre du cercle décrit par la pointe de l’aimantation ?

> [!INDICATION]
> Chercher une borne géométrique valable pendant une rotation complète. Elle doit rester valable même après un très grand nombre de tours.

#### Solution

**IV.3 — Sélectivité de la résonance.** Initialement, $\vec M_0=M_0\vec u_Z$ avec $M_0=CB_0/T$. La projection de $\vec M$ sur $\vec\Omega$ reste constante. Dans $R'$, son extrémité décrit donc un cercle de rayon

$$\rho=\frac{\|\vec\Omega\wedge\vec M_0\|}{\|\vec\Omega\|}.$$

La distance au point de départ ne dépasse pas le diamètre. Comme le point de départ appartient à $Oz$, la norme $M_\perp$ de la composante transversale est elle aussi majorée par ce diamètre. Ainsi, à tout instant,

$$\boxed{\frac{M_\perp}{M_0}\leqslant\frac{2\omega_1}{\sqrt{\omega_1^2+(\delta\omega)^2}}}.$$

Pour $|\delta\omega|\gg\omega_1$, les deux composantes transversales restent petites. Une bascule importante exige un désaccord de l’ordre de $\omega_1$ ou inférieur. C’est une plage très étroite puisque le rapport $\omega_1/|\omega_0|$ vaut $B_1/B_0$, très petit devant l’unité.

**Pourquoi le temps ne suffit-il pas hors résonance ?** Notons $\Omega=\|\vec\Omega\|$. La corde qui joint les positions initiale et courante de la pointe a pour longueur

$$\|\vec M(t)-\vec M_0\|=2\rho\,|\sin(\Omega t/2)|.$$

Attendre plus longtemps change le sinus, sans agrandir le cercle. À la résonance, l’axe effectif devient perpendiculaire à la position initiale et le cercle a pour rayon $M_0$.

> [!METHODE]
> Le critère à tester est le quotient de la valeur absolue du désaccord par la pulsation de bascule. Un désaccord très faible devant la pulsation de Larmor peut encore empêcher une bascule importante.

### Q29
> [!INDICATION]
> À la résonance, simplifier le vecteur de rotation dans $R'$. Calculer la direction de la vitesse initiale de la pointe.

> [!INDICATION]
> Pour passer au laboratoire, représenter le mouvement du plan contenant le cercle de bascule.

#### Solution

**IV.4 — Bascule à la résonance.** Pour $\omega=\omega_0$, la rotation dans $R'$ s’effectue autour de $-\vec u_X$. Initialement, la dérivée pointe vers $+\vec u_Y$. On en déduit

$$\boxed{\vec M(t)=M_0\bigl(\sin(\omega_1t)\,\vec u_Y(t)+\cos(\omega_1t)\,\vec u_Z\bigr)}.$$

Dans $R$, le vecteur $\vec u_Y(t)$ tourne lui-même autour de $Oz$. On a $\vec u_Y(t)=-\sin(\omega_0t)\vec e_x+\cos(\omega_0t)\vec e_y$. À gauche, les flèches indiquent le sens de parcours de la pointe de $\vec M$. À droite, chaque boucle représente un tour rapide autour de $Oz$ pendant la descente de la pointe.

```text
      Dans R′, vue depuis +X              Dans R, vue de côté
              +Z                                  +z
               ● départ                            ● départ
           ↗       ↘                            (──┼──)      ↓
         ╱           ╲                        (────┼────)    ↓
    −Y  ●      O      ●  +Y                  (─────O─────)   équateur
         ╲           ╱                        (────┼────)    ↓
           ↖       ↙                            (──┼──)      ↓
               ●                                   ●
              −Z                                  −z
```

Dans $R'$, la pointe parcourt un grand cercle du plan $YZ$. Dans $R$, elle s’enroule rapidement sur la sphère de rayon $M_0$ en allant du pôle nord au pôle sud, puis remonte. La rotation azimutale est horaire vue depuis $+z$ puisque $\omega_0<0$.

**Coordonnées dans le laboratoire.** Pour préciser le tracé, en remplaçant le vecteur mobile par ses composantes on obtient

$$M_x(t)=-M_0\sin(\omega_1 t)\sin(\omega_0 t),$$

$$M_y(t)=M_0\sin(\omega_1 t)\cos(\omega_0 t),$$

$$M_z(t)=M_0\cos(\omega_1 t).$$

La distance à l’axe est donc $M_0|\sin(\omega_1 t)|$. Elle part de zéro, atteint son maximum à l’équateur et s’annule de nouveau au pôle opposé. Les indices minuscules $x,y,z$ désignent ici les axes fixes du laboratoire.

> [!METHODE]
> Pour contrôler les deux dessins, vérifier que la hauteur de la pointe est la même dans les deux repères à tout instant. La transformation entre eux est une rotation autour de l’axe vertical.

### Q30
> [!INDICATION]
> Distinguer pulsation et nombre de tours par seconde. À quelle partie du spectre correspond la longueur d’onde dans le vide ?

#### Solution

**IV.5 — Domaine de fréquences.** La fréquence est positive, quel que soit le sens de rotation.

$$f=\frac{|\omega_0|}{2\pi}.$$

En prenant la valeur de III.8,

$$\boxed{f\simeq 6\times10^7\,\mathrm{Hz}}.$$

Il s’agit de **radiofréquences**, dans la bande des ondes métriques (VHF).

La longueur d’onde dans le vide est donnée par $\lambda_{\mathrm{onde}}=c/f$. On trouve environ $5\,\mathrm m$, ce qui confirme l’appartenance aux ondes métriques.

### Q31
> [!INDICATION]
> Écrire le flux d’énergie instantané d’une onde plane progressive. Quelle grandeur le champ tournant conserve-t-il au cours d’une période ?

#### Solution

**IV.6 — Flux d’énergie.** Pour une onde plane progressive dans le vide, $\vec E$ et $\vec B_1$ sont orthogonaux et $E=cB_1$. La norme du vecteur de Poynting $\vec\Pi=\vec E\wedge\vec B_1/\mu_0$ vaut donc

$$\boxed{\|\vec\Pi\|=\frac{cB_1^2}{\mu_0}}.$$

Pour $B_1=3\times10^{-5}\,\mathrm T$,

$$\boxed{\|\vec\Pi\|\simeq2\times10^5\,\mathrm{W\,m^{-2}}}.$$

Cette norme est constante, puisque le champ magnétique tourne à module constant.

Le carré du champ est la somme des carrés de ses deux composantes. La somme des deux facteurs trigonométriques au carré vaut un à chaque instant. Un facteur $1/2$ apparaîtrait dans la moyenne du carré d’une seule composante sinusoïdale donnée par son amplitude crête.

> [!PIEGE]
> Le calcul suppose l’onde plane dans le vide demandée par l’énoncé. Le champ près d’une bobine réelle ne suffit pas à lui seul à déterminer le flux d’énergie par cette relation.

### Q32
> [!INDICATION]
> À quelle vitesse la pointe parcourt-elle le grand cercle dans $R'$ ? Après la coupure, reprendre l’équation de IV.2 en maintenant la rotation du repère.

#### Solution

**IV.7 — Impulsion de bascule.** Le premier quart de tour est réalisé lorsque $\omega_1\tau=\pi/2$. Avec le même champ auxiliaire qu’en IV.6,

$$\boxed{\tau=\frac{\pi}{2\gamma B_1}},$$

$$\boxed{\tau\simeq2\times10^{-4}\,\mathrm s}.$$

À cet instant, IV.4 donne $\vec M(\tau)=M_0\vec u_Y(\tau)$. Après coupure, les deux termes de $\vec\Omega$ s’annulent à la résonance. L’aimantation est donc **constante dans $R'$ et orientée vers $+Y$**. Dans $R$, pour $t>\tau$, elle s’écrit

$$\boxed{\vec M(t)=M_0\vec u_Y(t)}.$$

**Calcul de la durée.** On peut éliminer $\gamma$ à l’aide de III.8 et écrire

$$\tau=\frac{\pi\hbar}{4\mu B_1}.$$

Le rapport des deux champs vaut $B_1/B_0=2\times10^{-5}$. La bascule lente s’effectue donc pendant un grand nombre de tours du repère, ce qui est cohérent avec le dessin en IV.4.

### Q33
> [!INDICATION]
> Raisonner d’abord sur deux petites régions ayant des désaccords de signes opposés. Comment s’additionnent leurs projections sur les axes mobiles ?

> [!INDICATION]
> Comparer la phase accumulée pendant l’impulsion et celle accumulée beaucoup plus tard.

#### Solution

**IV.8 — Déphasage.** Le désaccord local est petit devant $\omega_1$. À la fin de l’impulsion, les aimantations locales sont donc presque toutes orientées vers $+Y$. Une fois le champ auxiliaire coupé, chacune tourne dans $R'$ à la vitesse algébrique $-\delta\omega$ autour de $Z$. Pour un groupe de moments de même désaccord, la phase acquise depuis la coupure vaut

$$\phi(t)=-\delta\omega\,(t-\tau).$$

Au bout d’un temps de l’ordre de l’inverse de la dispersion des pulsations, les phases diffèrent sensiblement. Les composantes transversales se compensent alors partiellement. Pour une distribution continue usuelle des désaccords, **le signal transverse global s’atténue jusqu’à devenir très faible**, alors que chaque groupe conserve sa norme. La composante longitudinale reste voisine de zéro en l’absence de relaxation.

**Exemple à deux groupes.** Prenons deux groupes de même poids, de désaccords $+d$ et $-d$, initialement dirigés vers $+Y$ après l’impulsion. Leurs projections sur $X$ se compensent et leur somme sur $Y$ vaut

$$M_Y(t)=M_0\cos\bigl(d(t-\tau)\bigr).$$

Le signal peut donc s’annuler puis réapparaître. Pour une multitude de désaccords répartis continûment, les retours simultanés deviennent improbables. La seule inégalité $t\gg\tau$ ne garantit pas que les phases soient déjà dispersées.

> [!PIEGE]
> La disparition d’une somme de vecteurs peut avoir lieu sans raccourcissement de ses termes. Cet effet de phase est celui que la seconde impulsion va corriger.

### Q34
> [!INDICATION]
> Commencer par le groupe exactement résonant. Enchaîner les deux rotations en repérant leur axe commun.

> [!INDICATION]
> Pour un autre groupe, dessiner son vecteur juste avant la seconde impulsion. Comment une rotation d’un demi-tour autour de $X$ agit-elle sur ses coordonnées ?

> [!INDICATION]
> Décompter les deux durées de rotation libre à partir des dates écrites dans l’énoncé. Une petite vitesse angulaire peut produire une grande phase pendant ces intervalles.

#### Solution

**IV.9 — Écho de spin.** La seconde impulsion dure $2\tau$. À la résonance exacte, elle fait tourner l’aimantation de $\pi$ autour de $X$, ce qui change $+Y$ en $-Y$. Il n’y a aucune rotation libre dans $R'$ à la résonance. Ainsi

$$\boxed{\vec M(2T_E)=-M_0\vec u_Y(2T_E)}.$$

Considérons maintenant un groupe de désaccord non nul mais constant. On néglige ce désaccord pendant les impulsions, en conservant intégralement son effet pendant les intervalles libres. Posons

$$p=\delta\omega\,(T_E-\tau),$$

$$q=\delta\omega\,(T_E-2\tau).$$

Notons $\vec m$ l’aimantation locale divisée par sa norme, exprimée dans $R'$. Après la première impulsion,

$$\vec m(\tau)=\vec u_Y.$$

La rotation libre d’angle $-p$ autour de $Z$ donne

$$\vec m(T_E)=\sin p\,\vec u_X+\cos p\,\vec u_Y.$$

Le demi-tour autour de $X$ conserve la composante $X$ et inverse $Y$,

$$\vec m(T_E+2\tau)=\sin p\,\vec u_X-\cos p\,\vec u_Y.$$

La dernière rotation libre, d’angle $-q$, donne alors

$$\vec m(2T_E)=\sin(p-q)\,\vec u_X-\cos(p-q)\,\vec u_Y.$$

Les deux phases se compensent à une petite différence près,

$$p-q=\delta\omega\,\tau.$$

Cette phase est de l’ordre de $|\delta\omega|/\omega_1$, comme l’erreur due à l’inclinaison de l’axe pendant les impulsions. À l’ordre dominant, **tous les groupes se retrouvent vers $-Y$**, même si leurs phases à $T_E$ étaient très différentes.

$$\boxed{\vec M(2T_E)\simeq-M_0\vec u_Y(2T_E)}.$$

C’est l’écho de spin. La compensation des inhomogénéités statiques est exacte dans la limite des impulsions instantanées.

**Lecture géométrique.** Le demi-tour autour de $X$ agit dans le plan transverse comme une réflexion par rapport à $X$. Un groupe qui avait pris de l’avance se retrouve en retard par rapport au groupe résonant. Sa vitesse de précession libre a conservé son signe. Il rattrape donc ce retard. Cela suppose que le désaccord soit le même avant et après l’impulsion.

**Précision sur la durée des impulsions.** On peut contrôler l’approximation précédente sans supposer que $p$ est petit. Posons $\varepsilon=\delta\omega/\omega_1$. Pendant les impulsions, le vecteur unitaire porté par l’axe effectif est

$$\vec n=-\frac{\vec u_X+\varepsilon\vec u_Z}{\sqrt{1+\varepsilon^2}}.$$

L’angle parcouru en une durée $\tau$ est $\beta=(\pi/2)\sqrt{1+\varepsilon^2}$. Son écart à $\pi/2$ est du second ordre, alors que l’axe est incliné au premier ordre. En notant $\mathcal R_{\vec n}(\beta)$ la rotation d’axe orienté $\vec n$ et d’angle $\beta$, on obtient, dans la base mobile, la direction locale exacte à $2T_E$ par la composition

$$\vec m_{\text{écho}}=\mathcal R_{\vec u_Z}(-q)\,\mathcal R_{\vec n}(2\beta)\,\mathcal R_{\vec u_Z}(-p)\,\mathcal R_{\vec n}(\beta)\,\vec u_Z.$$

Les opérations se lisent de droite à gauche. Pour retrouver les quatre étapes précédentes, on remplace les deux rotations pendant les impulsions par leurs limites à la résonance, en gardant $p$ et $q$ inchangés. Les rotations libres conservent les normes des erreurs commises. L’erreur finale reste donc d’ordre $|\varepsilon|$, même pour de très longs délais.

> [!PIEGE]
> Le résidu $p-q$ calculé avec des impulsions d’axe supposé exactement transverse ne représente pas à lui seul la correction complète du premier ordre. L’inclinaison de l’axe contribue au même ordre.

### Q35
> [!INDICATION]
> Comparer la durée du quart de tour au plus court temps de relaxation. Quelles conditions initiales peut-on alors employer à la coupure ?

> [!INDICATION]
> Pour chaque composante, identifier la valeur limite et écrire l’équation de l’écart à cette limite.

#### Solution

**IV.10 — Relaxation.** Pour la matière grise, les temps de relaxation sont $T_1=0{,}9\,\mathrm s$ et $T_2=0{,}1\,\mathrm s$. Pendant la première impulsion, les corrections rapportées à $M_0$ sont au plus de l’ordre des rapports

$$\frac{\tau}{T_1}\simeq2\times10^{-4},$$

$$\frac{\tau}{T_2}\simeq2\times10^{-3}.$$

On peut donc négliger la relaxation pendant l’impulsion et partir de $(0,M_0,0)$ à $t=\tau$. Posons $s=t-\tau$ pour les instants postérieurs à la coupure. Les grandeurs $M_X$, $M_Y$ et $M_Z-M_0$ obéissent chacune à une équation de décroissance exponentielle. On obtient

$$\boxed{M_X(t)=0},$$

$$\boxed{M_Y(t)=M_0 e^{-s/T_2}},$$

$$\boxed{M_Z(t)=M_0\bigl(1-e^{-s/T_1}\bigr)}.$$

Voici les allures des courbes normalisées, avec l’origine des temps à la coupure.

```text
    MX / M₀              MY / M₀              MZ / M₀
 1 │                  1 ●                   1 ┊· · · · · · · · ·
   │                    │╲                    │          ╭──────
   │                    │ ╲                   │      ╭───╯
   │                    │  ╰╮                 │   ╭──╯
   │                    │   ╰───────          │ ╭─╯
 0 ●━━━━━━━━━━━━→ s   0 └────────────→ s    0 ●───────────────→ s
```

La décroissance de $M_Y$ est convexe, avec une valeur $M_0/e$ à $s=T_2$. La remontée de $M_Z$ est concave, avec une valeur $M_0(1-1/e)$ à $s=T_1$. Le retour longitudinal est neuf fois plus lent que la décroissance transversale.

**Rappel de cours.** Pour une équation $\dot u=-(u-u_\infty)/T$, on pose $v=u-u_\infty$. La variable $v$ vérifie $\dot v=-v/T$. Avec une condition initiale donnée à la date $\tau$, la solution s’écrit

$$u(t)=u_\infty+\bigl(u(\tau)-u_\infty\bigr)e^{-(t-\tau)/T}.$$

La pente à la coupure vaut l’écart entre la valeur finale et la valeur initiale divisé par $T$. La tangente initiale rencontre donc l’asymptote au bout d’une durée $T$ si la composante varie. C’est un moyen de placer les deux courbes sur une même échelle de temps.

> [!PIEGE]
> Les équations fournies décrivent l’évolution libre. Il faut démarrer leurs exponentielles à la coupure du champ auxiliaire. À l’instant où l’impulsion commence, l’aimantation est encore longitudinale.

### Q36
> [!INDICATION]
> Sur une frise, marquer l’instant où l’on applique le demi-tour et celui où l’on lit le signal. Pendant quelle durée totale la relaxation transversale a-t-elle agi ?

> [!INDICATION]
> Pour un bruit de mesure fixé, chercher à quelle date une petite variation de la constante de temps modifie le plus l’amplitude.

#### Solution

**IV.11 — Choix du délai.** L’écho corrige les déphasages statiques. La relaxation transversale agit pendant les deux intervalles libres. Pour des impulsions brèves, l’amplitude mesurée est donc

$$A(T_E)\simeq M_0 e^{-2T_E/T_2}.$$

Un écho trop précoce est peu sensible à $T_2$. Un écho trop tardif est trop faible. Pour un bruit absolu constant et $M_0$ connu, on maximise la sensibilité en posant $x=2T_E/T_2$.

$$\left|\frac{\partial A}{\partial T_2}\right|\simeq\frac{M_0}{T_2}\,x e^{-x}.$$

La dérivée de $x e^{-x}$ vaut $(1-x)e^{-x}$. Le maximum correspond à $x=1$. Pour la matière grise, avec $T_2=0{,}1\,\mathrm s$, on choisit donc

$$\boxed{T_E=\frac{T_2}{2}},$$

$$\boxed{T_E\simeq5\times10^{-2}\,\mathrm s}.$$

L’écho est ainsi observé vers $0{,}1\,\mathrm s$. Si l’amplitude initiale est inconnue, on relève plusieurs échos pour différents délais et on déduit $T_2$ de la pente $-1/T_2$ de $\ln(A/A_{\mathrm{ref}})$ en fonction de $2T_E$, avec une référence fixe.

**Exploitation de deux mesures.** Pour deux délais distincts $T_{E,a}$ et $T_{E,b}$, avec le second plus grand que le premier, notons $A_a$ et $A_b$ les amplitudes d’écho. Si les conditions de préparation sont identiques, le quotient élimine $M_0$ et l’on trouve

$$T_2\simeq\frac{2(T_{E,b}-T_{E,a})}{\ln(A_a/A_b)}.$$

Des mesures à plusieurs délais permettent de vérifier que la représentation logarithmique est bien une droite. La valeur proposée pour $T_E$ sert à placer une mesure sensible autour du temps de relaxation attendu.

> [!PIEGE]
> Dans les notations de ce sujet, le signal est lu à $2T_E$. Employer directement le délai de la seconde impulsion dans l’exponentielle ferait perdre un facteur deux.

## Bilan

**Trois vérifications à savoir refaire.**

- **La bobine.** À champ imposé, retrouver le courant volumique avant de modifier la géométrie. Comparer ensuite la puissance totale et la puissance par unité de volume. Elles ne répondent pas à la même question expérimentale.
- **L’aimantation.** Refaire la moyenne sur la sphère en distinguant l’angle solide de la colatitude. Le facteur $1/3$ de la loi de Curie provient de la moyenne d’un carré de projection dans l’espace.
- **La résonance.** Dans le repère tournant, dessiner les rotations successives d’un moment résonant et d’un moment légèrement désaccordé. Le premier quart de tour envoie $+Z$ vers $+Y$. Le demi-tour échange avance et retard de phase. Les moments se rejoignent ensuite vers $-Y$.

**Résultat expérimental.** L’écho réduit la perte de signal due à un champ statique inhomogène. La relaxation transversale subsiste et permet de mesurer $T_2$. Avec les données de la matière grise, on sépare bien les trois durées utiles, environ 0,2 ms pour la bascule, 50 ms avant la deuxième impulsion et 100 ms jusqu’à l’écho.

**À reprendre pour s’entraîner.** Retrouver les termes en $r$ et en $r^2$ de I.10 à partir des deux équations de Maxwell, puis reprendre les quatre étapes de IV.9 avec deux groupes tournant en sens opposés dans le repère mobile. Ces deux exercices testent respectivement le passage d’une symétrie à un développement local et le suivi des phases lors d’une succession de rotations.
