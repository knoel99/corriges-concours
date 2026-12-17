# Centrale-Supélec TSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/727938675ab1d3be037c4d585d979ebe7d806dc6#diff-2c35e8d378940ec2914224455a342cc2fdddef3658a51b8c6cf5c51cba7d84c2) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 36 questions portent sur le vélo d’appartement Pro-Form TDF : acquisition d’un parcours virtuel, calcul de la résistance à l’avancement, réalisation de cette résistance par frein magnétique, asservissement de la position des aimants et dimensionnement du dispositif d’inclinaison.

## Partie I — Récupération du parcours virtuel sur Internet

### I.A — Paramétrage et communication avec Internet

### Q1
#### Solution

Il s’agit d’un **réseau local domestique (LAN)**, dont le segment radio est un **WLAN Wi-Fi en mode infrastructure**. La topologie est **en étoile autour de la box**, qui joue le rôle de point d’accès pour le vélo et de passerelle vers Internet.

### Q2
#### Solution

L’adresse **physique**, ou adresse MAC, identifie l’interface sur la liaison locale ; elle est usuellement codée sur 48 bits. L’adresse **logique** IPv4, sur 32 bits, situe l’interface dans un réseau IP et sert au routage. Elle peut notamment être attribuée par DHCP.

Le masque `255.255.255.0` fixe les trois premiers octets à `192.168.1`, d’après la figure 3. Les adresses possibles sont de la forme **`192.168.1.n`** avec $1\le n\le254$ et $n\notin\{1,2,4,5,6,13\}$, soit **248 adresses**. Les six exclusions correspondent aux équipements déjà adressés. Les suffixes 0 et 255 correspondent respectivement à l’adresse du réseau et à celle de diffusion.

### I.B — Vérification de la qualité de connexion Wi-Fi du vélo Pro-Form TDF

### Q3
#### Solution

Sur la figure A, tracer l’horizontale à $-70\ \mathrm{dBm}$ puis rabattre ses intersections avec les flancs du lobe sur l’axe des fréquences. Les deux verticales se situent à $f_L\simeq2457\ \mathrm{MHz}$ et $f_H\simeq2467\ \mathrm{MHz}$. Tracer la verticale médiane à $f_c=(f_L+f_H)/2\simeq2462\ \mathrm{MHz}$. D’après la figure 4, c’est le **canal 11**.

### Q4
#### Solution

Sur la figure A, porter une double flèche entre les deux verticales tracées en Q3. Au seuil de réception fixé par le cahier des charges, l’écart est $B=f_H-f_L\simeq2467-2457=10\ \mathrm{MHz}$. Il dépasse le minimum de **8 MHz** et reste inférieur au maximum de canal de **22 MHz**.

```text
Puissance (dBm)   plateau du signal
                      ┌─────────┐
−70 ──────────────────●────┆────●──────
                      ┆    ┆    ┆
         fréquence   2457 2462 2467 MHz
                      ← 10 MHz →
```

### Q5
#### Solution

Le plateau de la figure A se situe autour de **$-60\ \mathrm{dBm}$**. En moyennant les puissances linéaires des points espacés de $0{,}1\ \mathrm{MHz}$ entre $2457{,}1$ et $2467{,}1\ \mathrm{MHz}$, on obtient environ $2{,}2\times10^{-9}\ \mathrm W$, soit **$-57\ \mathrm{dBm}$** à la précision du relevé.

| Contrôle | Résultat mesuré | Condition de conformité | Verdict |
|---|---|---|---|
| Fréquence centrale | 2462 MHz, canal 11 | Centre de l’un des canaux 1 à 13 | Conforme |
| Bande passante | Environ 10 MHz | Minimum 8 MHz et largeur de canal au plus 22 MHz | Conforme |
| Puissance moyenne reçue | Environ $-57\ \mathrm{dBm}$ | Supérieure à $-70\ \mathrm{dBm}$ | Conforme |

**La liaison satisfait les critères de l’essai.** La distance et les obstacles entre le vélo et la box peuvent atténuer le signal. Le partage du canal avec d’autres appareils peut réduire le débit disponible pour la vidéo.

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

Sur la figure 8, mener la verticale d’abscisse **950 kPa**, puis projeter le point correspondant sur l’axe des ordonnées. On lit **$C_R\simeq0{,}0041$**, sans unité.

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

On lit sur la droite d’ajustement $R_{T,1}\simeq9{,}9\ \mathrm N$ pour $v_1^2=40\ \mathrm{m^2\,s^{-2}}$ et $R_{T,2}\simeq26\ \mathrm N$ pour $v_2^2=130\ \mathrm{m^2\,s^{-2}}$. Avec $\rho(0)\simeq1{,}205\ \mathrm{kg\,m^{-3}}$ :

$$\begin{aligned}
A_pC_D&=\frac{2}{\rho(0)}\frac{R_{T,2}-R_{T,1}}{v_2^2-v_1^2}\\
&\simeq\frac{2}{1{,}205}\frac{26-9{,}9}{130-40}\simeq0{,}30\ \mathrm{m^2}.
\end{aligned}$$

### Q11
#### Solution

Le frein doit restituer **$R_{T,\max}=60\ \mathrm N$**. C’est le plafond observé sur les courbes et sur la surface de la figure 10. Sur le domaine non plafonné, la traînée croît en $v^2$ et la contribution de la pesanteur augmente avec la pente en montée.

### II.B — Dispositif de freinage

### Q12
#### Solution

Le moment élémentaire en $O$ est dirigé suivant $-\vec z_1$ pour $\omega>0$, car $\vec x_2\wedge\vec y_2=\vec z_1$. L’intégration sur le secteur actif donne :

$$\vec M_{O,f_L}=-\gamma e\omega B^2\int_{\theta_a}^{\theta_a+\alpha}\int_{R_1}^{R_d}r^3\,\mathrm dr\,\mathrm d\theta\,\vec z_1.$$

L’azimut $\theta_a$ désigne le bord initial du secteur actif.

$$\boxed{\vec M_{O,f_L}=-\frac{\gamma e\alpha B^2}{4}(R_d^4-R_1^4)\,\omega\,\vec z_1}$$

$$\boxed{M_f=\frac{\gamma e\alpha B^2}{4}(R_d^4-R_1^4)\,|\omega|}$$

L’angle $\alpha$ est en radians. À position d’aimants fixée, il s’agit d’un **frottement équivalent visqueux**. Ce frein seul ne donne ni arrêt en temps fini dans le modèle idéal, ni couple de maintien à vitesse nulle.

### Q13
#### Solution

Avec $R=0{,}35\ \mathrm m$, rayon de la roue du vélo réel, le couple requis est $M^\star=R R_{T,\max}=0{,}35\times60=21\ \mathrm{N\,m}$. Porter $21\ \mathrm{N\,m}$ en ordonnée de la figure 13, tracer l’horizontale jusqu’à la courbe puis lire **$\Delta y\simeq19{,}5\ \mathrm{mm}$** en abscisse. Le couple requis est donc atteignable **à 25 km/h**.

### II.C — Pilotage du dispositif de freinage

### Q14
#### Solution

La fermeture $\overrightarrow{CD}+\overrightarrow{DE}+\overrightarrow{EF}+\overrightarrow{FC}=\vec 0$ donne :

$$f\vec y'_4=-c\vec x'_1-d\vec y'_1-e\vec y'_3+g\vec y'_5.$$

Pour $i=3,5$, on projette $\vec y'_i=-\sin\theta_i\,\vec x'_1+\cos\theta_i\,\vec y'_1$. En prenant le carré de la norme de la fermeture, on élimine l’orientation $\theta_4$ de la biellette :

$$\boxed{(c-e\sin\theta_3+g\sin\theta_5)^2+(d+e\cos\theta_3-g\cos\theta_5)^2-f^2=0}$$

Les cotes $(c,d,e,f,g)$ valent $(32,27,10,70,50)$ en millimètres.

### Q15
#### Solution

À $25\ \mathrm{km\,h^{-1}}$, les deux courbes passent par l’origine. Pour $\theta_3=20^\circ$, la figure 15 donne $\Delta y\simeq14{,}5\ \mathrm{mm}$, puis la figure 13 donne $M_f\simeq16\ \mathrm{N\,m}$. Une droite passant par l’origine et ce point donne le modèle :

$$\boxed{M_f\simeq k\theta_3,\quad k\simeq0{,}8\ \mathrm{N\,m/deg}}$$

La figure 13 s’arrête à $\Delta y=20\ \mathrm{mm}$, ce qui limite la plage commune des deux figures à $\theta_3\lesssim28^\circ$.

## Partie III — Contrôle du freinage – Modélisation et réglage de la boucle de position

### Q16
#### Solution

Pour un CAN de 10 bits, le quantum idéal vaut $2{,}2/1024$ V. La course du potentiomètre est $160\pi/180$ rad.

$$\begin{aligned}
K_{\mathrm{CAN}}&=\frac{1024}{2{,}2}\simeq465{,}5\ \text{incréments}/\mathrm V,\\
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

```text
⟨uₘ⟩ (V)
12 │          ●
   │        ╱
   │      ╱
   │    ╱
   │  ╱
 0 ●──────────┴── α (incréments)
   0         255
```

### Q19
#### Solution

Dans le modèle moyen $U_m(p)=K_v\alpha(p)$, pour le sens choisi :

$$\boxed{K_v=\frac{U_0}{255}\simeq0{,}0471\ \mathrm V/\text{incrément}}$$

### Q20
#### Solution

Introduire une **saturation** de la commande entre 0 et 255 incréments pour le sens considéré. La tension moyenne est alors bornée entre 0 et 12 V. On peut aussi modéliser la **quantification** de la commande au pas d’un incrément.

### Q21
#### Solution

On identifie un premier ordre sur les variations autour du point de fonctionnement. Sur la figure B, tracer les horizontales des plateaux initial et final à environ $U_i=6{,}05\ \mathrm V$ et $U_f=8{,}8\ \mathrm V$. Le gain mesuré est $K_u=(U_f-U_i)/50\simeq0{,}055\ \mathrm V/\text{incrément}$.

Tracer l’horizontale $U_i+0{,}632(U_f-U_i)\simeq7{,}8\ \mathrm V$. La verticale à son intersection avec la montée donne $t\simeq0{,}60\ \mathrm s$. L’échelon commence à $0{,}50\ \mathrm s$, donc $\tau\simeq0{,}10\ \mathrm s$.

$$\boxed{\frac{U_v(p)}{\alpha(p)}\simeq\frac{0{,}055}{1+0{,}10p}}$$

On divise le gain en tension par le gain tachymétrique $K_g=0{,}12\ \mathrm{V\,s/rad}$ :

$$\boxed{H_v(p)\simeq\frac{0{,}46}{1+0{,}10p}}$$

Le gain statique de $H_v$ s’exprime en $\mathrm{rad\,s^{-1}}$ par incrément.

### Q22
#### Solution

Le tour de boucle inclut le capteur, mais ni l’adaptateur de consigne ni les biellettes situées après la prise de mesure :

$$\boxed{H_{\mathrm{BO}}(p)=\frac{K_c H_v(p)K_{\mathrm{red}}K_{\mathrm{pot}}K_{\mathrm{CAN}}}{p}\simeq\frac{0{,}76K_c}{p(1+p/10)}}$$

La valeur $0{,}76$ est celle du modèle donné pour la suite, cohérente avec la précision de l’identification. Pour $K_c>0$, le polynôme caractéristique du second ordre de Q24 a des coefficients strictement positifs, donc la boucle fermée est stable. La boucle ouverte comporte un intégrateur et l’adaptateur est réglé selon Q16. **L’écart permanent de position à une consigne en échelon est nul** dans le modèle linéaire.

### Q23
#### Solution

La phase vaut $-90^\circ-\arctan(\omega/10)$, avec l’arc tangente exprimé en degrés. Sur la figure C, tracer l’horizontale de phase à $-135^\circ$ puis la verticale passant par son intersection avec la courbe. On lit **10 rad/s** en abscisse. À cette pulsation, le module pour $K_c=1$ est $0{,}76/(10\sqrt{2})$, soit **$-25{,}4$ dB** sur le diagramme de gain.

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

Pour $K_\omega<K_c\le K_D$, on a $m_5\le m_{\mathrm{BF}}<1{,}29$ et $\omega_{0\mathrm{BF}}>3{,}89\ \mathrm{rad\,s^{-1}}$. Sur cette plage, l’abaque de la figure 20 donne un temps réduit inférieur à 7. On en déduit $t_{r,5\%}<7/3{,}89<1{,}8\ \mathrm s$.

Au-delà de $K_D$, le système est sous-amorti avec $m_{\mathrm{BF}}<m_5$. L’amplitude de l’écart indiciel normalisé est bornée par $e^{-5t}/\sqrt{1-m_{\mathrm{BF}}^2}$, soit au plus $1{,}39e^{-5t}$ puisque $m_{\mathrm{BF}}\omega_{0\mathrm{BF}}=5\ \mathrm{s^{-1}}$. À 2 s, cette borne est déjà inférieure à 5 %. La rapidité impose donc **$K_c>K_\omega$**.

### Q27
#### Solution

| Critère de la figure E | Valeurs de $K_c$ dans le modèle |
|---|---|
| Stabilité : marge de phase $>45^\circ$ | $0<K_c<10\sqrt{2}/0{,}76$ |
| Dépassement $\le5\,\%$ | $0<K_c\le K_D$ |
| Précision en échelon | Tout $K_c>0$ |
| Rapidité : coupure et temps à 5 % | $K_c>K_\omega$ |
| **Bilan** | **$K_\omega<K_c\le K_D$** |

La plage va donc **d’environ 2 à environ 6,9**. Les inégalités exactes portent sur les bornes non arrondies. Sur la figure D, la courbe de gain minimal entre dans la bande à $\pm5\,\%$ avant 2 s et celle de gain maximal présente un pic voisin de 1,05 pour une consigne unitaire. Par exemple, $K_c=25/7{,}6\simeq3{,}29$ donne l’amortissement critique, sans dépassement.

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

Isoler $\{1+c\}$ et appliquer le théorème du moment dynamique en $D$, fixe dans 0, selon $\vec x=\vec y\wedge\vec z$. Les actions en $D$ et la force tangentielle en $E$ ont un moment nul sur cet axe.

Le vélo est immobile. Le cycliste est en translation, donc son moment dynamique en $D$ est $\overrightarrow{DG}\wedge m\gamma\vec z$.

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

Sur la figure 22, le cosinus est positif et atteint environ $0{,}91$ à l’extrémité de la plage représentée, vers $\theta_1=42^\circ$. D’après Q32 :

$$\boxed{|\dot\lambda|_{\max}=R|\dot\theta_1|\max|\cos(\theta_2-\theta_1)|
\simeq250\times0{,}023\times0{,}91\simeq5{,}2\ \mathrm{mm\,s^{-1}}}$$

### Q34
#### Solution

$$\begin{aligned}
P_{\mathrm{utile}}&=Fv=1500\times0{,}0052=7{,}8\ \mathrm W,\\
P_{\text{abs, nécessaire}}&=\frac{P_{\mathrm{utile}}}{\eta}=26\ \mathrm W,\\
P_{\mathrm{abs,disponible}}&=U_{\mathrm{eff}}I_{\max}\cos\varphi=48\ \mathrm W.
\end{aligned}$$

Le courant nécessaire est d’environ **0,27 A**, inférieur à 0,5 A. **L’actionneur est suffisamment puissant en régime permanent** pour le point effort-vitesse demandé.

## Partie V — Synthèse

### Q35
#### Solution

| Exigence de la figure F | Validation | Démarche |
|---|---|---|
| 1.2.1 — Permettre un parcours virtuel | **Validée dans les conditions de l’essai.** Canal 11, bande d’environ 10 MHz, puissance moyenne d’environ $-57\ \mathrm{dBm}$ et calcul du profil de pente | Relevé spectral expérimental de la figure A et traitement des altitudes fournies par l’API |
| 1.2.2 — Donner la sensation de résistance au pédalage | **Validée dans les conditions étudiées.** À 25 km/h, les aimants atteignent le couple requis de 21 N·m pour environ 19,5 mm de déplacement. La boucle satisfait les critères du modèle pour $K_\omega<K_c\le K_D$ | Modélisation de la résistance recalée sur les essais sur piste. Lecture de la caractéristique du frein. Identification du moteur sur essai, étude de la boucle et simulation de la figure D |
| 1.1 — Incliner le vélo | **Partiellement validée.** Stabilité latérale à 0,5 m/s² et puissance suffisante pour la vitesse d’inclinaison prescrite. La validation complète du débattement de $\pm20\,\%$ sans basculement reste à établir | Modélisation dynamique du seuil de décollement, calcul cinématique et bilan de puissance en régime permanent |

L’inclinaison avant-arrière se fait autour de **l’axe transversal**, comme l’indique la figure 2. La mention « axe longitudinal » de la figure F ne désigne pas cette rotation.

### Q36
#### Solution

| Vélo | Inconvénients | Avantages |
|---|---|---|
| Pro-Form TDF | Immersion connectée tributaire du réseau ; mécanismes, électronique et commande plus complexes | Images du parcours, pente physique et résistance pilotées en fonction du trajet : sensations plus proches de la route |
| Traditionnel | Pas d’immersion Google Maps ni d’inclinaison synchronisée ; effort moins représentatif du parcours réel | Architecture plus simple ; entraînement sans dépendre de ces services en ligne, moins d’organes de commande à entretenir |

## Bilan

La chaîne de restitution relie **pente et vitesse → force longitudinale → couple de freinage → position des aimants**. Un gain proportionnel compris entre les limites calculées en Q27 suffit sur le modèle de position. L’étude du vérin donne **7,8 W utiles pour 26 W absorbés**, avec 48 W disponibles. Le seuil de basculement transversal vaut **1,38 m/s²** en module. Le relevé Wi-Fi satisfait les seuils prescrits et le frein fournit **21 N·m à 25 km/h** pour environ 19,5 mm de déplacement.
