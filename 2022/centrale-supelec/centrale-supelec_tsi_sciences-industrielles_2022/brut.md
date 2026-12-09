# Centrale-Supélec TSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 36 questions portent sur le vélo d’appartement Pro-Form TDF : acquisition d’un parcours virtuel, calcul de la résistance à l’avancement, réalisation de cette résistance par frein magnétique, asservissement de la position des aimants et dimensionnement du dispositif d’inclinaison.

Certaines figures de l’extraction ne contiennent que les axes et les légendes. Les résultats numériques qui peuvent être retrouvés indépendamment des tracés sont distingués des lectures impossibles.

## Partie I — Récupération du parcours virtuel sur Internet

### I.A — Paramétrage et communication avec Internet

### Q1
#### Solution

Il s’agit d’un **réseau local domestique (LAN)**, dont le segment radio est un **WLAN Wi-Fi en mode infrastructure**. La topologie est **en étoile autour de la box**, qui joue le rôle de point d’accès pour le vélo et de passerelle vers Internet.

### Q2
#### Solution

L’adresse **physique**, ou adresse MAC, identifie l’interface sur la liaison locale ; elle est usuellement codée sur 48 bits. L’adresse **logique** IPv4, sur 32 bits, situe l’interface dans un réseau IP et sert au routage. Elle peut notamment être attribuée par DHCP.

Le masque `255.255.255.0` est un `/24`. Si les trois premiers octets de l’adresse locale de la box sont `a.b.c`, les possibilités sont :

$$\boxed{\texttt{a.b.c.}n,\qquad 1\le n\le254,\quad n\text{ non déjà attribué ni réservé}}$$

`a.b.c.0` est l’adresse du réseau, `a.b.c.255` celle de diffusion. L’adresse de la box elle-même doit être exclue. Le préfixe numérique et les adresses déjà prises ne sont pas lisibles sur la figure 3 fournie.

### I.B — Vérification de la qualité de connexion Wi-Fi du vélo Pro-Form TDF

### Q3
#### Solution

Tracer une horizontale coupant les deux flancs du lobe reçu à un même niveau, puis les verticales donnant leurs abscisses $f_L$ et $f_H$. Le milieu donne $f_c\simeq(f_L+f_H)/2$. Le canal $n$ est celui dont le centre est le plus proche de cette estimation, parmi les centres :

$$\boxed{f_n=2412+5(n-1)\ \mathrm{MHz},\qquad 1\le n\le13}$$

La trace manque sur la figure A : **le canal effectif n’est pas identifiable** à partir des graduations seules.

### Q4
#### Solution

Lire les deux fréquences de bord au niveau de référence retenu pour la bande : pour la bande à mi-puissance, tracer l’horizontale située **3 dB sous le niveau de référence du lobe**. Si l’on contrôle la largeur utilisable au-dessus de $-70$ dBm, faire également la lecture à ce seuil, qui n’est pas une définition de la mi-puissance.

$$\boxed{B=f_H-f_L}$$

Le cahier des charges demande **au moins 8 MHz** et la largeur de canal maximale indiquée est **22 MHz**. La largeur mesurée et sa conformité ne sont pas déductibles sans la courbe A.

### Q5
#### Solution

Le niveau représentatif du plateau spectral donne une estimation de la puissance moyenne dans la bande. Pour des lectures équidistantes $L_i$ en dBm, l’estimation par moyenne des puissances linéaires, exprimée ensuite en dBm, est :

$$L_{\mathrm{moy}}=10\log_{10}\left(\frac{1}{N}\sum_{i=1}^N10^{L_i/10}\right).$$

| Contrôle | Condition de conformité | Résultat sur l’extrait |
|---|---|---|
| Fréquence centrale | Centre de l’un des canaux 1 à 13 | Non lisible |
| Bande passante | Au moins 8 MHz ; largeur de canal au plus 22 MHz | Non mesurable |
| Puissance reçue | Niveau moyen supérieur à $-70$ dBm | Non mesurable |

**La qualité de la liaison ne peut pas être certifiée sur cet extrait.** La distance et les obstacles entre le vélo et la box peuvent atténuer le signal ; le partage du canal avec d’autres appareils peut réduire le débit disponible pour la vidéo.

### I.C — Récupération des données d’altitude à partir de Google Maps

### Q6
#### Solution

La pente en pourcentage est le dénivelé signé divisé par la distance **horizontale**, multiplié par 100. Si `distance` désigne la longueur le long du tronçon, assimilé à un segment rectiligne, sa projection horizontale se calcule par Pythagore. Les longueurs sont dans la même unité, avec `distance > abs(dh)`.

```python
from math import sqrt

def calculerPentes(distance:float, altitude:[float]) -> [float]:
    pentes = []
    for i in range(len(altitude) - 1):
        dh = altitude[i + 1] - altitude[i]
        horizontal = sqrt(distance**2 - dh**2)
        pentes.append(100 * dh / horizontal)
    return pentes
```

Si `distance` est le pas **planimétrique** fourni sur la carte, il faut prendre directement `horizontal = distance`. On obtient alors `100 * dh / distance`, également l’approximation usuelle pour une faible pente si le pas est mesuré sur la route. La liste résultat contient une valeur par intervalle, et non par point.

## Partie II — Résistance au pédalage

### II.A — Modélisation de la résistance au pédalage

### Q7
#### Solution

Sur la figure 8, mener la verticale d’abscisse **950 kPa**, puis projeter son intersection avec la courbe sur l’axe des ordonnées. L’ordonnée obtenue est $C_R$, sans unité. **Sa valeur numérique n’est pas lisible** : la courbe elle-même manque.

### Q8
#### Solution

À $T=293$ K, la masse volumique et la traînée s’écrivent, avec $h$ en kilomètres :

$$\rho(h)=1{,}293\,\frac{273}{293}\exp(-0{,}124h).$$

$$R_A(h)=\frac12\rho(h)\,(0{,}22)\,15^2.$$

| Altitude | Masse volumique | Résistance aérodynamique |
|---|---:|---:|
| 0 km | $1{,}205\ \mathrm{kg\,m^{-3}}$ | **29,8 N** |
| 2,25 km | $0{,}911\ \mathrm{kg\,m^{-3}}$ | **22,6 N** |

À vitesse et température identiques, la traînée diminue d’environ **24 %**. Un modèle calé au niveau de la mer surestime donc cette composante en altitude : ici d’environ **7,3 N**. L’incidence sur la résistance *totale* dépend notamment de la pente et de la vitesse.

### Q9
#### Solution

Dans le sens positif de déplacement, en suivant la loi de roulement donnée par l’énoncé :

$$\boxed{R_T=\tfrac12\rho A_p C_Dv^2+C_RMg+Mg\sin\theta}$$

La force longitudinale correspondante est $\vec R_T=-R_T\vec x_1$. Le terme de pesanteur change de signe en descente.

### Q10
#### Solution

Sur le plat, $R_T=a v^2+b$ avec $a=\rho(0) A_pC_D/2$ et $b=C_RMg$. **La représentation en fonction de $v^2$ est une droite affine**, dont l’ordonnée à l’origine est la résistance au roulement.

Entre deux points éloignés de la droite ajustée aux essais :

$$\boxed{A_pC_D=\frac{2}{\rho(0)}\frac{R_{T,2}-R_{T,1}}{v_2^2-v_1^2}}$$

Le résultat s’exprime en $\mathrm{m^2}$. Les points de la figure 9 ne sont pas lisibles : **la valeur recalée** ne peut pas être chiffrée. Les $0{,}22\ \mathrm{m^2}$ de Q8 sont une donnée antérieure au recalage.

### Q11
#### Solution

Le frein doit restituer **la plus grande ordonnée de l’enveloppe des courbes de la figure 10**, sur le domaine de vitesse et de pente représenté. À pente fixée, le terme aérodynamique croît en $v^2$ ; à vitesse fixée, le terme de pesanteur croît avec la pente en montée. On note $R_{T,\max}$ la valeur maximale à restituer. La dernière graduation de l’axe vertical n’est pas une mesure de ce maximum ; le tracé manque.

### II.B — Dispositif de freinage

### Q12
#### Solution

Le moment élémentaire en $O$ est dirigé suivant $-\vec z_1$ pour $\omega>0$, car $\vec x_2\wedge\vec y_2=\vec z_1$. L’intégration sur le secteur actif donne :

$$\vec M_{O,f_L}=-\gamma e\omega B^2\int_0^\alpha\int_{R_1}^{R_d}r^3\,\mathrm dr\,\mathrm d\theta\,\vec z_1.$$

$$\boxed{\vec M_{O,f_L}=-\frac{\gamma e\alpha B^2}{4}(R_d^4-R_1^4)\,\omega\,\vec z_1}$$

$$\boxed{M_f=\frac{\gamma e\alpha B^2}{4}(R_d^4-R_1^4)\,|\omega|}$$

L’angle $\alpha$ est en radians. À position d’aimants fixée, il s’agit d’un **frottement équivalent visqueux**. Ce frein seul ne donne ni arrêt en temps fini dans le modèle idéal, ni couple de maintien à vitesse nulle.

### Q13
#### Solution

Le couple requis est $M^\star=R R_{T,\max}$, avec **$R=0{,}35$ m**, rayon de la roue du vélo réel. Si $G_{25}$ désigne la caractéristique de la figure 13 à 25 km/h, le déplacement à commander est :

$$\boxed{\Delta y=G_{25}^{-1}\big(0{,}35\,R_{T,\max}\big)}$$

Porter le couple en ordonnée, tracer l’horizontale jusqu’à la courbe, puis lire $\Delta y$ en abscisse. Cette construction suppose que le couple cible est atteint sur la course utile. Ni le maximum de la figure 10 ni la courbe de la figure 13 ne sont lisibles.

### II.C — Pilotage du dispositif de freinage

### Q14
#### Solution

Notons $O_3,O_5$ les centres fixes des bras d’entrée et de sortie, $B,C$ leurs attaches sur la biellette, et $L=BC$. Posons $\vec d=\overrightarrow{O_3O_5}$, $\vec r_3(\theta_3)=\overrightarrow{O_3B}$ et $\vec r_5(\theta_5)=\overrightarrow{O_5C}$. La fermeture donne $\overrightarrow{BC}=\vec d+\vec r_5-\vec r_3$. La longueur de la biellette est constante, d’où :

$$\boxed{f(\theta_3,\theta_5)=\|\vec d+\vec r_5(\theta_5)-\vec r_3(\theta_3)\|^2-L^2=0}$$

Dans une base fixe, chaque $\vec r_i$ a pour composantes $(l_i\cos\phi_i,l_i\sin\phi_i)$, avec $l_i$ la longueur du bras et $\phi_i$ son angle absolu, déduit de $\theta_i$ selon le zéro angulaire choisi. Cette écriture ne nécessite pas l’angle de la biellette. Les noms des cotes et les origines angulaires propres à la figure 14 ne sont pas restitués.

### Q15
#### Solution

À 25 km/h, composer la figure 15, $\Delta y=F(\theta_3)$, et la figure 13, $M_f=G_{25}(\Delta y)$. Sur leur plage utile commune, le modèle linéarisé s’écrit :

$$\boxed{M_f\simeq M_{f,0}+k(\theta_3-\theta_{3,0}),\qquad k=G_{25}'(\Delta y_0)F'(\theta_{3,0})}$$

Les pentes s’estiment par différences de deux ordonnées et de deux abscisses correspondantes. Le gain $k$ est en $\mathrm{N\,m}$ par degré. Si l’origine est commune et si l’on ajuste une droite par l’origine, on retient **$M_f\simeq k\theta_3$**. Les axes seuls ne déterminent pas $k$.

## Partie III — Contrôle du freinage – Modélisation et réglage de la boucle de position

### Q16
#### Solution

Pour un CAN de 10 bits, le quantum idéal vaut $2{,}2/1024$ V. La course du potentiomètre est $160\pi/180$ rad.

$$\begin{aligned}
K_{\mathrm{CAN}}&=\frac{1024}{2{,}2}\simeq465{,}5\ \mathrm{incréments/V},\\
K_{\mathrm{pot}}&=\frac{2{,}2}{160\pi/180}\simeq0{,}788\ \mathrm{V/rad}.
\end{aligned}$$

Il faut comparer deux images numériques de même échelle pour que $\theta_c=\theta_3$ donne un écart nul :

$$\boxed{K_a=K_{\mathrm{CAN}}K_{\mathrm{pot}}\simeq367\ \mathrm{rad^{-1}}}$$

La convention de droite joignant les codes extrêmes 0 et 1023 donne respectivement $465{,}0$ incréments/V et $366{,}3\ \mathrm{rad^{-1}}$ ; l’écart est inférieur à un pour mille.

### Q17
#### Solution

Le **pont en H quatre quadrants** permet de commander les deux signes de la tension et d’accepter les deux signes du courant : le moteur peut entraîner ou freiner dans les deux sens. On peut donc **approcher et éloigner les aimants**. La modulation de largeur d’impulsion règle la tension moyenne à partir d’une alimentation fixe.

### Q18
#### Solution

Dans le sens étudié, $u_m=U_0$ pendant $(\alpha/255)T_d$, puis $u_m=0$ pendant le reste de la période. Par intégration sur $T_d$ :

$$\boxed{\langle u_m\rangle=\frac{\alpha}{255}U_0}$$

Le tracé est le segment joignant **$(0,0\ \mathrm V)$ à $(255,12\ \mathrm V)$**, échantillonné aux valeurs entières de $\alpha$.

### Q19
#### Solution

Dans le modèle moyen $U_m(p)=K_v\alpha(p)$, pour le sens choisi :

$$\boxed{K_v=\frac{U_0}{255}\simeq0{,}0471\ \mathrm{V/incrément}}$$

### Q20
#### Solution

Introduire une **saturation** de la commande entre 0 et 255 incréments pour le sens considéré. La tension moyenne est alors bornée entre 0 et 12 V. On peut aussi modéliser la **quantification** de la commande au pas d’un incrément.

### Q21
#### Solution

Identifier un premier ordre sur les variations autour du point initial. Noter $U_i$ le niveau avant $t_0=0{,}5$ s et $U_f$ le niveau final. Le gain mesuré est $(U_f-U_i)/50$. Tracer l’horizontale $U_i+0{,}632(U_f-U_i)$ ; sa date d’intersection avec la réponse donne $t_0+\tau$. Pour obtenir $H_v$, diviser le gain en tension par le gain tachymétrique $K_g=0{,}12\ \mathrm{V\,s/rad}$.

La courbe B manque, mais les paramètres sont déductibles de la FTBO donnée après Q22 : pour $K_c=1$, cette FTBO vaut $H_v K_{\mathrm{red}}K_a/p$. Il vient :

$$\boxed{H_v(p)\simeq\frac{0{,}456}{1+0{,}10p}}$$

$$\boxed{\frac{U_v(p)}{\alpha(p)}=K_g H_v(p)\simeq\frac{0{,}0547}{1+0{,}10p}}$$

Les gains statiques sont respectivement en $\mathrm{rad\,s^{-1}}$ par incrément et en V par incrément. Le modèle prévoit une variation finale d’environ **2,74 V** pour 50 incréments, et le passage à 63,2 % vers **0,60 s**.

### Q22
#### Solution

Le tour de boucle inclut le capteur, mais ni l’adaptateur de consigne ni les biellettes situées après la prise de mesure :

$$\boxed{H_{\mathrm{BO}}(p)=\frac{K_c H_v(p)K_{\mathrm{red}}K_{\mathrm{pot}}K_{\mathrm{CAN}}}{p}=\frac{0{,}76K_c}{p(1+p/10)}}$$

Pour $K_c>0$, la boucle fermée est stable et la boucle ouverte comporte un intégrateur. Comme l’adaptateur est réglé selon Q16, **l’écart permanent de position à une consigne en échelon est nul** dans le modèle linéaire.

### Q23
#### Solution

La phase vaut $-90^\circ-\arctan(\omega/10)$, avec l’arc tangente exprimé en degrés. Elle atteint $-135^\circ$ à **10 rad/s**. À cette pulsation, le module pour $K_c=1$ est $0{,}76/(10\sqrt{2})$, soit **$-25{,}4$ dB**. Sur la figure C, on reporte la verticale issue du niveau de phase $-135^\circ$ sur le diagramme de gain.

Pour garder une marge de phase **strictement supérieure** à $45^\circ$, la translation du gain doit rester inférieure à $25{,}4$ dB :

$$\boxed{0<K_c<\frac{10\sqrt{2}}{0{,}76}\simeq18{,}6}$$

### Q24
#### Solution

Avec l’adaptation de Q16, le transfert de $\theta_c$ vers $\theta_3$ vaut $H_{\mathrm{BO}}/(1+H_{\mathrm{BO}})$ :

$$\boxed{H_{\mathrm{BF}}(p)=\frac{7{,}6K_c}{p^2+10p+7{,}6K_c}}$$

L’identification à la forme canonique du second ordre donne :

$$\begin{aligned}
K_{\mathrm{BF}}&=1,\\
\omega_{0\mathrm{BF}}&=\sqrt{7{,}6K_c}\ \mathrm{rad\,s^{-1}},\\
m_{\mathrm{BF}}&=\frac{5}{\sqrt{7{,}6K_c}}.
\end{aligned}$$

### Q25
#### Solution

Pour $0<m<1$, le premier dépassement relatif vaut $\exp(-\pi m/\sqrt{1-m^2})$. Il est nul pour $m\ge1$. La limite à 5 % correspond à :

$$m_5=\frac{\ln 20}{\sqrt{\pi^2+(\ln 20)^2}}\simeq0{,}6901.$$

Il faut $m_{\mathrm{BF}}\ge m_5$, donc :

$$\boxed{0<K_c\le K_D=\frac{25}{7{,}6m_5^2}\simeq6{,}91}$$

### Q26
#### Solution

Le module de la FTBO décroît avec $\omega$. La coupure est au-delà de $1{,}5\ \mathrm{rad\,s^{-1}}$ si le gain est **positif en dB** à cette pulsation. Sur le Bode pour $K_c=1$, la verticale à $1{,}5\ \mathrm{rad\,s^{-1}}$ donne environ $-6{,}0$ dB. La condition sur le gain est :

$$\boxed{K_c>K_\omega=\frac{1{,}5\sqrt{1+(1{,}5/10)^2}}{0{,}76}\simeq1{,}996}$$

Le temps de réponse est également compatible avec cette borne. À $K_\omega$, les pôles sont voisins de $-1{,}86$ et $-8{,}14\ \mathrm{s^{-1}}$ et le temps à 5 % vaut environ **1,75 s**. Dans le domaine suramorti, l’écart indiciel normalisé vaut :

$$e(t)=e^{-5t}\left(\cosh(\beta t)+\frac{5}{\beta}\sinh(\beta t)\right),\qquad \beta=\sqrt{25-7{,}6K_c}.$$

Il décroît à $t$ fixé lorsque $K_c$ augmente. Dans les cas critique et sous-amorti, $|e(t)|\le(1+5t)e^{-5t}$, quantité inférieure à $0{,}05$ pour $t\ge2$ s. **La condition temporelle ne resserre donc pas la borne de gain.**

### Q27
#### Solution

| Critère de la figure E | Valeurs de $K_c$ dans le modèle |
|---|---|
| Stabilité : marge de phase $>45^\circ$ | $0<K_c<10\sqrt{2}/0{,}76$ |
| Dépassement $\le5\,\%$ | $0<K_c\le K_D$ |
| Précision en échelon | Tout $K_c>0$ |
| Rapidité : coupure et temps à 5 % | $K_c>K_\omega$ |
| **Bilan** | **$K_\omega<K_c\le K_D$** |

La plage va donc **d’environ 2 à environ 6,9** ; les inégalités exactes portent sur les bornes non arrondies. Par exemple, $K_c=25/7{,}6\simeq3{,}29$ donne l’amortissement critique, sans dépassement.

## Partie IV — Étude du dispositif d’inclinaison

### IV.A — Problème de non basculement du vélo Pro-Form TDF

### Q28
#### Solution

Le graphe possède les deux sommets **$\{0\}$** et **$\{1+c\}$**. Ses arêtes, en assimilant la Terre à 0 pour la pesanteur, sont :

| Action entre les deux ensembles | Point | Action sur $\{1+c\}$ |
|---|---|---|
| Contact sphère-plan avec frottement | $D$ | $N_D\vec y+T_D\vec z$ |
| Contact sphère-plan avec frottement | $E$ | $N_E\vec y+T_E\vec z$ |
| Pesanteur sur le vélo | $G_1$ | $-m_1g\vec y$ |
| Pesanteur sur le cycliste | $G$ | $-mg\vec y$ |

Les interactions entre le vélo et le cycliste sont intérieures à l’ensemble isolé.

### Q29
#### Solution

Isoler $\{1+c\}$ et appliquer le théorème du moment dynamique en $D$, fixe dans 0, selon $\vec x=\vec y\wedge\vec z$. Les actions en $D$ et la force tangentielle en $E$ ont un moment nul sur cet axe. Le vélo est immobile ; le cycliste est en translation, donc son moment dynamique en $D$ est $\overrightarrow{DG}\wedge m\gamma\vec z$.

$$2dN_E-dm_1g+(c-d)mg=(b+e)m\gamma.$$

Ainsi :

$$\boxed{N_E=\frac{(m_1+m)gd-mgc+m(b+e)\gamma}{2d}}$$

Une décélération $\gamma<0$ décharge bien l’appui $E$.

### Q30
#### Solution

À la limite de basculement, $N_E=0$ :

$$\boxed{\gamma_{\mathrm{crit}}=-\frac{g\big((m_1+m)d-mc\big)}{m(b+e)}\simeq-1{,}38\ \mathrm{m\,s^{-2}}}$$

Le module limite **1,38 m/s²** dépasse les **0,5 m/s²** exigés. En particulier, pour $\gamma=-0{,}5\ \mathrm{m\,s^{-2}}$, on trouve encore $N_E\simeq254$ N. **Le critère de stabilité transversale de l’exigence 1.1 est satisfait** dans la configuration étudiée.

### IV.B — Dimensionnement du vérin

### Q31
#### Solution

$A$ est fixe dans 0 et $\overrightarrow{AB}=R\vec y_1$. En dérivant ce vecteur dans 0 :

$$\boxed{\vec V_{B\in1/0}=-R\dot\theta_1\vec x_1}$$

La dérivation de $\overrightarrow{OB}=\lambda\vec x_2$ donne :

$$\boxed{\vec V_{B\in2/0}=\dot\lambda\vec x_2+\lambda\dot\theta_2\vec y_2}$$

### Q32
#### Solution

Les vitesses au point commun $B$ sont égales. En projetant l’égalité de Q31 sur $\vec x_2$, le terme en $\dot\theta_2$ disparaît :

$$\boxed{\dot\lambda=-R\dot\theta_1\cos(\theta_2-\theta_1)}$$

### Q33
#### Solution

$$|\dot\lambda|_{\max}=R|\dot\theta_1|\max|\cos(\theta_2-\theta_1)|.$$

Le facteur $R|\dot\theta_1|$ vaut **5,75 mm/s**, borne supérieure géométrique. Le cas défavorable indiqué juste après la question donne la **vitesse maximale de dimensionnement de 5,2 mm/s**, correspondant à un maximum du facteur de projection voisin de $5{,}2/5{,}75\simeq0{,}90$. Il ne s’agit pas d’une lecture directe de la courbe 22, absente de l’extraction.

### Q34
#### Solution

$$\begin{aligned}
P_{\mathrm{utile}}&=Fv=1500\times0{,}0052=7{,}8\ \mathrm W,\\
P_{\mathrm{abs,nécessaire}}&=\frac{P_{\mathrm{utile}}}{\eta}=26\ \mathrm W,\\
P_{\mathrm{abs,disponible}}&=U_{\mathrm{eff}}I_{\max}\cos\varphi=48\ \mathrm W.
\end{aligned}$$

Le courant nécessaire est d’environ **0,27 A**, inférieur à 0,5 A. **L’actionneur est suffisamment puissant en régime permanent** pour le point effort-vitesse demandé.

## Partie V — Synthèse

### Q35
#### Solution

| Exigence de la figure F | Validation | Démarche |
|---|---|---|
| 1.2.1 — Permettre un parcours virtuel | Récupération et exploitation du profil établies ; qualité Wi-Fi non vérifiable sur l’extrait | Données d’altitude issues de l’API et calcul des pentes ; mesure spectrale à comparer aux critères de fréquence, de largeur et de puissance |
| 1.2.2 — Donner la sensation de résistance au pédalage | Loi de résistance établie ; asservissement validé sur le modèle pour $K_\omega<K_c\le K_D$. Validation du couple maximal conditionnée à la course utile | Essais sur piste et recalage ; modèle de Laplace ; comparaison du couple cible à la caractéristique à 25 km/h ; identification et étude de boucle fermée |
| 1.1 — Incliner le vélo | Stabilité latérale à 0,5 m/s² et dimensionnement en puissance pour la vitesse exigée validés. Débattement complet de $\pm20\,\%$ sans basculement non démontré par ces seuls calculs | Moment dynamique au seuil de décollement ; projection des vitesses ; bilan de puissance au régime permanent. Vérifier en plus la course et les configurations extrêmes |

L’inclinaison avant-arrière se fait autour de **l’axe transversal**, comme l’indique la figure 2. La mention « axe longitudinal » de la figure F ne désigne pas cette rotation.

### Q36
#### Solution

| Vélo | Inconvénients | Avantages |
|---|---|---|
| Pro-Form TDF | Immersion connectée tributaire du réseau ; mécanismes, électronique et commande plus complexes | Images du parcours, pente physique et résistance pilotées en fonction du trajet : sensations plus proches de la route |
| Traditionnel | Pas d’immersion Google Maps ni d’inclinaison synchronisée ; effort moins représentatif du parcours réel | Architecture plus simple ; entraînement sans dépendre de ces services en ligne, moins d’organes de commande à entretenir |

## Bilan

La chaîne de restitution relie **pente et vitesse → force longitudinale → couple de freinage → position des aimants**. Un gain proportionnel compris entre les limites calculées en Q27 suffit sur le modèle de position. L’étude du vérin donne **7,8 W utiles pour 26 W absorbés**, contre 48 W disponibles ; le seuil de basculement transversal vaut **1,38 m/s²** en module. Les validations expérimentales du Wi-Fi et de l’amplitude de freinage nécessitent les tracés originaux.
