# Centrale-Supélec TSI — Sciences industrielles 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Le robot SINTESI circule dans un couloir de pharmacie, lève sa tête à hauteur d'étagère et peut la retourner vers le magasin opposé. Quel est l'intérêt de lui ajouter un stockage temporaire de boîtes ? Pour répondre, il faut savoir combien de temps prennent les mouvements, ce qu'ils demandent aux moteurs et ce que le réseau électrique doit réellement fournir.

- **Partie I, Q1 à Q20 : construire le modèle.** On passe des liaisons aux lois de mouvement, puis d'une machine synchrone à une machine à courant continu équivalente. L'enjeu de mécanique est de ramener toutes les énergies cinétiques au même arbre.
- **Partie II, Q21 à Q36 : exploiter le modèle.** On dimensionne le freinage, on règle une boucle de position avec une contrainte de marge de phase, puis on distingue le temps de déplacement du temps de traitement d'une boîte.
- **Partie III, Q37 à Q40 : examiner une limite du modèle à axes indépendants.** La tête est excentrée. Une accélération en translation produit donc un moment autour de son pivot.

**Organisation possible des 4 h** : 1 h 45 pour la partie I, 1 h 35 pour la partie II, 30 min pour la partie III et 10 min de vérification. Calculatrice autorisée. Les Q4–Q6, Q13–Q15 et Q26–Q27 sont des groupes courts à ne pas laisser de côté. La difficulté des Q28–Q31 vient surtout du changement d'unité de l'erreur, d'abord en points de codeur, ensuite en mètres.

**Mode d'emploi.** Chercher à partir des indications avant d'ouvrir la solution. Certaines figures ne sont représentées que par leurs légendes et graduations dans le texte transmis ; le document réponse A–F manque. Une valeur imposée plus loin peut servir à poursuivre les calculs, mais pas à prétendre avoir lu une courbe.

## Partie I — Modélisation du robot SINTESI

On réduit d'abord le bras à ses trois mouvements utiles. On caractérise ensuite le mouvement de translation par deux voies : l'intégration d'une mesure d'accélération et le calcul d'un profil de consigne. Leur comparaison n'a de sens que si l'on garde la distinction entre **mesure** et **modèle**.

**I.A – Architecture du bras manipulateur 3 axes**

### Q1
> [!INDICATION]
> Lire la colonne « pièces considérées » du tableau 1 avant de regarder les moteurs. Pour chaque paire, demander quel mouvement relatif est permis.

#### Solution

Le chariot peut se déplacer horizontalement par rapport au bâti, sans tourner. L'ascenseur peut se déplacer verticalement par rapport au chariot, sans tourner. La tête peut tourner par rapport à l'ascenseur et son axe reste porté par celui-ci. Le graphe est donc :

```text
0 — glissière de direction X — 10 — glissière de direction Z — 20
                                                               |
                                                        pivot (F,Z)
                                                               |
                                                              30
```

C'est une **chaîne série à trois degrés de liberté**, deux translations et une rotation. Les indices 11, 12, 13 et 31 identifient des pièces utiles à l'étude de la transmission ou de l'inertie, pas des sommets du graphe minimal demandé.

### Q2
> [!INDICATION]
> Pour placer un symbole, identifier d'abord la pièce qui porte le guidage. Distinguer la direction d'une glissière de la droite qui définit l'axe d'un pivot.

#### Solution

Sur la ligne du bâti 0, placer le guide d'une **glissière horizontale** et relier son coulisseau à 10. Sur 10, qui emporte la colonne quand $x$ varie, placer le guide d'une **glissière verticale** et relier le coulisseau à 20. Enfin, dessiner le **pivot de verticale $(F,\vec Z)$** entre 20 et 30. La pièce 20 est ainsi raccordée à un élément de la glissière et à un élément du pivot.

Les positions $A$ et $D$ repèrent respectivement le chariot et l'ascenseur ; pour le pivot, il importe spécifiquement que l'axe passe par $F$. Cette description donne les raccordements à effectuer même en l'absence du fond de dessin A.

> [!PIEGE]
> Un guidage vertical dessiné sur le bâti au lieu du chariot empêcherait l'ascenseur d'accompagner le déplacement horizontal.

### Q3
> [!INDICATION]
> Traiter séparément le réducteur à courroie et la transformation de la rotation de son arbre de sortie en translation.

> [!INDICATION]
> Écrire une vitesse tangentielle avec un rayon **primitif**. Pour la translation, se placer au point de contact avec le brin immobile.

#### Solution

Appelons $R_m$ et $R_r$ les rayons primitifs des poulies du premier étage. Sans glissement, les vitesses périphériques ont même module. Pour une courroie non croisée et deux axes orientés de même sens, cela donne $R_m\omega_{11}=R_r\omega_{12}$. Les rayons sont proportionnels aux dentures pour un même pas :

$$\boxed{\rho_1=\frac{R_m}{R_r}=\frac{Z_m}{Z_r}}$$

Pour le second étage, soit $R_t$ le rayon de travail de la poulie solidaire de 12 au contact du brin fixe. Le point de contact a une vitesse nulle dans 0 ; les contributions de la translation du centre et de la rotation autour du centre s'y compensent. Par conséquent, $|v_x|=R_t|\omega_{12}|$, soit

$$\boxed{|\rho_x|=R_t\frac{Z_m}{Z_r}}$$

On détermine le signe en faisant tourner 12 dans le sens positif sur l'épure et en cherchant le sens de translation qui immobilise le point de contact. Le premier rapport est un rapport de vitesses angulaires ; le second, en **$\mathrm{m\,rad^{-1}}$**, est la distance parcourue par radian moteur. Les cotes ou dentures de A ne figurent pas dans le tableau 2. Pour la suite, on dispose du choix explicite $\rho_x=+0{,}01\ \mathrm{m\,rad^{-1}}$, mais pas d'une valeur géométrique indépendante de $\rho_1$.

**I.B – Analyse des déplacements mesurés**

### Q4
> [!INDICATION]
> Partir de la fonction de transfert d'un passe-bas unitaire et revenir au temps. À la date $iT_e$, quels sont les deux derniers échantillons disponibles pour estimer la dérivée ?

#### Solution

Pour un filtre du premier ordre, $(1+\tau p)A_{xf}(p)=A_x(p)$ à conditions initiales nulles. L'équation différentielle associée est $\tau\dot a_{xf}+a_{xf}=a_x$. En prenant la différence arrière à la date courante :

$$\tau\frac{a_{xf}[i]-a_{xf}[i-1]}{T_e}+a_{xf}[i]=a_x[i].$$

On regroupe les termes d'indice $i$ à gauche, puis on isole la nouvelle sortie :

$$\boxed{a_{xf}[i]=A\,a_{xf}[i-1]+B\,a_x[i]}$$

$$A=\frac{\tau}{\tau+T_e},\qquad B=\frac{T_e}{\tau+T_e}.$$

Avec $\tau=5T_e=0{,}05\ \mathrm s$, on trouve **$A=5/6$ et $B=1/6$**. La relation pour Z s'obtient en remplaçant $a_{xf}$ par $a_{zf}$ et $a_x$ par $a_z$.

> [!METHODE]
> Vérifier le gain statique sur une suite constante : quand l'ancienne sortie et l'entrée valent toutes deux $a$, la nouvelle sortie doit encore valoir $a$. Il faut bien $A+B=1$.

### Q5
> [!INDICATION]
> Le premier terme du vecteur est déjà fixé. Vérifier les indices nécessaires au premier passage de la boucle et ceux du dernier passage.

#### Solution

On calcule les coefficients une fois, hors de la boucle. `Te` et `tau` sont les variables globales du sujet.

```python
A = tau / (tau + Te)
B = Te / (tau + Te)
for i in range(1, N):
    axf[i] = A * axf[i - 1] + B * ax[i]
```

La boucle produit les termes 1 à `N - 1`, dans cet ordre : c'est la **sortie déjà filtrée** à l'étape précédente qu'il faut réutiliser. L'initialisation `axf[0] = ax[0]` fournie dans le sujet est conservée.

### Q6
> [!INDICATION]
> Sur un intervalle d'échantillonnage, relier la variation de vitesse à l'aire sous la courbe d'accélération. Choisir une extrémité du rectangle et s'y tenir.

#### Solution

Sur $[(i-1)T_e,iT_e]$, l'approximation par le rectangle à gauche donne

$$v_{xf}[i]-v_{xf}[i-1]\simeq T_e\,a_{xf}[i-1].$$

D'où, pour un départ au repos :

```python
vxf = np.zeros(N)
vxf[0] = 0.0
for i in range(1, N):
    vxf[i] = vxf[i - 1] + Te * axf[i - 1]
```

Le rectangle à droite conduirait à utiliser `axf[i]` et convient aussi si la convention est annoncée. Dans les deux cas, l'intégration donne une **variation** de vitesse : il faut connaître la vitesse initiale. Le même point s'applique à la deuxième intégration qui fournit la position.

### Q7
> [!INDICATION]
> Lire les titres des ordonnées de la figure 7 : la vitesse n'est pas portée directement sur le graphe de droite. Choisir la tangente appropriée.

> [!INDICATION]
> Une limite de vitesse spécifiée n'est pas nécessairement atteinte sur tout déplacement. Se demander quelle distance est disponible pour accélérer puis freiner.

#### Solution

À gauche, on mesure l'extrême en module de $a_{xf}$, et non celui de l'accélération brute de la figure 6. À droite, on identifie la partie la plus pentue de $x(t)$ et on évalue $\Delta x/\Delta t$ **sur sa tangente**, pas sur la corde joignant les deux extrémités du mouvement. Avec le fichier de points, on utiliserait :

```python
a_pic = np.max(np.abs(axf))
v_pic = np.max(np.abs(vxf))
```

Les références sont $2\ \mathrm{m\,s^{-2}}$ pour l'accélération et $2{,}5\ \mathrm{m\,s^{-1}}$ pour la vitesse. Les polylignes de la figure 7 ne sont pas disponibles : on ne peut pas donner les valeurs **mesurées**, ni attribuer un éventuel écart à un défaut. Le filtrage peut notamment arrondir les transitions d'accélération.

Le calcul de Q9 donne un repère utile : avec $2\ \mathrm{m\,s^{-2}}$ sur cette course, la pointe théorique est de $2{,}32\ \mathrm{m\,s^{-1}}$. Une pointe inférieure à $2{,}5\ \mathrm{m\,s^{-1}}$ n'établirait donc pas une insuffisance du moteur.

**I.C – Modélisations de l'axe X**

### Q8
> [!INDICATION]
> L'accélération est la pente de la vitesse. Pour la position, utiliser les aires sous le triangle et imposer la continuité au sommet de ce triangle.

#### Solution

On fixe $x(0)=0$ et on note $x_2=v_1t_2/2$ l'aire totale sous $v_x(t)$. La symétrie impose $t_2-t_1=t_1$. Les valeurs permettant de tracer les deux courbes sont :

| Intervalle | Accélération | Position |
|---|---|---|
| Avant le départ | $0$ | $0$ |
| $0<t<t_1$ | $+v_1/t_1$ | $v_1t^2/(2t_1)$ |
| $t_1<t<t_2$ | $-v_1/(t_2-t_1)$ | $x_2-v_1(t_2-t)^2/[2(t_2-t_1)]$ |
| Après l'arrivée | $0$ | $x_2$ |

La première parabole est convexe ; la seconde, concave. Elles se raccordent à $x(t_1)=v_1t_1/2=x_2/2$, avec la même tangente de pente $v_1$. Le dernier arc peut se construire à rebours depuis l'arrivée : la distance restant à parcourir à la date $t$ est l'aire du petit triangle entre $t$ et $t_2$.

> [!PIEGE]
> Au sommet de la vitesse, l'accélération idéale change de signe sans palier. La **position** ne présente ni angle ni maximum à cet instant.

### Q9
> [!INDICATION]
> Il y a deux informations indépendantes sur le triangle : sa pente et son aire. Les utiliser avant toute application numérique.

#### Solution

Sur la première rampe, $v_1=a_{\max}t_1$. L'aire totale du triangle est aussi le déplacement prescrit :

$$d=\frac{v_1t_2}{2}=a_{\max}t_1^2.$$

Avec $d=2{,}7\ \mathrm m$ et $a_{\max}=2\ \mathrm{m\,s^{-2}}$ :

$$t_1=\sqrt{\frac{d}{a_{\max}}}\simeq1{,}16\ \mathrm s,$$

$$\boxed{t_2=2t_1\simeq2{,}32\ \mathrm s}$$

La pointe vaut $v_1=\sqrt{a_{\max}d}\simeq2{,}32\ \mathrm{m\,s^{-1}}$. Elle est bien inférieure à $v_{\max}$. Autre vérification : accélérer jusqu'à $v_{\max}$ puis s'arrêter demanderait au minimum $v_{\max}^2/a_{\max}=3{,}125\ \mathrm m$, plus que la course étudiée.

### Q10
> [!INDICATION]
> Choisir la convention moteur, puis passer la loi des mailles d'un enroulement en représentation complexe. Quelle pulsation intervient dans une impédance ?

#### Solution

La tension simple aux bornes de l'enroulement équilibre la f.é.m. interne et les chutes de tension résistive et inductive. Pour des phaseurs efficaces :

$$\boxed{\underline V=\underline E+R\underline I_s+\mathrm j\omega_e L\underline I_s}$$

Le terme inductif est en quadrature avance sur le courant. On emploie la pulsation du courant statorique $\omega_e$ : pour trois paires de pôles, $\omega_e=3\omega_m$ à vitesse mécanique positive. La vitesse figurant dans les équations de puissance mécanique sera, elle, $\omega_m$.

### Q11
> [!INDICATION]
> Distinguer la puissance reçue aux bornes d'une phase de la puissance convertie en mécanique dans cette phase.

#### Solution

La partie résistive dissipe une puissance Joule ; l'inductance idéale n'absorbe pas de puissance active en moyenne. La puissance convertie par phase est donc la puissance active associée à $\underline E$ et $\underline I_s$, soit $EI_s\cos\psi$. Les trois phases étant équilibrées :

$$\boxed{P_{em}=3EI_s\cos\psi}$$

Il faut employer l'angle entre **f.é.m. et courant**, qui n'est pas en général le déphasage entre tension d'alimentation et courant.

### Q12
> [!INDICATION]
> Raccorder la formule de puissance au couple par la vitesse mécanique. Avant d'utiliser la constante de f.é.m., regarder entre quelles bornes elle est spécifiée.

#### Solution

La constante $k_{pp}=0{,}54\ \mathrm{V\,s\,rad^{-1}}$ donne la f.é.m. **composée**, alors que $E$ de Q11 est une f.é.m. simple. En triphasé équilibré, pour $\omega_m>0$,

$$E=\frac{k_{pp}\omega_m}{\sqrt 3}.$$

Avec $C_{em}=P_{em}/\omega_m$, il reste

$$C_{em}=\sqrt 3\,k_{pp}I_s\cos\psi.$$

L'autopilotage fixe $\cos\psi$ à $+1$ ou $-1$ : il reste un signe de fonctionnement et une constante, indépendante de la vitesse. Si l'on affecte ce signe au courant, on retrouve la loi $C_{em}=KI$ :

$$\boxed{K=\sqrt 3\times0{,}54\simeq0{,}935\ \mathrm{N\,m\,A^{-1}}}$$

Le quotient nominal $3{,}93/4{,}2$ en $\mathrm{N\,m\,A^{-1}}$ fournit un contrôle numérique. Dans des unités SI cohérentes, la même constante s'exprime en $\mathrm{V\,s\,rad^{-1}}$ pour la f.é.m., ou en $\mathrm{Wb}$. À partir de la question suivante, la valeur à employer est $0{,}9$.

### Q13
> [!INDICATION]
> Écrire la condition d'équivalence demandée au point nominal : quelle grandeur mécanique doit être la même ?

#### Solution

On veut retrouver $C_N=3{,}93\ \mathrm{N\,m}$. Dans le modèle de MCC où les seules pertes sont électriques, le couple utile au point considéré est le couple électromagnétique. Il faut donc

$$\boxed{I_N=\frac{C_N}{K}=\frac{3{,}93}{0{,}9}\ \mathrm A\simeq4{,}37\ \mathrm A}$$

Ce courant est légèrement différent des $4{,}2\ \mathrm A$ de la machine synchrone parce que le modèle utilise la constante de couple arrondie imposée.

### Q14
> [!INDICATION]
> Reconstituer le trajet d'un courant d'ohmmètre entre deux bornes d'un moteur couplé en étoile. Calculer ensuite les pertes en fonctionnement triphasé.

#### Solution

Entre deux bornes de l'étoile, le courant de mesure traverse deux phases en série. La résistance **d'une phase** vaut donc $R=5{,}96/2=2{,}98\ \Omega$. En fonctionnement équilibré, chacune des trois phases porte le courant efficace nominal $I_{sN}=4{,}2\ \mathrm A$. On obtient

$$P_{J,S}=3R I_{sN}^2\simeq157{,}7\ \mathrm W.$$

La MCC équivalente comporte un seul circuit d'induit traversé par le courant de Q13. L'équivalence de pertes impose $rI_N^2=P_{J,S}$ :

$$\boxed{r=\frac{3RI_{sN}^2}{I_N^2}\simeq8{,}3\ \Omega}$$

> [!PIEGE]
> Le facteur 2 intervient lors de la **mesure entre bornes** ; le facteur 3 intervient dans la **somme des pertes**. Utiliser directement $5{,}96\ \Omega$ par phase doublerait les pertes.

### Q15
> [!INDICATION]
> Une fois la vitesse établie et le courant constant, identifier les deux termes de tension qui subsistent dans l'induit.

#### Solution

La vitesse nominale est $3000/60=50$ tours par seconde, donc $\omega_N=100\pi\ \mathrm{rad\,s^{-1}}$. La dérivée du courant est nulle en régime permanent. On prend cette fois la valeur imposée $r=8\ \Omega$ :

$$\boxed{U_N=K\omega_N+rI_N\simeq282{,}7\ \mathrm V+34{,}9\ \mathrm V\simeq318\ \mathrm V}$$

La puissance $U_N I_N$ couvre à la fois la conversion électromécanique et les pertes cuivre. La tension trouvée est celle du **modèle continu** ; on ne cherche pas à reproduire la tension composée nominale de $210\ \mathrm V$ du moteur triphasé.

**I.D – Validation du dimensionnement de l'axe X**

### Q16
> [!INDICATION]
> À l'instant du démarrage, comparer la contre-f.é.m. à la tension appliquée. Distinguer ensuite modèle résistif et modèle inductif.

#### Solution

Le rotor est initialement immobile : $K\omega_m=0$. Avant la montée significative de la f.é.m., l'échelle du courant que tend à établir la source vaut

$$\boxed{\frac{U}{r}=\frac{320}{8}=40\ \mathrm A}$$

Le modèle électrique purement résistif donne directement ce courant à l'application de l'échelon, puis le courant décroît à mesure que la vitesse augmente. Si $l$ est conservée, le courant ne saute pas : il part de zéro, avec une pente initiale $U/l$. **Quelques dizaines d'ampères** constituent ici un ordre de grandeur d'appel en alimentation directe simulée, pas un réglage admissible du limiteur de courant du variateur réel.

### Q17
> [!INDICATION]
> Écrire une équation mécanique et une équation électrique avec le même courant. Éliminer ce courant avant de normaliser le dénominateur.

#### Solution

On note $I(p)$ le courant et l'on prend des conditions initiales nulles. À vide, sans frottement, $Jp\Omega_m=KI$. Dans la version causale simplifiée où le transitoire électrique est négligé, la loi d'induit est $U=rI+K\Omega_m$. La substitution de $I=Jp\Omega_m/K$ fait apparaître un premier ordre :

$$\boxed{\frac{\Omega_m}{U}=\frac{1/K}{1+(rJ/K^2)p}}$$

Son gain statique est $1/K$ : à vide en régime permanent, le couple et le courant s'annulent, et la tension équilibre exactement la f.é.m. Sa constante de temps est $\tau_m=rJ/K^2$.

Si le bloc électrique représente $1/(r+lp)$ au lieu de $1/r$, le même calcul donne la version complète :

$$\boxed{\frac{\Omega_m}{U}=\frac{1/K}{1+(rJ/K^2)p+(lJ/K^2)p^2}}$$

Dans la forme canonique du second ordre, $\omega_0=K/\sqrt{lJ}$ et $2\xi/\omega_0=rJ/K^2$. L'inscription du bloc de la figure 12 ne subsiste pas dans la source textuelle ; les deux écritures précisent exactement l'effet de la simplification.

### Q18
> [!INDICATION]
> Pour un premier ordre, quelle fraction de l'excursion est parcourue en une constante de temps ? Repérer l'instant de commutation de la tension, qui n'est pas nécessairement l'origine du graphique.

> [!INDICATION]
> Une vérification indépendante de l'inductance est possible si l'on lit simultanément le courant et la pente de vitesse.

#### Solution

La vitesse de régime permanent sous $320\ \mathrm V$ est $320/0{,}9\simeq356\ \mathrm{rad\,s^{-1}}$. Sur une montée du premier ordre à partir du repos, on repère $t_{63}$ lorsque la vitesse passe par environ $225\ \mathrm{rad\,s^{-1}}$. Si l'échelon débute à $t_0$, alors $\tau_m=t_{63}-t_0$ :

$$\boxed{J_{\rm id}=\frac{K^2}{r}(t_{63}-t_0)}$$

Pour effectuer la comparaison sans inventer la lecture du zoom, on peut calculer le temps qu'il faudrait observer pour retrouver la donnée constructeur :

$$\tau_{\rm constructeur}=\frac{8\times2{,}0\times10^{-4}}{0{,}9^2}\ \mathrm s\simeq1{,}98\ \mathrm{ms}.$$

Un intervalle de cet ordre donnerait une inertie voisine de $2\times10^{-4}\ \mathrm{kg\,m^2}$. En présence d'une dynamique électrique non négligeable, on peut choisir un instant où la pente de vitesse est nette et utiliser $J=Ki/\dot\omega_m$, puisque l'essai est à vide. **Sans les tracés de la figure 13, ni $J_{\rm id}$ ni l'écart au constructeur ne peuvent être mesurés.**

### Q19
> [!INDICATION]
> Faire l'inventaire des solides dont le centre de masse se déplace, puis celui des solides qui tournent. Un rotor bloqué relativement à son support appartient-il nécessairement au repos galiléen ?

#### Solution

On étudie un mouvement selon X seul : $z$ et $\theta$ sont constants. Les centres de masse des pièces 10, 11, 12, 13, 20 et 30 avancent à la vitesse $v_x$, les arbres 11 et 12 étant équilibrés. Ces pièces contribuent toutes à l'énergie de translation, avec une masse totale $M=70{,}06\ \mathrm{kg}$. Le rotor 31 est négligé par hypothèse.

À cette énergie s'ajoutent les énergies de rotation propre de 11 et 12. Il ne faut pas ajouter de rotation propre pour 13 ou 30 dans cet essai. Il vient

$$E_c=\frac12 Mv_x^2+\frac12 I_{11}\omega_{11}^2+\frac12 I_{12}\omega_{12}^2.$$

On choisit $\omega_{11}$ comme vitesse de référence. Après substitution de $v_x=\rho_x\omega_{11}$ et de $\omega_{12}=\rho_1\omega_{11}$, le facteur de $\omega_{11}^2/2$ est

$$\boxed{J_{1eq}=I_{11}+I_{12}\rho_1^2+M\rho_x^2}$$

> [!METHODE]
> Une inertie ramenée à l'arbre est définie par l'égalité des **énergies**, et non des couples. Les rapports cinématiques interviennent donc au carré. Le produit d'une masse par $\rho_x^2$ a bien la dimension d'une inertie.

### Q20
> [!INDICATION]
> Passer de l'accélération linéaire à l'accélération de l'arbre sur lequel l'inertie est ramenée. Utiliser les valeurs retenues explicitement après Q19.

#### Solution

Le théorème de l'énergie cinétique appliqué à l'ensemble mobile donne $\mathrm dE_c/\mathrm dt=C_m\omega_{11}$ : la pesanteur ne travaille pas sur la translation horizontale et les résistances sont négligées. On retrouve $C_m=J_{1eq}\dot\omega_{11}$. Or l'accélération moteur requise vaut $a_{\max}/\rho_x=200\ \mathrm{rad\,s^{-2}}$ :

$$\boxed{C_m=8\times10^{-3}\times200=1{,}6\ \mathrm{N\,m}}$$

La pointe de vitesse de l'essai représente environ $232\ \mathrm{rad\,s^{-1}}$, en deçà du régime nominal de $314\ \mathrm{rad\,s^{-1}}$. Le couple nécessaire est inférieur aussi bien aux $3{,}28\ \mathrm{N\,m}$ au blocage qu'aux $3{,}93\ \mathrm{N\,m}$ nominaux ; on n'a pas à mobiliser les $8{,}86\ \mathrm{N\,m}$ impulsionnels. La validation porte sur **cette manœuvre, dans le modèle sans résistances**.

## Partie II — Validation des performances du robot

Une même trajectoire soulève maintenant trois questions différentes : que devient l'énergie cinétique à l'arrêt, à quelle distance la position réelle suit-elle la consigne, et combien de déplacements sont nécessaires pour toute l'ordonnance ? Chacune demande un bilan différent.

**II.A – Justification et dimensionnement des résistances de dissipation**

### Q21
> [!INDICATION]
> Former le produit instantané de deux grandeurs signées. Examiner séparément un retour en accélération et un aller en décélération.

#### Solution

La puissance délivrée par l'arbre est $P_m=C_m\omega_m$. Pour l'aller, la vitesse est d'abord positive et croissante, avec un couple positif approximativement constant : $P_m$ monte de 0 à $P_c$. À l'inversion de couple, la vitesse est encore positive et maximale : la puissance passe à $-P_c$ dans l'approximation du sujet. Elle remonte ensuite linéairement jusqu'à zéro en fin de freinage.

Au retour, **la vitesse et le couple changent tous deux de signe par rapport à l'aller**. On reproduit donc le même tracé de puissance. Sur B, cela correspond à l'enchaînement suivant, en respectant les dates des changements de couple :

```text
aller  : 0 → +Pc ; saut à -Pc ; -Pc → 0
arrêt  : 0
retour : 0 → +Pc ; saut à -Pc ; -Pc → 0
```

Quand la puissance mécanique est négative, la machine reçoit de l'énergie du bras. La partie de cette énergie convertie en électricité remonte au bus continu. Le pont d'entrée à diodes n'est pas réversible vers le réseau ; le seul condensateur $C_f$ verrait sa tension augmenter. **L'interrupteur de freinage $K_f$ commande la dissipation dans $R_f$.**

> [!PIEGE]
> Revenir vers l'origine n'est pas synonyme de régénérer. C'est l'opposition du couple et de la vitesse, non le signe de la vitesse seul, qui caractérise le freinage mécanique.

### Q22
> [!INDICATION]
> Pour la crête, relever une hauteur ; pour la moyenne, additionner des aires. Quelles aires sollicitent réellement la résistance ?

> [!INDICATION]
> Prendre la durée du cycle entier au dénominateur, arrêts compris. À défaut du dessin B, la cinématique triangulaire donne la base et la hauteur des triangles de puissance.

#### Solution

La sollicitation de freinage à absorber se majore en affectant toute la puissance mécanique négative à la résistance, sans la diminuer des pertes cuivre. À l'entrée d'un freinage, le moteur tourne encore à la pointe de vitesse. Avec les estimations de Q9 et Q20 :

$$|\omega_{\rm pic}|=\frac{\sqrt{a_{\max}d}}{\rho_x}\simeq232\ \mathrm{rad\,s^{-1}},$$

$$\boxed{P_{\rm frein,crête}\simeq1{,}6\times232\simeq372\ \mathrm W}$$

La durée d'un freinage est $t_1\simeq1{,}16\ \mathrm s$. Son aire de puissance est d'environ $216\ \mathrm J$. C'est aussi l'énergie cinétique $J_{1eq}\omega_{\rm pic}^2/2$ à éliminer pour arriver au repos. Il y a **deux** freinages par aller-retour, donc environ $432\ \mathrm J$ à dissiper par cycle.

Pour un cycle reproduisant la fenêtre de 0 à 15 s de la figure 15 :

$$\boxed{\overline P_f\simeq\frac{432}{15}\ \mathrm W\simeq29\ \mathrm W}$$

La R90W39R admet $3\ \mathrm{kW}$ en crête et $90\ \mathrm W$ en moyenne : **elle convient au regard des deux puissances demandées**. Il s'agit d'une estimation par le profil idéal ; sur le document réponse complet, on intégrerait les triangles lus sur B et on utiliserait la période effective de répétition. Avec les aires estimées, la puissance moyenne atteint $90\ \mathrm W$ pour une période de $4{,}8\ \mathrm s$. La valeur ohmique est celle prescrite par le constructeur ; le cycle seul ne fixe pas le seuil de commutation du hacheur.

**II.B – Réglage des asservissements de position**

### Q23
> [!INDICATION]
> Partir de la variable que veut imposer le logiciel de pharmacie ; descendre jusqu'à la grandeur électrique que le variateur sait modifier rapidement.

#### Solution

Le logiciel donne une position. La **boucle de position**, extérieure, traduit l'écart de position en consigne de vitesse. La **boucle de vitesse** compare cette dernière à la vitesse mesurée ou reconstruite, et demande un couple, donc un courant. La **boucle de courant** intérieure pilote la puissance électrique pour réaliser cette dernière demande.

Comme $C_{em}=KI$ pour le courant signé du modèle, plafonner le courant revient à **plafonner le couple moteur**. Cela limite ensuite l'accélération à inertie et charge données ; ce n'est pas directement une limitation de position ou de vitesse.

### Q24
> [!INDICATION]
> Si le système était linéaire pour les deux essais, comment les deux courbes de vitesse se déduiraient-elles l'une de l'autre ?

#### Solution

Les consignes sont dans le rapport quatre. Dans un même modèle linéaire au repos, la grande réponse serait quatre fois la petite à chaque instant, avec le même temps relatif de montée. Or une forte erreur de vitesse peut faire demander plus de courant que le variateur n'en autorise.

Le bloc en cause est la **limitation de courant**. Pour le grand échelon, le couple est d'abord pratiquement imposé par la saturation ; avec une charge peu variable, $J\dot\omega_m=C_{em}-C_r$ donne alors une rampe de vitesse. À l'approche de la consigne, l'erreur devient assez faible pour sortir de saturation. C'est l'essai de faible amplitude qu'il faut privilégier pour identifier une dynamique linéaire.

### Q25
> [!INDICATION]
> Identifier séparément la valeur finale et la rapidité. Éviter la zone où le couple est limité.

#### Solution

Pour un échelon d'amplitude $\Delta\omega_c$ appliqué en $t_0$, un premier ordre donne une variation

$$\Delta\omega_m(t)=K\Delta\omega_c\left(1-\exp\left[-\frac{t-t_0}{\tau}\right]\right),\qquad t\geq t_0.$$

Le quotient de l'excursion finale par l'amplitude de l'échelon donne $K$. On peut le former directement en $\mathrm{tr\,min^{-1}}$ puisque les deux vitesses sont dans la même unité. Sur le petit essai à 300, pour une réponse finale à 300 partant de zéro, on repère le passage à $0{,}632\times300\simeq190\ \mathrm{tr\,min^{-1}}$. Le temps depuis le début de l'échelon donne $\tau$.

Les paramètres adoptés explicitement pour l'étude de position sont :

$$\boxed{K=1,\qquad \tau=0{,}020\ \mathrm s}$$

Ils permettent de poursuivre même si le tracé de la figure 17, nécessaire pour une identification indépendante, est absent. Il s'agit de la **boucle de vitesse régulée**, pas du moteur seul de Q18.

### Q26
> [!INDICATION]
> Pour étalonner les deux branches du comparateur, faire mentalement un tour moteur : combien de points sont décomptés et de combien se déplace le chariot ?

#### Solution

Le sujet donne déjà le décompte après exploitation des voies du codeur : $10\,000$ points par tour. Un tour correspondant à $2\pi$ radians,

$$\boxed{K_{cod}=\frac{10\,000}{2\pi}\simeq1592\ \mathrm{points\,rad^{-1}}}$$

Si le moteur a tourné de $\theta_m$ à partir de l'origine, le chariot a avancé de $x=\rho_x\theta_m$ et le codeur a compté $K_{cod}\theta_m$ points. Une consigne égale à ce même $x$ doit arriver au comparateur avec le **même nombre de points**. Ainsi $Ax=K_{cod}x/\rho_x$, d'où

$$\boxed{A=\frac{K_{cod}}{\rho_x}\simeq1{,}59\times10^5\ \mathrm{points\,m^{-1}}}$$

> [!PIEGE]
> Ne pas appliquer une seconde fois un facteur quatre à $10\,000$. Ne pas non plus multiplier par $\rho_x$ pour passer des points par radian aux points par mètre : ce sont des points **par unité de déplacement**.

### Q27
> [!INDICATION]
> La sensibilité donne le nombre de points par unité de grandeur. La résolution est le déplacement représenté par **un seul point**.

#### Solution

Le pas angulaire vaut $1/K_{cod}=2\pi/10\,000\simeq6{,}28\times10^{-4}\ \mathrm{rad}$, ou $0{,}036^\circ$. Ramené au chariot, il vaut

$$\boxed{\delta x=\frac{1}{A}=\rho_x\frac{2\pi}{10\,000}\simeq0{,}00628\ \mathrm{mm}}$$

Même un écart d'un pas entier est très inférieur à $0{,}5\ \mathrm{mm}$. Le codeur est donc suffisamment fin pour l'exigence la plus serrée de la figure 2. Il s'agit d'un test de **compatibilité** : un mauvais réglage dynamique, un jeu ou une erreur d'origine ne seraient pas corrigés par la seule finesse du comptage.

### Q28
> [!INDICATION]
> Ouvrir mentalement la boucle au comparateur et suivre un signal jusqu'à son retour en points. Ne pas inclure un bloc traversé seulement par la consigne.

#### Solution

L'écart en points traverse successivement $K_p$, la fonction de transfert de la boucle de vitesse $H(p)$, puis l'intégrateur $1/p$ qui donne un angle à partir d'une vitesse angulaire. Le codeur ramène cet angle en points. Le produit vaut donc

$$\boxed{L(p)=\mathrm{FTBO}(p)=K_pH(p)\frac{K_{cod}}{p}=\frac{K_pK_{cod}}{p(1+\tau p)}}$$

Si l'on préfère tracer la chaîne en position linéaire, le facteur aller de l'angle vers la position est $\rho_x$, et le retour de la position vers les points est $K_{cod}/\rho_x$ : le produit est inchangé. L'adaptateur de **consigne** ne se multiplie pas une deuxième fois dans $L$.

### Q29
> [!INDICATION]
> Un gain proportionnel positif translate le diagramme de module, sans modifier la phase. Chercher d'abord la pulsation où la phase a la valeur nécessaire.

> [!INDICATION]
> Une fois cette pulsation connue, imposer le module de passage à $0\ \mathrm{dB}$. Interpréter le résultat comme une borne sur le gain.

#### Solution

L'intégrateur contribue pour $-90^\circ$ et le pôle du premier ordre pour $-\arctan(\omega\tau)$. Une marge de phase de $45^\circ$ signifie une phase de $-135^\circ$ **au passage à gain unité**. Il faut donc $\omega\tau=1$, d'où $\omega_{45}=50\ \mathrm{rad\,s^{-1}}$.

Le module de la boucle vaut

$$|L(\mathrm j\omega)|=\frac{K_pK_{cod}}{\omega\sqrt{1+\omega^2\tau^2}}.$$

Pour $K_p=1$, il vaut environ $22{,}5$, soit $+27\ \mathrm{dB}$, à $\omega_{45}$. Il faut l'abaisser de $27\ \mathrm{dB}$. L'écriture exacte du réglage à la limite est

$$\boxed{K_{p,\max}=\frac{\sqrt2}{\tau K_{cod}}\simeq0{,}0444\ \mathrm{rad\,s^{-1}\,point^{-1}}}$$

C'est la construction à effectuer sur C, ici remplacée par le calcul. Un gain plus faible déplace la coupure vers les basses fréquences et donne une marge supérieure, au prix d'un suivi moins précis en rampe. À la limite on a $K_pK_{cod}\simeq70{,}7\ \mathrm{s^{-1}}$ ; l'arrondi à $70\ \mathrm{s^{-1}}$ est du côté admissible.

### Q30
> [!INDICATION]
> En retour unitaire, exprimer le rapport « erreur sur consigne » et non « sortie sur consigne ». Examiner la limite à basse fréquence après introduction de la rampe.

#### Solution

On travaille désormais en mètres : $\mu=x_c-x$. Avec $L(p)=K_1/[p(1+\tau p)]$, l'erreur vaut $X_c/(1+L)$. Pour $X_c(p)=V_x/p^2$, cela donne

$$\mu(p)=\frac{V_x(1+\tau p)}{p\,[\tau p^2+p+K_1]}.$$

Le polynôme du second ordre $\tau p^2+p+K_1$ est stable pour les paramètres positifs choisis. On peut appliquer le théorème de la valeur finale à l'erreur :

$$\boxed{\Delta x_v=\lim_{p\to0}p\mu(p)=\frac{V_x}{K_1}}$$

La dimension est celle d'une longueur : une vitesse en $\mathrm{m\,s^{-1}}$ divisée par un gain en $\mathrm{s^{-1}}$. Pour une rampe descendante, l'erreur change de signe ; l'exigence porte sur sa valeur absolue.

### Q31
> [!INDICATION]
> Tester séparément les deux entrées du tableau des exigences. Pour la rampe, déterminer le cas le plus défavorable parmi les vitesses autorisées.

#### Solution

Pour une consigne constante après un échelon, l'intégrateur dans $L(p)$ donne un gain de boucle infini à fréquence nulle. Comme la boucle fermée est stable, l'erreur finale est **nulle**, donc inférieure à $0{,}5\ \mathrm{mm}$ dans le modèle.

Pour une rampe, c'est la pente maximale qui donne la plus grande erreur permanente :

$$\boxed{\frac{v_{\max}}{K_1}=\frac{2{,}5}{70}\ \mathrm m\simeq35{,}7\ \mathrm{mm}<50\ \mathrm{mm}}$$

On peut aussi traduire l'exigence de traînage par $K_1>2{,}5/0{,}050=50\ \mathrm{s^{-1}}$, tandis que la marge de phase impose $K_1\leq70{,}7\ \mathrm{s^{-1}}$. **Le réglage à 70 satisfait les deux contraintes.** Le résultat porte sur le suivi permanent, hors saturation et sans perturbation. On a démontré la conformité pour X ; Z nécessiterait une modélisation et un réglage équivalents.

**II.C – Validation du choix de la tête EUCLID3D**

**II.C.1) Présentation du système de préhension — II.C.2) Validation du gain de temps**

La tête SLIM retourne au point de délivrance avec chaque boîte ; EUCLID3D peut les accumuler. Pour comparer les cycles, il faut donc compter non seulement les trajets, mais aussi les opérations de pince, de remise en rayon et de déchargement.

### Q32
> [!INDICATION]
> Sur un graphe d'états, distinguer une succession, une simultanéité d'actions et un choix de transition par garde. Le tableau des durées ne dit pas à lui seul lequel de ces cas se présente.

#### Solution

Pour calculer une durée, on relève sur D, de l'entrée à la sortie de l'état, la liste **ordonnée** des actions. On remplace chacune par sa durée du tableau 6. On additionne si la suivante attend la fin de la précédente. Si deux branches partent ensemble et doivent être toutes deux terminées, on prend le maximum de leurs deux temps de parcours.

Par exemple, « sortir pince » puis « rapprocher mors » puis « rentrer pince » représenterait $1{,}5+0{,}5+1=3{,}0\ \mathrm s$. Cela calcule le temps de **cette succession**, pas nécessairement le temps d'E2 : il manque précisément le graphe qui permettrait de les identifier. De même, la donnée « ouvrir tablier : $0{,}5\ \mathrm s$ » n'indique pas si l'ouverture a lieu en parallèle avec un autre mouvement.

Le texte donne néanmoins la garde de **Retour boîte(s) – E3**. Elle est vraie pour $r_1=2$, fausse pour $r_2=r_3=1$. **Il faut compter E3 une fois, sur la première rangée seulement.** Sans la description interne des états sur D, les durées individuelles E2, E3 et E4 n'ont pas de valeur numérique univoque.

### Q33
> [!INDICATION]
> Représenter les trois positions sur une droite graduée dont l'origine est la délivrance. Utiliser la ligne du tableau 7 qui relie le site courant au site suivant, pas systématiquement celle qui part de l'origine.

#### Solution

Le parcours avec stockage temporaire est $0\to 2\to1\to-2\to0$, en mètres. Il mesure $2+1+3+2=8\ \mathrm m$. Les durées sont celles du tableau 7, pas les distances divisées par la vitesse maximale : les mouvements courts comportent accélération et freinage.

Soit $h_i$ le délai sur place après l'arrivée en position $i$ avant de pouvoir repartir. Voici le tableau chronologique, en secondes depuis le début du premier mouvement :

| Étape | Début du déplacement | Durée | Fin du déplacement | Décision à l'arrivée |
|---|---|---:|---|---|
| Délivrance → pos1 | $0$ | $2{,}0$ | $2{,}0$ | Prise 1, passage par E3 |
| pos1 → pos2 | $2{,}0+h_1$ | $1{,}4$ | $3{,}4+h_1$ | Prise 2, pas de E3 |
| pos2 → pos3 | $3{,}4+h_1+h_2$ | $2{,}5$ | $5{,}9+h_1+h_2$ | Prise 3, pas de E3 |
| pos3 → délivrance | $5{,}9+h_1+h_2+h_3$ | $2{,}0$ | $7{,}9+h_1+h_2+h_3$ | Déchargement |

On obtient **$7{,}9\ \mathrm s$ de mouvement**. Les $h_i$ ne sont pas nécessairement égaux, notamment à cause de la garde sur le rang. Pour remplir les éventuelles cases d'états élémentaires de D, il faudrait reporter leurs temps issus de Q32 entre chaque fin de mouvement et le départ suivant.

### Q34
> [!INDICATION]
> Établir deux bilans, « déplacement » et « reste du cycle ». La grandeur de référence pour un gain en pourcentage est la durée de la solution que l'on remplace.

#### Solution

Pour SLIM, les aller-retours à chacune des trois positions durent au total $2(2+1{,}4+2)=10{,}8\ \mathrm s$. Sur les $34{,}8\ \mathrm s$ du cycle, il reste donc $24{,}0\ \mathrm s$ hors trajets. Pour EUCLID3D, si $h_d$ désigne le délai de délivrance final, et si l'on prend comme origine le départ, le temps hors trajets est $H=h_1+h_2+h_3+h_d$ ; plus généralement $H$ inclut toute attente initiale comptabilisée dans le cycle.

$$\boxed{T_E=7{,}9\ \mathrm s+H}$$

$$\boxed{g_T=100\,\frac{34{,}8\ \mathrm s-(7{,}9\ \mathrm s+H)}{34{,}8\ \mathrm s}\ \%}$$

La décomposition du gain absolu est instructive : $2{,}9\ \mathrm s$ gagnées sur les trajets, auxquelles s'ajoute la différence $24{,}0\ \mathrm s-H$ sur les opérations restantes. Il y a gain sur l'ensemble si $H<26{,}9\ \mathrm s$. **La première économie est chiffrée ; la durée totale et le gain global ne le sont pas sans D.**

> [!PIEGE]
> Transférer tels quels les $24\ \mathrm s$ de SLIM à EUCLID3D reviendrait à supposer les mêmes séquences de stockage et de délivrance, alors que les deux têtes diffèrent précisément sur ce point.

**II.C.3) Validation du gain énergétique**

### Q35
> [!INDICATION]
> À quelle frontière du système l'énergie est-elle comptée ? Une baisse de l'énergie cinétique de la tête peut-elle donner une énergie négative fournie par le réseau au robot ?

> [!INDICATION]
> La pente de l'énergie cumulée est une puissance. Pour repérer un palier, examiner tous les entraînements qui pourraient encore consommer.

#### Solution

Le cumul tracé est celui de l'énergie consommée à l'alimentation. Le pont à diodes ne restitue pas au réseau l'énergie que les moteurs peuvent renvoyer au bus continu ; le freinage peut notamment la dissiper dans une résistance. Ainsi,

$$\frac{\mathrm dE}{\mathrm dt}=P_{\rm prélevée}\geq0.$$

L'énergie peut **rester constante**, mais pas décroître. Pour compléter la figure E, on procède de gauche à droite entre 1 et 14 s :

1. Repérer le début et la fin des mouvements sur les courbes de position et distinguer les phases motrices des freinages.
2. Délimiter les intervalles où la puissance totale appelée au réseau est nulle : arrêt sans consommation modélisée, ou phase régénératrice sans autre prélèvement, par exemple.
3. Tracer les deux verticales de chaque intervalle et, entre elles, un palier au niveau atteint à gauche. Hors palier, raccorder par une croissance dont la pente est la puissance consommée.

**L'immobilité d'un seul axe ne suffit pas** si l'autre consomme ; une phase à vitesse négative n'est pas non plus un critère de palier. Les courbes et les zones à compléter de E n'étant pas disponibles, on ne peut pas attribuer de dates chiffrées à ces verticales.

### Q36
> [!INDICATION]
> Lire un bilan à la fin de chaque ordonnance, même si les deux fins n'ont pas la même abscisse. Ne pas confondre le dernier niveau d'énergie avec la dernière graduation de l'axe.

#### Solution

Notons $W_S=E_S(t_{f,S})-E_S(0)$ l'énergie consommée par SLIM pour l'ordonnance complète. On définit $W_E$ de même à la fin du cycle EUCLID3D. Si les cumuls partent de zéro, il suffit de relever leurs ordonnées finales. Les résultats demandés s'expriment par

$$\boxed{\text{économie en joules}=W_S-W_E}$$

$$\boxed{\text{économie en pourcentage}=100\,\frac{W_S-W_E}{W_S}\ \%}$$

Une réduction du nombre de déplacements peut réduire les accélérations et les pertes, mais une opération supplémentaire de stockage peut aussi demander de l'énergie. Un rapport de durées ou de distances ne remplace donc pas le rapport énergétique. **La figure 24 sans sa courbe et la légende de la figure E ne donnent pas les deux ordonnées nécessaires.**

## Partie III — Validation de la structure de correction de l'axe Thêta

Jusqu'ici, l'inertie de translation était étudiée à orientation fixe. Lorsque la tête pivote pendant le déplacement du chariot, son centre de masse excentré subit une accélération d'entraînement. La dernière partie demande d'en identifier le moment et le signe dans la boucle de rotation.

**III.A – Analyse du mouvement de l'axe Thêta**

### Q37
> [!INDICATION]
> Relier l'amplitude de rotation à la disposition des magasins. Pour vérifier la cinématique, mettre les spécifications et les graphes dans la même unité.

#### Solution

Les magasins bordent les deux côtés opposés du couloir. Présenter la même pince à l'autre magasin demande une variation d'orientation de **$180^\circ$, soit $\pi\ \mathrm{rad}$**. Sur le relevé de $\theta(t)$, il faut donc comparer les orientations finale et initiale, et non prendre l'ordonnée maximale sans tenir compte de l'origine.

Sur le relevé de $\omega(t)$, lire le niveau extrême en module pour la vitesse et la plus forte pente en module pour l'accélération. Les limites converties valent :

$$\omega_{\max}=100\,\frac{\pi}{180}\simeq1{,}745\ \mathrm{rad\,s^{-1}},$$

$$\alpha_{\max}=400\,\frac{\pi}{180}\simeq6{,}98\ \mathrm{rad\,s^{-2}}.$$

Comme contrôle d'ordre de grandeur, un demi-tour de repos à repos aux deux limites demanderait $0{,}25\ \mathrm s$ pour passer de 0 à $100^\circ\,\mathrm{s^{-1}}$, autant pour freiner et $1{,}55\ \mathrm s$ au palier, soit **au moins $2{,}05\ \mathrm s$**. C'est une borne théorique, pas une mesure des pentes. L'autre signal du graphe de gauche est l'accélération **linéaire** $a_x$, inutilisable comme accélération angulaire. Le respect effectif des limites n'est pas vérifiable avec les seules graduations de la figure 25.

**III.B – Modèle causal couplé des axes X et Thêta**

### Q38
> [!INDICATION]
> Isoler la charge tournante en aval du réducteur. Choisir un point et une projection qui éliminent les actions inconnues du pivot.

> [!INDICATION]
> Le point du pivot se déplace dans le référentiel galiléen : dans le moment dynamique, ne conserver que le terme de rotation autour de ce point ferait disparaître le couplage recherché.

#### Solution

On isole **la tête 30**. On applique **le théorème du moment dynamique en $F$, dans 0 galiléen, projeté sur $\vec Z$**. Le pivot parfait ne transmet pas de couple autour de son axe et la force de pesanteur, verticale, n'a pas de moment projeté sur cet axe. Reste le couple de sortie du réducteur. La conservation de puissance s'écrit $C_{\rm sortie}\dot\theta=C_{m\theta}\omega_{31}$, donc $C_{\rm sortie}=C_{m\theta}/\rho_3$.

Pour calculer le moment dynamique, on peut partir de celui au centre de masse et y ajouter $\overrightarrow{FG_{30}}\times m_{30}\vec a_{G_{30}}$. La contribution de rotation donne $(I_{30}+m_{30}R_{30}^2)\ddot\theta$ après projection ; la contribution d'entraînement du pivot est

$$(\overrightarrow{FG_{30}}\times m_{30}\ddot x\,\vec X)\cdot\vec Z=-m_{30}R_{30}\ddot x\cos\theta.$$

Il vient donc

$$\boxed{C_{m\theta}=\rho_3\left[J_3\ddot\theta-m_{30}R_{30}\ddot x\cos\theta\right]}$$

Le terme d'entraînement subsiste même à vitesse angulaire momentanément nulle si le chariot accélère et si le bras de levier projeté est non nul.

### Q39
> [!INDICATION]
> Le schéma causal doit calculer une accélération à partir des couples. Résoudre d'abord (III.1) dans ce sens ; ensuite seulement placer le signe du sommateur.

#### Solution

La relation de Q38 indique le couple moteur **à fournir** pour réaliser un mouvement. Pour obtenir l'effet du déplacement X **sur le mouvement** de Thêta à couple moteur donné, on isole $\ddot\theta$ :

$$\boxed{J_3\ddot\theta=\frac{C_{m\theta}}{\rho_3}+m_{30}R_{30}\ddot x\cos\theta}$$

Une réalisation textuelle de la zone de F, avec un sommateur côté tête, est la suivante :

```text
accélération x ──┐
                 produit ── gain m30 R30 ── entrée (+) du sommateur
cosinus de θ ────┘
couple moteur ── gain 1/ρ3 ──────────────── autre entrée (+)
somme ── gain 1/J3 ── accélération angulaire
```

Si la vitesse moteur de X est le signal disponible, on obtient l'accélération linéaire par $\ddot x=\rho_x\dot\omega_{11}$. Si le sommateur du dessin est au contraire en **couples moteur**, l'entrée additive vaut $\rho_3m_{30}R_{30}\ddot x\cos\theta$. Les deux schémas représentent le même couplage : le facteur de réduction ne doit intervenir qu'une seule fois dans le changement de côté.

> [!PIEGE]
> Recopier le signe « moins » du couple nécessaire dans une équation donnant l'accélération à couple imposé inverse la perturbation.

**III.C – Synthèse**

### Q40
> [!INDICATION]
> Dans le terme perturbateur, quelle distance représente un bras de levier ? Pour juger la conformité, distinguer écart de suivi pendant le mouvement et excursion au-delà de la cible.

#### Solution

À $x(t)$ et $\theta(t)$ donnés, le moment d'entraînement côté tête a pour module $m_{30}R_{30}|\ddot x\cos\theta|$. Éloigner le centre de masse du pivot augmente donc le **moment à compenser** et change aussi l'inertie $J_3$. À l'inverse, si le centre de masse est sur la verticale du pivot, le terme perturbateur est nul.

Pour $R_{30}=15\ \mathrm{cm}$, le texte précise que la courbe de réponse est pratiquement confondue avec celle de consigne : l'effet est faible dans la simulation indiquée. Le contrôle quantitatif consiste à repérer, pour chaque valeur de $R_{30}$, le premier extrême qui va au-delà de la cible, puis le plus grand dépassement s'il y en a plusieurs. L'écart **angulaire absolu** doit rester strictement inférieur à $1^\circ$, soit $\pi/180\simeq0{,}01745\ \mathrm{rad}$. La quasi-superposition est favorable au petit déport ; elle ne fournit pas à elle seule une mesure au degré près. Les extrêmes de l'autre réponse ne sont pas donnés dans le texte.

**Choix de conception :** placer le pivot près du barycentre de la tête en service, en rapprochant les éléments lourds de l'axe et en centrant le stockage temporaire. Il faut examiner plusieurs chargements : centrer la tête vide ne centre pas nécessairement la tête chargée. Déplacer des composants existants est préférable, si possible, à l'ajout d'un contrepoids qui augmenterait l'inertie à accélérer.

## Bilan

Trois méthodes se réutilisent directement sur d'autres systèmes :

- **Choisir la bonne frontière.** Pour un arbre moteur, ramener les énergies cinétiques à sa vitesse ; pour une résistance de freinage, intégrer les seules phases qui lui cèdent de l'énergie ; pour une ordonnance, additionner trajets **et** opérations de manipulation.
- **Choisir la bonne unité de comparaison.** Points, radians moteur et mètres décrivent le même déplacement via deux gains différents. Une fois la boucle ramenée en mètres, la borne de stabilité $K_1\leq70{,}7\ \mathrm{s^{-1}}$ et la borne de précision $K_1>50\ \mathrm{s^{-1}}$ permettent de justifier le réglage, plutôt que de simplement le citer.
- **Distinguer ce qui est validé de ce qui reste à lire.** Le besoin de $1{,}6\ \mathrm{N\,m}$, l'erreur de $35{,}7\ \mathrm{mm}$ et l'économie de $2{,}9\ \mathrm s$ sur les trajets découlent des données textuelles. Les gains globaux entre les têtes nécessitent le graphe d'états et les cumuls d'énergie. Enfin, la réduction du déport du centre de masse répond à une cause mécanique identifiée du défaut de suivi, avant même tout nouveau réglage du correcteur.
