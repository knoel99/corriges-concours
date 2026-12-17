# Centrale-Supélec PC — Physique 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi un récepteur radio entend-il un son descendant après une émission brève ? Pourquoi deux baleines à la même profondeur peuvent-elles recevoir un même motif sonore par plusieurs chemins ? **Océans, atmosphère et communications** pose deux problèmes de temps d’arrivée, mais leurs causes sont différentes.

- **Partie I, Q1 à Q13.** On part de la force de Lorentz sur une particule, on en déduit un courant macroscopique, puis on reporte ce courant dans les équations de Maxwell. Les points délicats sont les signes, la sélection du mode qui se propage et le passage de la vitesse de phase à la vitesse de groupe.
- **Partie II, Q14 à Q33.** On commence par la linéarisation des équations d’un fluide. Après un calcul d’intensité et d’atténuation, l’analogie avec l’optique géométrique permet de traiter le guidage dans l’océan. Pour obtenir un temps de parcours, il faudra intégrer le long du rayon, et non se contenter de mesurer sa longueur.

**Organisation possible des 4 heures** : 1 h 25 pour la partie I, 1 h 05 pour l’acoustique de II.A, 1 h 15 pour les rayons de II.B et 15 min de vérifications. Les questions de dynamique Q1 à Q7 et d’acoustique Q14 à Q20 forment deux entrées indépendantes et abordables. En cas de blocage sur la polarisation en Q12, on peut exploiter la dispersion fournie pour poursuivre. La seule lecture numérique indispensable qui manque dans l’extrait est celle du spectrogramme de Q13.

## Partie I — Particules chargées dans l’atmosphère

**I.A – Particule chargée en mouvement dans un champ magnétique**

La direction du champ fixe un axe privilégié. On va séparer le mouvement parallèle, auquel le champ magnétique ne contribue pas, du mouvement transverse, dont il change la direction.

### Q1
> [!INDICATION]
> Écrire la force magnétique dans la base directe. Pour étudier la norme de la vitesse, chercher la puissance de cette force plutôt que d’intégrer le système.

#### Solution

La relation fondamentale de la dynamique s’écrit $m\dot{\vec v}=q\vec v\times\vec B_0$. Les produits $\vec e_x\times\vec e_z=-\vec e_y$ et $\vec e_y\times\vec e_z=\vec e_x$ donnent

$$
\begin{aligned}
m\dot v_x&=qB_0v_y,\\
m\dot v_y&=-qB_0v_x,\\
m\dot v_z&=0.
\end{aligned}
$$

D’une part, $v_z$ reste égal à sa valeur initiale $v_\parallel$. D’autre part, en multipliant scalairement l’équation du mouvement par $\vec v$, on obtient

$$\frac{\mathrm d}{\mathrm dt}\left(\frac12 m|\vec v|^2\right)=q(\vec v\times\vec B_0)\cdot\vec v=0.$$

**La norme de la vitesse est constante**, avec $|\vec v|^2=v_\perp^2+v_\parallel^2$. Cela n’impose pas que le vecteur vitesse soit constant.

### Q2
> [!INDICATION]
> Soustraire à la vitesse sa composante selon le champ. Réécrire le produit vectoriel en plaçant le vecteur de l’axe de rotation en premier.

#### Solution

La vitesse projetée est $\vec w=v_x\vec e_x+v_y\vec e_y$. Sa dérivée est celle de $\vec v$, car la composante que l’on a retranchée est constante. La composante longitudinale ne contribue pas non plus au produit vectoriel avec $\vec B_0$. Il vient

$$\dot{\vec w}=\frac{qB_0}{m}\vec w\times\vec e_z.$$

Définissons la pulsation algébrique $\Omega_c=-qB_0/m$. Alors

$$\boxed{\dot{\vec w}=\Omega_c\,\vec e_z\times\vec w}$$

On peut aussi dériver cette équation. Comme $\vec e_z\times(\vec e_z\times\vec w)=-\vec w$, on obtient $\ddot{\vec w}+\Omega_c^2\vec w=\vec 0$.

> [!PIEGE]
> L’équation du second ordre ne contient que $\Omega_c^2$ : elle ne suffit pas, à elle seule, à choisir le sens de rotation. Garder l’équation du premier ordre.

### Q3
> [!INDICATION]
> Résoudre le mouvement de la vitesse avec sa direction initiale, puis intégrer ses deux composantes. Le centre du cercle n’est pas, en général, la position de départ.

#### Solution

Dans le plan direct $(x,y)$, l’équation de Q2 fait tourner la vitesse de l’angle $\Omega_ct$. La condition initiale fixe sans ambiguïté la phase :

$$\vec w(t)=v_\perp\big(\cos(\Omega_ct)\vec e_x+\sin(\Omega_ct)\vec e_y\big).$$

Avec $(x_0,y_0)$ comme position projetée initiale, l’intégration donne

$$
\begin{aligned}
x(t)-x_0&=\frac{v_\perp}{\Omega_c}\sin(\Omega_ct),\\
y(t)-y_0&=\frac{v_\perp}{\Omega_c}\big[1-\cos(\Omega_ct)\big].
\end{aligned}
$$

Le point $C$ de coordonnées $(x_0,y_0+v_\perp/\Omega_c)$ est fixe. Le carré de la distance à $C$ vaut $(v_\perp/\Omega_c)^2$ à tout instant. Le rayon est donc positif, tandis que la vitesse angulaire garde un signe :

$$\boxed{\rho_c=\left|\frac{v_\perp}{\Omega_c}\right|}$$

$$\boxed{\Omega_c=-\frac{qB_0}{m}}$$

Pour $v_\perp\ne0$, le cercle est parcouru en $2\pi/|\Omega_c|$. Si $v_\parallel\ne0$ également, le mouvement complet est une hélice : pendant chaque tour, la particule avance de $v_\parallel\,2\pi/|\Omega_c|$ suivant $z$.

### Q4
> [!INDICATION]
> Prendre un champ de quelques dizaines de microteslas. Avant de calculer, prévoir laquelle des deux particules doit tourner le plus vite.

#### Solution

Une valeur représentative du champ terrestre en France est $B_0\simeq50\ \mathrm{\mu T}$, soit $5\times10^{-5}\ \mathrm T$. Les deux particules portent des charges opposées de même valeur absolue. On trouve

$$
\begin{aligned}
\Omega_{c,e}&=\frac{eB_0}{m_e}\simeq +8{,}8\times10^6\ \mathrm{rad\,s^{-1}},\\
\Omega_{c,p}&=-\frac{eB_0}{m_p}\simeq -4{,}8\times10^3\ \mathrm{rad\,s^{-1}}.
\end{aligned}
$$

L’électron est beaucoup plus léger : le rapport des modules des pulsations est $m_p/m_e$. Le signe positif pour l’électron se vérifie directement : partant selon $+\vec e_x$, il est dévié vers $+\vec e_y$.

**I.B – Particule chargée en mouvement dans des champs électrique et magnétique croisés**

Un champ électrique constant ajoute un terme non homogène à l’équation de la vitesse. Une solution particulière judicieusement choisie permettra de réutiliser tout le mouvement circulaire de I.A.

### Q5
> [!INDICATION]
> Repartir des équations de Q1 et examiner quelle projection de la force est modifiée par le champ électrique.

#### Solution

La force est maintenant $q(\vec E_1+\vec v\times\vec B_0)$. Le terme électrique est porté par $\vec e_x$. Avec $\Omega_c=-qB_0/m$,

$$
\begin{aligned}
\dot v_x&=\frac{qE_1}{m}-\Omega_c v_y,\\
\dot v_y&=\Omega_c v_x,\\
\dot v_z&=0.
\end{aligned}
$$

Puisque la vitesse initiale n’a pas de composante verticale, **$v_z(t)=0$**. En revanche, l’argument de conservation de l’énergie cinétique de Q1 ne se transpose pas : la force électrique peut travailler.

### Q6
> [!INDICATION]
> Une solution constante doit annuler la force totale. Chercher d’abord sa projection sur $y$, puis sur $x$ ; utiliser enfin la restriction au plan.

#### Solution

La projection sur $y$ donne $\Omega_c v_x=0$, donc $v_x=0$. La projection sur $x$ devient $q(E_1+B_0v_y)=0$, d’où $v_y=-E_1/B_0$. La condition de transversalité fixe la composante restante à zéro. La seule vitesse constante du plan est donc

$$\boxed{\vec V_d=\frac{\vec E_1\times\vec B_0}{B_0^2}=-\frac{E_1}{B_0}\vec e_y}$$

À cette vitesse, les forces électrique et magnétique se compensent pour **l’un ou l’autre signe de la charge**. Sans la restriction au plan, on pourrait ajouter à $\vec V_d$ une vitesse constante arbitraire parallèle à $\vec B_0$.

### Q7
> [!INDICATION]
> Retrancher la solution particulière avant de résoudre. Distinguer le mouvement vu du référentiel en translation et la trajectoire vue du laboratoire.

#### Solution

Écrivons $\vec v=\vec V_d+\vec u$. La dérivée de $\vec V_d$ est nulle et la somme $\vec E_1+\vec V_d\times\vec B_0$ disparaît. Le système homogène est

$$
\begin{aligned}
\dot u_x&=-\Omega_c u_y,\\
\dot u_y&=\Omega_c u_x,\\
\dot u_z&=0.
\end{aligned}
$$

Ici $u_z=0$ et la condition initiale est $\vec u_0=\vec v_\perp-\vec V_d$. La vitesse relative tourne uniformément ; en intégrant la rotation, on obtient par exemple

$$
\vec r(t)=\vec r(0)+\vec V_dt+
\frac{\sin(\Omega_ct)}{\Omega_c}\vec u_0+
\frac{1-\cos(\Omega_ct)}{\Omega_c}\,\vec e_z\times\vec u_0.
$$

Les termes périodiques décrivent un cercle de rayon $|\vec u_0|/|\Omega_c|$ dans le référentiel de dérive. Dans le laboratoire, **la courbe est une trochoïde**. Si la rotation peut exactement annuler la translation à certains instants, soit $|\vec u_0|=|\vec V_d|\ne0$, on observe les points de rebroussement d’une cycloïde. Sans vitesse relative initiale, il ne reste que la translation.

> [!METHODE]
> Pour passer d’une description microscopique à une description de transport, repérer ce qui reste après une période. Ici, après un tour, la particule s’est déplacée de $\vec V_d\,2\pi/|\Omega_c|$, indépendamment de sa phase initiale.

**I.C – Les siffleurs ionosphériques**

On passe de la vitesse d’une charge à la densité de courant de l’ensemble des électrons. C’est l’orientation de ce courant, et pas seulement son amplitude, qui détermine la polarisation de l’onde.

### Q8
> [!INDICATION]
> Dans la définition de la densité de courant, quelle partie du mouvement transporte durablement les électrons d’une région vers une autre ?

> [!INDICATION]
> Identifier la taille de l’orbite non résolue. Ne pas oublier que le sens du courant électronique est opposé à celui du transport des électrons.

#### Solution

Le déplacement par rapport au centre de giration reste borné à l’échelle $\rho_g=|\vec v-\vec V_d|/|\Omega_c|$. Pour une observation à l’échelle $\ell\gg\rho_g$, on retient le déplacement des centres. Plus précisément, la contribution de rotation à la vitesse moyenne s’annule lorsqu’on moyenne sur une période cyclotron ou lorsque les phases des électrons sont désordonnées. Ce n’est pas une identité pour la vitesse instantanée de chaque électron.

La densité de courant moyenne est ainsi $-n^\star e\vec V_d$. Or $\vec V_d=-\vec e_z\times\vec E_1/B_0$. Dans l’expression obtenue, on remplace $eB_0/m$ par $\Omega_c$ et $n^\star e^2/m$ par $\epsilon_0\omega_p^2$ :

$$\boxed{\vec j\simeq\epsilon_0\frac{\omega_p^2}{\Omega_c}\,\vec e_z\times\vec E_1}$$

Le coefficient demandé est $\gamma=\epsilon_0\omega_p^2/\Omega_c$. Pour un champ électrique suivant $+x$, les électrons dérivent vers $-y$, mais le courant est dirigé vers $+y$. Il n’y a pas de valeur numérique unique du rayon de giration sans donnée de vitesse relative.

### Q9
> [!INDICATION]
> Mettre les trois expressions en unités SI. Pour la comparaison finale, convertir la fréquence maximale de l’onde en pulsation.

#### Solution

Pour $n^\star\sim10^{10}\ \mathrm{m^{-3}}$ et $B_0=5\times10^{-5}\ \mathrm T$, on obtient

$$
\begin{aligned}
\Omega_c&=\frac{eB_0}{m_e}\simeq 8{,}8\times10^6\ \mathrm{rad\,s^{-1}},\\
\omega_p&=\sqrt{\frac{n^\star e^2}{m_e\epsilon_0}}\simeq 5{,}6\times10^6\ \mathrm{rad\,s^{-1}},\\
a\equiv\frac{\omega_p^2}{\Omega_c}&=\frac{n^\star e}{\epsilon_0 B_0}\simeq 3{,}6\times10^6\ \mathrm{s^{-1}}.
\end{aligned}
$$

La borne VLF est $\omega_{\max}=2\pi\times10^4\ \mathrm{rad\,s^{-1}}$. Même à cette borne, $\omega/\Omega_c$ ne vaut qu’environ $0{,}007$ : les électrons effectuent de nombreux tours pendant une période de l’onde. On a aussi $\omega\ll\omega_p$ et $\omega\ll a$.

Cette dernière comparaison a une application précise. Avec le courant de Q8, pour un champ transverse, le rapport des amplitudes du courant de déplacement et du courant électronique vaut

$$\frac{\epsilon_0\omega E}{\epsilon_0 aE}=\frac{\omega}{a}\lesssim 0{,}018.$$

On pourra donc conserver les équations de Maxwell complètes avant de faire une simplification quantitative dans la dispersion.

### Q10
> [!INDICATION]
> Relier les deux champs par la loi de l’onde plane dans le vide. Calculer la moyenne du vecteur de Poynting en distinguant amplitude crête et valeur efficace.

#### Solution

Un champ harmonique rectiligne d’amplitude $E_1$ a pour carré moyen $E_1^2/2$. Le champ magnétique a pour amplitude $B_1=E_1/c$ ; avec $\vec\Pi=\vec E\times\vec B/\mu_0$, il vient

$$I_0=\frac{E_1B_1}{2\mu_0}.$$

On en tire les deux amplitudes :

$$
\begin{aligned}
E_1&=\sqrt{\frac{2I_0}{\epsilon_0 c}},\\
B_1&=\sqrt{\frac{2\mu_0 I_0}{c}}.
\end{aligned}
$$

Le seuil auquel le champ de l’onde serait aussi grand que le champ statique est $I_B=cB_0^2/(2\mu_0)$. Avec le champ terrestre de l’énoncé, **$I_B\simeq3{,}0\times10^5\ \mathrm{W\,m^{-2}}$**. Il suffit que $I_0\ll I_B$ pour que $B_1\ll B_0$. La condition est peu restrictive pour un signal radio naturel à la réception.

> [!PIEGE]
> Ce calcul porte sur une onde harmonique **dans le vide**. Sans forme temporelle imposée, une intensité moyenne fixe une valeur efficace et non une valeur crête ; dans un plasma, le rapport des champs n’est pas en général $c$.

### Q11
> [!INDICATION]
> Traduire les opérateurs à partir de la phase choisie. Dans Maxwell-Ampère, projeter sur l’axe de propagation avant de chercher à éliminer un champ.

#### Solution

On travaille ici sur les amplitudes complexes. L’action de $\nabla$ sur l’exponentielle plane revient à multiplier par $i\vec k$ ; celle de $\partial_t$ à multiplier par $-i\omega$. Cela donne

$$
\begin{aligned}
i\vec k\cdot\vec E&=\rho/\epsilon_0,\\
i\vec k\cdot\vec B&=0,\\
i\vec k\times\vec E&=i\omega\vec B,\\
i\vec k\times\vec B&=\mu_0\vec j-i\omega\vec E/c^2.
\end{aligned}
$$

La loi de courant impose $\vec k\cdot\vec j=0$, puisque $\vec k$ est dirigé suivant $\vec e_z$. Dans la dernière équation, le membre de gauche a également une projection nulle sur $\vec k$. Le terme de déplacement impose alors $\vec k\cdot\vec E=0$. La première équation donne $\rho=0$ ; la deuxième impose déjà $\vec k\cdot\vec B=0$.

**L’onde est transverse électromagnétique et ne crée pas de charge volumique nette dans le plasma neutre.** La neutralité ne signifie pas l’absence d’électrons : un courant est compatible avec une charge totale nulle.

> [!METHODE]
> Ne pas supprimer prématurément le courant de déplacement : si petit soit-il en norme, il fournit ici l’équation sur la composante longitudinale de $\vec E$.

### Q12
> [!INDICATION]
> Utiliser Maxwell-Faraday pour écrire le champ magnétique en fonction du champ électrique. Simplifier le double produit vectoriel en exploitant Q11.

> [!INDICATION]
> Projeter le résultat sur $x$ et $y$. Distinguer la condition d’existence d’une solution non nulle de la condition pour que cette solution se propage.

#### Solution

Maxwell-Faraday donne $\vec B=\vec k\times\vec E/\omega$. Comme $\vec E$ est transverse, $\vec k\times(\vec k\times\vec E)=-k^2\vec E$. Avec le courant transverse de Q8, Maxwell-Ampère devient alors

$$(c^2k^2-\omega^2)\vec E=i a\omega\,\vec e_z\times\vec E.$$

Posons $D=c^2k^2-\omega^2$. En composantes, cette équation se lit

$$
\begin{aligned}
D E_x&=-i a\omega E_y,\\
D E_y&= i a\omega E_x.
\end{aligned}
$$

Si une des composantes est nulle, les deux le sont. Sinon, en reportant la seconde équation dans la première, on trouve $D^2=a^2\omega^2$. Les solutions ont $E_y=iE_x$ pour $D=a\omega$, et $E_y=-iE_x$ pour $D=-a\omega$. Dans chaque cas les composantes ont même amplitude et sont en quadrature : à position fixée, l’extrémité du champ réel décrit un cercle, non une droite.

Il reste à choisir le signe de $D$. La branche $c^2 k^2=\omega^2-a\omega$ a un $k^2$ négatif en VLF ; elle ne donne pas l’onde progressive cherchée. Sur l’autre branche, la petite quantité est $\omega^2/(a\omega)=\omega/a$. À l’ordre retenu,

$$\boxed{c^2k^2\simeq a\omega=\frac{\omega_p^2}{\Omega_c}\omega}$$

Le mode est **transparent** : son nombre d’onde est réel. Cela concorde avec l’absence de travail du courant transverse, puisque le courant réel est orthogonal au champ électrique réel. Le milieu est néanmoins **dispersif** : l’indice $ck/\omega$ dépend de la fréquence. La transparence de ce mode ne s’étend pas au mode circulaire opposé.

### Q13
> [!INDICATION]
> Un spectrogramme date l’arrivée d’un paquet dans une bande de fréquences. Quelle vitesse donne le temps de transport de ce paquet ?

> [!INDICATION]
> L’heure d’émission n’est pas indiquée. Écrire deux lois de temps d’arrivée pour des points d’une même trace, puis les soustraire.

#### Solution

Le nombre d’onde positif en VLF vaut $k=\sqrt{a\omega}/c$. Il faut distinguer le déplacement d’une phase et celui de l’enveloppe :

$$
\begin{aligned}
v_\varphi&=\frac{\omega}{k}=c\sqrt{\frac{\omega}{a}},\\
v_g&=\left(\frac{\mathrm dk}{\mathrm d\omega}\right)^{-1}=2c\sqrt{\frac{\omega}{a}}.
\end{aligned}
$$

Les deux vitesses croissent avec la fréquence, mais c’est **$v_g$** qui intervient dans la datation. Après une émission brève à large bande, les hautes fréquences arrivent d’abord. Le récepteur restitue un son dont la hauteur diminue : c’est le siffleur.

Appelons $L$ la longueur du trajet et supposons $a$ constant comme dans le modèle. Une composante centrée sur $\nu$ arrive à l’instant

$$t(\nu)=t_e+\frac{L\sqrt a}{2c\sqrt{2\pi}}\,\nu^{-1/2}.$$

Sur un spectrogramme exploitable, on relèverait l’instant au centre de la trace pour plusieurs fréquences et on tracerait $t$ en fonction de $\nu^{-1/2}$. L’ordonnée à l’origine est inconnue, mais la pente donne $L$. Avec deux points seulement,

$$\boxed{L=\frac{2c\sqrt{2\pi}}{\sqrt a}\,\frac{t_b-t_h}{\nu_b^{-1/2}-\nu_h^{-1/2}}}$$

Les deux différences sont positives si $b$ désigne la basse fréquence. Pour une lecture en kilohertz, on peut prendre $X=(\nu/(1\ \mathrm{kHz}))^{-1/2}$ : le facteur qui multiplie $\Delta t/\Delta X$ vaut alors $2{,}5\times10^4\ \mathrm{km\,s^{-1}}$. **L’extrait décrit les axes et le codage en gris de la figure 6, mais ne fournit pas de points de la trace.** Le facteur de conversion est calculable, la pente mesurée ne l’est pas.

## Partie II — Ondes acoustiques sous-marines

**II.A – Ondes acoustiques dans l’eau**

On étudie d’abord des perturbations d’un état hydrostatique, non d’un état de pression uniforme. Trois relations interviennent : la conservation de la masse, la dynamique du fluide et la loi de compressibilité.

### Q14
> [!INDICATION]
> Choisir un volume de contrôle fixe. Quelle grandeur traverse sa frontière lorsqu’une masse de fluide entre ou sort ?

#### Solution

Pour un volume fixe $V$ de normale extérieure $\vec n$, le débit massique sortant est le flux de $\rho\vec v$. Sans source ni puits de masse,

$$\frac{\mathrm d}{\mathrm dt}\int_V\rho\,\mathrm dV=-\int_{\partial V}\rho\vec v\cdot\vec n\,\mathrm dS.$$

Le volume étant fixe, on peut dériver sous l’intégrale. Le théorème de la divergence transforme le second membre en intégrale de volume. Comme le bilan est valable pour tout $V$,

$$\boxed{\partial_t\rho+\nabla\cdot(\rho\vec v)=0}$$

Cette équation de **continuité** exprime la conservation locale de la masse. On ne doit pas écrire d’emblée $\nabla\cdot\vec v=0$ : la faible compressibilité de l’eau est précisément ce qui permet la propagation acoustique.

### Q15
> [!INDICATION]
> Identifier d’abord les termes qui existent en l’absence d’onde, puis les termes contenant un seul facteur perturbé.

> [!INDICATION]
> Dans la pesanteur, séparer le poids à l’équilibre et son petit supplément. Comparer ce dernier au gradient de surpression à l’échelle d’une longueur d’onde.

#### Solution

À l’équilibre, la vitesse est nulle et la masse volumique vaut $\rho_0$ dans le modèle. Ainsi $\nabla P_s=\rho_0\vec g$ ; le signe est positif suivant $z$ puisque la profondeur croît vers le bas.

Dans la continuité, $\partial_t\rho=\rho_0\chi\partial_t p_a$. Le flux massique vaut $\rho_0\vec v$ au premier ordre, car le produit $p_a\vec v$ est d’ordre deux. En divisant par $\rho_0$,

$$\boxed{\chi\partial_t p_a+\nabla\cdot\vec v=0}$$

Dans la dynamique, on néglige la viscosité à ce stade. L’accélération convective est quadratique en vitesse ; son rapport à l’accélération locale est de l’ordre de $|\vec v|/c_a$. Le facteur $\rho$ qui multiplie $\partial_t\vec v$ peut lui aussi être remplacé par $\rho_0$. Après soustraction de l’équilibre hydrostatique, il reste

$$\rho_0\partial_t\vec v=-\nabla p_a+\rho_0\chi p_a\vec g.$$

Le rapport du poids perturbé au gradient acoustique est de l’ordre de $\rho_0\chi g\lambda_a$, à un facteur $2\pi$ près dans le choix de l’échelle du gradient. On identifie en Q16 $\rho_0\chi=1/c_a^2$ : l’hypothèse sur la longueur d’onde permet donc de négliger ce terme. La seconde équation est

$$\boxed{\rho_0\partial_t\vec v=-\nabla p_a}$$

> [!PIEGE]
> Le terme $\rho_0\chi p_a\vec g$ n’est pas d’ordre deux : il est linéaire en $p_a$. C’est l’hypothèse de longueur d’onde courte à l’échelle $c_a^2/g$ qui le rend négligeable.

### Q16
> [!INDICATION]
> Faire apparaître la même dérivée de la vitesse dans les deux équations linéarisées, pour l’éliminer.

#### Solution

La dérivation temporelle de la continuité donne $\partial_t(\nabla\cdot\vec v)=-\chi\partial_t^2p_a$. La divergence de l’équation d’Euler fournit le même membre de gauche, multiplié par $\rho_0$, sous la forme $-\Delta p_a$. En identifiant,

$$\Delta p_a=\rho_0\chi\,\partial_t^2p_a.$$

Par comparaison avec l’équation d’onde sans dispersion,

$$\boxed{c_a=(\rho_0\chi)^{-1/2}}$$

La masse volumique représente l’inertie du milieu. L’inverse de la compressibilité représente sa raideur : à inertie fixée, un fluide moins compressible transmet le son plus vite.

### Q17
> [!INDICATION]
> Séparer la dépendance en temps, connue, de l’amplitude spatiale, encore inconnue.

#### Solution

Écrivons la pression réelle sous la forme $\operatorname{Re}(\widehat p(\vec r)e^{-i\omega t})$. La dérivée temporelle seconde de l’expression complexe vaut $-\omega^2\widehat p e^{-i\omega t}$. Il en résulte l’équation de **Helmholtz**

$$\boxed{\Delta\widehat p+k_a^2\widehat p=0}$$

où $k_a=\omega/c_a$. Aucune géométrie plane ou sphérique n’a été imposée par le seul choix d’un régime harmonique.

### Q18
> [!INDICATION]
> Choisir le signe de la phase qui se déplace vers les $X$ croissants. Utiliser ensuite l’équation vectorielle de quantité de mouvement, pas seulement l’équation de propagation scalaire.

#### Solution

Les plans de phase constante sont perpendiculaires à $\vec e_X$. Une fonction de $t-X/c_a$ se déplace sans déformation dans le sens positif ; dans le cas sinusoïdal, l’amplitude $p_m$ et la phase initiale $\varphi$ sont libres :

$$p_a(X,t)=p_m\cos(k_aX-\omega t+\varphi).$$

Le gradient spatial de la forme complexe est $ik_a\widehat p\vec e_X$. La relation $\rho_0\partial_t\vec v=-\nabla p_a$ impose donc

$$-i\omega\rho_0\widehat{\vec v}=-ik_a\widehat p\,\vec e_X.$$

En revenant aux champs réels, on trouve pour la partie acoustique de la vitesse

$$\boxed{\vec v(X,t)=\frac{p_a(X,t)}{\rho_0c_a}\vec e_X}$$

Les particules oscillent selon la direction de propagation : l’onde acoustique plane est **longitudinale**. Les deux perturbations sont en phase pour le sens de propagation choisi.

> [!PIEGE]
> Le texte place $Z_a$ en facteur de la **pression** pour obtenir la vitesse. Ce coefficient vaut donc $1/(\rho_0c_a)$ : c’est une admittance. L’impédance spécifique usuelle vaut $\rho_0c_a$ et s’exprime en $\mathrm{Pa\,s\,m^{-1}}$. La suite de l’énoncé confirme la relation physique $v_a=p_a/(\rho_0c_a)$.

### Q19
> [!INDICATION]
> Dans la dérivée radiale de la pression sphérique, ne dériver ni la seule phase, ni la seule amplitude. Comparer les deux termes obtenus.

#### Solution

L’amplitude complexe spatiale s’écrit $\widehat p=Ae^{ik_a r}/r$. Une dérivation donne

$$\partial_r\widehat p=\left(ik_a-\frac1r\right)\widehat p.$$

En utilisant l’équation radiale $i\omega\rho_0\widehat v_r=\partial_r\widehat p$, on obtient

$$\widehat v_r=\frac{\widehat p}{\rho_0 c_a}\left(1+\frac{i}{k_a r}\right).$$

Le terme supplémentaire est en quadrature avec la pression. Il est négligeable en amplitude pour **$k_a r\gg1$**. C’est le **champ lointain** : à l’échelle d’une longueur d’onde, le front est presque plan et le facteur géométrique $1/r$ varie peu. On peut alors utiliser le rapport pression/vitesse de l’onde plane, avec la direction locale $\vec e_r$.

### Q20
> [!INDICATION]
> Écrire « force de pression scalaire vitesse du capteur », puis moyenner. Le capteur suit ici le mouvement de l’eau.

#### Solution

Pour la normale choisie dans la question, la puissance reçue est $P\vec n\cdot\vec v\,\mathrm dS$. La pression statique ne contribue pas à sa moyenne : elle multiplie une vitesse oscillante de moyenne nulle. Pour la surpression, la règle de moyenne harmonique donne

$$\langle p_a v_r\rangle=\tfrac12\operatorname{Re}(\widehat p\,\widehat v_r^{\,*}).$$

En champ lointain, la vitesse radiale est en phase avec la surpression avec le coefficient réel $1/(\rho_0c_a)$. L’intensité transportée suivant le rayon vaut donc

$$\boxed{I_a=\frac{|\widehat p|^2}{2\rho_0c_a}}$$

Le capteur intercepte le flux à travers son aire projetée :

$$\boxed{\frac{\mathrm d\overline{\mathcal P}}{\mathrm dS}=I_a\,\vec e_r\cdot\vec n}$$

Un contrôle consiste à entourer une source isotrope d’une sphère : comme $|\widehat p|=|A|/r$, le produit $4\pi r^2 I_a$ est constant. La baisse de l’intensité en $1/r^2$ ne traduit donc, à elle seule, aucune dissipation.

### Q21
> [!INDICATION]
> Faire apparaître le module de l’exponentielle complexe avant de prendre le logarithme. À quel stade passe-t-on d’une amplitude à une intensité ?

#### Solution

Avec la convention de phase du sujet, $e^{ikr}=e^{ik'r}e^{-k''r}$. Entre deux rayons, le rapport des intensités est alors

$$\frac{I_a(r_0)}{I_a(r)}=\left(\frac r{r_0}\right)^2 e^{2k''(r-r_0)}.$$

En prenant dix fois le logarithme décimal, on trouve

$$P=20\log_{10}(r/r_0)+\frac{20k''}{\ln 10}(r-r_0).$$

Le premier terme est géométrique ; le second mesure la perte supplémentaire proportionnelle à la longueur parcourue. Ainsi,

$$\boxed{\alpha=\frac{20k''}{\ln 10}}$$

Si $k''$ est en $\mathrm{m^{-1}}$, $\alpha$ est en $\mathrm{dB\,m^{-1}}$. Une perte positive demande $k''>0$ avec cette convention.

### Q22
> [!INDICATION]
> Calculer d’abord le module de la partie imaginaire. Vérifier le signe en demandant si l’amplitude augmente ou diminue quand $r$ croît.

> [!INDICATION]
> Pour définir une longueur caractéristique, préciser quelle grandeur doit être divisée par $e$, après retrait de la divergence sphérique.

#### Solution

Avec les données de l’annexe, $\rho_0=1{,}025\times10^3\ \mathrm{kg\,m^{-3}}$ et $\eta=1{,}52\times10^{-3}\ \mathrm{Pa\,s}$. Pour $c_a\simeq1500\ \mathrm{m\,s^{-1}}$, les grandeurs à calculer sont

$$
\begin{aligned}
k'&=2\pi\nu/c_a,\\
\kappa=|k''|&=\frac{\eta(2\pi\nu)^2}{2\rho_0 c_a^3}.
\end{aligned}
$$

**Convention de signe.** La formule admise à cette question affiche $k''=-\kappa$. Les valeurs littérales sont donc négatives. Mais le facteur radial de Q21 est $e^{-k''r}$ : le signe négatif donnerait un gain. Pour décrire la viscosité comme une perte, on écrit le facteur d’amplitude $e^{-\kappa r}$, ce qui correspond à $k''=+\kappa$ dans la phase de Q21.

| $\nu$ | $k'$ ($\mathrm{m^{-1}}$) | $k''$ selon la formule imprimée ($\mathrm{m^{-1}}$) | $1/\kappa$ (amplitude) | $1/(2\kappa)$ (intensité) |
|---|---:|---:|---:|---:|
| $3\ \mathrm{kHz}$ | $12{,}6$ | $-7{,}8\times10^{-8}$ | $1{,}3\times10^4\ \mathrm{km}$ | $6{,}4\times10^3\ \mathrm{km}$ |
| $30\ \mathrm{kHz}$ | $126$ | $-7{,}8\times10^{-6}$ | $1{,}3\times10^2\ \mathrm{km}$ | $64\ \mathrm{km}$ |

Ces longueurs ne concernent que la perte visqueuse. Elles sont divisées par cent quand la fréquence est multipliée par dix : cette forte dépendance vient du carré de $k'$ dans la loi admise.

**II.B – Rayons acoustiques**

L’échelle de variation de la célérité devient ici très grande devant la longueur d’onde. Au lieu de calculer le champ en tout point, on cherche les normales aux fronts d’onde, puis on suit ces rayons dans le profil de célérité.

### Q23
> [!INDICATION]
> Examiner l’argument de l’exponentielle. En optique, quelle longueur accumule un supplément de phase quand l’indice n’est pas uniforme ?

#### Solution

La quantité $k_0\mathcal L$ est une phase. Puisque $k_0=\omega/c_{a0}$ est en $\mathrm{m^{-1}}$, **$\mathcal L$ est homogène à une longueur**. Il s’agit de l’analogue du chemin optique. Le long d’un rayon, à partir d’une origine de phase fixée, le chemin acoustique s’écrit $\int n\,\mathrm ds$. Un même mètre géométrique ne contribue donc pas de la même manière au chemin acoustique dans deux couches d’indices différents.

### Q24
> [!INDICATION]
> Dans l’équation admise, comparer le terme contenant une dérivée supplémentaire de la phase au terme de gradient au carré.

#### Solution

Pour ne garder que le terme dominant, il faut

$$\frac{|\Delta\mathcal L|}{k_0}\ll|\nabla\mathcal L|^2.$$

Si le gradient, de norme de l’ordre de $n$, change sur une longueur $\ell$, son terme de divergence est de l’ordre de $n/\ell$. La condition devient $k_0n\ell\gg1$. Autrement dit, la longueur d’onde locale $2\pi/(k_0n)$ doit être petite à l’échelle de variation de l’indice et de la direction de propagation.

L’équation restante est celle de l’**eikonale**, $|\nabla\mathcal L|^2=n^2$. L’indice étant positif, on définit la direction unitaire $\vec u$ du gradient :

$$\boxed{\nabla\mathcal L=n(\vec r)\vec u}$$

C’est le régime de l’acoustique géométrique. Il néglige la **diffraction**, liée à la longueur d’onde finie ; il ne néglige pas la réfraction, que l’on va précisément calculer.

### Q25
> [!INDICATION]
> Prendre un petit déplacement qui reste sur une surface $\mathcal L=\mathrm{constante}$ et calculer la variation de $\mathcal L$.

#### Solution

Sur une telle surface, $\mathrm d\mathcal L=\nabla\mathcal L\cdot\mathrm d\vec r=0$. Le gradient est donc normal à tous les déplacements tangents. Or le rayon acoustique a par définition la direction de $\vec u$, celle de ce gradient.

**Les rayons coupent orthogonalement les surfaces d’égal chemin acoustique.** À un instant donné, ces surfaces sont aussi celles d’égale phase. Ce résultat est l’analogue acoustique du **théorème de Malus** en optique géométrique.

### Q26
> [!INDICATION]
> Passer de couches discrètes à un profil continu en conservant l’invariant de Snell-Descartes. Examiner la valeur de l’angle là où le rayon cesse de descendre.

#### Solution

La normale aux couches est verticale. On mesure $\theta$ à partir de la verticale descendante, de sorte que la tangente a pour composantes $(\sin\theta,\cos\theta)$ dans le plan $(x,z)$. L’invariant de réfraction vaut $n(z)\sin\theta=\sin\theta_0$, car l’indice au départ vaut 1. Avec $n=c_{a0}/c_a$, il s’écrit

$$\sin\theta=\frac{c_a(z)}{c_{a0}}\sin\theta_0.$$

La tangente devient horizontale au point le plus profond. Pour que $\sin\theta$ atteigne 1 à partir d’une valeur inférieure, la célérité doit y être plus élevée qu’au départ. Comme ce point a $z>0$ et $c_a=c_{a0}(1+\Omega z)$, **$\Omega$ est positif**.

Le rayon se courbe vers la région de célérité plus faible. Au-delà de la profondeur de retournement, l’invariant imposerait un sinus supérieur à 1. La remontée s’interprète comme une **réflexion totale par réfraction continue**, analogue au retournement d’un rayon lumineux dans un mirage.

### Q27
> [!INDICATION]
> La géométrie d’une courbe plane se lit dans la rotation de sa tangente par unité de longueur parcourue. Paramétrer le rayon par son abscisse curviligne.

> [!INDICATION]
> Dériver l’expression de $\sin\theta$ obtenue en Q26 et utiliser la projection verticale d’un déplacement élémentaire le long du rayon.

#### Solution

Le long du rayon paramétré par $s$, la composante verticale de la tangente est $\mathrm dz/\mathrm ds=\cos\theta$. Dérivons la relation $\sin\theta=(1+\Omega z)\sin\theta_0$ :

$$\cos\theta\,\frac{\mathrm d\theta}{\mathrm ds}=\Omega\sin\theta_0\,\frac{\mathrm dz}{\mathrm ds}.$$

En dehors du point horizontal, on peut simplifier par $\cos\theta$. La relation obtenue s’y prolonge par continuité :

$$\frac{\mathrm d\theta}{\mathrm ds}=\Omega\sin\theta_0.$$

La courbure a donc un module constant. Géométriquement, sur un cercle un arc $\mathrm ds$ fait tourner le rayon, et donc aussi la tangente, de $|\mathrm d\theta|=\mathrm ds/r_c$. On trouve

$$\boxed{r_c=\frac{1}{|\Omega\sin\theta_0|}}$$

On peut vérifier le centre explicitement. Avec l’origine en $S$, intégrons $\mathrm dx=\sin\theta\,\mathrm ds$ et $\mathrm dz=\cos\theta\,\mathrm ds$ :

$$
\begin{aligned}
x&=\frac{\cos\theta_0-\cos\theta}{\Omega\sin\theta_0},\\
z&=\frac{\sin\theta-\sin\theta_0}{\Omega\sin\theta_0}.
\end{aligned}
$$

Ces coordonnées sont celles d’un cercle de centre $(\cot\theta_0/\Omega,-1/\Omega)$. La couche physique n’en contient qu’un arc. Si le gradient est nul, la courbure s’annule et l’on retrouve un rayon rectiligne.

### Q28
> [!INDICATION]
> En $H$, distinguer ce qui change de signe dans le profil de célérité de ce qui reste continu pour le rayon. Placer le prochain point de tangente horizontale avant de prolonger le dessin.

#### Solution

En $H$, le rayon atteint $z=0$ en **montant**, avec l’angle orienté $\pi-\theta_0$ par rapport à la verticale descendante. La célérité est continue : la tangente ne se brise pas. Le gradient, lui, passe de $\Omega_0>0$ à $\Omega_1<0$ ; la courbure change donc de signe. Le rayon décrit un arc dans la couche supérieure, devient horizontal en son point le plus haut, puis redescend sur l’axe.

```text
                        couche supérieure
                           .--- B ---.
                         /             \
axe z = 0    S----------H---------------K----------→ x
               \      /                   \
                 '- A'                      '- ...
                        couche inférieure (z > 0)
```

Le trait horizontal est l’axe du canal. À partir de $K$, le rayon repart comme en $S$. Le rayon de courbure dans chaque couche vaut $1/(|\Omega_i|\sin\theta_0)$ : si les modules des gradients diffèrent, les arcs supérieurs et inférieurs n’ont pas la même taille.

**Analogue : une fibre optique à gradient d’indice.** L’axe est ici un minimum de célérité, donc un maximum d’indice. De part et d’autre, la réfraction ramène le rayon vers cette région, sans réflexion sur une paroi matérielle.

### Q29
> [!INDICATION]
> Ne pas diviser la longueur de l’arc par une célérité constante. Écrire le temps élémentaire et prendre pour variable l’angle de la tangente.

> [!INDICATION]
> Au retour à la profondeur de $S$, l’angle a le même sinus qu’au départ, mais la composante verticale de la tangente a changé de signe.

#### Solution

Sur l’arc inférieur, $\theta$ augmente de $\theta_0$ à $\pi-\theta_0$, avec $\pi/2$ au point de profondeur maximale. La géométrie donne l’élément d’arc et la réfraction donne la célérité locale :

$$
\begin{aligned}
\mathrm ds&=\frac{\mathrm d\theta}{\Omega_0\sin\theta_0},\\
c_a(z)&=c_{a0}\frac{\sin\theta}{\sin\theta_0}.
\end{aligned}
$$

Les facteurs $\sin\theta_0$ se simplifient dans le temps élémentaire. Il vient

$$
\begin{aligned}
\delta t_0
&=\frac{1}{\Omega_0c_{a0}}\int_{\theta_0}^{\pi-\theta_0}\frac{\mathrm d\theta}{\sin\theta}\\
&=\frac{1}{\Omega_0c_{a0}}\left[\ln\tan\frac{\theta}{2}\right]_{\theta_0}^{\pi-\theta_0}.
\end{aligned}
$$

La tangente en demi-angle à la borne supérieure est la cotangente du demi-angle initial. On obtient

$$\boxed{\delta t_0=-\frac{2}{\Omega_0c_{a0}}\ln\tan\frac{\theta_0}{2}}$$

Le logarithme est négatif et la durée positive. Ici $\Omega_0$ est un **gradient relatif de célérité**, en $\mathrm{m^{-1}}$, et non la pulsation cyclotron de la partie I : le préfacteur a bien la dimension d’un temps.

### Q30
> [!INDICATION]
> Comparer la durée non à la longueur du rayon, mais à sa portée horizontale. Calculer ce rapport pour un arc avant de sommer sur plusieurs oscillations.

#### Solution

Sur l’arc $SH$, la portée vaut $\int_S^H\sin\theta\,\mathrm ds$. En utilisant la même variable que pour la durée, on obtient

$$
\begin{aligned}
\delta x_0
&=\frac{1}{\Omega_0\sin\theta_0}\int_{\theta_0}^{\pi-\theta_0}\sin\theta\,\mathrm d\theta\\
&=\frac{2\cot\theta_0}{\Omega_0}.
\end{aligned}
$$

Dans la couche supérieure, le sens de variation de $\theta$ s’inverse, ainsi que le signe du gradient. Les expressions positives de portée et de durée sont donc celles de la couche inférieure avec $|\Omega_1|$ au lieu de $\Omega_0$. Pour l’une comme pour l’autre,

$$\frac{\delta t_i}{\delta x_i}=-\frac{\tan\theta_0}{c_{a0}}\ln\tan\frac{\theta_0}{2}.$$

Ce rapport commun permet d’additionner directement les portées et les temps. Le résultat est exact entre passages sur l’axe constituant des arcs complets ; sur une grande distance, la contribution relative d’une fraction d’arc aux extrémités est négligeable. Ainsi,

$$\boxed{\Delta t=\frac{\Delta x}{c_{a0}}f(\theta_0)}$$

avec $f(\theta_0)=-\tan\theta_0\ln\tan(\theta_0/2)$.

> [!METHODE]
> Les gradients déterminent séparément la largeur de chaque arc et son temps de parcours. Leur disparition dans le rapport ne signifie pas que le canal est homogène : elle vient de la même dépendance des deux grandeurs en $1/|\Omega_i|$.

### Q31
> [!INDICATION]
> L’expression est indéterminée à l’horizontale. Introduire l’écart angulaire à l’horizontale ou utiliser la primitive de Q29 pour étudier le logarithme.

#### Solution

Posons $\varepsilon=\pi/2-\theta_0>0$. Le facteur $\tan\theta_0=\cot\varepsilon$ est équivalent à $1/\varepsilon$. Pour l’autre facteur, il est utile de revenir à l’intégrale :

$$-\ln\tan\frac{\theta_0}{2}=\int_{\theta_0}^{\pi/2}\frac{\mathrm d\theta}{\sin\theta}.$$

Sur ce petit intervalle, l’intégrande tend vers 1 ; l’intégrale est donc équivalente à $\varepsilon$. Le produit tend vers **$f(\pi/2)=1$ par prolongement continu**. Un rayon de plus en plus proche de l’horizontale s’écarte de moins en moins de l’axe : à la limite, la durée est simplement $\Delta x/c_{a0}$.

### Q32
> [!INDICATION]
> Deux effets sont en concurrence : la longueur géométrique du trajet et la célérité dans les couches visitées. Pour les départager, comparer l’intégrale de Q31 à celle qui donne $\cot\theta_0$.

#### Solution

Pour $0<\theta<\pi/2$, on a $1/\sin\theta<1/\sin^2\theta$. Par intégration,

$$-\ln\tan\frac{\theta_0}{2}<\int_{\theta_0}^{\pi/2}\frac{\mathrm d\theta}{\sin^2\theta}=\cot\theta_0.$$

La multiplication par $\tan\theta_0>0$ donne **$0<f(\theta_0)<1$**. Le rayon incliné arrive donc avant le rayon axial à portée horizontale égale, pour les trajets complets comparés.

En effet, le trajet axial est le plus court géométriquement, mais il se déroule **entièrement dans la couche la plus lente**. Le rayon incliné passe une partie de son trajet dans des couches plus rapides ; sur l’ensemble de l’arc, ce gain dépasse le coût du détour. Il ne serait pas correct de prétendre que la composante horizontale de sa vitesse est partout supérieure à $c_{a0}$ : au départ, elle vaut seulement $c_{a0}\sin\theta_0$.

### Q33
> [!INDICATION]
> Dans le modèle sans pertes, l’enjeu est de reconnaître une succession de sons, non de calculer une intensité minimale. Chercher dans l’annexe la durée du motif le plus court à préserver.

> [!INDICATION]
> Proposer un faisceau centré sur l’horizontale. Comparer, pour la même portée, l’instant d’arrivée par l’axe et celui d’un rayon guidé du bord du faisceau.

#### Solution

L’annexe donne une durée de **une à quelques secondes par note**. Si les copies d’une note qui ont suivi des chemins différents arrivent sur un intervalle aussi grand que la note, sa séparation avec la note suivante devient difficile. Prenons comme durée tolérable $\tau\sim1\ \mathrm s$ ; employer la durée du chant entier ne testerait pas la conservation de ses détails.

Supposons que les rayons reçus occupent un faisceau de demi-ouverture $10^\circ$ par rapport à l’horizontale. Pour le rayon extrême descendant, cela signifie $\theta_0=80^\circ$ **par rapport à la verticale**. Ce choix correspond à des rayons peu inclinés : la célérité au point de retournement ne doit dépasser $c_{a0}$ que du facteur $1/\sin80^\circ\simeq1{,}015$. Il s’agit d’une hypothèse d’émission, pas d’une directivité mesurée.

Sur ce faisceau, le temps le plus long est celui du trajet axial. Le temps du bord incliné est plus court ; la fonction $f$ augmente vers 1 quand on se rapproche de l’horizontale. Cela se vérifie aussi par dérivation : le signe de $f'(\theta)$ est celui de $\ln\cot(\theta/2)-\cos\theta$, positif car l’intégrale de $1/\sin u$ de $\theta$ à $\pi/2$ est supérieure à celle de $\sin u$ sur le même intervalle.

Pour un émetteur et un récepteur sur l’axe, on estime donc l’étalement des temps sur les trajets reçus par

$$\delta t_{\mathrm{étal}}\simeq\frac{D}{c_{a0}}\big[1-f(80^\circ)\big].$$

Numériquement $1-f(80^\circ)\simeq5{,}1\times10^{-3}$. Avec $c_{a0}$ de l’ordre de $1500\ \mathrm{m\,s^{-1}}$, la condition $\delta t_{\mathrm{étal}}\lesssim\tau$ donne

$$\boxed{D_{\max}\sim\frac{c_{a0}\tau}{1-f(80^\circ)}\simeq3\times10^5\ \mathrm m}$$

On trouve ainsi **quelques centaines de kilomètres** pour distinguer des notes d’une seconde avec cette ouverture. Un faisceau plus étroit ou un motif plus long conduit à une portée estimée plus grande. Le résultat suppose que plusieurs trajets guidés contribuent effectivement au signal. Il ne prédit pas jusqu’où un son isolé reste détectable : cela demanderait aussi un bilan de puissance, le bruit ambiant et un seuil auditif.

## Bilan

- **Savoir choisir la moyenne.** La vitesse instantanée de l’électron n’est pas sa vitesse de dérive. De même, une amplitude de pression n’est pas une intensité : le flux moyen fait intervenir un produit de grandeurs réelles.
- **Contrôler les conventions avant les calculs.** Le sens de $\vec v\times\vec B$, le signe de la phase complexe, le sens de la normale au capteur et l’origine des angles de réfraction ont chacun une conséquence mesurable.
- **Identifier ce qui disperse un signal.** Dans l’ionosphère, deux fréquences ne se propagent pas à la même vitesse de groupe. Dans le canal SOFAR du modèle, deux rayons peuvent transporter **la même fréquence** et arriver à des instants différents.
- **Pour une estimation ouverte**, choisir une grandeur observable, annoncer l’hypothèse nécessaire et donner la portée du résultat. Une pente de spectrogramme mesurerait une longueur de trajet ; une durée de note fournit seulement un critère conditionnel d’intelligibilité.
