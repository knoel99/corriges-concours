# Centrale-Supélec TSI — Physique-chimie 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eff70b4a1520e4b1f37c874ca48a2f20c443387c#diff-0b125705287683cd659ad4a1aa2278d65c754cff3e7f39644e8a60b8921afc42) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Elle comporte 56 questions réparties en deux parties indépendantes. La première étudie le blanchiment dentaire, la stérilisation et la transmission wifi de ses données, puis la dynamique d’une fraise. La seconde porte sur le modèle électrique du cœur, le travail fourni au sang et la mesure d’une viscosité par un dispositif de Couette.

## Partie I — Cabinet dentaire

### I.A — Produit de blanchiment pour les dents

### Q1
#### Solution

En milieu aqueux acide, les demi-équations écrites dans le sens de la réduction sont :

$$\mathrm{H_2O_2(aq)}+2\,\mathrm{H^+(aq)}+2\,e^-\rightleftharpoons 2\,\mathrm{H_2O(l)}$$

$$\mathrm{O_2(g)}+2\,\mathrm{H^+(aq)}+2\,e^-\rightleftharpoons\mathrm{H_2O_2(aq)}$$

Le peroxyde d’hydrogène est **l’oxydant du premier couple et le réducteur du second**.

### Q2
#### Solution

Le potentiel standard du premier couple est supérieur à celui du second : l’écart est de $1{,}09\,\mathrm V$. La réduction du peroxyde en eau est donc favorisée lorsqu’elle est couplée à l’oxydation du peroxyde en dioxygène. En retranchant la seconde demi-équation de la première, on obtient la **dismutation** :

$$\boxed{2\,\mathrm{H_2O_2(aq)}\longrightarrow 2\,\mathrm{H_2O(l)}+\mathrm{O_2(g)}}$$

### Q3
#### Solution

L’agent blanchissant est **le peroxyde d’hydrogène $\mathrm{H_2O_2}$**. Les espèces oxygénées réactives qu’il peut former oxydent les pigments. La dismutation de Q2 libère du **dioxygène $\mathrm{O_2}$**. Elle décrit la décomposition du peroxyde, qui est distincte de l’oxydation des pigments.

### Q4
#### Solution

Le peroxyde d’hydrogène cède un proton à l’eau :

$$\mathrm{H_2O_2(aq)}+\mathrm{H_2O(l)}\rightleftharpoons \mathrm{HO_2^-(aq)}+\mathrm{H_3O^+(aq)}$$

La constante est la constante d’acidité du couple, $K_a=10^{-pK_a}$, soit **$K_a\simeq 2{,}5\times10^{-12}$** à $298\,\mathrm K$.

### Q5
#### Solution

Si cette réaction est seule prise en compte, elle forme les deux ions à la même concentration $x$. Avec $c^\circ=1\,\mathrm{mol\,L^{-1}}$ :

$$K_a=\frac{x^2}{c^\circ(C-x)}.$$

L’approximation $x\ll C$ donne $x\simeq\sqrt{K_a c^\circ C}$, soit $5{,}0\times10^{-8}\,\mathrm{mol\,L^{-1}}$, bien inférieur à $C$. Le calcul donne formellement

$$\boxed{\mathrm{pH}\simeq 7{,}30}.$$

Ce pH basique pour un acide ajouté à l’eau pure est incohérent : **l’autoprotolyse de l’eau n’est pas négligeable**.

### Q6
#### Solution

Il faut coupler la dissociation acide de Q4 à **l’autoprotolyse** :

$$2\,\mathrm{H_2O(l)}\rightleftharpoons \mathrm{H_3O^+(aq)}+\mathrm{OH^-(aq)}.$$

En notant $h=[\mathrm{H_3O^+}]$, l’électroneutralité impose $h=[\mathrm{OH^-}]+[\mathrm{HO_2^-}]$. Le peroxyde étant très peu dissocié, $[\mathrm{H_2O_2}]\simeq C$. Les deux lois d’équilibre donnent alors

$$h^2\simeq K_e(c^\circ)^2+K_a c^\circ C.$$

On trouve $h\simeq1{,}12\times10^{-7}\,\mathrm{mol\,L^{-1}}$, soit **$\mathrm{pH}\simeq6{,}95$**, conformément à la mesure.

### I.B — Utilisation d’un autoclave

### Q7
#### Solution

À pression en ordonnée et température en abscisse, l’allure du diagramme de l’eau est la suivante, hors échelle :

```text
P
↑      ╲        liquide             ● C
│       ╲                       _.-´
│ solide ╲                 _.-´
│         ╲           _.-´
│          ●_____..-´
│       .-´ Tr             vapeur
│    .-´
└────────────────────────────────────→ T
```

Au **point triple** Tr se rejoignent la courbe de sublimation (solide-vapeur), la courbe de fusion (solide-liquide, de pente négative pour la glace ordinaire) et la courbe de vaporisation (liquide-vapeur, de pente positive). Cette dernière s’achève au **point critique** C.

### Q8
#### Solution

Une **vapeur saturante** est une vapeur en équilibre avec la phase condensée du même corps, ici l’eau liquide. À température $T$ fixée, sa **pression partielle** est la pression de vapeur saturante $P_{\mathrm{sat}}(T)$.

### Q9
#### Solution

Avant la première ouverture, la quantité d’air est constante. Pour l’air parfait, à volume gazeux supposé constant :

$$P_1=P_0\frac{T_1}{T_0}.$$

Avec $T_1=358\,\mathrm K$, on obtient **$P_1\simeq1{,}22\,\mathrm{bar}$**. La pression totale à l’ouverture est $P_0+\Delta P$, soit $1{,}69\,\mathrm{bar}$. Par addition des pressions partielles :

$$\boxed{P_{\mathrm{vapeur}}=P_0+\Delta P-P_1\simeq0{,}47\,\mathrm{bar}}.$$

### Q10
#### Solution

Après la purge, la vapeur saturante exerce à elle seule la pression totale réglée par la soupape. En inversant la loi de Duperray, la température exprimée en degrés Celsius vaut

$$t=100\left(\frac{P_0+\Delta P}{P_0}\right)^{1/4}.$$

On obtient **$t\simeq114\,^\circ\mathrm C$**, dans le domaine de validité indiqué.

### Q11
#### Solution

Une pression de réglage supérieure augmenterait la température d’ébullition, mais aussi la force de pression $\Delta P\,S$ sur un couvercle de surface $S$. **Le réglage permet d’atteindre la température utile à la cuisson tout en conservant une marge de sécurité pour la cuve et sa fermeture.**

### Q12
#### Solution

Il faut **évacuer l’air, y compris les poches d’air dans la charge**, et permettre à la vapeur d’eau saturée d’atteindre toutes les surfaces pendant la durée requise. Sa condensation sur les instruments plus froids leur cède de la chaleur. En présence d’air, la pression totale ne garantit pas la pression partielle de vapeur recherchée.

### Q13
#### Solution

La loi de Duperray donne $P_{\mathrm{sat}}=P_0(134/100)^4$, soit **$3{,}22\,\mathrm{bar}$ en pression absolue**. La surpression correspondante est d’environ **$2{,}22\,\mathrm{bar}$**, contre $0{,}69\,\mathrm{bar}$ pour l’auto-cuiseur : l’autoclave doit résister à une différence de pression nettement supérieure.

### Q14
#### Solution

Le motif de la feuille vire du gris au noir lorsque la vapeur d’eau saturée pénètre le pack et atteint la feuille dans les conditions du test. **Le test b est réussi**, car tout le motif est noir, y compris le carré central. **Le test c a échoué**, car la périphérie a noirci et le centre est resté gris. **L’image a** montre le motif gris avant exposition et sert de témoin pour apprécier le virage.

### Q15
#### Solution

La longueur d’onde est $\lambda=c/f$. À $2{,}45\,\mathrm{GHz}$, on obtient **$\lambda\simeq0{,}122\,\mathrm m$**, soit environ $12\,\mathrm{cm}$. Il s’agit des **micro-ondes**, dans le domaine des ondes radio.

### Q16
#### Solution

Dans le vide sans charges ni courants :

$$\begin{aligned}
\nabla\cdot\vec E&=0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\frac{\partial\vec B}{\partial t},\\
\nabla\times\vec B&=\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}.
\end{aligned}$$

Le rotationnel de Maxwell-Faraday vaut $-\partial_t(\nabla\times\vec B)$. D’après l’identité du double rotationnel et la nullité de $\nabla\cdot\vec E$, il vaut aussi $-\Delta\vec E$. On en déduit, avec $\mu_0\varepsilon_0=1/c^2$ :

$$\boxed{\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}=\vec 0}.$$

### Q17
#### Solution

Le champ est uniforme dans chaque plan $z=\mathrm{constante}$ et dirigé selon $\vec u_x$. Pour une onde monochromatique progressant vers les $z$ croissants :

$$\boxed{\vec E(z,t)=E_m\cos(\omega t-kz+\varphi_0)\,\vec u_x}.$$

$E_m$ est l’amplitude, $\varphi_0$ la phase à l’origine, $\omega=2\pi f$ la pulsation et $k=\omega/c$ le nombre d’onde. Une phase constante se déplace bien à la vitesse $+c$.

### Q18
#### Solution

Maxwell-Faraday donne pour cette onde $\vec B=\vec u_z\times\vec E/c$. En notant $\Phi=\omega t-kz+\varphi_0$ :

$$\boxed{\vec B(z,t)=\frac{E_m}{c}\cos\Phi\,\vec u_y}.$$

### Q19
#### Solution

Le vecteur de Poynting est $\vec\Pi=(\vec E\times\vec B)/\mu_0$. Ainsi,

$$\boxed{\vec\Pi(z,t)=\varepsilon_0 c E_m^2\cos^2\Phi\,\vec u_z}.$$

Il est dirigé dans le sens de propagation.

### Q20
#### Solution

À position fixée, la moyenne de $\cos^2\Phi$ sur une période vaut $1/2$. D’où

$$\boxed{\langle\vec\Pi\rangle=\frac{\varepsilon_0 c E_m^2}{2}\,\vec u_z}.$$

### Q21
#### Solution

La puissance moyenne se répartit uniformément sur la sphère de rayon $d$ ; l’intensité moyenne y est $I=P/(4\pi d^2)$. En l’identifiant à la norme du résultat de Q20 :

$$E_m=\sqrt{\frac{P}{2\pi d^2\varepsilon_0 c}}.$$

Pour $P=0{,}100\,\mathrm W$ et $d=5\,\mathrm m$, **$E_m\simeq0{,}49\,\mathrm{V\,m^{-1}}$**.

### Q22
#### Solution

**Oui.** L’amplitude estimée est environ $125$ fois plus petite que $61\,\mathrm{V\,m^{-1}}$. Le seuil donné pour cette bande de fréquences est respecté dans le modèle de l’énoncé.

### I.C — Instrumentation rotative

### Q23
#### Solution

La puissance d’un couple axial est le produit de son moment algébrique par la vitesse angulaire :

$$\boxed{\mathcal P_1=-\alpha\omega^2}.$$

Un frottement dissipatif a une puissance strictement négative pour $\omega\ne0$ : **$\alpha>0$**.

### Q24
#### Solution

Le théorème du moment cinétique projeté sur l’axe fixe donne

$$J\frac{\mathrm d\omega}{\mathrm dt}=\Gamma_0-\alpha\omega.$$

La solution particulière constante est $\Gamma_0/\alpha$ ; la solution homogène est proportionnelle à $e^{-\alpha t/J}$. La condition $\omega(0)=0$ impose

$$\boxed{\omega(t)=\frac{\Gamma_0}{\alpha}\left(1-e^{-\alpha t/J}\right)}.$$

### Q25
#### Solution

Le terme exponentiel tend vers zéro. La vitesse angulaire limite, à laquelle les deux couples se compensent, est

$$\boxed{\omega_l=\frac{\Gamma_0}{\alpha}}.$$

### Q26
#### Solution

En remplaçant $\omega$ par $\omega_l(1+\varepsilon)$ dans le bilan des couples, on obtient

$$J\omega_l\dot\varepsilon=\Gamma_0(1+\gamma\cos\Omega t)-\alpha\omega_l(1+\varepsilon).$$

Comme $\alpha\omega_l=\Gamma_0$, les termes constants s’annulent. Il reste

$$\boxed{\dot\varepsilon+\frac{\alpha}{J}\varepsilon=\frac{\alpha\gamma}{J}\cos\Omega t}.$$

### Q27
#### Solution

Pour $t\gg\tau$, avec $\tau=J/\alpha$, le terme homogène en $e^{-t/\tau}$ est négligeable. Cherchons la réponse forcée sous la forme $\varepsilon(t)=\operatorname{Re}(\underline{\varepsilon}e^{i\Omega t})$. En remplaçant la dérivation par $i\Omega$ dans l’équation de Q26, on obtient

$$\underline{\varepsilon}=\frac{\gamma}{1+i\Omega J/\alpha}.$$

Pour une intensité $\gamma\geq0$, le module et l’opposé de l’argument donnent, dans $\varepsilon(t)=a\cos(\Omega t-\phi)$ :

$$\boxed{a=\frac{\gamma}{\sqrt{1+(\Omega J/\alpha)^2}}}$$

$$\boxed{\phi=\arctan(\Omega J/\alpha)}.$$

Pour $\gamma<0$, on remplace $\gamma$ par $|\gamma|$ dans l’amplitude et on ajoute $\pi$ à la phase $\phi$.

### Q28
#### Solution

Un anneau massif de grand rayon ajoute un moment d’inertie de l’ordre de $MR^2$. **Augmenter $J$ atténue l’ondulation de vitesse** à pulsation non nulle, sans changer $\omega_l$. Le poids et l’encombrement d’un tel volant sont incompatibles avec la maniabilité d’un instrument utilisé en bouche. On peut **réguler l’entraînement** ou réduire les irrégularités du couple, donc $\gamma$. À amplitude de couple donnée, des fluctuations plus rapides sont également mieux filtrées.

### Q29
#### Solution

Pour un rayon de fraise $R$, la vitesse périphérique vaut $v_l=2\pi R n$, où $n$ est la fréquence en tours par seconde. Avec $n=400\,000/60\,\mathrm{s^{-1}}$ :

$$\boxed{v_l\simeq42\,\frac{R}{1\,\mathrm{mm}}\ \mathrm{m\,s^{-1}}}.$$

Un rayon d’ordre millimétrique correspond ainsi à **plusieurs dizaines de mètres par seconde** : la vitesse de coupe est élevée malgré la petite taille de l’outil. Aucune cote de rayon n’est fournie dans le texte pour préciser cette estimation.

### Q30
#### Solution

Le contact crée un **couple résistant de coupe et de frottement**. À l’ancienne vitesse, le couple moteur ne compense plus les couples résistants : la fraise ralentit. Le nouvel équilibre s’établit à une vitesse inférieure. La valeur précise de la diminution dépend de la charge.

### Q31
#### Solution

La **fibre optique** amène la lumière au voisinage immédiat de la fraise et éclaire la zone de travail. Les **jets d’eau** refroidissent l’outil et la dent, limitent l’échauffement de la pulpe et évacuent les débris de coupe.

## Partie II — Fonctionnement du cœur

### II.A — Activité électrique du cœur

**II.A.1) Charges ponctuelles et dipôle électrique**

### Q32
#### Solution

Pour $r>0$, avec $\vec u_r$ dirigé de $O$ vers $M$, la loi de Coulomb donne

$$\boxed{\vec E(M)=\frac{q}{4\pi\varepsilon_0 r^2}\vec u_r}.$$

L’intégration de $E_r=-\mathrm dV/\mathrm dr$ avec $V(\infty)=0$ donne

$$\boxed{V(M)=\frac{q}{4\pi\varepsilon_0 r}}.$$

### Q33
#### Solution

Une **ligne de champ** est une courbe tangente en chacun de ses points au champ et orientée dans son sens. Une **équipotentielle** est une surface sur laquelle $V$ est constant. Ici les lignes sont les demi-droites issues de $O$, dirigées vers l’extérieur, et les équipotentielles les sphères centrées en $O$. En coupe, ces sphères donnent des cercles :

```text
           ↑
        .--|--.
       /   |   \
  ←---(---(O)---)---→
       \   |   /
        '--|--'
           ↓
```

### Q34
#### Solution

Les potentiels des deux charges en $O$ sont opposés, donc **$V(O)=0$**.

Le champ de $+q$ en $O$ s’éloigne de $B$. Celui de $-q$ se dirige vers $A$. Les deux sont dirigés vers les $x$ décroissants. Par superposition,

$$\boxed{\vec E(O)=-\frac{2q}{4\pi\varepsilon_0a^2}\vec u_x}.$$

### Q35
#### Solution

À grande distance, $\vec E=-\nabla V$ avec $V=p\cos\theta/(4\pi\varepsilon_0r^2)$. La dérivation radiale donne

$$\boxed{E_r=\frac{2p\cos\theta}{4\pi\varepsilon_0 r^3}}.$$

La composante polaire est $E_\theta=-(1/r)\partial V/\partial\theta$, soit

$$\boxed{E_\theta=\frac{p\sin\theta}{4\pi\varepsilon_0 r^3}}.$$

La composante azimutale est nulle par indépendance de $V$ en $\varphi$.

### Q36
#### Solution

La tangente de l’angle entre $\vec u_r$ et $\vec E$ est $E_\theta/E_r$ si $E_r\ne0$. Ainsi,

$$\boxed{\tan\alpha=\tfrac12\tan\theta}.$$

Le quadrant est fixé par les signes des composantes ; pour $\theta=\pi/2$, le champ est perpendiculaire à $OM$ et $\alpha=\pi/2$.

### Q37
#### Solution

Pour $\theta=0$, le champ est radial, dans le sens de $\vec p$ :

$$\boxed{\vec E_{\mathrm{axial}}=\frac{2p}{4\pi\varepsilon_0 r^3}\vec u_x}.$$

Pour $\theta=\pi/2$, le champ est selon $\vec u_\theta$, qui vaut alors $-\vec u_x$ :

$$\boxed{\vec E_{\text{équatorial}}=-\frac{p}{4\pi\varepsilon_0 r^3}\vec u_x}.$$

```text
          E ← ● M équatorial
              │
 A (−q) ───── O ───── B (+q) ───── ● M axial → E     x →
```

**II.A.2) Dérivations périphériques**

### Q38
#### Solution

Il y a **trois dérivations unipolaires**. On choisit l’une des électrodes $R$, $L$ ou $F$. L’autre borne est la référence $W$.

Il y a **trois dérivations bipolaires**, associées aux paires $RL$, $RF$ et $LF$. Permuter les bornes ne fait que changer le signe du signal.

### Q39
#### Solution

Les dérivations donnent des **projections suivant des directions différentes** dans le plan frontal. Les comparer aide à déterminer l’orientation de l’activité électrique et à repérer une anomalie selon les directions où elle se manifeste. Ces tracés complémentaires ne constituent pas six mesures indépendantes du dipôle.

### Q40
#### Solution

À chaque instant, l’expression vectorielle du potentiel donne, sans variable angulaire :

$$\begin{aligned}
V_R&=\frac{\vec p\cdot\overrightarrow{OR}}{4\pi\varepsilon_0 r_R^3},\\
V_L&=\frac{\vec p\cdot\overrightarrow{OL}}{4\pi\varepsilon_0 r_L^3},\\
V_F&=\frac{\vec p\cdot\overrightarrow{OF}}{4\pi\varepsilon_0 r_F^3}.
\end{aligned}$$

### Q41
#### Solution

$O$ est fixe et le centre de gravité du triangle équilatéral est aussi son centre circonscrit. Les trois distances sont donc **constantes et égales**, de valeur commune $r_0$. De plus, la propriété du centre de gravité donne

$$\boxed{\overrightarrow{OR}+\overrightarrow{OL}+\overrightarrow{OF}=\vec 0}.$$

### Q42
#### Solution

En sommant les expressions de Q40 de même dénominateur, le numérateur est le produit scalaire de $\vec p$ par le vecteur nul de Q41. Par conséquent, $V_R+V_L+V_F=0$. On peut prendre comme référence

$$\boxed{V_W=\frac{V_R+V_L+V_F}{3}=0}.$$

On relie les trois électrodes à un **même nœud par trois résistances identiques**. L’appareil de mesure ayant une très grande impédance d’entrée, il ne prélève pratiquement pas de courant. La loi des nœuds donne alors pour $V_W$ la moyenne des trois potentiels.

### II.B — Écoulement sanguin et cœur

**II.B.1) Débit, travail cardiaque et viscosité du sang**

### Q43
#### Solution

Le débit est le produit de la fréquence par le volume éjecté à chaque battement. Ainsi $V=D_v/f$, soit **$V\simeq0{,}077\,\mathrm L$ ou $77\,\mathrm{mL}$ par battement**.

### Q44
#### Solution

Éjecter le volume $V$ à la pression $P_1$ demande le travail $P_1V$. À l’admission, le travail de pression reçu par le sang est $P_2V$. En négligeant les variations d’énergie cinétique et de pesanteur du sang entre l’entrée et la sortie, on déduit du bilan d’énergie mécanique le travail utile par battement.

$$W_{\mathrm u}=(P_1-P_2)V.$$

Avec $P_1-P_2=10{,}4\,\mathrm{kPa}$ et $V\simeq7{,}7\times10^{-5}\,\mathrm{m^3}$, **$W_{\mathrm u}\simeq0{,}80\,\mathrm J$ par battement**.

### Q45
#### Solution

Sur une journée au régime indiqué, le nombre de battements est $N=70\times60\times24$, soit $100\,800$. Le travail utile journalier $NW_{\mathrm u}$ vaut environ $8{,}1\times10^4\,\mathrm J$. Pour le rendement $\rho=0{,}60$, l’énergie totale à fournir au cœur est

$$W_{\mathrm{total}}=\frac{NW_{\mathrm u}}{\rho}.$$

On obtient **environ $1{,}35\times10^5\,\mathrm J$ par jour**, soit une puissance moyenne modeste, voisine de **$1{,}6\,\mathrm W$**, mais fournie en continu.

### Q46
#### Solution

Le pascal est le newton par mètre carré. L’unité $\mathrm{Pa\,s}$ est donc le **$\mathrm{kg\,m^{-1}\,s^{-1}}$**, d’où

$$\boxed{[\eta]=\mathsf{M\,L^{-1}\,T^{-1}}}.$$

### Q47
#### Solution

Après une légère remontée aux taux de cisaillement les plus faibles, la viscosité apparente diminue sur l’essentiel de la courbe. Le sang est **rhéofluidifiant** dans cette plage. À température fixée, pour un fluide newtonien, la contrainte de cisaillement est proportionnelle au taux de cisaillement, avec une viscosité constante comme coefficient. Aux forts cisaillements, le plateau autour de $4\times10^{-3}\,\mathrm{Pa\,s}$ justifie donc **l’approximation newtonienne dans l’aorte**. Dans la zone des capillaires, la viscosité varie sensiblement.

**II.B.2) Viscosimètre de Couette**

### Q48
#### Solution

La stationnarité supprime la dépendance temporelle ; l’invariance par rotation autour de $Oz$ et, hors des bords, par translation selon $Oz$, supprime les dépendances en $\theta$ et en $z$ des **composantes cylindriques**. Comme $v_z=0$ par hypothèse :

$$\boxed{\vec v(M)=v_r(r)\vec u_r+v_\theta(r)\vec u_\theta}.$$

### Q49
#### Solution

L’incompressibilité se réduit à $\mathrm d(rv_r)/\mathrm dr=0$. Ainsi $rv_r$ est constant dans l’entrefer. L’imperméabilité de la paroi intérieure impose $v_r(R_1)=0$ ; la constante est donc nulle :

$$\boxed{v_r(r)=0}.$$

### Q50
#### Solution

La condition d’adhérence impose au fluide la vitesse de chaque paroi. En notant $v$ la composante tangentielle orientée dans le sens choisi pour les rotations :

$$\boxed{v(R_1)=R_1\omega_1}$$

$$\boxed{v(R_2)=R_2\omega_2}.$$

### Q51
#### Solution

Le profil $v(r)=Ar+B/r$ impose $A+B/R_i^2=\omega_i$ pour chacun des deux rayons. La résolution du système donne

$$\boxed{A=\frac{\omega_2 R_2^2-\omega_1 R_1^2}{R_2^2-R_1^2}}$$

$$\boxed{B=\frac{R_1^2R_2^2(\omega_1-\omega_2)}{R_2^2-R_1^2}}.$$

### Q52
#### Solution

Le cylindre intérieur est désormais fixe, donc $v(R_1)=0$ et $B=-AR_1^2$. La dérivée du profil est $v'(r)=A-B/r^2$, d’où $v'(R_1)=2A$. Dans l’analogie plane à la paroi fixe, la contrainte tangentielle exercée par le fluide sur cette paroi est $\eta v'(R_1)$. Ainsi,

$$\boxed{\mathrm d\vec F=2\eta A\,\mathrm dS\,\vec u_\theta}.$$

### Q53
#### Solution

La force est tangentielle et son bras de levier par rapport à $Oz$ est $R_1$. Son moment algébrique élémentaire est

$$\boxed{\mathrm d\Gamma=R_1\,\mathrm dF_\theta=2\eta A R_1\,\mathrm dS}.$$

### Q54
#### Solution

Le moment élémentaire a le même signe sur toute la surface latérale, d’aire $2\pi R_1L$. Son intégration donne $\Gamma=4\pi\eta A L R_1^2$. En substituant l’expression de $A$ pour $\omega_1=0$ :

$$\boxed{\Gamma=4\pi\eta L\,\frac{\omega_2R_1^2R_2^2}{R_2^2-R_1^2}}.$$

### Q55
#### Solution

Pour maintenir le cylindre immobile, le moment résultant doit être nul. Il faut appliquer le **moment de maintien opposé au moment visqueux** :

$$\boxed{\Gamma_{\mathrm{app}}=-4\pi\eta L\,\frac{\omega_2R_1^2R_2^2}{R_2^2-R_1^2}}.$$

### Q56
#### Solution

On impose une vitesse extérieure non nulle connue et on mesure le couple nécessaire pour bloquer le cylindre intérieur, par exemple avec un capteur de couple. Les rayons et la longueur immergée étant connus :

$$\boxed{\eta=\frac{|\Gamma_{\mathrm{app}}|(R_2^2-R_1^2)}{4\pi L|\omega_2| R_1^2R_2^2}}.$$

## Bilan

Le même soin dans le choix de la grandeur physique est décisif dans les deux parties : pression **partielle** pour la saturation, amplitude **crête** pour le champ wifi, différence de pression pour le travail cardiaque. Deux mesures sont construites à partir d’un équilibre : le nœud de Wilson réalise une moyenne de potentiels, et le couple de maintien du viscosimètre mesure le moment transmis par le fluide.
