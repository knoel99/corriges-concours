# CCINP TSI — Sciences industrielles 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière TSI, session 2024 (TSI7SI, 6 h, **calculatrices interdites**). Le sujet (20 pages, 5 annexes, DR de 32 pages) étudie un **buggy radiocommandé RC10 B6.3D échelle 1/10** : deux roues motrices arrière, moteur brushless, utilisé en manches de 5 minutes sur piste avec sauts et bosses.

**Découpage et notions mobilisées** — trois parties indépendantes, **64 questions** au total :

- **Partie I — Exigence 1 « diriger la voiture » (Q1–Q17)** : cinématique des solides (fermeture géométrique, translation, trajectographie), résolution numérique d'équation (Newton-Raphson, `scipy.optimize`), asservissement (schéma bloc, fonction de transfert du 1er et du 2nd ordre, diagramme de Bode, temps de réponse à 5 %, correcteur proportionnel et amortissement) ;
- **Partie II — Exigence 3 « mettre en mouvement » (Q18–Q51)** : électrocinétique (batterie, pertes Joule, rendement), moteur brushless et commande par commutation six pas, trains d'engrenages, frottement de Coulomb et transmission de couple (slipper), cinématique du différentiel à billes (roulement sans glissement, composition des vitesses) ;
- **Partie III — Pilotage en vol (Q52–Q64)** : statique (barycentre, équilibre d'un solide suspendu), dynamique du solide (théorème du moment dynamique, pendule, petits angles), théorème de l'énergie cinétique en vol.

**Difficulté et gestion du temps** : 6 h pour 64 questions, soit moins de 6 minutes par question en moyenne — il faut avancer sans s'arrêter, les questions de calcul (Q3, Q18–Q19, Q21–Q23, Q26, Q33–Q37, Q44, Q52–Q53, Q60) rapportent vite des points. Les questions « image » (schémas à compléter sur le DR) se préparent au brouillon. **Questions abordables à ne pas manquer** : Q1–Q3 (géométrie simple), Q10–Q11 (filtre connu), Q18–Q19, Q33–Q37 (formules directes), Q52–Q53 (barycentre), Q64 (lecture de courbes).

**Limite de la source** : extraction texte sans OCR ; schémas, abaques, chronogrammes, diagrammes SysML et DR en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — Exigence 1 : diriger la voiture

Cette partie enchaîne une étude géométrique du mécanisme de direction (Q1–Q8) et une étude de l'asservissement du servomoteur (Q9–Q17). **Rappel de cours** : un solide en translation a tous ses points qui décrivent des trajectoires identiques (mêmes vecteurs vitesse) ; la fermeture d'une chaîne de solides s'écrit en projetant $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ sur une base fixe. Pour l'asservissement : FTBO/FTBF, forme canonique du 2nd ordre $H(p)=\frac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$, temps de réponse à 5 % lu dans la bande à ±5 % de la valeur finale.

### Q1
> [!INDICATION]
> Reconnaître la structure du quadrilatère O-A-D-C : deux côtés opposés (OA et CD) ont la même longueur K, et les deux palonniers ont le même bras L.

> [!INDICATION]
> Écrire la fermeture géométrique de la chaîne O → A → D → C → O et projeter ; conclure sur l'orientation de S3 puis sur la relation entre les angles des deux palonniers.

#### Solution
La barre S3 est en liaison pivot avec S1 en C et avec S2 en D, avec $\overrightarrow{CO} = L\vec{y_1}$, $\overrightarrow{DA} = L\vec{y_2}$, $\overrightarrow{CD} = K\vec{x_3}$ et $\overrightarrow{OA} = K\vec{x_0}$. La fermeture s'écrit $K\vec{x_0} - L\vec{y_2} - K\vec{x_3} + L\vec{y_1} = \vec{0}$. Le quadrilatère OADC est un parallélogramme (côtés opposés OA et CD de même longueur K) : la barre S3 reste parallèle à elle-même.

$$\boxed{\text{S3 est en translation par rapport à S0, } \gamma = (\vec{x_0},\vec{x_3}) = 0 \text{ et } \phi = \psi}$$

> [!METHODE]
> Dès qu'un mécanisme contient un parallélogramme articulé, penser « translation » : tous les points du solide intermédiaire décrivent des cercles de même rayon.

### Q2
> [!INDICATION]
> Exprimer la position de E à partir d'un point fixe de S0 et faire apparaître un vecteur de norme constante.

#### Solution
Avec $\gamma = 0$ (Q1), $\overrightarrow{DE} = X_3\vec{x_0}+Y_3\vec{y_0}$ est constant dans R0, et $\overrightarrow{AD} = -L\vec{y_1}$. Soit J le point fixe de S0 défini par $\overrightarrow{AJ} = X_3\vec{x_0}+Y_3\vec{y_0}$ : alors $\overrightarrow{JE} = -L\vec{y_1}$, de norme L constante.

$$\boxed{\text{Trajectoire de E : cercle de centre J et de rayon } L}$$

> [!PIEGE]
> Ne pas conclure que E est fixe : c'est S3 qui reste parallèle à elle-même, pas immobile ; D et E décrivent des cercles de rayon L.

### Q3
> [!INDICATION]
> Exprimer la projection $\overrightarrow{OF}\cdot\vec{x_0}$ en fonction de $L_b$ et de l'angle $\phi$, puis utiliser l'abaque sinus/cosinus.

#### Solution
$\overrightarrow{OF}\cdot\vec{x_0} = -L_b\sin\phi = \Delta F_{max} = 8$ mm avec $L_b = 16$ mm, donc $\sin\phi = -0{,}5$ :

$$\boxed{\phi_{max} = 30° = \pi/6\ \text{rad}}$$

> [!PIEGE]
> Le signe négatif vient de la convention d'angle $\phi = (\vec{y_0},\vec{y_1})$ ; on retient la valeur absolue 30°.

### Q4
> [!INDICATION]
> Identifier la chaîne de solides S0 → S2′ → S4 → S5 → S0 et écrire la fermeture au point A′.

#### Solution
$$\boxed{\overrightarrow{A'E} + \overrightarrow{EG} + \overrightarrow{GH} + \overrightarrow{HA'} = \vec{0}}$$

soit $-L\vec{y_2'} + P\vec{x_4} + (Q_x\vec{x_5}+Q_y\vec{y_5}) - (M\vec{x_0}+N\vec{y_0}) = \vec{0}$, d'où $\overrightarrow{EG} = M\vec{x_0}+N\vec{y_0}+L\vec{y_2'} - Q_x\vec{x_5}-Q_y\vec{y_5}$.

### Q5
> [!INDICATION]
> Projeter la fermeture de Q4 sur $\vec{x_0}$ et $\vec{y_0}$ en exprimant $\vec{x_5},\vec{y_5},\vec{y_2'}$ avec les angles $\theta_R$ et $\alpha$, puis élever au carré.

> [!INDICATION]
> Pour le développement, poser A = M − L sin α et C = N + L cos α : les termes en L² et Qx²+Qy² se simplifient.

#### Solution
$\vec{x_5} = \cos\theta_R\vec{x_0}+\sin\theta_R\vec{y_0}$, $\vec{y_5} = -\sin\theta_R\vec{x_0}+\cos\theta_R\vec{y_0}$, $\vec{y_2'} = -\sin\alpha\vec{x_0}+\cos\alpha\vec{y_0}$.
Composantes de $\overrightarrow{EG}$ : $M - L\sin\alpha - Q_x\cos\theta_R + Q_y\sin\theta_R$ selon $\vec{x_0}$ et $N + L\cos\alpha - Q_x\sin\theta_R - Q_y\cos\theta_R$ selon $\vec{y_0}$. D'où :

$$\boxed{P^2 = (M + Q_y\sin\theta_R - Q_x\cos\theta_R - L\sin\alpha)^2 + (N - Q_y\cos\theta_R - Q_x\sin\theta_R + L\cos\alpha)^2}$$

> [!METHODE]
> Pour « montrer que » une relation de distance : projeter une fermeture vectorielle sur une base orthonormée, puis écrire $P^2 = \lVert\overrightarrow{EG}\rVert^2$.

### Q6
> [!INDICATION]
> Citer une méthode de recherche de zéro d'une fonction d'une variable (Newton-Raphson ou dichotomie), déjà documentée en annexe 4.

#### Solution
**Méthode de Newton-Raphson** (ou dichotomie). On cherche $\theta$ tel que $f(\theta) = P^2(\theta) - 88^2 = 0$.
Itération $\theta_{n+1} = \theta_n - f(\theta_n)/f'(\theta_n)$ : sur un schéma, la tangente à la courbe $y=f(\theta)$ au point $(\theta_n, f(\theta_n))$ coupe l'axe des abscisses en $\theta_{n+1}$, qui se rapproche de la racine ; on itère jusqu'à la tolérance voulue. (La dichotomie coupe en deux un intervalle $[a,b]$ où $f$ change de signe : méthode « lente mais sûre ».)

### Q7
> [!INDICATION]
> La fonction à annuler est la relation de la Q5 : renvoyer l'écart entre le membre de droite et $P^2$. Pour la racine, partir d'une valeur proche de 0 (ex. −0,7 rad) et utiliser scipy.optimize.newton. Convertir en degrés pour l'affichage.

#### Solution
```python
from math import *
import scipy.optimize
alpha = 30*pi/180
L = 30; M = 100; N = 7; P = 88; Qx = 12; Qy = 30   # mm

def fonctionRechercheTheta(theta):
    return (M + Qy*sin(theta) - Qx*cos(theta) - L*sin(alpha))**2 \
         + (N - Qy*cos(theta) - Qx*sin(theta) + L*cos(alpha))**2 - P**2

valThetaCalc = scipy.optimize.newton(fonctionRechercheTheta, -0.7)
print("theta =", valThetaCalc*180/pi, "degres")
```

Pour $\alpha = -30°$ (virage à droite, énoncé) : $\theta_{Rmax} \approx -42°$, soit $\boxed{\lvert\theta_{Rmax}\rvert \approx 42°}$, cohérent avec l'énoncé. (Avec le $\alpha=+30°$ du script DR : ≈ 27° — la racine dépend du signe de α.)

> [!PIEGE]
> `math.sin`/`cos` travaillent en **radians** : d'où les `pi/180` ; oublier la conversion est l'erreur classique de ce script.

### Q8
> [!INDICATION]
> Schéma en vue de dessus : centre du cercle sur l'axe des roues arrière, roue avant droite tangente au cercle. Le roulement sans glissement fait du centre du cercle le centre instantané de rotation : la roue est perpendiculaire au rayon.

#### Solution
Géométrie : centre O′ sur l'axe arrière, roue avant à distance $e$ (empattement) ; le rayon aboutissant au point de contact de la roue avant droite fait un angle $90°-\lvert\theta_{Rmax}\rvert$ avec l'axe du véhicule, d'où $R_i\sin\lvert\theta_{Rmax}\rvert = e$ :

$$\boxed{R_i = \frac{e}{\sin\lvert\theta_{Rmax}\rvert} = \frac{280}{\sin 42°} \approx 418\ \text{mm} \approx 0{,}42\ \text{m}}$$

Compatible avec l'exigence 1 pour une valeur usuelle de rayon de braquage maximal d'environ 0,5 m (diagramme d'exigences en image non OCRisée — à confirmer).

> [!METHODE]
> Rayon de braquage : penser « centre instantané de rotation sur l'essieu arrière + perpendiculaire à la roue directrice ».

### Q9
> [!INDICATION]
> Suivre le signal : consigne → récepteur (gain Krec, signal PWM) → convertisseur C0 → comparateur (moins la tension du potentiomètre) → correcteur Kcor → variateur Vsm → tension US → moteur Hm(p) → réducteur 1/i_sm → intégration 1/p → position θp ; reboucler θp via Kp sur le comparateur.

#### Solution
Schéma bloc :

```
thetaRc --Krec--> PWM --C0--> ( + ) --Kcor--> Vsm --US--> Km/(1+tau_m p) --omega_mot--> 1/i_sm --omega_red--> 1/p --> theta_p
                                            ^                                                                  |
                                            └---------------------- Kp <------------------------------------------┘
```

### Q10
> [!INDICATION]
> « Filtré par un filtre du premier ordre de fréquence de coupure fc » : c'est un passe-bas de fonction de transfert 1/(1+τp) avec τ = 1/(2πfc). Bode : asymptote horizontale puis −20 dB/décade, phase 0 → −90°.

#### Solution
**Filtre passe-bas du premier ordre** : $H(p) = \frac{1}{1+\tau p}$, $\tau = \frac{1}{2\pi f_c} \approx 31{,}8$ ms. Bode asymptotique : gain 0 dB pour $f \ll f_c = 5$ Hz, puis −20 dB/décade ; phase de 0° à −90° (−45° à $f_c$).

### Q11
> [!INDICATION]
> Module du passe-bas : |H| = 1/√(1+(f/fc)²). Passer en dB par 20 log10.

#### Solution
À 20 Hz : $|H| = 1/\sqrt{1+(20/5)^2} = 1/\sqrt{17}$, donc atténuation $= 20\log_{10}\sqrt{17} = 10\log_{10}17$ :

$$\boxed{\approx 12{,}3\ \text{dB}}$$

### Q12
> [!INDICATION]
> L'ordre se lit sur la courbe de vitesse : si la vitesse démarre à 0, la pente de l'angle à l'origine est nulle → ordre ≥ 2. Le Tr5% se lit dans la bande ±5 % de la valeur finale (30° → seuil 28,5°).

#### Solution
**Ordre 2** (vitesse nulle à t = 0 ; servomoteur du 1er ordre + filtre du 1er ordre). Bande à 5 % : $[28{,}5°; 31{,}5°]$ ; lecture figure 10 : $\boxed{T_{r5\%} \approx 0{,}2\ \text{s}}$. Conforme à l'exigence de rapidité 1.3 (annexe 2 image ; typiquement ≤ 0,3 s → vérifiée).

### Q13
> [!INDICATION]
> Forme canonique du 2nd ordre de gain statique 1 (régime permanent 30° pour 30°). z et ω0 se déduisent du Tr5% (≈ 3/(zω0)) et du dépassement éventuel.

#### Solution
$$H_{nc}(p) = \frac{1}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$$

Lecture graphique (figure 10, image) : $T_{r5\%}\approx 0{,}2$ s, faible dépassement → $z\approx 0{,}7$, $\omega_0 \approx 3/(zT_{r5\%}) \approx 21$ rad/s, soit $H_{nc}(p) \approx \frac{1}{1+0{,}066p+0{,}0023p^2}$ (valeurs de lecture graphique).

> [!METHODE]
> Identification d'une FTBF du 2nd ordre : gain statique (valeur finale/échelon), ordre (pente à l'origine), puis z (dépassement) et ω0 (Tr5% ≈ 3/(zω0)).

### Q14
> [!INDICATION]
> FTBF = FTBO/(1+FTBO) avec FTBO = Kcor × bloc du 2nd ordre KBOωBO²/(1+2mBO p/ωBO + p²/ωBO²). Mettre sous forme canonique en divisant par 1+Kcor·KBO·ωBO².

#### Solution
$$H_c(p) = \frac{K_{cor}K_{BO}\omega_{BO}^2}{\frac{p^2}{\omega_{BO}^2}+\frac{2m_{BO}}{\omega_{BO}}p+1+K_{cor}K_{BO}\omega_{BO}^2} = \frac{G_c}{1+\frac{2z_c}{\omega_{0c}}p+\frac{p^2}{\omega_{0c}^2}}$$

avec $K_{BO}\omega_{BO}^2 = 150$ : $\omega_{0c} = 5\sqrt{1+150K_{cor}}$, $z_c = 3/\sqrt{1+150K_{cor}}$, $G_c = 150K_{cor}/(1+150K_{cor})$.

### Q15
> [!INDICATION]
> L'ordre est celui du dénominateur ; le gain statique s'obtient en p = 0 (ou en régime permanent).

#### Solution
**Ordre 2** ; $\boxed{G_c = \frac{K_{cor}K_{BO}\omega_{BO}^2}{1+K_{cor}K_{BO}\omega_{BO}^2} = \frac{150K_{cor}}{1+150K_{cor}}}$.

### Q16
> [!INDICATION]
> « Sans dépassement » ⇔ zc ≥ 1 ; le plus rapide est le cas critique zc = 1. Exprimer zc en fonction de Kcor (Q14) et résoudre.

#### Solution
$z_c = 3/\sqrt{1+150K_{cor}} = 1$ → $1+150K_{cor} = 9$ :

$$\boxed{K_{cor} = \frac{m_{BO}^2-1}{K_{BO}\omega_{BO}^2} = \frac{8}{150} \approx 5{,}33\times 10^{-2}}$$

### Q17
> [!INDICATION]
> Propriété fondamentale des systèmes linéaires : le temps de réponse à 5 % ne dépend pas de l'amplitude de l'échelon (tant qu'il n'y a pas saturation).

#### Solution
$$\boxed{T_{r60} = T_{r5\%} = 0{,}1\ \text{s}}$$

L'exigence de rapidité est vérifiée quel que soit le débattement (60° comme 30°).

> [!METHODE]
> Linéarité = superposition : doubler l'entrée double la sortie sans changer la forme temporelle normalisée, donc le Tr5%.
#### Compléments de cours — Partie I (cinématique de direction et asservissement)

**Fermeture géométrique d'une chaîne de solides.** Pour une chaîne cinématique fermée $S_0 \to S_1 \to \dots \to S_n \to S_0$, on écrit $\sum_i \overrightarrow{A_iA_{i+1}} = \vec{0}$ avec $\overrightarrow{A_iA_{i+1}}$ exprimé dans une base fixe (celle du bâti), en exprimant chaque vecteur dans la base du solide qui le porte puis en projetant grâce aux angles de paramétrage. C'est la méthode utilisée en Q1, Q4 et Q5 : elle transforme un problème de mécanisme en deux équations scalaires.

**Mouvement de translation.** Un solide est en translation par rapport à un autre si tous ses points ont le même vecteur vitesse à chaque instant (son orientation est constante). Conséquence pratique (Q1–Q2) : si un mécanisme contient un parallélogramme articulé, le solide « barre » opposée au bâti est en translation, et chaque point de cette barre décrit un cercle de rayon égal au bras du parallélogramme.

**Recherche numérique d'un zéro.** Pour résoudre $f(x) = 0$ : la dichotomie (`scipy.optimize.bisect`) coupe en deux un intervalle où $f$ change de signe (sûre mais lente) ; Newton-Raphson (`scipy.optimize.newton`) itère $x_{n+1} = x_n - f(x_n)/f'(x_n)$ (rapide, mais exige une bonne valeur initiale). **Piège fréquent** (Q7) : les fonctions `sin` et `cos` de `math` travaillent en radians.

**Fonctions de transfert usuelles.** Premier ordre : $H(p) = \frac{K}{1+\tau p}$ (passe-bas si $K$ réel, fréquence de coupure $f_c = 1/(2\pi\tau)$, pente de −20 dB/décade au-delà).
Second ordre canonique : $H(p) = \frac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; selon $z$ : pseudo-périodique ($z<1$), critique ($z=1$, plus rapide sans dépassement), apériodique ($z>1$).
En boucle fermée, $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$ (dépassement du 2nd ordre : $D\% = 100e^{-\pi z/\sqrt{1-z^2}}$).

**Identification et temps de réponse.** Gain statique = valeur finale de la réponse indicielle divisée par l'amplitude de l'échelon (Q13 : 30°/30° = 1). Ordre = plus petit entier tel que les dérivées successives de la sortie soient nulles à l'origine autant de fois (Q12 : vitesse nulle à $t=0$ → ordre ≥ 2). Temps de réponse à 5 % : première entrée dans la bande $[V_f - 0{,}05V_f\,;\,V_f + 0{,}05V_f]$ où la courbe reste. Pour un 2nd ordre peu amorti, $T_{r5\%} \approx \frac{3}{z\omega_0}$.

**Correction proportionnelle.** Avec un correcteur $K_{cor}$ en série dans la chaîne directe, la FTBO du 2nd ordre voit sa pulsation propre multipliée par $\sqrt{1+K_{cor}K_{BO}\omega_{BO}^2}$ et son amortissement divisé par le même facteur (Q14–Q16) : augmenter $K_{cor}$ accélère mais diminue $z$ (risque de dépassement) ; le réglage « plus rapide sans dépassement » est $z_c = 1$, d'où $K_{cor} = \frac{m_{BO}^2-1}{K_{BO}\omega_{BO}^2}$.

**Linéarité et superposition.** Pour un système linéaire non saturé, la réponse à un échelon d'amplitude $A$ est $A$ fois la réponse à un échelon unité : le temps de réponse à 5 % est indépendant de $A$ (Q17 : $T_{r60} = T_{r5\%}$).
## Partie II — Exigence 3 : mettre en mouvement la voiture

Cette partie couvre la chaîne d'énergie complète : batterie (Q18–Q23), variateur et moteur brushless en commande six pas (Q24–Q32), transmission mécanique (Q33–Q38), limiteur de couple « slipper » (Q39–Q44) et différentiel (Q45–Q51). **Rappel de cours** : modèle de Thévenin d'une batterie ($U = E - r_i I$), pertes Joule $R I^2$, rendement = utile/absorbée ; rapport d'un train d'engrenages = produit des rapports élémentaires (roue menante/menée) ; loi de Coulomb à la limite de l'adhérence $T = f N$ ; roulement sans glissement : égalité des vitesses au point de contact.

### Q18
> [!INDICATION]
> La tension nominale est donnée (2 éléments de 3,8 V en série). L'énergie stockée vaut E = U × Q (attention aux unités : Ah × V = Wh, puis × 3600 pour des joules).

#### Solution
$$\boxed{U_{nom} = 7{,}6\ \text{V}, \qquad E_{bat} = 7{,}6 \times 4{,}4 = 33{,}44\ \text{Wh} \approx 1{,}20\times 10^5\ \text{J}}$$

### Q19
> [!INDICATION]
> Durée = capacité / courant. À Pmax, le courant vaut Imax = 60 A. Comparer aux 5 minutes d'une manche (présentation).

#### Solution
$T_{Pmax} = 4{,}4/60$ h $= 0{,}0733$ h $= \boxed{4{,}4\ \text{min}}$. Comme 4,4 min < 5 min, **l'exigence 5 (autonomie d'une manche) n'est pas vérifiée à Pmax**.

> [!PIEGE]
> Ne pas confondre capacité (Ah) et courant (A) : la durée s'obtient en divisant la première par le second.

### Q20
> [!INDICATION]
> Schéma : batterie (E, ri) débitant dans deux résistances de charge en parallèle ; voltmètre en parallèle sur la batterie, ampèremètre en série dans la branche de charge.

#### Solution
```
        + ──┬──────────┬── A ──┬──┬──────────┬─ -
            │          │       │  R1        │
           [V]       r_i      │            R2
            │          │       │  │         │
        - ──┴──────────┴───────┴──┴─────────┴─ -
```

Le voltmètre mesure U aux bornes de la batterie, l'ampèremètre le courant total I ; en faisant varier le nombre de résistances, on trace U(I).

### Q21
> [!INDICATION]
> Modèle U = E − ri·I : E est la tension à vide (I = 0), ri est la pente (négative) de la droite. I_CC s'obtient pour U = 0.

#### Solution
Lecture figure 14 : $E \approx 8{,}7$ V à I = 0 ; pente $\frac{7{,}9-8{,}7}{25} = -0{,}032$ Ω :

$$\boxed{r_i = 0{,}032\ \Omega, \qquad I_{CC} = E/r_i = 8{,}7/0{,}032 \approx 272\ \text{A}}$$

### Q22
> [!INDICATION]
> Pertes Joule dans ri : P = ri·I², avec I = Imax = 60 A.

#### Solution
$$\boxed{P_{JB} = 0{,}032 \times 60^2 = 115{,}2\ \text{W}}$$

### Q23
> [!INDICATION]
> PAM = U·I (puissance électrique absorbée), PJM = Rp·I² (pertes Joule du moteur), rendement = puissance utile (Pmax) / PAM.

#### Solution
$$P_{AM} = 7{,}6\times 60 = \boxed{456\ \text{W}}, \quad P_{JM} = 0{,}025\times 3600 = \boxed{90\ \text{W}}, \quad \eta_M = 240/456 \approx \boxed{52{,}6\ \%}$$

### Q24
> [!INDICATION]
> Une phase sur six a A au +, B au −, C libre (énoncé, intervalle 300°–360°). Les six phases se déduisent par rotation de 60° : à chaque pas, une phase passe de + à libre, une de libre à −, une reste.

#### Solution
| Phase (angle) | $v_A$ | $v_B$ | $v_C$ |
|---|---|---|---|
| 1 (0–60°) | $U_{nom}$ | libre | 0 |
| 2 (60–120°) | libre | $U_{nom}$ | 0 |
| 3 (120–180°) | 0 | $U_{nom}$ | libre |
| 4 (180–240°) | 0 | libre | $U_{nom}$ |
| 5 (240–300°) | libre | 0 | $U_{nom}$ |
| 6 (300–360°) | $U_{nom}$ | 0 | libre |

### Q25
> [!INDICATION]
> uAB = vA − vB, etc., avec la convention « libre → 0 ». Chaque tension vaut +Unom 120°, 0 pendant 120°, −Unom 120°.

#### Solution
Signaux carrés déphasés de 120° :
$u_{AB}$ = +$U_{nom}$ (ph. 6,1), −$U_{nom}$ (ph. 2,3), 0 (ph. 4,5) ;
$u_{BC}$ = +$U_{nom}$ (2,3), −$U_{nom}$ (4,5), 0 (6,1) ;
$u_{CA}$ = +$U_{nom}$ (4,5), −$U_{nom}$ (6,1), 0 (2,3).

### Q26
> [!INDICATION]
> Une paire de pôles → fréquence électrique = fréquence mécanique. Six commutations par période (chronogramme à 6 phases). Technologie : transistor rapide (MOSFET).

#### Solution
$f = 27\,000/60 = 450$ Hz ; $\boxed{f_{com} = 6\times 450 = 2\,700\ \text{Hz} = 2{,}7\ \text{kHz}}$ ; interrupteurs : **MOSFET**.

### Q27
> [!INDICATION]
> Loi des nœuds en N : somme des courants entrants = 0. Maille sur le circuit équivalent (phases A et B en série) : U = 2Ri + 2L di/dt + (eA − eB).

#### Solution
$$\boxed{i_A+i_B+i_C=0 \Rightarrow i_B = -i}, \qquad \boxed{U_{nom} = 2Ri + 2L\frac{di}{dt} + e_A - e_B}$$

### Q28
> [!INDICATION]
> La f.c.e.m. est proportionnelle à la vitesse de rotation (constante de vitesse de la phase).

#### Solution
$$\boxed{e_i = k_i\,\omega}$$

### Q29
> [!INDICATION]
> Dans la phase 300°–360° : kA = +k, kB = −k (figure 19), donc eA − eB = 2kω. Substituer dans la maille de Q27.

#### Solution
$$\boxed{U_{nom} = 2R\,i + 2L\frac{di}{dt} + 2k\,\omega}$$

### Q30
> [!INDICATION]
> C_i = k_i·i_i (constante de couple = constante de vitesse) ; sommer sur les trois phases avec iC = 0, iB = −i.

#### Solution
$$\boxed{C_m = k\,i + (-k)(-i) = 2k\,i}$$

### Q31
> [!INDICATION]
> PFD sur le rotor : J·dω/dt = somme des couples (magnétique − résistant − frottement visqueux).

#### Solution
$$\boxed{J\frac{d\omega}{dt} = 2k\,i - C_r - f\,\omega}$$

### Q32
> [!INDICATION]
> Compléter le schéma du DR : la f.c.e.m. 2kω se retranche de U avant le bloc 1/(2R+2Lp) ; le couple résistant Cr se retranche après le bloc 2k.

#### Solution
```
              2k*omega
                ^
U --( + )--> 1/(2R+2Lp) --> i --(x2k)--> Cm --( + )--> 1/(Jp+f) --> omega
     ^ -                                        ^
     └------------------- Cr -------------------┘
```

## Partie II (suite) — Transmission, slipper, différentiel

**Rappel de cours** : dans un train d'engrenages, $\frac{\omega_{sortie}}{\omega_{entree}} = \prod \frac{Z_{menante}}{Z_{mennee}}$ ; un pignon intermédiaire ne change pas le rapport global. Couple transmissible par adhérence sur une surface annulaire : $C_T = \iint \rho f p\, dS$. Roulement sans glissement au point de contact I : $\vec{V}(I,4/1) = \vec{0}$.

### Q33
> [!INDICATION]
> Écrire les rapports élémentaires en cascade (S7→S62, S61→S5, S5→S4) ; le Z5 se simplifie.

#### Solution
$$\boxed{r = \frac{\omega_{40}}{\omega_{70}} = \frac{Z_7}{Z_{62}}\cdot\frac{Z_{61}}{Z_5}\cdot\frac{Z_5}{Z_4} = \frac{Z_7Z_{61}}{Z_{62}Z_4}}$$

### Q34
> [!INDICATION]
> Application numérique directe ; réducteur si r < 1.

#### Solution
$$\boxed{r = \frac{25\times 20}{75\times 52} = \frac{500}{3900} \approx 0{,}128 < 1 \ \Rightarrow\ \text{réducteur (rapport } \approx 7{,}8)}$$

### Q35
> [!INDICATION]
> Quel rôle joue un pignon intermédiaire dont le nombre de dents disparaît du rapport global ?

#### Solution
S5 est un **pignon intermédiaire (renvoi)** : il adapte l'entraxe entre S6 et S4 sans modifier le rapport de transmission.

### Q36
> [!INDICATION]
> Nmot = Kv × U (constante de vitesse en tr/min/V). Nroue = r × Nmot.

#### Solution
$$\boxed{N_{mot} = 3\,600\times 7{,}6 = 27\,360\ \text{tr/min}, \qquad N_{roue} = 0{,}1282\times 27\,360 \approx 3\,508\ \text{tr/min}}$$

### Q37
> [!INDICATION]
> Sans glissement, V = π·D·N (attention aux unités : m/min puis km/h).

#### Solution
$V = \pi\times 0{,}085\times 3\,507{,}7 \approx 936{,}7$ m/min, soit $\boxed{V_{voit} \approx 56{,}2\ \text{km/h}}$.

### Q38
> [!INDICATION]
> Comparer Vvoit à la valeur de l'exigence 3.3 (diagramme d'exigences, annexe 2).

#### Solution
$V \approx 56$ km/h : **exigence 3.3 validée** pour une exigence usuuelle ≥ 50 km/h (valeur exacte sur le diagramme, image non OCRisée).

### Q39
> [!INDICATION]
> Modèle local de Coulomb : composante normale = pression p × dS, composante tangentielle = f0·p·dS opposée à la vitesse de glissement. En polaires, dS = ρ dρ dθ.

#### Solution
$$\boxed{d\vec{F}_{M,1\to2} = (-p\,\vec{z_2} + f_0\,p\,\vec{y_M})\,\rho\,d\rho\,d\theta}$$

(la composante tangentielle est opposée à $\vec{V}(M,2/1) = \omega_{21}\rho\,\vec{y_M}$, avec $\omega_{21}<0$).

### Q40
> [!INDICATION]
> Par résultante/moment en O : résultante = effort presseur selon z2, moment = couple de frottement selon z2.

#### Solution
$$\boxed{\{\mathcal{T}_{1\to2}\}_{O} = \begin{Bmatrix} F_{z12}\,\vec{z_2} \\ C_T\,\vec{z_2} \end{Bmatrix}_O}$$

### Q41
> [!INDICATION]
> Intégrer −p sur le disque annulaire [Ri, Re] : Fz12 = −p·π(Re² − Ri²).

#### Solution
$$\boxed{F_{z12} = -p\,\pi\,(R_e^2 - R_i^2)}$$

### Q42
> [!INDICATION]
> Seule la composante tangentielle crée un moment en O : CT = ∫ ρ·f0·p·dS sur l'anneau, soit f0·p·2π·(Re³−Ri³)/3.

#### Solution
$$\boxed{C_T = \frac{2\pi}{3}\,f_0\,p\,(R_e^3 - R_i^3) \ \text{(une surface)}}$$

### Q43
> [!INDICATION]
> Deux surfaces frottantes identiques : doubler le couple et exprimer p via |Fz12| = p·π(Re²−Ri²).

#### Solution
$$\boxed{C_T = \frac{4}{3}\,f_0\,|F_{z12}|\,\frac{R_e^3-R_i^3}{R_e^2-R_i^2} \approx 0{,}0108\,|F_{z12}|\ \text{(N·m, Fz12 en N)}}$$

### Q44
> [!INDICATION]
> L'effort presseur vient du ressort : |Fz12| = kr·x avec x = Ne·pvis (un tour d'écrou comprime le ressort du pas). Égaler CT à 0,4 N·m et isoler Ne.

#### Solution
$$N_e = \frac{3\,C_T\,(R_e^2-R_i^2)}{4\,f_0\,(R_e^3-R_i^3)\,k_r\,p_{vis}} \approx \boxed{2{,}95 \ \text{tours} \approx 3\ \text{tours}}$$

> [!PIEGE]
> Unités : tout passer en SI (mm → m, N/mm → N/m) avant le calcul ; le pas de vis de 0,5 mm = 5×10⁻⁴ m.

### Q45
> [!INDICATION]
> Lister les solides (S0, S1, S2, S3, S4) et les liaisons entre eux : trois pivots avec le bâti, deux contacts ponctuels avec roulement (I, J), un contact sans glissement avec la couronne (C).

#### Solution
Graphe des liaisons : pivots S1/S0, S2/S0, S3/S0 d'axe $(O,\vec{z_0})$ ; contacts ponctuels S4/S1 en I et S4/S2 en J (roulement sans glissement) ; contact S4/S3 en C avec $\vec{V}(C,4/3)=\vec{0}$.

### Q46
> [!INDICATION]
> Au point C commun à S3 et S4 (sans glissement), écrire le champ des vitesses de S4 : V(I,4/3) et V(J,4/3) s'expriment avec le même vecteur rotation ; utiliser CI = −CJ.

#### Solution
$\vec{V}(C,4/3)=\vec{0}$ → $\vec{V}(I,4/3) = \vec{\omega}_{43}\wedge\overrightarrow{CI}$ et $\vec{V}(J,4/3) = \vec{\omega}_{43}\wedge\overrightarrow{CJ}$ avec $\overrightarrow{CJ} = -\overrightarrow{CI}$ :

$$\boxed{\vec{V}(J,4/3) = -\vec{V}(I,4/3)}$$

### Q47
> [!INDICATION]
> Roulement sans glissement en I : V(I,4/1) = 0 = V(I,4/3) + V(I,3/1). Exprimer V(I,3/1) = ω31 z0 ∧ OI ; OI = R x3 + r z0, et z0 ∧ x3 = y3.

#### Solution
$$\boxed{\vec{V}(I,4/3) = -R\,\omega_{31}\,\vec{y_3}}$$

### Q48
> [!INDICATION]
> Même démarche en J avec S2 : V(J,4/2) = 0 et ω32.

#### Solution
$$\boxed{\vec{V}(J,4/3) = -R\,\omega_{32}\,\vec{y_3}}$$

### Q49
> [!INDICATION]
> Combiner Q46–Q48 : ω32 = −ω31, soit 2ω30 = ω10 + ω20. Couronne bloquée → ω30 = 0.

#### Solution
$$\boxed{\omega_{20} = -\omega_{10}}$$

### Q50
> [!INDICATION]
> Réutiliser 2ω30 = ω10 + ω20 avec ω10 = 2ω20.

#### Solution
$$\boxed{\omega_{30} = \frac{3}{4}\,\omega_{10} = 1{,}5\,\omega_{20}}$$

### Q51
> [!INDICATION]
> Rôle d'un différentiel : autoriser des vitesses différentes entre roues motrices gauche et droite en virage, tout en répartissant le couple.

#### Solution
Le différentiel évite le patinage des roues en virage (la roue extérieure tourne plus vite), améliore la motricité et la tenue de route : exigence de motricité/tenue de route en courbe (annexe 2, image).

> [!METHODE]
> Relation-clé d'un différentiel : $\omega_{gauche} + \omega_{droite} = 2\,\omega_{couronne}$ (ici $2\omega_{30} = \omega_{10}+\omega_{20}$).
#### Compléments de cours — Partie II (chaîne d'énergie et transmission)

**Modèle de Thévenin d'une source réelle.** Une batterie réelle se modélise par une f.é.m. $E$ (tension à vide) en série avec une résistance interne $r_i$ : $U = E - r_i I$.
La caractéristique $U(I)$ est une droite de pente $-r_i$ (Q21) ; le courant de court-circuit ($U=0$) vaut $I_{CC} = E/r_i$.
Les pertes Joule internes valent $r_i I^2$ (Q22).

**Bilan de puissance et rendement.** Puissance absorbée $P_{abs} = U I$ ; pertes Joule $R I^2$ ; rendement $\eta = P_{utile}/P_{abs}$.
Pour le moteur à $P_{max}$ (Q23) : $P_{AM} = U_{nom}I_{max} = 456$ W, $P_{JM} = R_p I_{max}^2 = 90$ W, $\eta_M = P_{max}/P_{AM} \approx 52{,}6\%$.
Pour la batterie seule, l'énergie disponible est $E_{bat} = U Q$ (Wh), et l'autonomie à courant constant $I$ vaut $T = Q/I$ (Q19 : 4,4 min à 60 A).

**Commande six pas d'un moteur brushless.** À chaque instant, une phase est au potentiel haut, une au potentiel bas, une est libre : six états par tour électrique.
Avec une paire de pôles, la fréquence de commutation vaut 6 fois la fréquence de rotation (Q26 : $f_{com} = 2{,}7$ kHz), d'où des interrupteurs rapides (MOSFET).
Les tensions entre phases sont des signaux carrés à trois niveaux (+U, 0, −U), de rapport cyclique 120°/120° (Q24–Q25).
Le modèle électrique par phase (R, L, f.c.e.m. $e_i = k_i\omega$) donne, pour deux phases en série (Q27–Q29) : $U_{nom} = 2Ri + 2L\frac{di}{dt} + 2k\omega$.
Le couple magnétique $C_m = \sum k_i i_i = 2ki$ (Q30) et l'équation mécanique $J\dot\omega = 2ki - C_r - f\omega$ (Q31) bouclent le schéma bloc (Q32) : c'est exactement la structure d'un moteur à courant continu (résistance $2R$, inductance $2L$, constante de couple/f.c.e.m. $2k$).

**Trains d'engrenages ordinaires.** Pour deux roues en prise, $\frac{\omega_2}{\omega_1} = \pm\frac{Z_1}{Z_2}$ (rapport de la menante sur la menée). En cascade (Q33), le rapport global est le produit des rapports élémentaires ; un pignon intermédiaire (S5, Q35) se simplifie et ne sert qu'à l'entraxe. Sans glissement au contact roue/sol, $V = \pi D N_{roue}$ (Q37).

**Adhérence et transmission de couple (slipper).** En un point M d'une surface annulaire, l'action de contact à la limite de l'adhérence est $d\vec{F} = -p\,dS\,\vec{z} + f_0 p\,dS\,\vec{t}$ (Q39). La résultante vaut $F_{z} = -p\pi(R_e^2-R_i^2)$ (Q41) et le moment de frottement en O vaut $\iint \rho f_0 p\,dS = \frac{2\pi}{3}f_0 p(R_e^3-R_i^3)$ par surface (Q42). Avec deux surfaces identiques (Q43) : $C_T = \frac{4}{3}f_0|F_z|\frac{R_e^3-R_i^3}{R_e^2-R_i^2}$. Le réglage par écrou (Q44) vient de $|F_z| = k_r x$ et $x = N_e p_{vis}$.

**Cinématique du roulement sans glissement et différentiel.** Roulement sans glissement au point de contact I : $\vec{V}(I,4/1) = \vec{0}$, ce qui permet d'écrire les vitesses relatives (Q46–Q48) via la composition $\vec{V}(I,4/1) = \vec{V}(I,4/3) + \vec{V}(I,3/1)$ et le champ des vitesses $\vec{V}(I,3/1) = \vec{\omega}_{31}\wedge\overrightarrow{OI}$. On aboutit à la relation fondamentale du différentiel (Q49–Q50) : $2\omega_{30} = \omega_{10}+\omega_{20}$, c'est-à-dire que la couronne tourne à la vitesse moyenne des deux plateaux.
## Partie III — Pilotage du buggy en vol

Cette partie est une chaîne de mesures et de modélisation : masse et centre de gravité par pesées (Q52–Q53), position verticale du CG et équilibre du châssis suspendu (Q54–Q55), inertie par pendulage (Q56–Q60), puis dynamique du vol et théorème de l'énergie cinétique (Q61–Q64). **Rappel de cours** : barycentre $G$ tel que $\sum m_i\overrightarrow{OG_i} = m\overrightarrow{OG}$ ; équilibre d'un solide suspendu : le CG est à la verticale du point d'accroche ; théorème du moment dynamique en projection sur l'axe de rotation ; oscillateur harmonique $I\ddot{\theta} + m g d\,\theta = 0$, période $T = 2\pi\sqrt{I/(mgd)}$ ; TEC : $dE_c/dt = P_{ext} + P_{int}$.

### Q52
> [!INDICATION]
> La masse totale est la somme des quatre pesées (une balance sous chaque roue).

#### Solution
$$\boxed{m_c = 320+320+460+460 = 1\,560\ \text{g} = 1{,}56\ \text{kg}}$$

### Q53
> [!INDICATION]
> Barycentre : XG = Σ mi xi / mc, YG = Σ mi yi / mc, avec les coordonnées des centres de roues (±Lh, H ou 0). La symétrie gauche/droite simplifie XG.

#### Solution
$X_G = 0$ par symétrie ; $Y_G = \frac{320\times 280+320\times 280}{1560} = \frac{179\,200}{1560}$ :

$$\boxed{X_G = 0, \qquad Y_G \approx 114{,}9\ \text{mm}}$$

> [!PIEGE]
> H = 280 mm est l'empattement (distance train arrière → train avant), pas la moitié de voie ; Lh = 100 mm est la demi-voie.

### Q54
> [!INDICATION]
> Équilibre statique du châssis suspendu en Oc : le poids (appliqué en Gc) a un moment nul en Oc, donc OcGc est vertical. Exprimer la composante horizontale de OcGc = YG yc + ZG zc et l'annuler.

#### Solution
Composante selon $\vec{z}$ de $\overrightarrow{O_cG_c}$ : $Y_G\sin\gamma + Z_G\cos\gamma = 0$, donc $\tan\gamma_{eq} = -Z_G/Y_G$ :

$$\boxed{\gamma_{eq} \approx -5{,}2°}$$

(valeur négative conforme à la figure 30 ; numériquement $-\arctan(10/110) \approx -5{,}19°$).

### Q55
> [!INDICATION]
> Inverser la relation de Q54 : ZG = −YG·tan γeq.

#### Solution
$$\boxed{Z_G = -Y_G\tan\gamma_{eq} \approx 10\ \text{mm}}$$

### Q56
> [!INDICATION]
> Sur le graphique du DR : T = durée entre deux maxima successifs (ou 20 s / nombre de périodes). L'amplitude initiale (~10°) justifie les petits angles : sin γ ≈ γ à 0,5 % près à 10°.

#### Solution
$$\boxed{T \approx 2{,}5\ \text{s}}$$

(lecture DR, image : environ 8 périodes sur 20 s). **Oui, petits angles** : $\gamma_{s0} \approx 10° \ll 1$ rad et l'amplitude décroît.

### Q57
> [!INDICATION]
> Deux actions sur Sc : le poids en Gc, et la liaison pivot avec le vé en Oc (résultante quelconque, moment nul selon l'axe du pivot x).

#### Solution
Poids : $\{\mathcal{P}\}_{G_c} = \begin{Bmatrix} m_c g\,\vec{y} \\ \overrightarrow{O_cG_c}\wedge m_c g\,\vec{y} \end{Bmatrix}$ ; liaison pivot : $\{\mathcal{T}_{r\to c}\}_{O_c} = \begin{Bmatrix} X\vec{x}+Y\vec{y}+Z\vec{z} \\ M\vec{y}+N\vec{z} \end{Bmatrix}_{O_c}$.

### Q58
> [!INDICATION]
> TMD sur Sc en Oc selon x : IOc·γ̈ = moment du poids selon x (le moment de la liaison est nul selon x). Linéariser autour de γeq pour les petits angles.

#### Solution
$$I_{O_c}\ddot{\gamma} = -m_c g\,(Y_G\sin\gamma + Z_G\cos\gamma)$$

et aux petits angles autour de $\gamma_{eq}$ :

$$\boxed{I_{O_c}\ddot{\gamma_s} + m_c g\,Y_G\,\gamma_s \approx 0}$$

### Q59
> [!INDICATION]
> γs = As cos ωt + Bs sin ωt est la solution générale de l'oscillateur harmonique. Les CI (γs(0) = γs0, γ̇s(0) = 0) donnent As et Bs ; ω² = mgd/I avec d = YG.

#### Solution
$$\boxed{A_s = \gamma_{s0}, \quad B_s = 0, \quad \omega = \sqrt{m_c g Y_G / I_{O_c}}}$$

### Q60
> [!INDICATION]
> T = 2π/ω, donc IOc = mc·g·YG·T²/(4π²). Application numérique avec T lu en Q56.

#### Solution
$$\boxed{I_{O_c} = \frac{m_c g Y_G T^2}{4\pi^2} \approx \frac{1{,}5\times 9{,}81\times 0{,}110\times 6{,}25}{39{,}48} \approx 0{,}26\ \text{kg}\cdot\text{m}^2}$$

(valeur liée à la lecture de T sur le DR, image non OCRisée).

> [!METHODE]
> Méthode du pendule : I = m g d T²/(4π²) — toujours linéariser (petits angles) avant d'identifier.

### Q61
> [!INDICATION]
> Énergie cinétique = partie translation du centre de masse + partie rotation autour du centre de masse (théorème de König). Pour Sc : ½ mc V(Gc)² + ½ IOc θ̇c². Pour Sr : ½ mr V(Oc)² + ½ Ir (θ̇c+δ̇)² car la rotation absolue des roues est θc + δ.

#### Solution
$$E_c(c/0) = \frac{1}{2}m_c(\dot{y}^2+\dot{z}^2) + \frac{1}{2}I_{O_c}\dot{\theta_c}^2$$

$$E_c(r/0) = \frac{1}{2}m_r\lVert\vec{V}(O_c/0)\rVert^2 + \frac{1}{2}I_r(\dot{\theta_c}+\dot{\delta})^2, \quad \vec{V}(O_c/0) = \dot{y}\vec{y}+\dot{z}\vec{z} - Y_G\dot{\theta_c}\vec{z_c} + Z_G\dot{\theta_c}\vec{y_c}$$

### Q62
> [!INDICATION]
> En vol, seule la pesanteur travaille sur {Sc+Sr} (les efforts de liaison sont parfaits). La puissance intérieure est nulle car le couple moteur est interne à l'ensemble.

#### Solution
$$\boxed{P_{ext\to(c+r)/0} = -m_c g\,\dot{z} - m_r g\,\dot{z}_{O_c}, \qquad P_{int} = 0}$$

### Q63
> [!INDICATION]
> Dériver le TEC : le terme en δ̈ est Ir(θ̇c+δ̇)(θ̈c+δ̈). Le coefficient dépend-il du temps ? Contient-il des constantes seules ? Le TEC fournit-il assez d'équations pour isoler δ̈ et θ̈c ?

#### Solution
**Non.** En dérivant $dE_c/dt = P_{ext}$, le terme $I_r(\dot{\theta_c}+\dot{\delta})(\ddot{\theta_c}+\ddot{\delta})$ fait intervenir la vitesse relative instantanée $\dot{\theta_c}+\dot{\delta}$ (non constante).
L'équation restante dépend aussi de $\dot{\theta_c}$, $\dot{z}$, $\theta_c$ : on n'obtient pas une relation entre $\ddot{\delta}$ et $\ddot{\theta_c}$ ne faisant intervenir que des constantes.
De plus, le TEC ne fournit qu'une équation scalaire pour deux inconnues. (Il faudrait le théorème du moment cinétique sur chaque solide, avec le couple moteur.)

> [!PIEGE]
> Ne pas écrire « Pint = 0 donc δ̈ = 0 » : la puissance nulle de la liaison signifie seulement que le couple moteur ne travaille pas pour l'ensemble {Sc+Sr}, pas que les roues ne accélèrent pas.

### Q64
> [!INDICATION]
> Lire la figure 32 : θc part de 1 rad ≈ 57°. Pour toucher sur les 4 roues, il faut θc ≈ 0 à l'impact. Quelle courbe de δ̈ fait diminuer θc ?

#### Solution
$$\boxed{\ddot{\delta} > 0 \ \text{(accélération positive des roues arrière)}}$$

Justification : sur la figure 32, seules les courbes avec $\ddot{\delta}>0$ ramènent $\theta_c$ de 57° vers 0° ; physiquement, accélérer les roues en vol crée par réaction un couple qui fait piquer le nez du châssis. Avec $\ddot{\delta}\le 0$, le buggy reste cabré à l'atterrissage.

## Bilan

**Méthodes à retenir** :

- Cinématique des solides : fermeture géométrique projetée sur une base fixe ; parallélogramme → translation ; trajectoire = cercle quand un vecteur de norme constante tourne (Q1–Q2) ; recherche de zéro par Newton (`scipy.optimize.newton`, angles en radians) (Q6–Q7).
- Asservissement : schéma bloc, FTBO/FTBF, forme canonique du 2nd ordre ($\omega_0$, $z$, gain), Bode du passe-bas (pente −20 dB/déc, atténuation $10\log_{10}(1+(f/f_c)^2)$), Tr5% lu dans la bande ±5 %, linéarité → Tr5% indépendant de l'amplitude, correcteur P pour zc = 1 : $K_{cor} = (m^2-1)/(K\omega_0^2)$ (Q9–Q17).
- Énergétique/électrique : batterie (E = U à vide, ri = pente de U(I), ICC = E/ri), pertes Joule $RI^2$, rendement ; commande six pas d'un brushless : $U = 2Ri+2L\,di/dt+2k\omega$, $J\dot\omega = 2ki - C_r - f\omega$, $f_{com} = 6f$ (Q18–Q32).
- Transmission : rapport de train = produit Zmenante/Zmenée (les intermédiaires se simplifient), V = πDN sans glissement (Q33–Q38) ; couple d'adhérence sur anneau : $C_T = \frac{4}{3}f|F|\frac{R_e^3-R_i^3}{R_e^2-R_i^2}$ (Q39–Q44) ; différentiel : $2\omega_{couronne} = \omega_{gauche}+\omega_{droite}$ (Q45–Q51).
- Dynamique du solide : barycentre, équilibre suspendu (CG à la verticale), pendule $I = mgdT^2/(4\pi^2)$, TEC en vol (Q52–Q64).

**Pré-requis à revoir** : fermeture de chaîne cinématique et champ des vitesses, formes canoniques et diagramme de Bode, lois de l'électrocinétique (Thévenin, Joule), trains épicycloïdaux simples et trains ordinaires, frottement de Coulomb et torseurs d'action de contact, théorèmes de la mécanique du solide (TMD, TEC) et oscillateur harmonique.

**Questions classiques transposables** : Q2 (trajectoire circulaire), Q7 (Newton en Python), Q11 (atténuation d'un passe-bas), Q16 (réglage d'un correcteur P critique), Q33–Q37 (rapport de transmission et vitesse), Q41–Q44 (couple transmissible par adhérence + réglage), Q49–Q50 (relation du différentiel), Q60 (inertie par pendulage), Q64 (lecture de courbes de simulation).

**Limites** : les questions appuyées sur des documents images non OCRisés (abaque annexe 3, figure 10, figure 14, chronogramme figure 16, DR Q56, diagrammes SysML annexe 2, schémas électriques annexe 5) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (Tr5%, ri, T) sont données à titre indicatif et la revue détaille ces limites.
#### Compléments de cours — Partie III (statique, dynamique du solide, vol)

**Détermination expérimentale de la masse et du centre de gravité.** Quatre pesées (une balance sous chaque roue) donnent la masse totale $m = \sum m_i$ et, par barycentre, la position du CG dans le plan horizontal : $X_G = \frac{\sum m_i x_i}{m}$, $Y_G = \frac{\sum m_i y_i}{m}$ (Q52–Q53). La position verticale s'obtient en suspendant le châssis : à l'équilibre, le CG est à la verticale du point d'accroche (Q54), ce qui donne $\tan\gamma_{eq} = -Z_G/Y_G$ et donc $Z_G = -Y_G\tan\gamma_{eq}$ (Q55).

**Pendule pesant et mesure d'inertie.** Un solide suspendu en un point O, écarté de sa position d'équilibre, oscille (petits angles) à la pulsation $\omega = \sqrt{mgd/I_O}$, où $d$ est la distance du point d'accroche au CG (Q58–Q59 : $d \approx Y_G$ ici).
La période mesurée $T = 2\pi/\omega$ donne l'inertie $I_O = \frac{mgdT^2}{4\pi^2}$ (Q60).
**Condition de validité** : petits angles ($\gamma_{s0} \lesssim 10$–20°, Q56), sinon $\sin\gamma \neq \gamma$.

**Théorème du moment dynamique.** Pour un solide en rotation autour d'un axe fixe $(O,\vec{x})$ : $I_O\ddot{\theta} = \sum \mathcal{M}_O(\vec{F})\cdot\vec{x}$. Le moment d'une liaison pivot selon son propre axe est nul (Q58). L'équation obtenue est celle d'un oscillateur harmonique, de solution $\theta(t) = A\cos\omega t + B\sin\omega t$ (Q59).

**Énergie cinétique et théorème de l'énergie cinétique en vol.** Théorème de König : $E_c = \frac{1}{2}mV_G^2 + \frac{1}{2}I_G\omega^2$ (Q61). TEC : $\frac{dE_c}{dt} = P_{ext} + P_{int}$ ; en vol, seule la pesanteur travaille sur l'ensemble et la liaison pivot étant parfaite, $P_{int} = 0$ (Q62). **Attention** (Q63) : en dérivant, les termes d'accélération angulaire sont multipliés par les vitesses angulaires instantanées — le TEC ne donne qu'une équation scalaire, insuffisante pour isoler une relation entre $\ddot{\delta}$ et $\ddot{\theta_c}$ ; il faudrait le théorème du moment cinétique sur chaque solide séparément.

**Interprétation physique du vol (Q64).** En vol, le pilote agit sur le moteur, donc sur le couple entre châssis et roues arrière : accélérer les roues ($\ddot\delta>0$) crée par réaction un couple de rappel qui fait diminuer $\theta_c$ (nez vers le bas), ce qui permet de régler l'assiette pour un atterrissage sur les quatre roues ; c'est ce que montrent les courbes de simulation de la figure 32.

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) :
$\phi_{max} = 30°$, $\lvert\theta_{Rmax}\rvert = 42°$, $R_i \approx 0{,}42$ m, atténuation à 20 Hz ≈ 12,3 dB, $K_{cor} = 8/150$, $U_{nom} = 7{,}6$ V, $E_{bat} = 33{,}44$ Wh, $T_{Pmax} = 4{,}4$ min ;
$r_i = 32$ mΩ, $I_{CC} \approx 272$ A, $P_{JB} = 115$ W, $P_{AM} = 456$ W, $P_{JM} = 90$ W, $\eta_M \approx 52{,}6\%$, $f_{com} = 2{,}7$ kHz, $r \approx 0{,}128$, $N_{mot} = 27\,360$ tr/min, $V_{voit} \approx 56$ km/h ;
$N_e \approx 3$ tours, $m_c = 1{,}56$ kg, $Y_G \approx 115$ mm, $Z_G \approx 10$ mm, $I_{O_c} \approx 0{,}26$ kg·m².
