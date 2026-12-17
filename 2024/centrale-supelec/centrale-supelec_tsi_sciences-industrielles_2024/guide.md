# Centrale-Supélec TSI — Sciences industrielles 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3b6b93550e2f1a026fe87948ea5b9853be44fcf1#diff-59ff589e33baba69321358564ce3aee0765ba795e4cbc3c925ec7d406112390e) |

## Présentation du sujet

Le robot SINTESI circule dans un couloir de pharmacie, lève sa tête à hauteur d'étagère et peut la retourner vers le magasin opposé. Quel est l'intérêt de lui ajouter un stockage temporaire de boîtes ? Pour répondre, il faut savoir combien de temps prennent les mouvements, ce qu'ils demandent aux moteurs et ce que le réseau électrique doit réellement fournir.

- **Partie I, Q1 à Q20 : construire le modèle.** On passe des liaisons aux lois de mouvement, puis d'une machine synchrone à une machine à courant continu équivalente. L'enjeu de mécanique est de ramener toutes les énergies cinétiques au même arbre.
- **Partie II, Q21 à Q36 : exploiter le modèle.** On dimensionne le freinage, on règle une boucle de position avec une contrainte de marge de phase, puis on distingue le temps de déplacement du temps de traitement d'une boîte.
- **Partie III, Q37 à Q40 : examiner une limite du modèle à axes indépendants.** La tête est excentrée. Une accélération en translation produit donc un moment autour de son pivot.

**Organisation possible des 4 h** : 1 h 45 pour la partie I, 1 h 35 pour la partie II, 30 min pour la partie III et 10 min de vérification. Calculatrice autorisée. Les Q4–Q6, Q13–Q15 et Q26–Q27 sont des groupes courts à ne pas laisser de côté. La difficulté des Q28–Q31 vient surtout du changement d'unité de l'erreur, d'abord en points de codeur, ensuite en mètres.

**Mode d'emploi.** Chercher à partir des indications avant d'ouvrir la solution. Garder le sujet et le document réponse à portée de main pour consulter les figures numérotées et les figures A à F.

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

Les points $A$ et $D$ repèrent respectivement le chariot et l'ascenseur. Placer les symboles dans les ellipses de la figure A. Sur cette vue en perspective, le symbole de 0–10 suit la direction oblique $\vec X$ du trièdre et celui de 10–20 suit la verticale $\vec Z$. L'axe du pivot passe par $F$.

> [!PIEGE]
> Un guidage vertical dessiné sur le bâti au lieu du chariot empêcherait l'ascenseur d'accompagner le déplacement horizontal.

### Q3
> [!INDICATION]
> Traiter séparément le réducteur à courroie et la transformation de la rotation de son arbre de sortie en translation.

> [!INDICATION]
> Écrire une vitesse tangentielle avec un rayon **primitif**. Pour la translation, se placer au point de contact avec le brin immobile.

#### Solution

Les poulies du premier étage ont pour rayons primitifs $R_{11}=16\ \mathrm{mm}$ et $R_{12a}=37\ \mathrm{mm}$. La courroie non croisée donne la même vitesse tangentielle signée sur les deux poulies : $R_{11}\omega_{11}=R_{12a}\omega_{12}$. On obtient

$$\boxed{\rho_1=\frac{R_{11}}{R_{12a}}=\frac{16}{37}\simeq0{,}432}$$

Pour le second étage, le rayon vers le contact avec le brin fixe est orienté selon $+\vec Y$ dans la section de la poulie. Il vaut $R_{12b}=24\ \mathrm{mm}$. Comme $\vec Z\times\vec Y=-\vec X$, une rotation positive de 12 donne au contact une vitesse $-R_{12b}\omega_{12}\vec X$ par rapport au chariot. Pour que le contact soit immobile dans le bâti, cette vitesse doit compenser celle du centre de la poulie, $v_x\vec X$. On trouve

$$\boxed{\rho_x=R_{12b}\rho_1\simeq0{,}0104\ \mathrm{m\,rad^{-1}}}$$

Le premier rapport est sans dimension. Le second exprime le déplacement du chariot par radian moteur. Convertir $24\ \mathrm{mm}$ en mètres donne une valeur cohérente avec l'arrondi à $0{,}01\ \mathrm{m\,rad^{-1}}$ imposé ensuite.

**I.B – Analyse des déplacements mesurés**

### Q4
> [!INDICATION]
> Partir de la fonction de transfert d'un passe-bas unitaire et revenir au temps. À la date $iT_e$, quels sont les deux derniers échantillons disponibles pour estimer la dérivée ?

#### Solution

Pour un filtre du premier ordre, $(1+\tau p)A_{xf}(p)=A_x(p)$ à conditions initiales nulles. L'équation différentielle associée est $\tau\dot a_{xf}+a_{xf}=a_x$. En prenant la différence arrière à la date courante :

$$\tau\frac{a_{xf}[i]-a_{xf}[i-1]}{T_e}+a_{xf}[i]=a_x[i].$$

On regroupe les termes d'indice $i$ à gauche, puis on isole la nouvelle sortie :

$$\boxed{a_{xf}[i]=A\,a_{xf}[i-1]+B\,a_x[i]}$$

$$
\begin{aligned}
A&=\frac{\tau}{\tau+T_e},\\
B&=\frac{T_e}{\tau+T_e}.
\end{aligned}
$$

Avec $\tau=5T_e=0{,}05\ \mathrm s$, on trouve **$A=5/6$ et $B=1/6$**.

La relation pour Z s'obtient en remplaçant $a_{xf}$ par $a_{zf}$ et $a_x$ par $a_z$.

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

Sur la courbe en trait plein, les plateaux d'accélération sont proches de $\pm2\ \mathrm{m\,s^{-2}}$, avec des pointes résiduelles d'environ **$2{,}4\ \mathrm{m\,s^{-2}}$ en module**. L'accélération filtrée dépasse donc brièvement la valeur spécifiée de $2\ \mathrm{m\,s^{-2}}$.

Vers $4{,}2\ \mathrm s$, la partie la plus pentue de $x(t)$ donne environ **$2{,}3\ \mathrm{m\,s^{-1}}$**.

Le calcul de Q9 donne un repère utile : avec $2\ \mathrm{m\,s^{-2}}$ sur cette course, la pointe théorique est de $2{,}32\ \mathrm{m\,s^{-1}}$. La vitesse mesurée reste sous la limite de $2{,}5\ \mathrm{m\,s^{-1}}$, comme le prévoit le profil sans palier à vitesse maximale.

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
> À l'instant du démarrage, comparer la contre-f.é.m. à la tension appliquée. Quel bloc de la figure 12 fournit le courant ?

#### Solution

Le rotor est initialement immobile : $K\omega_m=0$. Avant la montée significative de la f.é.m., l'échelle du courant que tend à établir la source vaut

$$\boxed{\frac{U}{r}=\frac{320}{8}=40\ \mathrm A}$$

Le bloc $1/r$ de la figure 12 donne ce courant à l'application de l'échelon. Le pic de la figure 13 est d'environ $35\ \mathrm A$, du même ordre de grandeur. Ensuite, la vitesse augmente et la f.é.m. réduit la tension aux bornes de la résistance d'induit, donc le courant.

### Q17
> [!INDICATION]
> Écrire une équation mécanique et une équation électrique avec le même courant. Éliminer ce courant avant de normaliser le dénominateur.

#### Solution

On note $I(p)$ le courant et l'on prend des conditions initiales nulles. À vide, la figure 12 donne $Jp\Omega_m=KI$. Le gain électrique $1/r$ reçoit la différence entre la tension d'alimentation et la f.é.m. : $rI=U-K\Omega_m$. La substitution de $I=Jp\Omega_m/K$ fait apparaître un premier ordre :

$$\boxed{\frac{\Omega_m}{U}=\frac{1/K}{1+(rJ/K^2)p}}$$

Son gain statique est $1/K$ : à vide en régime permanent, le couple et le courant s'annulent, et la tension équilibre exactement la f.é.m. Sa constante de temps est $\tau_m=rJ/K^2$.

### Q18
> [!INDICATION]
> Pour un premier ordre, quelle fraction de l'excursion est parcourue en une constante de temps ? Repérer l'instant de commutation de la tension, qui n'est pas nécessairement l'origine du graphique.

#### Solution

Sur le zoom de la figure 13, le plateau est proche de $355\ \mathrm{rad\,s^{-1}}$, ce qui concorde avec $320/K$. La vitesse atteint $63{,}2\,\%$ de ce plateau, soit environ $224\ \mathrm{rad\,s^{-1}}$, à $t_{63}\simeq22\ \mathrm{ms}$.

L'échelon commence à $t_0=20\ \mathrm{ms}$, soit $\tau_m=t_{63}-t_0\simeq2\ \mathrm{ms}$.

$$\boxed{J_{\rm id}=\frac{K^2\tau_m}{r}\simeq2{,}0\times10^{-4}\ \mathrm{kg\,m^2}}$$

L'inertie du tableau 2 correspond à $\tau_m=1{,}98\ \mathrm{ms}$. La valeur identifiée est en accord avec la donnée constructeur à la précision de lecture du graphe.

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

La puissance délivrée par l'arbre est $P_m=C_m\omega_m$. Dans B, le couple approché à l'aller vaut $+1{,}6\ \mathrm{N\,m}$ en accélération puis $-1{,}0\ \mathrm{N\,m}$ au freinage. La vitesse est encore proche de $220\ \mathrm{rad\,s^{-1}}$ à l'inversion de couple. La puissance passe donc d'environ $+350\ \mathrm W$ à $-220\ \mathrm W$, avant de remonter à zéro.

Au retour, **la vitesse et le couple changent tous deux de signe par rapport à l'aller**. Le produit a donc la même allure. Tracer les segments suivants, avec un saut de puissance à l'inversion du couple à $4{,}2$ et $12{,}6\ \mathrm s$.

| Phase | Intervalle approximatif (s) | Puissance (W) |
|---|---:|---|
| Accélération aller | 3 à 4,2 | 0 → +350 |
| Freinage aller | 4,2 à 5,4 | −220 → 0 |
| Accélération retour | 11,4 à 12,6 | 0 → +350 |
| Freinage retour | 12,6 à 13,8 | −220 → 0 |

À chaque arrêt, la puissance mécanique est nulle.

Quand la puissance mécanique est négative, la machine reçoit de l'énergie du bras. La partie de cette énergie convertie en électricité remonte au bus continu. Le pont d'entrée à diodes n'est pas réversible vers le réseau ; le seul condensateur $C_f$ verrait sa tension augmenter. **L'interrupteur de freinage $K_f$ commande la dissipation dans $R_f$.**

> [!PIEGE]
> Revenir vers l'origine n'est pas synonyme de régénérer. C'est l'opposition du couple et de la vitesse, non le signe de la vitesse seul, qui caractérise le freinage mécanique.

### Q22
> [!INDICATION]
> Pour la crête, relever une hauteur ; pour la moyenne, additionner des aires. Quelles aires sollicitent réellement la résistance ?

> [!INDICATION]
> Prendre la durée du cycle entier au dénominateur, arrêts compris. Sur B, repérer la base et la hauteur des deux triangles de freinage.

#### Solution

On majore la sollicitation de la résistance en lui attribuant toute la puissance mécanique récupérée au freinage. Au début du freinage, le moteur tourne encore à la pointe de vitesse. On multiplie cette vitesse par le module du **couple de freinage** lu sur B.

$$\boxed{P_{\text{frein, crête}}\simeq1{,}0\times220\ \mathrm W\simeq220\ \mathrm W}$$

Chaque freinage dure environ $1{,}2\ \mathrm s$. L'aire d'un triangle de freinage vaut environ $132\ \mathrm J$. Les **deux** freinages cumulent donc environ $260\ \mathrm J$ par aller-retour.

Pour un cycle reproduisant la fenêtre de 0 à 15 s de la figure 15,

$$\boxed{\overline P_f\simeq\frac{260}{15}\ \mathrm W\simeq18\ \mathrm W}$$

La R90W39R admet $3\ \mathrm{kW}$ en crête et $90\ \mathrm W$ en moyenne. **Elle convient au regard des deux puissances demandées.**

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

Après l'application d'un échelon d'amplitude $\Delta\omega_c$ à $t_0$, un premier ordre donne la variation

$$\Delta\omega_m(t)=K\Delta\omega_c\left(1-\exp\left[-\frac{t-t_0}{\tau}\right]\right).$$

Le quotient de l'excursion finale par l'amplitude de l'échelon donne $K$. Sur le petit essai de la figure 17, la vitesse passe de 0 à environ $300\ \mathrm{tr\,min^{-1}}$ pour une consigne de même amplitude. Le gain est donc voisin de 1.

Le seuil à $63{,}2\,\%$ de l'excursion, soit $190\ \mathrm{tr\,min^{-1}}$, est atteint vers $40\ \mathrm{ms}$. L'échelon se produit à $20\ \mathrm{ms}$, d'où $\tau\simeq20\ \mathrm{ms}$.

On retrouve ainsi le modèle adopté pour l'étude de position.

$$\boxed{H(p)=\frac{1}{1+0{,}020p}}$$

Ce premier ordre représente la **boucle de vitesse régulée**. Q18 concernait la dynamique du moteur seul.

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

$$
\begin{aligned}
\mathrm{FTBO}(p)&=K_pH(p)\frac{K_{cod}}p\\
&=\frac{K_pK_{cod}}{p(1+\tau p)}.
\end{aligned}
$$

On note cette fonction $L(p)$ dans la suite.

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

Sur la figure C, avec $K_p=1$, la coupure se lit vers $280\ \mathrm{rad\,s^{-1}}$, à une phase proche de $-170^\circ$. La marge initiale est donc de l'ordre de $10^\circ$, en dessous des $45^\circ$ demandés.

Un gain plus faible déplace la coupure vers les basses fréquences et donne une marge supérieure, au prix d'un suivi moins précis en rampe. À la limite on a $K_pK_{cod}\simeq70{,}7\ \mathrm{s^{-1}}$. L'arrondi à $70\ \mathrm{s^{-1}}$ est du côté admissible.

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

Sur D, on additionne les durées d'actions successives. Lorsque deux branches démarrent ensemble et doivent toutes deux être terminées, on retient la durée de la plus longue.

- **E2, prise.** Sortir la pince, serrer les mors, rentrer la pince, écarter les mors, ouvrir puis fermer le tablier. Ces six actions successives prennent $1{,}5+0{,}5+1+0{,}5+0{,}5+0{,}5=4{,}5\ \mathrm s$.
- **E3, retour de boîte.** Pendant le positionnement, la sortie de la tige et celle de la pince ont lieu en parallèle. La tige impose $2\ \mathrm s$. Pendant l'alignement, la tige rentre pendant que la pince serre, desserre et rentre. La pince impose $0{,}5+0{,}5+1=2\ \mathrm s$. Les deux sous-états se succèdent et totalisent **$4\ \mathrm s$**.
- **E4, délivrance.** Ouvrir la trappe, faire tourner le tapis pendant le délai de $2\ \mathrm s$ inscrit sur la transition, puis fermer la trappe. La durée est $0{,}5+2+0{,}5=3\ \mathrm s$.

### Q33
> [!INDICATION]
> Représenter les trois positions sur une droite graduée dont l'origine est la délivrance. Utiliser la ligne du tableau 7 qui relie le site courant au site suivant, pas systématiquement celle qui part de l'origine.

#### Solution

Le parcours avec stockage temporaire est $0\to 2\to1\to-2\to0$, en mètres. Il mesure $2+1+3+2=8\ \mathrm m$. Les durées sont celles du tableau 7, pas les distances divisées par la vitesse maximale : les mouvements courts comportent accélération et freinage.

Après la première prise, la garde $r_1\ne1$ impose E3. Pour les deux prises suivantes, le rang vaut 1 et on passe directement au prochain déplacement. Une fois $i=4$, les trois références ont été traitées et E1 ramène la tête à la zone de délivrance, où E4 décharge les boîtes.

| État | Position ou trajet | $i$ | Durée (s) |
|---|---|---:|---:|
| E1 | Délivrance → pos1 | 1 | 2 |
| E2 | pos1 | 1 | 4,5 |
| E3 | pos1 | 1 | 4 |
| E1 | pos1 → pos2 | 2 | 1,4 |
| E2 | pos2 | 2 | 4,5 |
| E1 | pos2 → pos3 | 3 | 2,5 |
| E2 | pos3 | 3 | 4,5 |
| E1 | pos3 → délivrance | 4 | 2 |
| E4 | Délivrance | 4 | 3 |

### Q34
> [!INDICATION]
> Établir deux bilans, « déplacement » et « reste du cycle ». La grandeur de référence pour un gain en pourcentage est la durée de la solution que l'on remplace.

#### Solution

Pour EUCLID3D, les quatre déplacements totalisent $7{,}9\ \mathrm s$. La tête prend trois boîtes, remet en place une boîte de la première rangée puis décharge les trois références à la délivrance.

$$
\begin{aligned}
T_E&=(7{,}9+3\times4{,}5+4+3)\ \mathrm s\\
&=28{,}4\ \mathrm s.
\end{aligned}
$$

Le gain absolu est $34{,}8-28{,}4=6{,}4\ \mathrm s$, soit $6{,}4/34{,}8\simeq18{,}4\,\%$ du cycle SLIM. Les allers-retours avec SLIM prennent $10{,}8\ \mathrm s$. La diminution du temps de trajet représente donc $2{,}9\ \mathrm s$ des $6{,}4\ \mathrm s$ gagnées.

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

$$\frac{\mathrm dE}{\mathrm dt}=P_{\text{prélevée}}\geq0.$$

Entre $1$ et $14\ \mathrm s$, le tracé se complète en s'aidant des positions et des segments d'énergie déjà portés sur E.

1. La première accélération fait croître l'énergie jusqu'à environ $220\ \mathrm J$ vers $2\ \mathrm s$. Le premier trajet de SLIM sur la figure 24 donne le même repère.
2. Prolonger le palier fourni jusqu'au départ de pos1 vers $11{,}5\ \mathrm s$. Ce palier couvre la fin freinée de l'approche puis la prise E2 et le retour de boîte E3.
3. Reprendre la croissance vers pos2, lorsque Z remonte. Raccorder vers $13\ \mathrm s$ au palier voisin de $680\ \mathrm J$ visible après la zone à compléter. Ce second palier se poursuit au-delà de $14\ \mathrm s$.

Tracer les verticales de changement d'allure vers **$2$, $11{,}5$ et $13\ \mathrm s$**. Pour décider si le cumul est constant, considérer tous les entraînements : un axe peut rester moteur pendant qu'un autre freine.

### Q36
> [!INDICATION]
> Lire un bilan à la fin de chaque ordonnance, même si les deux fins n'ont pas la même abscisse. Ne pas confondre le dernier niveau d'énergie avec la dernière graduation de l'axe.

#### Solution

Lorsque les cumuls partent de zéro, leur ordonnée finale donne directement l'énergie prélevée pour l'ordonnance complète. La figure 24 donne un palier final proche de $1\,930\ \mathrm J$ pour SLIM. Sur la figure E, celui d'EUCLID3D est proche de $1\,220\ \mathrm J$. En notant $W_S$ et $W_E$ ces deux énergies, on obtient

$$\boxed{W_S-W_E\simeq710\ \mathrm J}$$

$$\boxed{\frac{W_S-W_E}{W_S}\simeq37\,\%}$$

La référence du pourcentage est l'énergie du cycle SLIM complet.

## Partie III — Validation de la structure de correction de l'axe Thêta

Jusqu'ici, l'inertie de translation était étudiée à orientation fixe. Lorsque la tête pivote pendant le déplacement du chariot, son centre de masse excentré subit une accélération d'entraînement. La dernière partie demande d'en identifier le moment et le signe dans la boucle de rotation.

**III.A – Analyse du mouvement de l'axe Thêta**

### Q37
> [!INDICATION]
> Relier l'amplitude de rotation à la disposition des magasins. Pour vérifier la cinématique, mettre les spécifications et les graphes dans la même unité.

#### Solution

Les magasins bordent les deux côtés opposés du couloir. Présenter la même pince à l'autre magasin demande une variation d'orientation de **$180^\circ$, soit $\pi\ \mathrm{rad}$**. Sur le relevé de $\theta(t)$, il faut donc comparer les orientations finale et initiale, et non prendre l'ordonnée maximale sans tenir compte de l'origine.

La courbe de position donne une variation d'environ $3{,}15\ \mathrm{rad}$, en accord avec le demi-tour. Les limites converties valent

$$
\begin{aligned}
\omega_{\max}&=100\,\frac{\pi}{180}\ \mathrm{rad\,s^{-1}}
 \simeq1{,}745\ \mathrm{rad\,s^{-1}},\\
\alpha_{\max}&=400\,\frac{\pi}{180}\ \mathrm{rad\,s^{-2}}
 \simeq6{,}98\ \mathrm{rad\,s^{-2}}.
\end{aligned}
$$

Le palier de vitesse est voisin de $1{,}75\ \mathrm{rad\,s^{-1}}$. Le pic atteint environ $1{,}78\ \mathrm{rad\,s^{-1}}$, soit $102^\circ\,\mathrm{s^{-1}}$, légèrement au-dessus de la limite.

Pour l'accélération, on estime une pente sur la courbe de vitesse angulaire. Entre $9{,}69$ et $9{,}79\ \mathrm s$, on lit environ $0{,}49$ puis $1{,}38\ \mathrm{rad\,s^{-1}}$. La pente moyenne vaut déjà $8{,}9\ \mathrm{rad\,s^{-2}}$, soit environ $510^\circ\,\mathrm{s^{-2}}$.

Au moins une pente instantanée atteint cette valeur ou la dépasse. L'essai dépasse donc la limite d'accélération. Le signal $a_x$ de la même figure donne l'accélération linéaire du chariot.

**III.B – Modèle causal couplé des axes X et Thêta**

### Q38
> [!INDICATION]
> Isoler la charge tournante en aval du réducteur. Choisir un point et une projection qui éliminent les actions inconnues du pivot.

> [!INDICATION]
> Le point du pivot se déplace dans le référentiel galiléen : dans le moment dynamique, ne conserver que le terme de rotation autour de ce point ferait disparaître le couplage recherché.

#### Solution

On isole **la tête 30**. On applique **le théorème du moment dynamique en $F$, dans 0 galiléen, projeté sur $\vec Z$**. Le pivot parfait ne transmet pas de couple autour de son axe et la force de pesanteur, verticale, n'a pas de moment projeté sur cet axe. Reste le couple de sortie du réducteur. La conservation de puissance s'écrit $C_{\rm sortie}\dot\theta=C_{m\theta}\omega_{31}$, donc $C_{\rm sortie}=C_{m\theta}/\rho_3$.

Pour calculer le moment dynamique, on peut partir de celui au centre de masse et y ajouter $\overrightarrow{FG_{30}}\times m_{30}\vec a_{G_{30}}$. La contribution de rotation donne $(I_{30}+m_{30}R_{30}^2)\ddot\theta$ après projection. Seule la composante horizontale de l'accélération du pivot contribue au moment d'entraînement projeté.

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

Sur F, obtenir $\dot\omega_{11}$ en dérivant le signal $\omega_{11}$ ou en prélevant directement la sortie du bloc $1/J_{1eq}$. Appliquer un bloc cosinus au signal $\theta$. Multiplier les deux signaux obtenus et appliquer le gain $\rho_x m_{30}R_{30}$.

La sortie est un couple côté tête. Elle rejoint l'entrée positive « Pert », après le bloc $1/\rho_3$ et avant le bloc $1/J_3$.

> [!PIEGE]
> Recopier le signe « moins » du couple nécessaire dans une équation donnant l'accélération à couple imposé inverse la perturbation.

**III.C – Synthèse**

### Q40
> [!INDICATION]
> Dans le terme perturbateur, quelle distance représente un bras de levier ? Pour juger la conformité, distinguer écart de suivi pendant le mouvement et excursion au-delà de la cible.

#### Solution

À $x(t)$ et $\theta(t)$ donnés, le moment d'entraînement côté tête a pour module $m_{30}R_{30}|\ddot x\cos\theta|$. Éloigner le centre de masse du pivot augmente donc le **moment à compenser** et change aussi l'inertie $J_3$. À l'inverse, si le centre de masse est sur la verticale du pivot, le terme perturbateur est nul.

Dans le zoom de la figure 26, la cible est voisine de $180{,}5^\circ$. Pour $R_{30}=20\ \mathrm{cm}$, la réponse monte jusque vers $182{,}8^\circ$, soit environ **$2{,}3^\circ$ de dépassement**. Elle excède donc la limite de $1^\circ$. Pour $R_{30}=15\ \mathrm{cm}$, la réponse reste quasi confondue avec la consigne et satisfait ce seuil à la précision de lecture du zoom.

**Choix de conception :** placer le pivot près du barycentre de la tête en service, en rapprochant les éléments lourds de l'axe et en centrant le stockage temporaire. Il faut examiner plusieurs chargements : centrer la tête vide ne centre pas nécessairement la tête chargée. Déplacer des composants existants est préférable, si possible, à l'ajout d'un contrepoids qui augmenterait l'inertie à accélérer.

## Bilan

Trois méthodes se réutilisent directement sur d'autres systèmes :

- **Choisir la bonne frontière.** Pour un arbre moteur, ramener les énergies cinétiques à sa vitesse ; pour une résistance de freinage, intégrer les seules phases qui lui cèdent de l'énergie ; pour une ordonnance, additionner trajets **et** opérations de manipulation.
- **Choisir la bonne unité de comparaison.** Points, radians moteur et mètres décrivent le même déplacement via deux gains différents. Pour une marge de phase d'au moins $45^\circ$, il faut $K_1\leq70{,}7\ \mathrm{s^{-1}}$. La précision en rampe impose $K_1>50\ \mathrm{s^{-1}}$. Ces deux bornes justifient le réglage.
- **Comparer les bilans sur un cycle complet.** Le graphe d'états donne un gain de $6{,}4\ \mathrm s$ avec EUCLID3D et les cumuls d'énergie une économie d'environ $710\ \mathrm J$. La réduction du déport du centre de masse limite le dépassement angulaire dû à la translation.
