# Mines-Ponts PC — Physique 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f9bddad8a2d2d7070d32ac8ae4d7669e616fa401#diff-99327c433042f11a8fee15e35c66eb049bc8056c6f74f0abbf36370e0e63d4a4) |

## Présentation du sujet

Trois expériences posent trois questions différentes : une araignée peut-elle décoller, une corde de soie produit-elle un spectre harmonique, et pourquoi la rosée se rassemble-t-elle en gouttes au lieu de rester en film continu ? Les parties sont indépendantes. Les applications numériques sont demandées à un chiffre significatif, sans calculatrice.

| Partie | Questions | Raisonnement à construire |
|---|---|---|
| I. Des araignées volantes | Q1–Q9 | Estimer un poids et deux forces ; passer du potentiel d’une charge à l’énergie et au mouvement collectif de plusieurs fils. |
| II. Produire de la musique avec des fils d’araignée | Q10–Q15 | Établir une équation d’onde, imposer des nœuds, puis distinguer l’effet de la tension de celui de la flexion. |
| III. Chapelet de gouttes d’eau sur une toile d’araignée | Q16–Q25 | Conserver le volume, calculer une variation d’aire, puis relier gradient de pression, débit et croissance d’une perturbation. |

**Organisation possible des 4 h.** Réserver 1 h 15 à la première partie, 55 min à la deuxième, 1 h 35 à la troisième et 15 min aux vérifications. Les Q1–Q4, Q10–Q14 et la diffraction en Q25 constituent de bons points d’entrée. Le calcul de débit en Q21 est plus long ; pour la suite, il suffit de savoir que le débit s’oppose au gradient de pression et de connaître la limite de la mobilité pour un film mince.

## Partie I — Des araignées volantes

Le décollage dépend du bilan des **forces extérieures** sur l’ensemble araignée-fils. Pour comprendre la forme de l’éventail, il faut en revanche tenir compte des interactions **intérieures**, qui écartent les charges les unes des autres.

### Q1
> [!INDICATION]
> La taille donnée est une longueur de bout en bout. Choisir un diamètre pour la sphère et une masse volumique plausible pour des tissus vivants.

#### Solution

Prenons pour hypothèse $\rho_{\rm corps}\simeq\rho_e$, sans prétendre que la masse volumique de l’araignée a été mesurée. Avec $d$ son diamètre, le modèle est

$$m_g\simeq \rho_e\frac{4\pi}{3}\left(\frac d2\right)^3.$$

À l’extrémité basse de la plage, le rayon vaut $1\,\mathrm{mm}$. Le volume est donc de l’ordre de $4\times10^{-9}\,\mathrm{m^3}$, d’où **$m_{g,\min}\simeq 4\times10^{-6}\,\mathrm{kg}$**, soit $4\,\mathrm{mg}$. À l’autre extrémité, il faut multiplier cette masse par $(7/2)^3$ : on trouve environ **$2\times10^{-4}\,\mathrm{kg}$**.

La quantité qui servira pour le décollage est un **poids** : pour le plus petit diamètre, $m_{g,\min}g\simeq4\times10^{-5}\,\mathrm N$.

> [!PIEGE]
> Prendre la taille pour un rayon plutôt que pour un diamètre multiplie la masse estimée par huit. Cette erreur se propage directement au nombre de fils requis.

### Q2
> [!INDICATION]
> Appliquer le théorème de Gauss à une petite boîte qui chevauche la surface du conducteur. Quelle est l’orientation du champ sur la face supérieure ?

> [!INDICATION]
> Pour tester le modèle global, intégrer le champ supposé uniforme entre le sol et l’ionosphère, et comparer la tension calculée à la tension mesurée.

#### Solution

Choisissons $\hat e_z$ vertical ascendant. Dans le conducteur à l’équilibre électrostatique, le champ est nul. Sur la face supérieure de la boîte de Gauss, de section $S$, le flux est $-E_0S$. La charge enfermée est $\sigma S$, d’où

$$\boxed{\sigma=-\varepsilon_0E_0\simeq-1\times10^{-9}\,\mathrm{C\,m^{-2}}.}$$

Le signe négatif est cohérent avec un champ dirigé vers le sol. Pour la tension, il faut distinguer deux grandeurs :

- **La prédiction du condensateur plan sans charge volumique :** la différence de potentiel est $E_0 z_0$, soit environ $7\times10^6\,\mathrm V$, l’ionosphère étant au potentiel le plus élevé.
- **La mesure :** $360\,\mathrm{kV}$ sur $60\,\mathrm{km}$ correspondent à un champ moyen descendant de $6\,\mathrm{V\,m^{-1}}$.

Le désaccord est d’un facteur vingt. **La relation locale entre champ et charge de surface reste utilisable ; c’est l’hypothèse de champ uniforme sur $60\,\mathrm{km}$ qui échoue.**

> [!PIEGE]
> Le facteur $1/2$ du champ d’un plan chargé isolé dans le vide ne convient pas pour déduire la charge de surface du champ total juste à l’extérieur d’un conducteur.

### Q3
> [!INDICATION]
> Comparer, dans l’équation de Navier-Stokes, l’ordre de grandeur de l’accélération convective et celui de la diffusion visqueuse de quantité de mouvement.

> [!INDICATION]
> Distinguer l’échelle à laquelle l’air rencontre la section d’un brin de la distance que l’air peut parcourir le long de ce brin.

#### Solution

Avec une échelle de vitesse $U$ et une échelle de longueur $d_f$, le terme convectif par unité de volume est de l’ordre de $\rho_a U^2/d_f$. Le terme visqueux est de l’ordre de $\eta_a U/d_f^2$. Leur rapport est le nombre de Reynolds.

L’air adhère au fil et sa vitesse augmente quand on s’éloigne radialement de sa surface. Pour caractériser l’écoulement **au voisinage du fil**, on choisit donc sa dimension transversale $d_f=2r$. Le rayon donnerait le même ordre de grandeur.

La loi des gaz parfaits à pression et température ambiantes usuelles fournit l’estimation suivante.

$$\rho_a=\frac{P M_a}{R T_{\rm air}}\sim 1\,\mathrm{kg\,m^{-3}}.$$

Avec $U=0{,}1\,\mathrm{m\,s^{-1}}$ et $d_f=2\,\mu\mathrm m$, il vient

$$\boxed{\mathrm{Re}_{d_f}=\frac{\rho_a U d_f}{\eta_a}\sim10^{-2}.}$$

La viscosité est prépondérante à cette échelle. Pour un courant parallèle au fil, on peut aussi définir un Reynolds **longitudinal** $\rho_a U L/\eta_a$, d’environ $6\times10^3$ ; il concerne le développement sur la longueur, et non la comparaison précédente à l’échelle du diamètre.

### Q4
> [!INDICATION]
> Faire deux listes : les paramètres nécessaires à une loi de traînée et les données effectivement nécessaires au bilan de décollage. L’énoncé fournit déjà l’intensité de la force sur un fil.

#### Solution

Avant le décollage, la traînée dépend de la vitesse de l’air par rapport au fil, des deux dimensions de celui-ci, de la viscosité de l’air et, si l’inertie intervient, de sa masse volumique. Dans la limite purement visqueuse, la force est linéaire en $U$ et en $\eta_a$. Le produit $\eta_a U L$ a la dimension d’une force ; le coefficient multiplicatif peut dépendre de $L/r$. Il n’y a pas lieu d’appliquer la formule de Stokes d’une **sphère** à ce cylindre très allongé.

Dans le courant ascendant, si $N$ fils fournissent chacun environ un micronewton, leur force totale est de l’ordre de $N\times10^{-6}\,\mathrm N$. Le seuil est obtenu par comparaison au poids :

$$N_{\rm air}\sim\frac{\rho_e\pi d_{\min}^3g}{6 F_{\rm air}}.$$

Il vient **environ quarante fils**. Ce nombre est compatible, en ordre de grandeur, avec les quelques dizaines observées, mais seulement pour les petites masses et si les contributions ascendantes s’additionnent effectivement. À courant donné, la force requise croît comme le cube de la taille de l’araignée dans le modèle de Q1.

### Q5
> [!INDICATION]
> Regarder le cône de dessus. Le problème de distance entre extrémités devient un problème de cordes d’un cercle.

> [!INDICATION]
> À partir d’un sommet du polygone, compter séparément le sommet opposé. Lors du passage du potentiel à l’énergie totale, compter chaque paire une seule fois.

#### Solution

La longueur $L$ est une génératrice du cône. Sa projection horizontale donne le rayon $R_f=L\sin\alpha$. Numérotons les sommets de $0$ à $2n-1$.

L’angle orienté au centre entre les sommets $0$ et $k$ est $\pi k/n$. La longueur de la corde vaut donc

$$d_k=2R_f\sin\left(\frac{\pi k}{2n}\right).$$

Le potentiel au sommet $0$ est la somme des $q/(4\pi\varepsilon_0d_k)$ pour $k\ne0$. Après extraction du facteur commun $q/(8\pi\varepsilon_0R_f)$, le terme $k=n$ vaut 1.

Les termes $k$ et $2n-k$ sont égaux. On retrouve donc

$$G(n)-1=2\sum_{k=1}^{n-1}\frac{1}{\sin(\pi k/(2n))}.$$

La somme des inverses des cosinus est égale à celle des inverses des sinus : il suffit d’y remplacer $k$ par $n-k$. Les deux écritures de l’énoncé sont ainsi identifiées et

$$\boxed{V=\frac{qG(n)}{8\pi\varepsilon_0L\sin\alpha}.}$$

L’entier demandé est **$p=8$**. Tous les sommets ont le même potentiel dû aux autres.

La somme des $2n$ termes $qV$ compte cependant l’interaction de $i$ avec $j$, puis celle de $j$ avec $i$. Après division par deux,

$$\boxed{U_{\rm int}=\frac{nq^2G(n)}{8\pi\varepsilon_0 L\sin\alpha}.}$$

Le numérateur est positif quel que soit le signe commun des charges. Pour minimiser l’énergie, il faut maximiser le rayon du cercle : sa plus grande valeur est $L$. **L’éventail s’aplatit à l’horizontale**, avec $\alpha=\pi/2$.

> [!METHODE]
> Pour vérifier un facteur de comptage, prendre $n=1$. Il n’y a alors que deux charges, séparées de $2L\sin\alpha$ ; la formule doit redonner l’énergie d’une seule paire.

### Q6
> [!INDICATION]
> Il n’y a qu’une coordonnée de mouvement. Écrire la vitesse d’une masse située au milieu d’un fil, puis l’énergie mécanique de l’ensemble.

> [!INDICATION]
> Linéariser autour de l’angle trouvé en Q5, et non autour d’un fil vertical.

#### Solution

Les azimuts des fils restent fixes dans le mouvement considéré. Pour chaque milieu de fil, une variation $d\alpha$ correspond à un déplacement de module $(L/2)|d\alpha|$. On peut donc écrire l’énergie cinétique sous la forme $\tfrac12 I\dot\alpha^2$, avec

$$I=2nm\left(\frac L2\right)^2.$$

Posons $C=nq^2G(n)/(8\pi\varepsilon_0 L)$. Le support $S$ est fixe et aucune dissipation n’est prise en compte. L’énergie $\tfrac12 I\dot\alpha^2+C/\sin\alpha$ est conservée. En dérivant par rapport au temps, on obtient l’équation $I\ddot\alpha=-dU_{\rm int}/d\alpha$, soit

$$\boxed{\ddot\alpha=\frac{q^2G(n)}{4\pi\varepsilon_0mL^3}\frac{\cos\alpha}{\sin^2\alpha}.}$$

Le signe constitue un contrôle : si le fil est légèrement relevé au-dessus de l’horizontale, $\alpha<\pi/2$ et l’accélération angulaire tend à augmenter $\alpha$. Plus précisément, pour $u=\alpha-\pi/2$ petit, on a $\cos\alpha\simeq-u$ et $\sin^2\alpha\simeq1$. On reconnaît un oscillateur harmonique de pulsation propre au carré $C/I>0$. **L’équilibre est stable** et

$$\boxed{T=2\pi\sqrt{\frac{4\pi\varepsilon_0mL^3}{q^2G(n)}}.}$$

> [!PIEGE]
> Le milieu du fil est à $L/2$ pour le calcul de l’énergie cinétique, mais la charge reste à l’extrémité, à distance $L$ de $S$, pour le calcul électrostatique.

### Q7
> [!INDICATION]
> Déduire le potentiel extérieur de l’orientation du champ. À quelle hauteur se trouve chaque charge par rapport à $S$ ?

> [!INDICATION]
> Dans l’équation d’équilibre, isoler une fonction de l’angle. Étudier sa monotonie sur l’intervalle correspondant à un éventail levé.

#### Solution

Avec $z$ orienté vers le haut, $E_z=-E_0$ et $E_z=-dV_{\rm ext}/dz$. Le potentiel extérieur croît donc avec l’altitude. Si $S$ est l’origine des altitudes et des potentiels, les $2n$ charges sont toutes au potentiel $E_0 L\cos\alpha$. Leur énergie extérieure s’ajoute à l’énergie des paires :

$$U(\alpha)=\frac{C}{\sin\alpha}+2nq E_0L\cos\alpha.$$

Il n’y a pas de facteur $1/2$ dans le deuxième terme : le champ terrestre est imposé, il n’est pas créé par les autres fils. À l’équilibre, la dérivée par rapport à $\alpha$ est nulle :

$$-\frac{C\cos\alpha}{\sin^2\alpha}-2nqE_0L\sin\alpha=0.$$

En remplaçant $C$ par son expression, on obtient

$$\boxed{\frac{\sin^3\alpha}{\cos\alpha}=-\frac{qG(n)}{16\pi\varepsilon_0E_0L^2}.}$$

Sur $]0,\pi/2[$, le membre de gauche est positif, strictement croissant et prend toutes les valeurs de zéro à l’infini. **La charge doit être négative** : le champ tire alors les extrémités vers le haut tandis que leur répulsion ouvre l’éventail. À l’équilibre, l’angle augmente si $|q|$ augmente. Il augmente aussi avec $n$ à $q$ fixé : dans la somme de Q5, les anciens termes augmentent et un terme positif s’ajoute lorsque $n$ augmente. Allonger les fils ou augmenter le champ réduit au contraire l’angle.

Pour six fils, on prend $n=3$, et non $n=6$. Le calcul de la charge s’écrit

$$q=-\frac{16\pi\varepsilon_0E_0L^2}{G(3)}\frac{1}{4\sqrt{3}}.$$

La valeur fournie de $G(3)$ permet de simplifier la racine carrée. On trouve **$q\simeq-1\,\mathrm{nC}$ par fil**.

### Q8
> [!INDICATION]
> Isoler ensemble l’araignée et ses fils. Quelles forces électriques subsistent lorsqu’on additionne les forces sur toutes les charges ?

#### Solution

Les forces mutuelles de répulsion s’annulent deux à deux dans le bilan de l’ensemble. Elles expliquent une géométrie, pas un décollage du centre de masse. En revanche, la force due au champ terrestre sur une charge vaut $q\vec E_0$. Pour la charge négative de la question précédente, elle est ascendante et de module

$$F_1=|q|E_0\simeq1\times10^{-7}\,\mathrm N.$$

Avec $N$ fils, on obtient $N$ fois cette force. Par exemple, six charges de module $1\,\mathrm{nC}$ fournissent environ $7\times10^{-7}\,\mathrm N$ au total. La condition pour porter le poids de la plus petite araignée est

$$N\gtrsim\frac{m_{g,\min}g}{|q|E_0}.$$

Le quotient est de l’ordre de **quelques centaines**. Il dépasse le nombre de fils observé. À charge donnée, une amplification locale du champ peut réduire ce nombre ; les courants ascendants étudiés en Q4 peuvent également contribuer.

### Q9
> [!INDICATION]
> Relier le champ juste à l’extérieur d’un conducteur à sa charge surfacique. Comparer une pointe exposée et une vaste région presque plane.

#### Solution

À la surface d’un conducteur en équilibre, le potentiel est constant et le champ extérieur est normal à la surface. Sur une partie saillante de très petit rayon de courbure, les charges se concentrent davantage. Le module du champ juste à l’extérieur, $|\sigma|/\varepsilon_0$, y est donc plus élevé.

On peut se représenter cet effet à l’aide de deux sphères conductrices éloignées, de rayons différents, reliées au même potentiel. Pour une sphère pratiquement isolée, à potentiel donné par rapport à l’infini, le champ de surface est inversement proportionnel au rayon. Cela illustre pourquoi **le champ près d’une pointe peut être bien supérieur au champ ambiant**, sans que le potentiel de la pointe diffère de celui du conducteur qui la porte.

## Partie II — Produire de la musique avec des fils d’araignée

Le premier modèle attribue la force de rappel à la tension d’un fil déjà tendu. Le deuxième ajoute une résistance à la courbure. Il faut distinguer la condition géométrique qui sélectionne les nombres d’onde de la loi dynamique qui leur associe des fréquences.

### Q10
> [!INDICATION]
> Construire le triangle de côtés $dx$, $dz$ et $ds$ à $t$ fixé. Écrire ensuite le bilan des forces dans la direction où l’accélération est nulle.

#### Solution

À un instant donné, la portion orientée vers la droite a pour projections $dx$ et $dz=z_x\,dx$. Par le théorème de Pythagore puis par projection de la tangente unitaire,

$$
\begin{aligned}
ds&=dx\sqrt{1+z_x^2},\\
\cos\alpha&=(1+z_x^2)^{-1/2},\\
\sin\alpha&=z_x(1+z_x^2)^{-1/2}.
\end{aligned}
$$

La partie droite du fil exerce en $x+dx$ la traction $+\vec T(x+dx,t)$ sur le tronçon ; la partie gauche exerce en $x$ la traction $-\vec T(x,t)$. Aucun mouvement longitudinal n’est considéré. La projection horizontale de la résultante cinétique impose donc

$$T_x(x+dx,t)-T_x(x,t)=0.$$

La composante $T_x$ est indépendante de $x$. La norme vaut $T_x\sqrt{1+z_x^2}$ : elle ne diffère de $T_x$ qu’au deuxième ordre en pente. **Au premier ordre, la tension est donc uniforme le long du fil.** En l’absence de variation imposée aux supports, on conserve la tension de repos : l’allongement dû à la déflexion, obtenu en intégrant $ds-dx$, ne commence lui aussi qu’au deuxième ordre.

> [!PIEGE]
> La projection horizontale seule impose l’uniformité en espace de $T_x$, pas sa constance en temps. La linéarisation autour d’un état de tension donné intervient dans la seconde conclusion.

### Q11
> [!INDICATION]
> Utiliser la tangence de la traction pour exprimer sa composante verticale à partir de sa composante horizontale. C’est la différence des composantes verticales aux deux bouts du tronçon qui l’accélère.

#### Solution

Le rapport $T_z/T_x$ est la pente du fil, soit $z_x$. Au premier ordre, $T_z\simeq Tz_x$, où $T$ désigne la tension de repos. Le bilan transverse sur le tronçon est alors

$$\mu\,dx\,z_{tt}=\big[T_z(x+dx,t)-T_z(x,t)\big].$$

En divisant par $dx$ et en passant à la limite, la différence des pentes devient la courbure linéarisée $z_{xx}$. Il reste $\mu z_{tt}=Tz_{xx}$, ou

$$\boxed{z_{tt}-c^2z_{xx}=0.}$$

La quantité **$c=\sqrt{T/\mu}$** a la dimension d’une vitesse, puisque $T/\mu$ est en $\mathrm{m^2\,s^{-2}}$. C’est la célérité de propagation d’une perturbation transversale, et non la vitesse verticale $\partial_t z$ d’un point matériel.

### Q12
> [!INDICATION]
> Faire deux dérivations de chaque terme par rapport à $t$, puis à $x$. Pour déterminer le sens de propagation, suivre un point de profil d’argument constant.

#### Solution

Chaque dérivation temporelle d’une fonction de $x-ct$ apporte un facteur $-c$ ; pour une fonction de $x+ct$, ce facteur est $+c$. Après deux dérivations, le signe a disparu dans les deux cas. Pour $f$ et $g$ deux fois dérivables,

$$
\begin{aligned}
\partial_t^2 z&=c^2f''(x-ct)+c^2g''(x+ct),\\
\partial_x^2 z&=f''(x-ct)+g''(x+ct).
\end{aligned}
$$

La somme des deux profils vérifie donc l’équation de Q11. Un point repéré dans le profil $f$ par $x-ct=x_0$ se retrouve à $x=x_0+ct$ : **$f$ voyage vers la droite**. Par le même raisonnement, **$g$ voyage vers la gauche**. Dans ce modèle de fil souple, ni l’un ni l’autre ne se déforme au cours de sa propagation.

### Q13
> [!INDICATION]
> Factoriser la dépendance temporelle commune. Annuler d’abord le déplacement en $x=0$, puis utiliser la relation obtenue pour l’annuler en $x=\ell$.

#### Solution

En notation complexe, le déplacement est la partie réelle de $e^{j\omega t}(Ae^{-jkx}+Be^{jkx})$, avec $j^2=-1$. Pour un signal sinusoïdal non statique, imposer un déplacement nul à tout instant revient à annuler son amplitude complexe.

- En $x=0$, cela impose $A+B=0$.
- En $x=\ell$, après remplacement de $B$ par $-A$, cela impose $-2jA\sin(k\ell)=0$.

Si $A$ est non nul, la corde contient donc un nombre entier de demi-longueurs d’onde. Pour le fil souple, la substitution d’une onde sinusoïdale dans Q11 donne $\omega^2=c^2 k^2$. Les pulsations positives permises sont

$$\boxed{\omega_n=\frac{n\pi c}{\ell}}$$

L’indice $n$ est un entier strictement positif.

Le déplacement est le produit d’un facteur spatial $\sin(n\pi x/\ell)$ par un facteur sinusoïdal temporel. Les points où le facteur spatial s’annule ne bougent jamais. C’est une **onde stationnaire** construite avec deux ondes progressives de sens opposés et de même amplitude.

### Q14
> [!INDICATION]
> Prendre le premier mode non nul. Remonter de la fréquence à la célérité puis à la tension. Convertir la masse linéique en kilogrammes par mètre avant de calculer.

#### Solution

Le mode fondamental a une longueur d’onde $2\ell$ ; sa célérité est donc $2\ell f_1$. La relation trouvée en Q11 fournit

$$\boxed{T=\mu(2\ell f_1)^2.}$$

Il faut utiliser $0{,}5\,\mathrm{mg\,m^{-1}}=5\times10^{-7}\,\mathrm{kg\,m^{-1}}$. Avec $\ell=\frac13\,\mathrm m$ et $f_1=300\,\mathrm{Hz}$, la célérité $2\ell f_1$ vaut $2\times10^2\,\mathrm{m\,s^{-1}}$. Son carré, multiplié par la masse linéique, donne **$T=2\times10^{-2}\,\mathrm N$**.

Cette tension est très inférieure à $T_e\sim10\,\mathrm N$. **La corde fonctionne dans son régime élastique.**

### Q15
> [!INDICATION]
> Pour une composante sinusoïdale, remplacer chaque dérivée spatiale par la multiplication appropriée. Résoudre l’équation obtenue en prenant $k^2$ pour inconnue.

> [!INDICATION]
> Garder les modes spatiaux sinusoïdaux demandés. Pour comparer les timbres, examiner le rapport d’un partiel au multiple correspondant de la fondamentale, plutôt que la seule valeur d’une fréquence.

#### Solution

Posons $J_b=E\pi a^4/4$. Sur chacune des composantes progressives, la dérivée seconde en $x$ multiplie l’onde par $-k^2$, et la dérivée quatrième par $+k^4$. Les deux forces de rappel conduisent à la relation de dispersion

$$\mu\omega^2=Tk^2+J_bk^4.$$

En posant $X=k^2$, on doit résoudre $J_bX^2+TX-\mu\omega^2=0$. Pour une onde propagative de nombre d’onde réel positif, la seule racine admissible fournit

$$\boxed{k=\sqrt{\frac{\sqrt{T^2+4J_b\mu\omega^2}-T}{2J_b}}.}$$

L’énoncé demande de conserver la même forme d’onde. Les nœuds terminaux de ces solutions sinusoïdales imposent de nouveau $k_n=n\pi/\ell$. On déduit alors de la dispersion

$$\omega_n^2=c^2\left(\frac{n\pi}{\ell}\right)^2\left[1+\frac{J_b}{T}\left(\frac{n\pi}{\ell}\right)^2\right].$$

Avec $f_n=\omega_n/(2\pi)$, on obtient la forme demandée :

$$\boxed{f_n=\frac{nc}{2\ell}\sqrt{1+Bn^2}.}$$

Le coefficient sans dimension est

$$\boxed{B=\frac{\pi^2J_b}{T\ell^2}=\frac{E\pi^3a^4}{4T\ell^2}.}$$

La corde de soie est plus fine mais son module de Young est plus grand. Pour savoir quel effet l’emporte, il faut comparer **les produits $Ea^4$**. Leur rapport, soie sur corde classique, est $(6{,}0/2{,}5)(7/8)^4$ : le coefficient $B$ augmente d’environ $40\,\%$. Or le rapport

$$\frac{f_n}{n f_1}=\sqrt{\frac{1+Bn^2}{1+B}}$$

est supérieur à 1 et croît avec $B$ pour $n>1$. **Les partiels du son de la corde de soie sont plus étirés vers l’aigu relativement à sa fondamentale.** C’est une différence d’inharmonicité. Les amplitudes des pics, qui dépendent notamment de l’excitation, ne se calculent pas à partir de cette relation.

> [!METHODE]
> Séparer deux étapes : les conditions aux limites sélectionnent les formes spatiales ; la relation de dispersion associe une pulsation à chaque forme. Pour une corde raide avec de véritables encastrements imposant aussi la pente, on ne pourrait pas reprendre sans examen les sinusoïdes du fil souple.

## Partie III — Chapelet de gouttes d’eau sur une toile d’araignée

Dans l’étude statique, le critère est le signe de la variation d’aire **à volume fixé**. Dans l’étude dynamique, il faut savoir si l’écoulement alimente ou vide les surépaisseurs. La concordance des deux critères permettra de vérifier les signes.

### III.A — Approche statique

### Q16
> [!INDICATION]
> L’eau occupe un anneau et non un disque. Intégrer la section de cet anneau sur une période spatiale, avant et après perturbation.

> [!INDICATION]
> Conserver le carré de la perturbation dans le bilan de volume : la perturbation elle-même a une moyenne nulle.

#### Solution

Le cylindre extérieur a pour rayon $R_0=a+h_0$, le cylindre solide a pour rayon $a$. Sur une période,

$$V_0=\pi\lambda(R_0^2-a^2).$$

Dans l’état modulé, écrivons $R(z)=R_m+\epsilon\cos(kz)$ avec $R_m=a+h_m$. L’intégrale de la section contient un terme linéaire en cosinus, de moyenne nulle, et un terme en cosinus carré, de moyenne $1/2$. Elle donne

$$
\begin{aligned}
V&=\pi\int_0^\lambda\big[(R_m+\epsilon\cos(kz))^2-a^2\big]\,dz\\
&=\pi\lambda\left(R_m^2+\frac{\epsilon^2}{2}-a^2\right).
\end{aligned}
$$

Le liquide est incompressible et l’on suit un motif périodique : les échanges nets entre les deux sections séparées d’une période sont nuls. L’égalité des volumes impose $R_m^2=R_0^2-\epsilon^2/2$. La condition $kL\gg1$ justifie de négliger les extrémités du fil. Pour $\epsilon\ll h_0$, on peut développer la racine positive :

$$R_m=R_0\sqrt{1-\frac{\epsilon^2}{2R_0^2}}.$$

Après soustraction de $a$, au premier ordre non nul de la correction,

$$\boxed{h_m=h_0-\frac{\epsilon^2}{4R_0}+O\!\left(\frac{\epsilon^4}{R_0^3}\right).}$$

L’entier vaut **$\chi=4$**. Le rayon moyen doit donc **diminuer**. Maintenir $h_m=h_0$ tout en ondulant le film créerait du volume de liquide.

### Q17
> [!INDICATION]
> Dans l’expression de l’aire, distinguer le facteur rayon et le facteur qui allonge la génératrice inclinée. Tous deux doivent être développés au même ordre en amplitude.

#### Solution

La surface eau-solide ne change pas tant que la fibre reste entièrement mouillée. L’interface libre initiale est la surface latérale d’un cylindre, sans disques aux extrémités du motif périodique. Son énergie est donc

$$\boxed{\mathcal E_0=2\pi\gamma R_0\lambda.}$$

Pour le profil perturbé, la génératrice n’est plus parallèle à $Oz$. L’énergie vaut

$$\mathcal E=2\pi\gamma\int_0^\lambda \big[R_m+\epsilon\cos(kz)\big]\sqrt{1+k^2\epsilon^2\sin^2(kz)}\,dz.$$

Il y a deux contributions d’ordre deux :

1. Dans le terme sans pente, l’intégration laisse $R_m$ au lieu de $R_0$. Par Q16, la correction vaut $-\epsilon^2/(4R_0)$ sur le rayon moyen.
2. Pour $k\epsilon\ll1$, la racine apporte un terme $\tfrac12 k^2\epsilon^2\sin^2(kz)$. Il est déjà quadratique : on peut donc le multiplier par $R_0$ plutôt que par le rayon perturbé. Sa moyenne, après multiplication, vaut $R_0k^2\epsilon^2/4$.

En additionnant et en multipliant par $2\pi\gamma\lambda$, on trouve

$$\boxed{\mathcal E-\mathcal E_0=\frac{2\pi\gamma\lambda\,\epsilon^2}{4R_0}(k^2R_0^2-1)+o(\epsilon^2).}$$

> [!PIEGE]
> Si l’on remplace immédiatement le rayon moyen par $R_0$, il ne reste que le coût positif de la pente. On conclut alors à tort que toute modulation augmente l’aire.

### Q18
> [!INDICATION]
> L’état non modulé correspond à une amplitude nulle. Examiner si une petite amplitude non nulle donne une énergie plus haute ou plus basse.

#### Solution

La tension superficielle est positive. Pour une perturbation de nombre d’onde fixé, le signe du terme quadratique de Q17 est donc celui de $k^2R_0^2-1$.

Si $kR_0>1$, le coût de la pente domine : revenir au cylindre uniforme réduit l’énergie. **Le mode est stable.** Si $0<kR_0<1$, la réduction du rayon moyen domine : une modulation diminue l’énergie et **le mode est instable**. Au seuil, le calcul à l’ordre deux ne tranche pas le comportement non linéaire.

En termes de longueurs, la condition d’instabilité s’écrit

$$\boxed{\lambda>2\pi R_0.}$$

La longueur à comparer à la période axiale est ainsi **la circonférence extérieure**, pas le diamètre. L’argument énergétique décide du caractère favorable d’un mode, mais ne dit pas encore à quelle vitesse il croît.

### III.B — Approche dynamique

### Q19
> [!INDICATION]
> Utiliser séparément la symétrie de rotation et l’incompressibilité. Examiner ensuite les trois composantes de l’équation de Navier-Stokes.

#### Solution

Le fil, le film uniforme et le forçage axial ne distinguent pas d’azimut : le profil laminaire considéré est indépendant de $\theta$. Pour un champ ne comportant que la composante $v\hat e_z$, la divergence vaut $\partial_z v$. Comme le fluide est incompressible, la vitesse est également indépendante de $z$. Il reste un profil $v(r)$.

Le terme instationnaire est nul et le terme convectif est $v\partial_z(v\hat e_z)=\vec 0$. Comme la direction $\hat e_z$ est fixe, le laplacien de la vitesse est axial. En l’absence de gravité, les bilans radial et azimutal imposent que la pression ne dépende ni de $r$ ni de $\theta$. La composante axiale donne

$$\frac{\eta}{r}\frac{d}{dr}\left(r\frac{dv}{dr}\right)=\frac{dP}{dz}.$$

À gauche ne figure que $r$, à droite que $z$. L’égalité devant être vraie pour tout point du film, les deux expressions sont constantes. On note **$\beta=dP/dz$ le gradient algébrique**. Pour un courant vers $+z$, on s’attend à $\beta<0$.

> [!METHODE]
> Dans cet écoulement parallèle établi, le terme convectif est nul par la forme du champ de vitesse. Il n’est pas nécessaire de le supprimer sur la base d’une estimation du nombre de Reynolds.

### Q20
> [!INDICATION]
> Multiplier l’équation par $r$ avant d’intégrer. Commencer par la condition qui porte sur la dérivée, puis utiliser la condition d’adhérence.

#### Solution

L’équation radiale à résoudre est $(rv')'=\beta r/\eta$. Une première intégration donne $rv'=\beta r^2/(2\eta)+C_1$. La contrainte tangentielle est prise nulle à la surface libre. La condition $v'(R_0)=0$ donne $C_1=-\beta R_0^2/(2\eta)$. Il reste

$$v'(r)=\frac{\beta}{2\eta}\left(r-\frac{R_0^2}{r}\right).$$

L’intégration de $a$ à $r$ utilise directement l’adhérence à la fibre, $v(a)=0$. On obtient

$$v(r)=\frac{\beta}{2\eta}\left[\frac{r^2-a^2}{2}-R_0^2\ln\left(\frac ra\right)\right].$$

En factorisant, cette expression s’écrit sous la forme de l’énoncé :

$$v(r)=-\alpha\left[\left(\frac{R_0}{a}\right)^2\ln\left(\frac ra\right)+\frac12\left(1-\frac{r^2}{a^2}\right)\right],$$

avec

$$\boxed{\alpha=\frac{\beta a^2}{2\eta}.}$$

Si $\beta<0$, la vitesse est croissante depuis la fibre jusqu’à la surface libre, où sa dérivée s’annule. Le liquide avance bien vers les basses pressions.

### Q21
> [!INDICATION]
> Découper la section en anneaux de rayon $r$ et d’épaisseur $dr$. Introduire une variable d’intégration sans dimension avant d’utiliser la primitive du formulaire.

#### Solution

Un anneau de section $2\pi r\,dr$ transporte le débit $2\pi r v(r)\,dr$. Posons $u=r/a$ et $y=1+x=R_0/a$. En utilisant Q20,

$$Q=-2\pi a^2\alpha\int_1^y u\left[y^2\ln u+\frac{1-u^2}{2}\right]du.$$

Une primitive de l’intégrande est

$$y^2\left(\frac{u^2}{2}\ln u-\frac{u^2}{4}\right)+\frac{u^2}{4}-\frac{u^4}{8}.$$

Entre $1$ et $y$, elle donne $(4y^4\ln y-3y^4+4y^2-1)/8$. Le débit s’écrit donc d’abord

$$Q=\frac{\pi\beta a^4}{8\eta}\left[1+3y^4-4y^4\ln y-4y^2\right].$$

Or $a h_0^3=a^4 x^3$. En extrayant ce facteur, on obtient l’expression demandée.

$$\boxed{Q=\frac{2\pi a h_0^3\beta}{3\eta}\,\xi(x).}$$

La fonction introduite dans l’énoncé est

$$\boxed{\xi(x)=\frac{3}{16x^3}\left[1+3(1+x)^4-4(1+x)^4\ln(1+x)-4(1+x)^2\right].}$$

Pour un film très mince, le crochet vaut $-16x^3/3+O(x^4)$, d’où $\xi(x)\to-1$. Le débit est donc proportionnel à l’opposé du gradient de pression. Le facteur $h_0^3$ explique la forte diminution du débit lorsque l’épaisseur de liquide diminue.

### Q22
> [!INDICATION]
> Dériver le profil par rapport à $z$ en considérant l’amplitude comme constante à l’instant choisi. Appliquer ensuite la loi de débit locale en gardant son signe.

#### Solution

La loi capillaire fournie s’écrit

$$P_z=-\gamma\left(\frac{h_z}{a^2}+h_{zzz}\right).$$

Le premier terme vient de la variation de courbure autour du fil ; le second, de la courbure dans la direction axiale. Pour $h=h_m+\epsilon(t)\cos(kz)$, on a $h_z=-k\epsilon\sin(kz)$ et $h_{zzz}=k^3\epsilon\sin(kz)$. Le gradient vaut donc

$$\boxed{P_z=\gamma k(a^{-2}-k^2)\epsilon(t)\sin(kz).}$$

On reprend le coefficient de proportionnalité entre le débit et le gradient de pression trouvé en Q21. Il est évalué à l’épaisseur de référence $h_0$. Seul le gradient $\beta$ est remplacé par $P_z(z,t)$ dans cette loi. On obtient

$$\boxed{Q(z,t)=\frac{2\pi a h_0^3}{3\eta}\,\xi(h_0/a)\,\gamma k(a^{-2}-k^2)\epsilon(t)\sin(kz).}$$

Une variation du coefficient avec l’épaisseur locale contribuerait à l’ordre $\epsilon^2$, car le gradient est déjà d’ordre $\epsilon$.

**Vérification physique.** Prenons une surépaisseur en $z=0$ et une grande longueur d’onde. Juste à droite de cette surépaisseur, le gradient calculé est positif et le débit négatif : l’eau revient vers la surépaisseur. C’est précisément le comportement déstabilisant attendu en Q18.

### Q23
> [!INDICATION]
> Isoler un tronçon fixe en $z$. Écrire « accumulation = débit entrant moins débit sortant » avant de remplacer la section par une expression en fonction du rayon.

#### Solution

La section occupée par le liquide à l’abscisse $z$ est $\mathcal A(z,t)=\pi[R(z,t)^2-a^2]$. Dans un intervalle fixe $[z_1,z_2]$, l’incompressibilité et l’absence de perte de liquide par la surface libre imposent

$$\frac{d}{dt}\int_{z_1}^{z_2}\mathcal A(z,t)\,dz=Q(z_1,t)-Q(z_2,t).$$

Pour tout intervalle, cela entraîne $\partial_t\mathcal A=-\partial_zQ$. Comme le rayon solide $a$ est constant, la dérivée temporelle ne porte que sur $R^2$. Finalement,

$$\boxed{\partial_zQ=-2\pi R\,\partial_tR.}$$

> [!PIEGE]
> Si le débit de sortie dépasse le débit d’entrée, le rayon du film doit diminuer. Cela permet de vérifier le signe moins de la relation.

### Q24
> [!INDICATION]
> Le débit commence au premier ordre en amplitude. Dans ses facteurs multiplicatifs, utiliser l’épaisseur de base et la limite de la fonction de géométrie.

> [!INDICATION]
> Identifier le coefficient du même mode spatial de part et d’autre de la conservation du volume. C’est le signe du taux temporel, non celui du débit en un point, qui décide de la stabilité.

#### Solution

Au premier ordre, $h_m$ ne varie pas d’après Q16. La dérivée temporelle du rayon vaut donc $\dot\epsilon\cos(kz)$.

Dans le produit $R\,\partial_t R$, on peut remplacer le premier facteur par $R_0$, puis par $a$ puisque $h_0\ll a$. Dans la loi de débit, cette même limite donne $\xi(h_0/a)\simeq-1$.

En dérivant l’expression de Q22 par rapport à $z$, il vient à cet ordre

$$\partial_zQ=-\frac{2\pi a h_0^3\gamma}{3\eta}\,k^2(a^{-2}-k^2)\epsilon\cos(kz).$$

L’autre expression de $\partial_zQ$ est $-2\pi a\dot\epsilon\cos(kz)$. En identifiant les amplitudes de ces deux fonctions de $z$, on trouve

$$\boxed{\dot\epsilon+\delta(a^2k^4-k^2)\epsilon=0,}$$

avec

$$\boxed{\delta=\frac{\gamma h_0^3}{3\eta a^2}.}$$

Ce coefficient positif est en $\mathrm{m^2\,s^{-1}}$. La solution vaut $\epsilon(t)=\epsilon(0)e^{s(k)t}$, où

$$s(k)=\delta k^2(1-a^2k^2).$$

- Si **$0<ka<1$**, le taux est positif : une fluctuation, même petite, est amplifiée.
- Si **$ka>1$**, la modulation s’amortit.
- Si **$ka=1$**, le mode est marginal dans la théorie linéaire. Le cas $k=0$ ne décrit pas un motif de gouttes. Une variation uniforme de l’épaisseur changerait le volume, fixé ici.

On retrouve $\lambda_c=2\pi a$, limite de $2\pi R_0$ pour un film mince. On peut en outre distinguer le **seuil** du **mode le plus rapide** : le maximum de $k^2-a^2k^4$ est atteint pour $ka=1/\sqrt2$, non pour $ka=1$. Si l’on se restreint strictement aux très longues ondes $ka\ll1$, on ne parcourt que la branche croissante en temps, instable, du modèle.

### Q25
> [!INDICATION]
> Assimiler la silhouette du fil à un obstacle diffractant et utiliser l’ouverture complémentaire. Identifier la demi-largeur de la tache et la largeur de l’obstacle avant de calculer.

> [!INDICATION]
> Pour interpréter le résultat, préciser quelle longueur de la future succession de gouttes est décrite par une période de modulation.

#### Solution

À $633\,\mathrm{nm}$, la lumière est **rouge**. Le fil assimilé à un obstacle opaque et une fente de largeur $2a$ transmettent des portions complémentaires du faisceau. La somme de leurs champs redonne le faisceau sans obstacle. En diffraction lointaine, hors du faisceau direct, leurs champs sont donc opposés et leurs minima coïncident. C’est le principe de Babinet.

La largeur de la fente est le **diamètre** du fil. L’angle du premier minimum vérifie donc

$$\sin\theta_1=\frac{\lambda_0}{2a}.$$

Sur l’écran, la distance entre le centre et ce minimum est **$b/2$**. Comme $b/(2D)\ll1$, on a $\sin\theta_1\simeq\tan\theta_1=b/(2D)$. Les deux facteurs 2 ont des origines différentes et se simplifient. On obtient

$$\boxed{a\simeq\frac{D\lambda_0}{b}\simeq1\times10^{-5}\,\mathrm m.}$$

Pour le seuil, il est préférable d’utiliser directement les données, et non le rayon déjà arrondi à un chiffre :

$$\lambda_c\simeq 2\pi\frac{(2\,\mathrm m)(633\times10^{-9}\,\mathrm m)}{9\times10^{-2}\,\mathrm m}\simeq9\times10^{-5}\,\mathrm m.$$

L’ordre de grandeur demandé pour **l’échelle axiale minimale de formation d’une goutte** est donc **un dixième de millimètre**. Deux bosses successives de la modulation sont séparées d’une période $\lambda$. Chaque zone où $h>h_m$ s’étend sur une demi-période et donne la même échelle d’ordre de grandeur. Pour attribuer un diamètre à la goutte finale, il faudrait connaître le volume d’eau qu’elle récupère, donc notamment l’épaisseur du film initial.

## Bilan

Trois vérifications peuvent être réutilisées dans d’autres problèmes :

- **Choisir le système avant de sommer.** Les répulsions mutuelles ouvrent l’éventail mais ne le soulèvent pas. De même, le facteur $1/2$ dans l’énergie des paires ne doit pas être appliqué à l’énergie dans un champ extérieur imposé.
- **Distinguer ce qui fixe la forme de ce qui fixe la fréquence.** Pour les modes sinusoïdaux, les deux nœuds imposent le nombre d’onde. La tension puis la rigidité interviennent dans la relation de dispersion. Les amplitudes nécessitent encore d’autres informations.
- **Ne supprimer un terme qu’après avoir déterminé l’ordre utile.** En statique, la petite diminution du rayon moyen est quadratique mais décisive pour le signe de l’énergie. En dynamique, la même correction disparaît légitimement au premier ordre. Le retour au seuil $\lambda_c\simeq2\pi a$ par les deux méthodes vérifie à la fois le bilan de volume et le sens de l’écoulement.
