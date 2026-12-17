# Mines-Ponts PSI — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d837ab229915bd3e06feb125d2590c1957f639b7#diff-5f915cff568cac5e6c1aebb43ca912247d569d493ff764dfe74854b54b91341a) |

## Présentation du sujet

**1. Présentation — Mouvement de roulis et stabilisateur gyroscopique.** Comment agir sur le roulis avec un mécanisme dont l'actionneur fait tourner une enceinte autour d'un **autre** axe ? Le lien entre les deux axes est le moment cinétique du volant. La partie 2 établit ce lien, la partie 3 l'utilise dans une boucle de commande, la partie 4 précise comment obtenir la vitesse du volant et à quel moment autoriser la stabilisation.

- **Q1–Q9 :** changements de base, moment dynamique, identification par un lâcher, régime sinusoïdal. La difficulté est de dériver le moment cinétique dans le bon référentiel.
- **Q10–Q22 :** chaîne de puissance, mécanisme à deux boucles, compressibilité, schémas-blocs et avance de phase. Il faut distinguer le transfert depuis le courant du transfert depuis le couple de mer.
- **Q23–Q25 :** dimensionnement inertiel et logique séquentielle. Ces questions peuvent s'aborder indépendamment de la réduction du schéma-blocs.

**Gestion des 4 h.** Une répartition possible est de consacrer 75 minutes à la dynamique, 115 minutes à l'hydraulique et à l'automatique, 35 minutes à la mise en œuvre et 15 minutes à la lecture et aux vérifications. Le graphe de Q2, l'identification de Q4, le calcul d'erreur de Q19 et le bilan mécanique de Q23 sont à traiter même si un calcul de couplage a résisté. Sans calculatrice, les ordres de grandeur se lisent avantageusement en décibels.

Dans les solutions, $\Gamma=C_3\omega_m$ désigne le moment cinétique algébrique de rotation propre du volant.

## 2. Modélisation dynamique du stabilisateur gyroscopique

Le bateau 1 roule par rapport à la terre 0 ; l'enceinte 2 bascule par rapport au bateau ; le volant 3 tourne par rapport à l'enceinte. Pour écrire la dynamique, on a besoin des vitesses **absolues**, alors que les angles du paramétrage décrivent des mouvements **relatifs**.

**2.1. Paramétrage**

### Q1
> [!INDICATION]
> Sur chaque figure, commencer par l'axe qui ne change pas. Les deux autres vecteurs forment le plan dans lequel on dessine l'angle.

> [!INDICATION]
> Composer d'abord les trois vitesses sans projeter. Il ne reste alors qu'un seul axe à décomposer pour obtenir toute l'expression dans la base 2.

#### Solution

Pour le roulis, $\vec x_0=\vec x_1$ est l'axe sortant du plan du dessin. On porte $\alpha$ de $\vec y_0$ vers $\vec y_1$, et de $\vec z_0$ vers $\vec z_1$.

Pour le Cardan, l'axe commun sortant est $\vec y_1=\vec y_2$. On porte $\beta$ de $\vec z_1$ vers $\vec z_2$ et de $\vec x_1$ vers $\vec x_2$.

Enfin, pour la rotation propre $\gamma$, l'axe commun sortant est $\vec z_2=\vec z_3$. L'angle va de $\vec x_2$ vers $\vec x_3$ et de $\vec y_2$ vers $\vec y_3$.

Sur chaque dessin, placer le premier vecteur de départ vers la droite et le second vers le haut, puis les faire tourner dans le sens antihoraire.

La composition avant projection donne :

$$\vec\Omega_{3/0}=\dot\alpha\,\vec x_1+\dot\beta\,\vec y_1+\omega_m\,\vec z_2.$$

Pour le changement de base autour de $\vec y_1$, le sens direct mène de $\vec z_1$ vers $\vec x_1$. Ainsi :

$$\begin{aligned}
\vec z_2&=\cos\beta\,\vec z_1+\sin\beta\,\vec x_1,\\
\vec x_2&=\cos\beta\,\vec x_1-\sin\beta\,\vec z_1,\\
\vec x_1&=\cos\beta\,\vec x_2+\sin\beta\,\vec z_2.
\end{aligned}$$

D'où la réponse dans la base demandée :

$$\boxed{\vec\Omega_{3/0}=\dot\alpha\cos\beta\,\vec x_2+\dot\beta\,\vec y_2+(\omega_m+\dot\alpha\sin\beta)\vec z_2}$$

> [!PIEGE]
> $\omega_m$ n'est pas, en général, toute la composante de la vitesse absolue suivant $\vec z_2$ : une partie de la rotation de roulis se projette aussi sur cet axe.

**2.2. Hypothèses et actions mécaniques**

### Q2
> [!INDICATION]
> Tracer une première fois le graphe avec les seules liaisons. Ajouter ensuite les actions à distance, l'eau et les deux actionneurs ; une liaison parfaite peut coexister avec un actionneur entre les mêmes solides.

#### Solution

Les sommets sont la terre 0, le bateau 1, l'enceinte 2 et le volant 3. Les arêtes cinématiques sont les pivots $0/1$ d'axe $(O,\vec x_0)$, $1/2$ d'axe $(O,\vec y_1)$ et $2/3$ d'axe $(O,\vec z_2)$.

À ce graphe on superpose :

| Origine et destinataire | Action à représenter |
|---|---|
| Terre sur 1 | $-M_1g\vec z_0$ en $G_1$, point de l'axe de roulis |
| Terre sur 3 | $-M_3g\vec z_0$ en $O$ ; le poids de 2 est négligé |
| Eau sur 1 | $\vec R_{\rm eau}$ et, en $O$, $C_{\rm eau}\vec x_0$ |
| Moteur, entre 2 et 3 | Couple $C_{\rm mot}\vec z_2$ sur 3, opposé sur 2 |
| Modulateur, entre 1 et 2 | $\vec R_h$ et, en $O$, $C_h\vec y_1$ sur 2 ; torseur opposé sur 1 |

Le redressement hydrostatique est déjà inclus dans $C_{\rm eau}$ : il ne faut pas l'ajouter une deuxième fois. De même, le « couple gyroscopique » n'est pas un actionneur supplémentaire à dessiner : il apparaîtra par le calcul de la dynamique.

### Q3
> [!INDICATION]
> Quelle projection élimine à la fois la réaction du pivot avec la terre et les moments des poids ? Pour que l'action motrice soit interne, où doit passer la frontière d'isolement ?

#### Solution

On entoure **tout l'ensemble mobile $\{1,2,3\}$**. Les actions réciproques entre 1, 2 et 3 disparaissent du bilan extérieur, mais les rotations de 2 et 3 contribuent encore au moment dynamique. En $O$, fixe dans la terre supposée galiléenne, on applique :

$$\vec\delta_O(\{1,2,3\}/0)\cdot\vec x_0=\sum\vec M_{O,\rm ext}\cdot\vec x_0.$$

Le pivot $0/1$ n'exerce pas de couple autour de son axe libre. Comme $G_1$ est sur cet axe, le poids du bateau ne donne pas non plus de moment de roulis ; le poids de 3 passe par $O$. Le membre de droite vaut donc $C_{\rm eau}$. Le membre de gauche approché par l'énoncé vaut $I_b\ddot\alpha+\Gamma\dot\beta$. Il s'agit bien d'une **équation de moment**, pas de résultante.

### Q4
> [!INDICATION]
> Le lâcher est une réponse libre dont la valeur finale est nulle. Pour utiliser un abaque de réponse à un échelon, translater l'ordonnée, pas l'axe des temps.

> [!INDICATION]
> Chercher d'abord une mesure sans dimension qui fixe l'amortissement. Relever ensuite le temps à partir duquel la courbe reste dans la bande à 5 %.

#### Solution

Sans houle ni gyroscope actif, le bateau obéit à $I_b\ddot\alpha+f_b\dot\alpha+k_b\alpha=0$. Écrivons $\alpha=\hat\alpha+\alpha_0$. La nouvelle grandeur part de zéro et vérifie :

$$\ddot{\hat\alpha}+2\xi\omega_0\dot{\hat\alpha}+\omega_0^2\hat\alpha=-\omega_0^2\alpha_0.$$

C'est l'équation d'un second ordre de gain statique 1 soumis à l'échelon $-\alpha_0$. Ici $\alpha_0=-10^\circ$ ; la valeur finale de $\hat\alpha$ est donc $10^\circ$.

Sur la courbe de $\alpha$, le premier maximum positif, divisé par $10^\circ$, donne directement le premier dépassement **en fraction de l'échelon**. On lit $\xi$ sur l'abaque des dépassements ou on utilise :

$$D_1=\exp\left(-\frac{\pi\xi}{\sqrt{1-\xi^2}}\right).$$

Sur la figure 7, le premier maximum de $\alpha$ vaut environ $7{,}3^\circ$. Le dépassement relatif $D_1\simeq0{,}73$ donne **$\xi\simeq0{,}10$** sur l'abaque.

La bande à 5 % a une demi-largeur de $0{,}5^\circ$ et est centrée sur la valeur finale. Pour $\alpha$, la courbe entre définitivement dans cette bande vers $24\ \mathrm{s}$.

L'abaque de l'annexe 3 donne alors $t_{5\,\%}\omega_0\simeq29$, d'où **$\omega_0\simeq1{,}2\ \mathrm{rad\,s^{-1}}$**. Les deux premiers maxima, vers $2{,}6$ et $7{,}9\ \mathrm{s}$, donnent une pseudo-période compatible avec ce résultat.

Indépendamment du graphique, l'identification des deux écritures de l'équation donne :

$$\begin{aligned}
k_b&=I_b\omega_0^2,\\
f_b&=2I_b\xi\omega_0.
\end{aligned}$$

**2.3. Comportement dynamique**

### Q5
> [!INDICATION]
> Pour obtenir l'équation de Cardan, se placer du côté mobile du pivot de Cardan. Une projection sur son axe libre élimine ses inconnues de liaison.

> [!INDICATION]
> L'inertie du volant est diagonale aussi dans la base 2. En revanche, cette base n'est pas galiléenne : ne pas dériver seulement les composantes du moment cinétique.

#### Solution

On isole $\{2,3\}$. Le moteur est à l'intérieur de cette frontière. Le pivot $1/2$ ne transmet pas de moment suivant $\vec y_1$. Le poids de 3 n'a pas de moment en $O$, et 2 est supposé sans masse ni inertie dans ce calcul.

Le théorème du moment dynamique en $O$, projeté sur $\vec y_1$, a donc pour membre extérieur **$C_h$**.

Le point $O$ est le centre d'inertie du volant. Les moments d'inertie transversaux sont égaux : quelle que soit la rotation de la base 3 autour de $\vec z_2$, on garde les composantes principales $A_3,A_3,C_3$ dans la base 2. Il résulte de Q1 que :

$$\vec\sigma_O=A_3\dot\alpha\cos\beta\,\vec x_2+A_3\dot\beta\,\vec y_2+C_3(\omega_m+\dot\alpha\sin\beta)\vec z_2.$$

Comme $O$ est fixe dans 0, $\vec\delta_O$ est la dérivée galiléenne de ce vecteur. La dérivée prise dans 2 fournit $A_3\ddot\beta$ suivant $\vec y_2$. Pour le terme de transport il faut employer la vitesse de **la base de dérivation 2**, qui ne contient pas la rotation propre $\omega_m\vec z_2$ :

$$\vec\Omega_{2/0}=\dot\alpha\cos\beta\,\vec x_2+\dot\beta\,\vec y_2+\dot\alpha\sin\beta\,\vec z_2.$$

La composante du produit vectoriel recherchée est $\Omega_z\sigma_x-\Omega_x\sigma_z$. On obtient ainsi :

$$\vec\delta_O\cdot\vec y_2=A_3\ddot\beta+(A_3-C_3)\dot\alpha^2\sin\beta\cos\beta-\Gamma\dot\alpha\cos\beta.$$

En égalant ce résultat à $C_h$ :

$$\boxed{A_3\ddot\beta=C_h+\Gamma\dot\alpha\cos\beta+(C_3-A_3)\dot\alpha^2\sin\beta\cos\beta}$$

> [!METHODE]
> Un contrôle court consiste à dériver le scalaire $\vec\sigma_O\cdot\vec y_1$. Il faut alors retrancher $\vec\sigma_O\cdot(\mathrm d\vec y_1/\mathrm dt)_0$ pour retrouver $\vec\delta_O\cdot\vec y_1$. C'est la même correction de base mobile.

### Q6
> [!INDICATION]
> Distinguer les petites perturbations de la vitesse propre du rotor : celle-ci est une constante du point de fonctionnement, pas une petite quantité.

#### Solution

Au voisinage du repos en roulis et en précession, $\cos\beta$ vaut 1 au premier ordre. L'expression en $\dot\alpha^2\sin\beta$ disparaît de la linéarisation. Au contraire, $\Gamma\dot\alpha$ est du premier ordre en vitesse de roulis et doit être conservé. D'où :

$$\boxed{I_g\ddot\beta=C_h+\Gamma\dot\alpha}$$

L'inertie de Cardan est $I_g=A_3$.

**Pourquoi $A_3$ et non $C_3$ ?** Le terme d'accélération concerne la rotation autour de l'axe transverse de Cardan. L'inertie axiale $C_3$ intervient, elle, dans le moment cinétique $\Gamma$ qui assure le couplage.

### Q7
> [!INDICATION]
> Lire d'abord les deux équations à l'instant exact de l'application du couple. Puis se placer un court instant plus tard : une vitesse initialement nulle a pu prendre un signe.

#### Solution

Le document-réponse fixe un couple de mer $C_0>0$ à partir du repos. Au départ, aucun rappel ni frottement n'agit, puisque $\alpha=\dot\alpha=0$. Le terme gyroscopique de roulis est nul lui aussi puisque $\dot\beta=0$. Donc :

$$\ddot\alpha(0^+)=\frac{C_{\rm mer}(0^+)}{I_b}.$$

L'accélération de Cardan à cet instant vaut zéro, car elle dépend de la vitesse de roulis. Dès que $\dot\alpha$ devient positive, le couple de Cardan $\Gamma\dot\alpha$ devient positif, car le volant tourne dans le sens direct. D'après (3) avec $C_h=0$, $\ddot\beta$ devient positive. Par intégration à partir du repos :

$$\dot\beta=\frac{\Gamma}{I_g}\alpha.$$

Les choix à retenir pour le début du mouvement sont donc :

| Colonne du tableau | Choix à rayer | Choix restant |
|---|---|---|
| Variation de $\alpha$ | Négativement | Positivement |
| Couple gyroscopique sur le Cardan | Négatif | Positif |
| Variation de $\beta$ | Négativement | Positivement |
| Couple gyroscopique sur l'axe du bateau | Positif | Négatif |
| Le couple gyroscopique de roulis s'oppose à $C_0$ | Non | Oui |

> [!PIEGE]
> Au démarrage, le couple gyroscopique s'oppose aussi bien au déplacement qu'au sens de la vitesse qui vient d'apparaître. Pendant une oscillation complète, ces deux sens ne coïncident pas toujours : ici le couple est proportionnel à l'opposé de **l'angle** de roulis.

### Q8
> [!INDICATION]
> Puisque $C_h=0$, on peut intégrer une fois l'équation de Cardan. L'équation de roulis contient précisément la vitesse que donne cette intégration.

#### Solution

Avec les conditions initiales prescrites, $I_g\dot\beta=\Gamma\alpha$. La réaction gyroscopique sur le bateau est par conséquent $-\Gamma^2\alpha/I_g$. On voit apparaître un terme de **raideur équivalente**, et non un amortissement supplémentaire :

$$I_b\ddot\alpha+f_b\dot\alpha+\left(k_b+\Gamma^2/I_g\right)\alpha=C_{\rm mer}.$$

Le passage dans le domaine de Laplace, sans terme initial, donne :

$$\boxed{H(p)=\frac{1}{K+Ap+Bp^2}}$$

où $K=k_b+\Gamma^2/I_g$, $A=f_b$, $B=I_b$.

Si les racines du dénominateur sont réelles, leur produit $K/B$ est positif et leur somme $-A/B$ est négative : elles sont toutes deux négatives. Si elles sont complexes conjuguées, leur partie réelle vaut $-A/(2B)<0$. **Le transfert $C_{\rm mer}\to\alpha$ est donc stable.**

Cette conclusion est correctement délimitée. Par exemple, un couple de mer constant peut donner un roulis final constant non nul. La relation de Cardan donne alors une vitesse de basculement finale non nulle ; il n'est pas possible d'en conclure à une inclinaison $\beta$ bornée. C'est une raison de commander le basculement.

### Q9
> [!INDICATION]
> En régime établi, une sinusoïde traversant un système linéaire stable garde sa pulsation. Ce sont son amplitude et son origine de phase qui changent.

> [!INDICATION]
> À chaque pulsation demandée, relever le module en dB et la phase pour les deux configurations sur la figure 8. Diviser le nombre de décibels par 20 pour obtenir l'exposant demandé.

#### Solution

Avec le couple $C_0\sin(\omega t)$ :

$$\alpha(t)=C_0\lvert H(j\omega)\rvert\sin\bigl(\omega t+\arg H(j\omega)\bigr).$$

Le dénominateur est $X+jY$, avec $X=K_\star-I_b\omega^2$ et $Y=f_b\omega$. La raideur $K_\star$ est $k_b$ sur le bateau non stabilisé et $k_b+\Gamma^2/I_g$ sur le bateau muni du gyroscope libre. Ainsi :

$$\begin{aligned}
\lvert H(j\omega)\rvert&=(X^2+Y^2)^{-1/2},\\
\arg H(j\omega)&=-\arg(X+jY).
\end{aligned}$$

Sur la figure 8, un niveau de gain $g$ en dB correspond au rapport d'amplitude $10^{g/20}$. Les lectures sont approximatives.

| Configuration | $\omega$ en $\mathrm{rad\,s^{-1}}$ | Gain (dB) | Rapport en $\mathrm{rad/(N\,m)}$ | Phase |
|---|---:|---:|---:|---:|
| Sans stabilisation | 1 | $-91$ | $10^{-4{,}55}$ | $\simeq-24^\circ$ |
| Sans stabilisation | 10 | $-135{,}5$ | $10^{-6{,}78}$ | $\simeq-179^\circ$ |
| Avec stabilisation | 1 | $-138{,}5$ | $10^{-6{,}93}$ | $\simeq0^\circ$ |
| Avec stabilisation | 10 | $-128$ | $10^{-6{,}40}$ | $\simeq-4^\circ$ |

À $1\ \mathrm{rad\,s^{-1}}$, la baisse de $47{,}5\ \mathrm{dB}$ divise l'amplitude du roulis par environ 240 pour un même couple de mer. À $10\ \mathrm{rad\,s^{-1}}$, le gain augmente d'environ $7{,}5\ \mathrm{dB}$, soit un facteur 2,4. La raideur supplémentaire repousse la résonance vers les pulsations élevées, ce qui explique ces deux effets.

## 3. Modélisation du régulateur hydraulique

On passe d'une précession libre à une précession pilotée. Il faut successivement identifier le trajet de la puissance, la transmission mécanique et les signes des couplages dynamiques avant de fermer une boucle sur la mesure de roulis.

**3.1. Architecture du système**

### Q10
> [!INDICATION]
> Suivre la puissance, non les informations. À quel endroit passe-t-on d'un couple pression-débit à un couple de grandeurs force-vitesse ?

#### Solution

Les quatre blocs du document-réponse se lisent de gauche à droite.

| Étape | Élément | Ce qui sort de l'étape |
|---|---|---|
| Distribuer | Servo-distributeur | Énergie hydraulique distribuée vers les chambres choisies |
| Convertir | Vérins $a$ et $b$ | Énergie mécanique de translation des tiges |
| Transmettre | Structure articulée | Énergie mécanique de rotation autour de l'axe de Cardan |
| Agir sur le système | Enceinte portant le volant tournant | Variation d'orientation du moment cinétique, donc couple de roulis |

Le servo-distributeur reçoit à la fois l'énergie hydraulique fournie par l'alimentation et l'ordre transmis par le contrôleur électronique. La position de blocage du tiroir permet d'empêcher le déplacement des vérins sans arrêter la rotation propre du volant.

### Q11
> [!INDICATION]
> Faire d'abord un dessin de mouvement sans tuyaux : pour la rotation demandée, chaque distance entre attaches de vérin augmente-t-elle ou diminue-t-elle ?

> [!INDICATION]
> Ne pas confondre le sens de déplacement du tiroir et le sens du débit. C'est le contenu de la case qui vient en face des orifices qu'il faut suivre.

#### Solution

Pour chaque vérin, on oriente $\vec u_i$ de l'attache fixe vers l'attache mobile. Dans le référentiel bateau, la vitesse de variation de la longueur est $\dot\ell_i=\vec V_{\rm attache}\cdot\vec u_i$. Par exemple, les vitesses des points $A$ et $C$ de l'enceinte ont des sens opposés puisque $\overrightarrow{OA}=-\overrightarrow{OC}$. Le signe de leur projection sur **chaque axe orienté** permet de décider quelle tige doit sortir.

Sur le document-réponse, $A$ est l'attache haute et $C$ l'attache basse. Les deux tiges sont à gauche de leur corps. Une rotation antihoraire déplace $A$ vers la gauche et $C$ vers la droite. Elle correspond à la sortie de $a$ et à la rentrée de $b$.

La commande $U-$ déplace le tiroir vers le haut et amène la **case inférieure** en position active. Sur cette case, suivre le chemin depuis $p_{\rm alim}$ jusqu'à la sortie de travail dont part le rouge. L'autre sortie de travail communique avec $p_{\rm retour}$ et reçoit le bleu.

| Sens de la flèche autour de $O$ | Circuit rouge, depuis l'alimentation | Circuit bleu, vers le retour |
|---|---|---|
| Antihoraire | Fond de $a$ (droite) et côté tige de $b$ (gauche) | Côté tige de $a$ (gauche) et fond de $b$ (droite) |
| Horaire | Côté tige de $a$ (gauche) et fond de $b$ (droite) | Fond de $a$ (droite) et côté tige de $b$ (gauche) |

Pressuriser la chambre de fond fait sortir la tige. Pressuriser la chambre annulaire la fait rentrer. En position de blocage, les deux lignes de travail sont fermées.

**3.2. Modélisation des différents constituants**

### Q12
> [!INDICATION]
> Ne pas décider de toutes les liaisons à partir de la seule vue plane. Un contact sphérique et un contact cylindrique arrêté axialement n'autorisent pas les mêmes rotations dans l'espace.

#### Solution

Le modèle principal comporte le bâti 1, l'enceinte 2, les tiges $3a,3b$ et les corps $4a,4b$. La rotation de 2 sur 1 est celle du pivot $(O,\vec y_1)$. Pour chaque branche on retient le modèle suivant :

| Liaison de la branche $i$ | Modèle proposé | Justification |
|---|---|---|
| Bâti 1 – corps $4i$ | Pivot $(B,\vec y_1)$ pour $a$, $(D,\vec y_1)$ pour $b$ | Une portée cylindrique assure le centrage et l'arrêt axial empêche la translation suivant l'axe de la portée |
| Corps $4i$ – tige $3i$ | Pivot glissant $(A,\vec x_{3a})$ pour $a$, $(C,\vec x_{3b})$ pour $b$ | Le guidage cylindrique laisse libres le coulissement et la rotation axiale de la tige |
| Tige $3i$ – enceinte 2 | Rotule en $A$ pour $a$, en $C$ pour $b$ | Le contact sphérique impose un centre commun et laisse libres les rotations relatives |

Sur l'épure, les points $A$ et $C$ sont symétriques par rapport à $O$ suivant $\vec z_2$.

Sur la branche supérieure, on relie $A$ à $B$ par la tige et le corps du vérin a. Sur la branche inférieure, on relie $C$ à $D$ par la tige et le corps du vérin b.

> [!PIEGE]
> Une glissière imposerait en plus une antirotation de la tige. La course du vérin resterait la même sur le dessin plan, mais le décompte des mobilités internes ne serait plus le même.

### Q13
> [!INDICATION]
> Bloquer mentalement la position de l'enceinte. Quelles pièces pourraient encore tourner sans déplacer aucun centre d'attache ?

> [!INDICATION]
> Compter en trois dimensions : pour chaque liaison, le nombre d'inconnues statiques est six moins son nombre de degrés de liberté.

#### Solution

Une seule coordonnée utile suffit : $\beta$. Sitôt l'angle de Cardan donné, les positions des attaches mobiles et les deux longueurs de vérins sont fixées. En revanche, pour chaque vérin du modèle de Q12, la tige peut tourner sur son axe dans le corps, puisque la rotule à l'autre extrémité ne l'en empêche pas. Donc $m_u=1$, $m_i=2$, $m=3$.

Il y a 5 solides autres que le bâti, donc 30 équations scalaires d'équilibre possibles avant examen de leur indépendance. Le pivot central apporte 5 inconnues de liaison. Chacune des deux branches en apporte 5 pour le pivot, 4 pour le pivot glissant, et 3 pour la rotule. La formule spatiale donne :

$$\begin{aligned}
N_s&=5+2(5+4+3)=29,\\
h&=N_s-30+m=2.
\end{aligned}$$

Par rotation du corps autour de son pivot et coulissement de la tige, l'extrémité de chaque vérin se déplace dans un plan normal à $\vec y_1$.

Pour le vérin $a$, le centre $A$ porté par l'enceinte 2 doit donc avoir la même cote suivant $\vec y_1$ que le point $B$ porté par le bâti 1.

Pour le vérin $b$, cette condition s'applique aux points $C$ et $D$. Une liberté d'orientation à la rotule ne compense pas un décalage de son centre hors du plan.

### Q14
> [!INDICATION]
> Pour chaque équation, isoler une variable utilisable en sortie de bloc. Dans l'équation de débit, séparer la part due au mouvement de la part due à la compression.

> [!INDICATION]
> Sur le bateau, vérifier si la sortie choisie est un angle ou une vitesse : un facteur $p$ les distingue.

#### Solution

Posons $D=S\ell$, où $\ell=OA=OC$ est le bras de levier utilisé dans (4). Le coefficient de $\dot C_h$ est $\lambda=V_0/(2BD)$, avec $B$ le paramètre hydraulique de l'énoncé. Les grandeurs hydrauliques et géométriques interviennent donc dans deux effets distincts :

$$Q=D\Omega_\beta+\lambda p C_h.$$

Tout le débit qui n'est pas absorbé par le déplacement $D\Omega_\beta$ sert à faire varier le couple hydraulique. En particulier, le transfert de ce débit excédentaire vers le couple contient une **intégration**.

Pour les deux axes, le couplage passe par une vitesse et les signes sont opposés :

$$\begin{aligned}
I_gp\Omega_\beta&=C_h+\Gamma\Omega_\alpha,\\
P_b(p)\alpha&=C_{\rm mer}-\Gamma\Omega_\beta,\\
P_b(p)&=I_bp^2+f_bp+k_b.
\end{aligned}$$

Le document-réponse fixe $H_3=-\Gamma$. La sortie de ce bloc arrive avec un signe $+$ au sommateur de roulis et un signe $-$ à celui de Cardan.

| Repère du document-réponse | Rapport de signaux | Bloc |
|---|---|---|
| $H_1$ | $C_h/(Q-D\Omega_\beta)$ | $1/(\lambda p)$ |
| $H_2$ | $\Omega_\beta/(C_h+\Gamma\Omega_\alpha)$ | $1/(I_gp)$ |
| $H_3$ | Terme de couple par unité de vitesse sur l'autre axe | $-\Gamma$ |
| $H_4$ | $\Omega_\alpha/(C_{\rm mer}-\Gamma\Omega_\beta)$ | $p/P_b(p)$ |
| $H_5$ | $\alpha/\Omega_\alpha$ | $1/p$ |
| $H_6$ | Débit géométrique par unité de vitesse de Cardan | $D$ |

Le bloc d'entrée connu vaut $K_{\rm sv}=Q/I$. Le produit $H_4H_5$ donne le transfert du couple résultant de roulis à l'angle.

> [!METHODE]
> Pour contrôler le signe des deux couplages, multiplier le couple de chaque axe par sa vitesse. Les puissances croisées sont $+\Gamma\Omega_\alpha\Omega_\beta$ et $-\Gamma\Omega_\beta\Omega_\alpha$ en écriture instantanée : elles s'annulent dans le bilan du système mécanique.

### Q15
> [!INDICATION]
> Conserver les noms des blocs. Éliminer d'abord le signal intérieur à la boucle de débit, puis la vitesse de Cardan. Il restera une sortie et deux entrées indépendantes.

> [!INDICATION]
> Dans la forme demandée, le coefficient de l'entrée perturbatrice n'est pas $H_a$ : cette entrée traverse encore un signe et un bloc après $H_a$.

#### Solution

Dans la convention de Q14, et en écrivant $Q=K_{\rm sv}I$, les quatre relations de signaux sont :

$$\begin{aligned}
C_h&=H_1(Q-H_6\Omega_\beta),\\
\Omega_\beta&=H_2(C_h-H_3\Omega_\alpha),\\
\Omega_\alpha&=H_4(C_{\rm mer}+H_3\Omega_\beta),\\
\alpha&=H_5\Omega_\alpha.
\end{aligned}$$

Insérons la première relation dans la deuxième. Le débit géométrique engendre une boucle de retour négatif dont le dénominateur local est $N=1+H_1H_2H_6$. On a :

$$N\Omega_\beta=H_1H_2Q-H_2H_3\Omega_\alpha.$$

Pour ne pas diviser à plusieurs reprises, multiplions la troisième relation par $N$ avant d'y remplacer $N\Omega_\beta$. Après regroupement :

$$\bigl(N+H_2H_3^2H_4\bigr)\Omega_\alpha=H_4N C_{\rm mer}+H_1H_2H_3H_4 Q.$$

Notons $\Delta=N+H_2H_3^2H_4$. Dans l'expression de l'angle, $H_b$ multiplie $Q$ et $-H_bH_a$ multiplie $C_{\rm mer}$, conformément au signe du sommateur réduit. On obtient

$$\boxed{H_b=\frac{H_1H_2H_3H_4H_5}{\Delta}}$$

$$\boxed{H_a=-\frac{N}{H_1H_2H_3}}$$

Ainsi $\alpha=H_b(K_{\rm sv}I-H_aC_{\rm mer})$. Le signe mécanique entre débit de (4) et roulis vient du couple $-\Gamma\Omega_\beta$. Pour la suite en automatique, la polarité de la commande électrique est celle du transfert **courant-angle** spécifié par le sujet, de gain statique positif.

### Q16
> [!INDICATION]
> Examiner séparément le niveau de basse fréquence, la pente après la cassure et la rotation totale de phase. Un pic à lui seul ne suffit pas à choisir un ordre.

#### Solution

Le modèle de comportement cohérent avec celui adopté ensuite sur la bande des vagues est :

$$G(p)=\frac{K}{1+2\xi p/\omega_0+(p/\omega_0)^2}.$$

Sur la figure 9, le plateau à basse fréquence, le pic de résonance et la pente voisine de $-40\ \text{dB/décade}$ caractérisent le second ordre sous-amorti. La phase part du voisinage de $0^\circ$ et évolue vers $-180^\circ$.

Procédure d'identification sans application numérique :

1. Lire le plateau $g_0$ en dB. Le gain statique $K=10^{g_0/20}$ s'exprime en $\mathrm{rad\,A^{-1}}$.
2. Lire la pulsation à laquelle la phase vaut $-90^\circ$ ; c'est $\omega_0$, car la partie réelle du dénominateur s'y annule. L'intersection des deux asymptotes de gain est un autre repère de $\omega_0$.
3. Lire le module **à cette même pulsation**. On a $\lvert G(j\omega_0)\rvert=K/(2\xi)$, d'où $\xi$.

> [!PIEGE]
> L'abscisse du pic n'est pas exactement $\omega_0$. Pour ce modèle, le maximum est à $\omega_r=\omega_0\sqrt{1-2\xi^2}$ lorsque $\xi<1/\sqrt2$.

### Q17
> [!INDICATION]
> Partir du signal effectivement mesuré : la centrale mesure-t-elle l'inclinaison du volant ou le roulis du bateau ? Identifier ensuite le sommateur par lequel entre la houle.

#### Solution

On mesure l'angle $\alpha$ du bateau. Le premier comparateur soustrait la mesure $K_{\rm capt}\alpha$ à la consigne $\alpha_c$. Le correcteur reçoit cet écart et délivre un courant, puis le servo-distributeur fournit un débit. Au second sommateur, le bloc $H_a$ permet d'exprimer l'effet de la perturbation en une grandeur homogène au débit :

```text
                           Cmer → [Ha] ──┐
                                         ↓ (−)
αc ──(+)→ Σ1 ── ε → [C] ── I → [Ksv] ─Q→ Σ2 ─Qe→ [Hb] ──┬→ α
          ↑ (−)                                         │
          └──────────── mesure ← [Kcapt] ───────────────┘
```

$$\begin{aligned}
\varepsilon&=\alpha_c-K_{\rm capt}\alpha,\\
I&=C(p)\varepsilon,\\
Q&=K_{\rm sv}I,\\
Q_e&=Q-H_a(p)C_{\rm mer},\\
\alpha&=H_b(p)Q_e.
\end{aligned}$$

Le retour part de la sortie du dernier bloc et passe par $K_{\rm capt}=1$. Il y a **deux entrées externes**, consigne et couple perturbateur, mais une seule variable régulée. À retour unitaire, la FTBO est $L=CG$ avec $G=K_{\rm sv}H_b$. En particulier, les deux transferts en boucle fermée ne sont pas interchangeables :

$$\begin{aligned}
\left.\frac{\alpha}{\alpha_c}\right|_{C_{\rm mer}=0}&=\frac{CG}{1+CG},\\
\left.\frac{\alpha}{C_{\rm mer}}\right|_{\alpha_c=0}&=-\frac{H_bH_a}{1+CG}.
\end{aligned}$$

Le deuxième est celui qu'il faudra lire pour évaluer la réponse aux vagues.

### Q18
> [!INDICATION]
> Former $1+L(p)$ avec le modèle du second ordre donné. Pour un polynôme du second degré, il n'est pas nécessaire de calculer les deux racines.

#### Solution

Notons $K=K_{\rm sv}K_b=2\ \mathrm{rad\,A^{-1}}$. Avec $C=K_p$, la fermeture de la boucle change le terme constant du dénominateur. Le polynôme caractéristique, après multiplication par $\omega_0^2$, est :

$$p^2+2\xi\omega_0p+\omega_0^2(1+KK_p).$$

Le coefficient de $p$ est strictement positif. Le critère pour le second ordre est donc simplement $1+KK_p>0$. Il est respecté **pour tout $K_p\geq0$**, ce qui démontre la propriété pour les gains usuels du correcteur. Si l'on autorisait les gains négatifs, il y aurait un pôle nul à $K_p=-1/K$ et un pôle positif en dessous de cette valeur. La stabilité « quel que soit le gain » se comprend avec le sens de correction prévu.

> [!METHODE]
> Sur ce modèle, la pulsation propre fermée devient $\omega_0\sqrt{1+KK_p}$ et l'amortissement réduit devient $\xi/\sqrt{1+KK_p}$. Garder des pôles stables ne suffit donc pas pour garantir un faible dépassement.

### Q19
> [!INDICATION]
> Le cahier des charges compare l'erreur finale à l'amplitude de l'échelon. Écrire le transfert de l'écart plutôt que celui de la sortie.

#### Solution

En l'absence de couple de mer, $\varepsilon=\alpha_c/(1+K_pG)$. Pour $K_p>0$, la FTBO $K_pG$ est de classe zéro et de gain statique $KK_p$. Un échelon d'amplitude $\alpha_{c0}$ a pour transformée $\alpha_{c0}/p$. La stabilité établie en Q18 permet le passage à la valeur finale.

$$\begin{aligned}
\varepsilon_\infty&=\lim_{p\to0}p\frac{\alpha_{c0}/p}{1+K_pG(p)},\\
\varepsilon_\infty&=\frac{\alpha_{c0}}{1+KK_p}.
\end{aligned}$$

L'erreur relative $\lvert\varepsilon_\infty/\alpha_{c0}\rvert$ doit être inférieure ou égale à $0{,}05$. Pour les gains stables, il faut donc $1+KK_p\geq20$.

$$\boxed{K_p\geq9{,}5\ \mathrm{A\,rad^{-1}}}$$

Le seuil est inclus puisque l'exigence de précision est une inégalité large. Le produit de $K_p$ par le gain en $\mathrm{rad\,A^{-1}}$ est bien sans dimension.

### Q20
> [!INDICATION]
> Ranger les deux cassures dans l'ordre croissant avant de tracer. Le zéro apporte de la pente, le pôle en enlève.

> [!INDICATION]
> Au milieu logarithmique des cassures, les arguments des deux facteurs du correcteur sont complémentaires. Utiliser cette pulsation pour placer un point exact sur chaque diagramme.

#### Solution

Le zéro de $C(p)=K_p(1+a\tau p)/(1+\tau p)$ agit à $\omega_z=1/(a\tau)$ et le pôle à $\omega_p=1/\tau$. Comme $a>1$, le zéro agit en premier. Pour tracer le **gain asymptotique** :

1. tracer l'horizontale à $20\log_{10}K_p$ jusqu'à $\omega_z$ ;
2. monter à $+20\ \text{dB/décade}$ entre $\omega_z$ et $\omega_p$ ;
3. prolonger par l'horizontale à $20\log_{10}(aK_p)$ au-delà de $\omega_p$.

Les deux cassures sont séparées de $\log_{10}a$ décades ; la montée totale est donc $20\log_{10}a$, ce qui vérifie la cohérence du dessin. Le **gain réel** raccorde sans angle ces trois segments. Son expression provient du quotient des modules :

$$\lvert C(j\omega)\rvert=K_p\sqrt{\frac{1+(a\tau\omega)^2}{1+(\tau\omega)^2}}.$$

Pour la phase, le diagramme asymptotique en marches ajoute $90^\circ$ à partir de $\omega_z$, puis les retranche à partir de $\omega_p$. La phase réelle est la différence de deux rotations progressives :

$$\phi_C(\omega)=\arctan(a\tau\omega)-\arctan(\tau\omega).$$

Elle tend vers zéro aux deux extrémités et reste positive entre elles. À $\omega_*=\sqrt{\omega_z\omega_p}$, les deux arguments des arctangentes valent $\sqrt a$ et $1/\sqrt a$. Le point à placer est donc :

| Diagramme réel | Ordonnée à $\omega_*=1/(\tau\sqrt a)$ |
|---|---|
| Gain | $20\log_{10}(K_p\sqrt a)$, à mi-hauteur en dB |
| Phase | $\phi_{\max}=\arcsin((a-1)/(a+1))$, sommet de la bosse |

La phase réelle n'atteint pas $90^\circ$ pour $a$ fini. Sa valeur réelle maximale sert au réglage.

Allures en abscisse logarithmique. Pour le gain, $g_0=20\log_{10}K_p$ et $g_\infty=20\log_{10}(a K_p)$. Les deux tracés passent par $20\log_{10}(K_p\sqrt a)$ à $\omega_*$.

```text
Gain (dB)        Asymptotique                  Réel
g∞          │                     ──────  │                    ╭──────
            │                   ╱         │                 ╭──╯
            │                ╱            │               ╭─╯
            │             ╱               │            ╭──╯
g₀          │───────────╱                 │────────────╯
            └───────────┴────┴────┴───→   └───────────┴────┴────┴───→ log ω
                       ωz   ω*   ωp                  ωz   ω*   ωp

Phase (°)        Asymptotique                  Réelle
90°         │           ┌─────────┐       │
φmax        │           │         │       │                ╭╮
            │           │         │       │             ╭──╯╰──╮
0°          │───────────┘         └─────  │─────────────╯      ╰──────
            └───────────┴────┴────┴───→   └───────────┴────┴────┴───→ log ω
                       ωz   ω*   ωp                  ωz   ω*   ωp
```
### Q21
> [!INDICATION]
> À la coupure visée, convertir la marge de phase en phase totale désirée. Comparer cette phase à celle du procédé seul à la même pulsation.

> [!INDICATION]
> Le centrage en fréquence et la hauteur de la bosse fixent deux paramètres. Le dernier réglage ne doit plus déplacer la phase, seulement le niveau de gain.

#### Solution

À la pulsation de coupure, la marge vaut $180^\circ+\arg L(j\omega_c)$. Pour obtenir $60^\circ$, la FTBO doit donc présenter une phase de $-120^\circ$.

À $10\ \mathrm{rad\,s^{-1}}$, la phase de $G$ lue sur le Bode du document-réponse est voisine de $-180^\circ$. Il faut environ $60^\circ$ d'avance.

Avec $r=10/1{,}2$ et $\xi=0{,}1$, le modèle adopté affine la lecture.

$$\arg G(j\omega_c)=-180^\circ+\arctan\left(\frac{2\xi r}{r^2-1}\right)\simeq-178{,}6^\circ.$$

Le modèle donne donc **environ $58{,}6^\circ$ d'avance**. On place le maximum de phase du correcteur à la pulsation de coupure.

- **Hauteur de l'avance :** inverser la formule du sujet pour obtenir $a=(1+\sin\phi_{\max})/(1-\sin\phi_{\max})$.
- **Position du maximum :** imposer $\omega_*=10\ \mathrm{rad\,s^{-1}}$, d'où $\tau=1/(\omega_c\sqrt a)$.
- **Passage à 0 dB :** on veut $\lvert C(j\omega_c)G(j\omega_c)\rvert=1$. Or le module du correcteur vaut alors $K_p\sqrt a$. Par conséquent :

$$\boxed{K_p=\frac{1}{\sqrt a\,\lvert G(j\omega_c)\rvert}}$$

> [!PIEGE]
> Déplacer verticalement le gain pour imposer la coupure **avant** d'avoir ajouté le zéro et le pôle ferait oublier le facteur $\sqrt a$. L'avance de phase n'agit pas seulement sur la phase.

### Q22
> [!INDICATION]
> Identifier sur la réponse temporelle deux répétitions du même phénomène. L'instant où l'on bascule de configuration n'est pas une répétition du signal.

> [!INDICATION]
> Pour comparer deux oscillations centrées éventuellement différemment, utiliser les deux valeurs crête à crête, mesurées hors des transitoires.

#### Solution

Une fois un régime sinusoïdal établi, le roulis a la période $T$ du couple de mer, même s'il est fortement atténué. Si $n$ périodes séparent deux crêtes de même type, on calcule :

$$\omega_{\rm mer}=\frac{2\pi n}{t_{k+n}-t_k}.$$

Sur la figure 11, on relève sept périodes entre les maxima vers $52{,}2$ et $96{,}2\ \mathrm{s}$. Ainsi, $T\simeq6{,}3\ \mathrm{s}$ et **$\omega_{\rm mer}\simeq1\ \mathrm{rad\,s^{-1}}$**.

À cette pulsation, le diagramme de perturbation $H_r=\alpha/C_{\rm mer}$ de la figure 10 donne $g_r\simeq-112\ \mathrm{dB}$. On divise cette lecture par 20 pour obtenir **$\lvert H_r\rvert\simeq10^{-5{,}6}\ \mathrm{rad/(N\,m)}$**.

Pour le bateau sans stabilisateur, on utilise le diagramme de gauche de la figure 8. Le renvoi à la figure 12 dans la question est une coquille. On y lit $g_s\simeq-91\ \mathrm{dB}$, soit $10^{-4{,}55}\ \mathrm{rad/(N\,m)}$.

On compare les deux valeurs à la même pulsation. L'écart de $21\ \mathrm{dB}$ correspond à un rapport $10^{(g_r-g_s)/20}\simeq0{,}09$. Le pic de résonance du bateau vers $1{,}2\ \mathrm{rad\,s^{-1}}$ est fortement réduit et les deux gains se rapprochent en haute fréquence. Le modèle de Q17 rend compte du rejet par le facteur $1/(1+CG)$ appliqué au transfert perturbateur du mécanisme commandé.

Sur le tracé temporel, relever une excursion crête à crête avant l'activation et une autre suffisamment longtemps après. Le couple excitateur est inchangé. Le rapport demandé est :

$$\eta=\frac{(\alpha_{\max}-\alpha_{\min})_{\rm avec}}{(\alpha_{\max}-\alpha_{\min})_{\rm sans}}.$$

On lit sur la figure 11 une demi-excursion d'environ $34^\circ$ avant l'activation à $40\ \mathrm{s}$ et $2{,}7^\circ$ en régime établi après activation. Les facteurs 2 se simplifient dans le rapport. On obtient **$\eta\simeq2{,}7/34\simeq0{,}08$**, en accord avec la lecture fréquentielle à la précision des graphiques.

## 4. Mise en œuvre du système

La dernière partie change de régime de fonctionnement. Pour dimensionner le moteur on étudie précisément la phase où $\omega_m$ **n'est plus constante**. Pour autoriser la stabilisation, la commande doit ensuite savoir où le volant se trouve dans cette phase.

**4.1. Dimensionnement du volant d'inertie et de la motorisation**

### Q23
> [!INDICATION]
> L'inertie axiale peut être trouvée avant les dimensions du volant. Exploiter la puissance à l'instant où elle est fournie, puis l'évolution de vitesse pendant le lancement.

> [!INDICATION]
> À proportions fixées, la masse dépend du rayon. Ne pas la traiter comme une constante indépendante quand on utilise la formule du moment d'inertie.

#### Solution

Le bateau est fixe, le Cardan ne bascule pas, les frottements sont négligés. Il n'y a donc ni puissance de précession ni puissance dissipée à fournir. À l'instant où $\omega_m=\omega_{m,\max}$, le moteur développe sa puissance maximale, ce qui fixe le **couple** constant :

$$\begin{aligned}
C_{\rm mot}&=\frac{P_{\max}}{\omega_{m,\max}},\\
C_{\rm mot}&=2{,}0\ \mathrm{N\,m}.
\end{aligned}$$

Sur l'axe de rotation, le théorème du moment dynamique donne $C_3\dot\omega_m=C_{\rm mot}$. Le couple étant constant, l'accélération l'est aussi et vaut $1050/2100=0{,}50\ \mathrm{rad\,s^{-2}}$. L'inertie recherchée est donc :

$$C_3=\frac{P_{\max}T_{\max}}{\omega_{m,\max}^2}=4{,}0\ \mathrm{kg\,m^2}.$$

Pour un cylindre plein de hauteur $h=R/3$, le calcul géométrique donne :

$$\begin{aligned}
M&=\rho\pi R^2 h,\\
C_3&=\frac{1}{2}MR^2,\\
C_3&=\frac{\rho\pi R^5}{6}.
\end{aligned}$$

D'où $R=(6C_3/(\rho\pi))^{1/5}$. Sans calculatrice, on peut vérifier la valeur par $0{,}25^5=1/1024$, très proche de $24/(7800\pi)$. Le prédimensionnement est **$R\simeq25\ \mathrm{cm}$ et $h\simeq8{,}3\ \mathrm{cm}$**.

> [!PIEGE]
> Écrire $P_{\max}T_{\max}=C_3\omega_{m,\max}^2/2$ serait faux. C'est le **couple** qui est constant : la puissance croît linéairement de zéro à $P_{\max}$. La méthode énergétique correcte utiliserait la puissance moyenne $P_{\max}/2$.

**4.2. Gestion du système**

### Q24
> [!INDICATION]
> Pour chaque événement, distinguer l'état de la motorisation, celui de la stabilisation et le mode d'affichage. Un appui qui ne déclenche aucune transition ne doit pas inverser la couleur d'un bouton.

#### Solution

Le premier appui sur AFF, avant S1, fait passer du cadran initial à la courbe. L'appui sur ONOFF entre S1 et S2 lance la rotation et fait apparaître la barre. À 25 min, la région « Stabilisation – Attente » cède la place à « Choix stabilisation », qui affiche STAB en gris. La barre reste affichée jusqu'au seuil distinct de 35 min, atteint entre S4 et S5.

| Situation | Zone d'affichage | ONOFF | STAB | Barre de progression visible |
|---|---|---|---|---|
| S1 | Courbe | Gris | Caché | Non |
| S2 | Courbe | Bleu | Caché | Oui |
| S3 | Courbe | Bleu | Gris | Oui |
| S4 | Courbe | Bleu | Bleu | Oui |
| S5 | Courbe | Bleu | Gris | Non |
| S6 | Cadran | Bleu | Bleu | Non |
| S7 | Cadran | Gris | Caché | Non |

STAB passe au bleu entre S3 et S4, au gris entre S4 et S5, puis au bleu entre S5 et S6. L'appui sur AFF entre S5 et S6 rétablit le cadran. Entre S6 et S7, ONOFF arrête le volant et l'initialisation de l'écran masque STAB. Le mode d'affichage reste en cadran.

**Appuis à entourer.** L'appui sur STAB entre S2 et S3 survient avant l'apparition du bouton. L'appui sur STAB entre S6 et S7 survient après qu'ONOFF l'a fait disparaître.

### Q25
> [!INDICATION]
> Une horloge remise à zéro au dernier appui et l'état mécanique réel du rotor n'ont pas la même mémoire. Quel capteur permet de décider immédiatement si l'attente est encore utile ?

#### Solution

Après un arrêt de commande de dix minutes, le volant tourne encore. Le capteur de vitesse permet de remplacer les deux temporisations de l'annexe 4. Chaque transition est examinée lors d'une nouvelle mesure.

| Transition de l'annexe 4 | Temporisation d'origine | Garde sur la mesure |
|---|---|---|
| Stabilisation – Attente → Choix stabilisation | 25 min | $[\lvert\omega_{m,\rm mes}\rvert\geq\omega_{\rm stab}]$ |
| Lancement volant → Vitesse maximale atteinte | 35 min | $[\lvert\omega_{m,\rm mes}\rvert\geq\omega_{m,\max}]$ |

Le premier seuil autorise l'apparition de STAB en gris. L'activation reste commandée par l'utilisateur. Le deuxième seuil correspond à la vitesse maximale et provoque la disparition de la barre.

On effectue une première mesure dès l'entrée dans « Volant en rotation », puis des mesures régulières. Une garde de niveau permet le franchissement dès cette première mesure si le volant a conservé une vitesse suffisante. Sinon, l'accélération se poursuit depuis la vitesse résiduelle.

## Bilan

- **Choix d'isolement :** pour le roulis, inclure tout le mécanisme ; pour le Cardan, isoler enceinte et volant. Dans les deux cas, projeter le moment sur l'axe libre fait disparaître des inconnues sans supposer les efforts de liaison nuls.
- **Sens physique du couplage :** les deux équations contiennent le même moment cinétique $\Gamma$, avec des signes opposés dans les couples reçus. Sans modulation, il en résulte une raideur apparente en roulis et un risque de course excessive sur l'autre axe.
- **Lecture des performances :** la précision dépend du gain continu de boucle ; la marge de phase se mesure à la coupure effective ; la réponse aux vagues dépend du transfert de perturbation. Ce sont trois calculs différents.
- **Validation d'un résultat :** au lancement, contrôler la différence entre puissance maximale et puissance moyenne ; à la remise en service, distinguer « moteur commandé » de « vitesse suffisante mesurée ». Dans les deux cas, la grandeur qui fixe la décision est l'état réel du volant.
