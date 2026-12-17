# Centrale-Supélec TSI — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b5f9c35c1104585d6a62eb3e7cb023dd60cf109e#diff-f840ee6e10ed041597f5c0fecd459422d8ac0556510b68762517f5d9ec5635db) |

## Présentation du sujet

L’épreuve (4 h, calculatrice autorisée) étudie le robot suspendu CAROCA. Huit câbles déplacent et orientent une plate-forme chargée de masse maximale $616\ \mathrm{kg}$. Dans le plan médian, les câbles sont regroupés par paires en quatre câbles équivalents. Il faut distinguer la longueur d’un câble, l’effort résultant d’une paire et le couple fourni par **un** moteur.

Les 35 questions traitent successivement de la géométrie inverse, de la dynamique d’une montée verticale, du budget d’incertitude et de la mesure d’inclinaison, de l’alimentation électrique, de l’asservissement de position et de la comparaison avec un portique roulant.

## Partie I — Gestion de l’attitude de la plate-forme dans le plan médian

**I.A — Relations entre longueurs des câbles et angles d’inclinaison des câbles et de la plate-forme**

### Q1
#### Solution

Dans la base fixe du plan, $\vec u_1$ a pour composantes $(-\sin\alpha_1,\cos\alpha_1)$ et $\vec u_3$ a pour composantes $(\cos\alpha_3,\sin\alpha_3)$. La fermeture s’écrit
$$-\lambda_1\vec u_1+2\ell\vec x_4+\lambda_3\vec u_3=2L\vec x_0.$$
Ses projections sont :
$$\boxed{\lambda_1\sin\alpha_1+2\ell\cos\beta+\lambda_3\cos\alpha_3=2L}$$
$$\boxed{-\lambda_1\cos\alpha_1+2\ell\sin\beta+\lambda_3\sin\alpha_3=0}$$

**I.B — Relations entre longueurs des câbles et attitude de la plate-forme**

### Q2
#### Solution

On a $\overrightarrow{M_1G}=\ell\vec x_4-h\vec y_4$. En ajoutant $\overrightarrow{AC}=2H\vec y_0$ et $\overrightarrow{CM_1}=-\lambda_1\vec u_1$, on obtient :
$$\begin{aligned}
x&=\lambda_1\sin\alpha_1+\ell\cos\beta+h\sin\beta,\\
y&=2H-\lambda_1\cos\alpha_1+\ell\sin\beta-h\cos\beta.
\end{aligned}$$
On pose
$$\begin{aligned}
f_1(\beta)&=\ell\cos\beta+h\sin\beta,\\
f_2(\beta)&=2H+\ell\sin\beta-h\cos\beta.
\end{aligned}$$
La somme des carrés des deux projections du câble élimine $\alpha_1$ :
$$\boxed{\lambda_1=\sqrt{(x-f_1(\beta))^2+(y-f_2(\beta))^2}}$$

**I.C — Mise en place du modèle inverse**

### Q3
#### Solution

L’attitude plane a trois degrés de liberté. Hors singularité, il faut **trois longueurs indépendantes pilotées en position**. Par exemple, $\lambda_1$ et $\lambda_2$ fixent la forme du triangle $CM_1M_2$, dont le troisième côté est rigide. Il reste une rotation d’ensemble autour de $C$, fixée localement par $\lambda_3$ sur la branche d’assemblage retenue. La quatrième longueur est alors imposée par la géométrie.

On pilote le quatrième câble équivalent **en effort**. Ses deux moteurs sont commandés de manière coordonnée pour que chaque brin suive la longueur requise tout en restant sous tension.

## Partie II — Commande des moteurs pour une évolution rectiligne de la plate-forme dans le plan médian

### Q4
#### Solution

La dérivation des deux relations géométriques donne :
$$\begin{aligned}
\dot\lambda_1\sin\alpha_1+\lambda_1\dot\alpha_1\cos\alpha_1&=0,\\
\dot\lambda_1\cos\alpha_1-\lambda_1\dot\alpha_1\sin\alpha_1&=-\dot y.
\end{aligned}$$
La somme pondérée par $\sin\alpha_1$ et $\cos\alpha_1$ élimine $\dot\alpha_1$. La différence pondérée par $\cos\alpha_1$ et $\sin\alpha_1$ élimine $\dot\lambda_1$. D’où :
$$\boxed{\dot\lambda_1=-\dot y\cos\alpha_1}$$
$$\boxed{\lambda_1\dot\alpha_1=\dot y\sin\alpha_1}$$

**II.A — Étude de l’évolution dynamique**

### Q5
#### Solution

La vitesse angulaire du tambour vaut $\rho\omega_m$ en enroulement. La longueur libre diminue :
$$\boxed{\dot\lambda_1=-R\rho\omega_m}$$

### Q6
#### Solution

Les quatre rotors contribuent à l’énergie cinétique de rotation et la plate-forme est en translation. D’après Q4 et Q5, $\dot y=r\omega_m$ avec $r=R\rho/\cos\alpha_1$. Ainsi :
$$\begin{aligned}
E_c(\Sigma/R_0)&=4\,\frac12 J_m\omega_m^2+\frac12 M\dot y^2\\
&=\frac12 J_{\text{éq}}\omega_m^2.
\end{aligned}$$
$$\boxed{J_{\text{éq}}=4J_m+M\left(\frac{R\rho}{\cos\alpha_1}\right)^2}$$

### Q7
#### Solution

Les quatre puissances motrices s’ajoutent, y compris pour les moteurs dont le couple et la vitesse sont tous deux comptés négativement. Le poids développe la puissance $-Mg\dot y$ et les appuis fixes parfaits ne fournissent pas de puissance. Donc
$$\mathcal P_{\mathrm{ext}}=4C_m\omega_m-Mg\dot y=\mathcal C\omega_m,$$
avec
$$\boxed{\mathcal C=4C_m-Mg\,\frac{R\rho}{\cos\alpha_1}}$$

### Q8
#### Solution

Le théorème de l’énergie cinétique donne $\mathrm dE_c/\mathrm dt=\mathcal P_{\mathrm{ext}}$, les pertes internes étant nulles. Après dérivation, puis simplification par $\omega_m$ en mouvement :
$$J_{\text{éq}}\dot\omega_m+\tfrac12\dot J_{\text{éq}}\omega_m=4C_m-Mgr.$$
Comme $\dot r=r\tan\alpha_1\,\dot\alpha_1$, il vient
$$\boxed{C_m=\frac14\left[(4J_m+Mr^2)\dot\omega_m+Mr^2\tan\alpha_1\,\dot\alpha_1\omega_m+Mgr\right]}$$
où $r=R\rho/\cos\alpha_1$.

**II.B — Évolution du couple moteur sur une phase d’accélération / décélération de la plate-forme**

### Q9
#### Solution

**Figure B — cadre de calcul.** Soit $a_y=0{,}5\ \mathrm{m\,s^{-2}}$ la valeur absolue de l’accélération. Le sommet du triangle de vitesse est $V_{\max}=a_yT/2$ ; son aire est $d=TV_{\max}/2$. Ainsi :
$$\boxed{T=2\sqrt{d/a_y}\simeq2{,}83\ \mathrm{s}}$$
$$\boxed{V_{\max}=\sqrt{a_y d}\simeq0{,}707\ \mathrm{m\,s^{-1}}}$$

**Tracés à reporter :**

| Intervalle | $\dot y(t)$ | $y(t)$ |
|---|---|---|
| $0\le t\le T/2$ | $a_y t$ | $h+a_y t^2/2$ |
| $T/2\le t\le T$ | $a_y(T-t)$ | $h+d-a_y(T-t)^2/2$ |

La vitesse est affine sur chaque demi-intervalle et s’annule aux deux extrémités. Les deux arcs paraboliques de position ont une tangente commune de pente $V_{\max}$ à $T/2$ et des tangentes horizontales au départ et à l’arrivée.

```text
Vitesse verticale (m/s)
 0,707 |                *
       |              ** **
       |            **     **
       |           *         *
       |         **           **
       |        *               *
       |      **                 **
       |    **                     **
       |   *                         *
       | **                           **
     0 |*                               *
       ++---------------+---------------+>
        0             1,41            2,83  t (s)

Hauteur du centre G (m)
   1,5 |                           ******
       |                        ***
       |                     ***
       |                   **
       |                 **
     1 |                *
       |              **
       |            **
       |         ***
       |      ***
   0,5 |******
       ++---------------+---------------+>
        0             1,41            2,83  t (s)
```

### Q10
#### Solution

À l’équilibre, tous les termes cinétiques de Q8 disparaissent. Le couple de maintien **par moteur** est
$$\boxed{C_{m,\mathrm{stat}}=\frac{MgR\rho}{4\cos\alpha_1}}$$

### Q11
#### Solution

Posons $u=L-\ell$ et $v=2H-y-h>0$, respectivement distance horizontale et dénivelée du brin supérieur. Sa longueur est $\lambda_1=\sqrt{u^2+v^2}$ et $\cos\alpha_1=v/\lambda_1$. L’équilibre vertical impose $2F_1\cos\alpha_1=Mg$, d’où
$$\boxed{F_1=F_3=\frac{Mg}{2}\sqrt{1+\left(\frac{L-\ell}{2H-y-h}\right)^2}}$$
Il s’agit de l’effort **par câble équivalent**, résultante de deux câbles matériels dans le modèle.

## Partie III — Analyse de l’influence des différentes sources d’incertitude sur le positionnement de la plate-forme

**III.A — Analyse de deux sources d’incertitude sur le positionnement de la plate-forme**

**III.A.1 — Estimation de l’incertitude due à la résolution du codeur**

### Q12
#### Solution

Les deux voies et les deux fronts donnent $4\times2048=8192$ incréments par tour moteur. En prenant un incrément comme borne d’incertitude :
$$\boxed{\Delta\theta_{\mathrm{cod}}=\frac{360^\circ}{8192}\simeq0{,}0439^\circ}$$
Le déplacement du câble correspond à l’angle du **tambour** en radians :
$$\boxed{\Delta\lambda_{\mathrm{cod}}=R\rho\,\frac{2\pi}{8192}\simeq1{,}15\times10^{-3}\ \mathrm{mm}}$$

### Q13
#### Solution

Le jeu indiqué est déjà ramené en sortie du réducteur. Ainsi
$$\boxed{\Delta\lambda_{\text{réd}}=R\,\frac{\pi}{180}\frac{10}{60}\simeq0{,}175\ \mathrm{mm}}$$

### Q14
#### Solution

L’amplification géométrique $1/\cos\alpha_1$ est maximale en haut de course, où la dénivelée est minimale. La distance horizontale reste constante.

Avec $2H=3\ \mathrm m$ et $h=0{,}50\ \mathrm m$, on a $v=1{,}00\ \mathrm m$ à la cote $y=h+d=1{,}50\ \mathrm m$. La distance horizontale vaut $u=3{,}50-0{,}75=2{,}75\ \mathrm m$ et le facteur maximal est $\sqrt{u^2+v^2}/v\simeq2{,}93$.
$$\begin{aligned}
\Delta y_{\mathrm{cod}}&\simeq2{,}93\,\Delta\lambda_{\mathrm{cod}}\simeq0{,}00337\ \mathrm{mm},\\
\Delta y_{\text{réd}}&\simeq2{,}93\,\Delta\lambda_{\text{réd}}\simeq0{,}511\ \mathrm{mm}.
\end{aligned}$$
**Même cumulées, ces deux contributions restent très inférieures aux $10\ \mathrm{mm}$ admissibles ; leur compensation n’est pas nécessaire à ce titre.**

**III.A.2 — Estimation de l’incertitude due à l’allongement des câbles**

### Q15
#### Solution

En traction élastique linéaire uniforme, $F/S=E\,\Delta\lambda/\lambda$. Pour un diamètre $D_c=9\ \mathrm{mm}$ :
$$S=\frac{\pi D_c^2}{4}\simeq63{,}6\ \mathrm{mm^2}.$$
$$\boxed{\Delta\lambda=\frac{F\lambda}{ES}}$$

### Q16
#### Solution

Dans la montée centrée, chacun des quatre câbles matériels porteurs reprend $F_1/2$. Après doublement de cet effort individuel, l’effort de calcul vaut $F_{\mathrm{dim}}=Mg/(2\cos\alpha_1)$. Avec les notations de Q11 :
$$F_{\mathrm{dim}}\lambda_1=\frac{Mg}{2}\left(v+\frac{u^2}{v}\right).$$
Sur la course, $v$ décroît de $2$ à $1\ \mathrm m$ et reste inférieur à $u=2{,}75\ \mathrm m$. La dérivée du terme entre parenthèses par rapport à $v$ est $1-u^2/v^2<0$ : le produit, donc l’allongement, est **maximal en position haute**.

On y a $\lambda_1\simeq2{,}93\ \mathrm m$, un effort centré par câble d’environ $4{,}42\ \mathrm{kN}$ et un effort de calcul de $8{,}84\ \mathrm{kN}$. Avec $E=102{,}2\ \mathrm{GPa}$ :
$$\boxed{\Delta\lambda_{\mathrm{rdm}}=\frac{F_{\mathrm{dim}}\lambda_1}{ES}\simeq3{,}98\ \mathrm{mm}}$$
$$\boxed{\Delta y_{\mathrm{rdm}}\simeq\frac{\Delta\lambda_{\mathrm{rdm}}}{\cos\alpha_1}\simeq11{,}6\ \mathrm{mm}}$$
**La déformation seule peut dépasser la tolérance de $10\ \mathrm{mm}$ : il faut en tenir compte dans le pilotage.**

**III.B — Détection d’un défaut de positionnement**

### Q17
#### Solution

À conditions initiales nulles, la figure 7 donne
$$p\widehat\Theta=\Omega_{\mathrm{gyro}}+K_f(\Theta_{\mathrm{acc}}-\widehat\Theta).$$
En regroupant les termes en $\widehat\Theta$, on identifie :
$$\boxed{H_a(p)=\frac{K_f}{p+K_f}}$$
$$\boxed{H_g(p)=\frac{1}{p+K_f}}$$

### Q18
#### Solution

L’entrée de $H_1$ est l’angle $\Theta_{\mathrm{gyro}}=\Omega_{\mathrm{gyro}}/p$. Il faut donc $H_1=pH_g$ et $H_2=H_a$. Avec $\tau_f=1/K_f$ :
$$\boxed{H_1(p)=\frac{\tau_f p}{1+\tau_f p}}$$
$$\boxed{H_2(p)=\frac{1}{1+\tau_f p}}$$
La constante de temps est en secondes, la pulsation de cassure $\omega_f=K_f$ en $\mathrm{rad\,s^{-1}}$. Les gains de bande passante sont unitaires et sans dimension. On vérifie $H_1+H_2=1$.

### Q19
#### Solution

Pour $s=\omega/K_f$, les gains réels en décibels sont :
$$\begin{aligned}
G_1&=20\log_{10}s-10\log_{10}(1+s^2),\\
G_2&=-10\log_{10}(1+s^2).
\end{aligned}$$

| Courbe | Asymptote pour $s<1$ | Asymptote pour $s>1$ | Gain réel à $s=1$ |
|---|---|---|---|
| $H_1$ | $20\log_{10}s$, pente $+20\ \text{dB/décade}$ | $0\ \mathrm{dB}$ | $-3{,}01\ \mathrm{dB}$ |
| $H_2$ | $0\ \mathrm{dB}$ | $-20\log_{10}s$, pente $-20\ \text{dB/décade}$ | $-3{,}01\ \mathrm{dB}$ |

Les courbes réelles, arrondies sous les asymptotes, se coupent à $\omega=K_f$. **$H_1$ est un passe-haut sur l’angle gyrométrique ; $H_2$ est un passe-bas sur l’angle accélérométrique.**

Les points `.` figurent les asymptotes, les étoiles `*` les courbes réelles et les `x` les portions confondues à l’échelle du tracé.

```text
Gain de H1 (passe-haut) (dB)
     0 |                ......xxxxxxxxxxx
       |               .  ****
    -3 |             ..***
       |            . *
       |           .**
       |          x*
    -9 |         x
       |        x
       |      xx
       |     x
   -15 |    x
       |   x
       | .x
       |x*
   -21 |
       ++---------------+---------------+>
        0,1             1              10  ω/K_f (log)

Gain de H2 (passe-bas) (dB)
     0 |xxxxxxxxxxx......
       |           ****  .
    -3 |               ***..
       |                  * .
       |                   **.
       |                     *x
    -9 |                       x
       |                        x
       |                         xx
       |                           x
   -15 |                            x
       |                             x
       |                              x.
       |                               *x
   -21 |
       ++---------------+---------------+>
        0,1             1              10  ω/K_f (log)
```

### Q20
#### Solution

L’équation temporelle est $\dot{\hat\theta}=\omega_{\mathrm{gyro}}+K_f(\theta_{\mathrm{acc}}-\hat\theta)$. Pour obtenir exactement la forme demandée avec les mesures à l’indice $n$, on écrit
$$\frac{\hat\theta_n-\hat\theta_{n-1}}{T_e}=\omega_{\mathrm{gyro},n}+K_f(\theta_{\mathrm{acc},n}-\hat\theta_n).$$
Il vient
$$\hat\theta_n=\mathcal A(\hat\theta_{n-1}+T_e\omega_{\mathrm{gyro},n})+\mathcal B\theta_{\mathrm{acc},n},$$
avec
$$\boxed{\mathcal A=\frac{1}{1+K_fT_e}}$$
$$\boxed{\mathcal B=\frac{K_fT_e}{1+K_fT_e}=1-\mathcal A}$$

**Précision de discrétisation.** Cette différence arrière est un Euler implicite, résolu explicitement. L’Euler explicite strict donnerait
$$\hat\theta_n=(1-K_fT_e)\hat\theta_{n-1}+T_e\omega_{\mathrm{gyro},n-1}+K_fT_e\theta_{\mathrm{acc},n-1}.$$
Au premier ordre en $T_e$, la forme demandée peut aussi être employée avec $\mathcal A=1-K_fT_e$ et $\mathcal B=K_fT_e$ ; elle n’est pas l’identité exacte d’Euler explicite.

### Q21
#### Solution

**Figure C — compléments aux pointillés**, avec les poids rationnels de Q20. L’horloge est en microsecondes et `Tau` en secondes.

```text
Définition du filtre
    A = 1 / (1 + Kf * Te * 1e-6)
    B = 1 - A

Attente → Traitement
    when(Dt >= Te)

Traitement
    Angle_X = A * (Angle_X + Te * 1e-6 * GyrX) + B * AccX
    Angle_Y = A * (Angle_Y + Te * 1e-6 * GyrY) + B * AccY
    Angle_Z = A * (Angle_Z + Te * 1e-6 * GyrZ) + B * AccZ
```

Le pas de calcul est $T_e=2\ \mathrm{ms}$. Avec $K_f=10\ \mathrm{s^{-1}}$, on obtient $A\simeq0{,}98039$ et $B\simeq0{,}01961$. Les variables `AccX`, `AccY`, `AccZ` représentent les **angles** issus du traitement accélérométrique, selon la légende de la figure C.

## Partie IV — Étude de l’exigence « fournir l’énergie électrique aux moteurs »

**IV.A — Détermination de la tension d’alimentation du moteur synchrone**

### Q22
#### Solution

Pour $\psi=0$ ou $\pi$, $|\cos\psi|=1$ : **la valeur absolue du couple est maximale à courant donné**. Pour un couple imposé, le courant et les pertes Joule sont minimaux.

Avec $\omega_m$ en abscisse, $C_m$ en ordonnée et la loi **algébrique donnée** $C_m=k_tI_s\cos\psi$ sur un axe fixe :

| $\psi$ | Signe du couple | $\omega_m>0$ | $\omega_m<0$ |
|---|---|---|---|
| $0$ | positif | I, moteur | II, freinage |
| $\pi$ | négatif | IV, freinage | III, moteur |

Si le déphasage est au contraire **référencé à la f.é.m. effective dans chaque sens de marche**, c’est la puissance $C_m\omega_m=3EI_s\cos\psi$ qui a le signe du cosinus, $E$ étant alors une valeur efficace positive. Dans cette convention, « en phase » désigne les quadrants moteurs I et III, « en opposition » les quadrants générateurs II et IV. Les deux lectures coïncident pour la rotation positive étudiée ensuite.

### Q23
#### Solution

En convention récepteur :
$$\underline V_s=\underline E+R_s\underline I_s+j\omega L_c\underline I_s.$$

Diagramme de Fresnel pour $\psi=0$, avec le courant pour référence : $\overrightarrow{OA}$ représente $\underline E$, $\overrightarrow{AB}$ la chute résistive, $\overrightarrow{BC}$ la chute inductive et $\overrightarrow{OC}$ la tension résultante.

```text
                           C
                        ↗  ↑
                    V_s    │ ω L_c I_s
                  ↗        │
 O ─────────────→ A ─────→ B     axe de I_s
          E          R_s I_s
```

$$\boxed{V_s=\sqrt{(E+R_s I_s)^2+(\omega L_c I_s)^2}}$$

### Q24
#### Solution

La fréquence de rotation est $n=60\omega_m/(2\pi)\simeq2144\ \mathrm{tr\,min^{-1}}$. La tension à vide de $134\ \mathrm V$ est donnée **entre phases** pour $1000\ \mathrm{tr\,min^{-1}}$. Avec l’étoile et quatre paires de pôles :
$$\begin{aligned}
E&=\frac{134}{\sqrt3}\frac{n}{1000}\simeq165{,}9\ \mathrm V,\\
I_s&=\frac{C_m}{k_t}\simeq2{,}25\ \mathrm A,\\
f&=\frac{4\omega_m}{2\pi}\simeq142{,}9\ \mathrm{Hz}.
\end{aligned}$$
Le bilan de conversion électromécanique à $\psi=0$ donne $3EI_s=C_m\omega_m$. Il confirme $E\simeq166\ \mathrm V$ avec les constantes constructeur arrondies.

Avec $\omega=4\omega_m=898\ \mathrm{rad\,s^{-1}}$, les chutes résistive et inductive valent respectivement $2{,}55$ et $24{,}3\ \mathrm V$. Q23 donne :
$$\boxed{V_s\simeq170{,}1\ \mathrm V}$$
$$\boxed{U_s=\sqrt3\,V_s\simeq295\ \mathrm V}$$

**IV.B — Analyse de la tension délivrée par le variateur**

### Q25
#### Solution

En régime périodique établi, la tension moyenne aux bornes d’une inductance de lissage en série est nulle, car le courant retrouve sa valeur après une période. Il n’y a donc pas de chute moyenne dans la liaison continue idéale entre tension redressée et bus lissé :
$$\boxed{U_0=\langle u_{\mathrm{red}}\rangle=\frac{3\sqrt2}{\pi}U_r}$$
Au réseau minimal, $U_r=0{,}90\times400=360\ \mathrm V$. Le bus fournit alors environ $486\ \mathrm V$, soit un fondamental entre phases disponible de $0{,}67\times486\simeq326\ \mathrm V$. **Même à la tolérance basse du réseau, $326>295$ : la tension est suffisante.**

**IV.C — Justification de la présence de la résistance de freinage $R_F$**

### Q26
#### Solution

En descente freinée, le moteur peut fonctionner en génératrice et renvoyer de l’énergie vers le bus continu. Le pont de diodes de la figure 9 bloque le retour vers le réseau. Le transistor $T_F$ met alors en circuit la résistance $R_F$, qui **dissipe l’excédent par effet Joule et limite la tension du bus**.

### Q27
#### Solution

Pour une descente entre deux états de même énergie cinétique, l’énergie récupérable est la diminution d’énergie potentielle. Par moteur :
$$\boxed{W_{\text{réc}}=\frac M4\,g d=154\times9{,}81\times1\simeq1{,}51\ \mathrm{kJ}}$$
Pour l’ensemble des quatre moteurs porteurs, cela représente $6{,}04\ \mathrm{kJ}$.

### Q28
#### Solution

Le bus est initialement à $540\ \mathrm V$ et ne doit pas dépasser $594\ \mathrm V$. L’énergie **supplémentaire** stockable est
$$\boxed{\Delta W_C=\tfrac12 C(594^2-540^2)\simeq61{,}2\ \mathrm J}$$
Le condensateur contient alors $353\ \mathrm J$ au total, contre $292\ \mathrm J$ initialement. La réserve de $61{,}2\ \mathrm J$ est très inférieure aux $1510\ \mathrm J$ récupérables par moteur : **la résistance de freinage est nécessaire** dans cette architecture.

## Partie V — Étude de l’asservissement de la longueur d’un câble pour gérer le mouvement

### Q29
#### Solution

Le premier ordre a son gain à $-3\ \mathrm{dB}$ du gain statique pour $\omega\tau=1$. Avec $f_c=200\ \mathrm{Hz}$ :
$$\boxed{\tau=\frac{1}{2\pi f_c}\simeq7{,}96\times10^{-4}\ \mathrm s=796\ \mathrm{\mu s}}$$

### Q30
#### Solution

On a $\varepsilon=K_a\theta_c-c\theta$. Pour que $\varepsilon=0$ entraîne $\theta=\theta_c$ pour toute consigne, il faut
$$\boxed{K_a=c=1304\ \mathrm{point\,rad^{-1}}}$$
Alors $\varepsilon=c\mu$.

### Q31
#### Solution

**Figure D.** Le produit des blocs de la boucle, capteur compris, donne
$$\boxed{H_{\mathrm{bo}}(j\omega)=\frac{K}{j\omega(1+j\tau\omega)}}$$
avec $K=abc\simeq1777\ \mathrm{s^{-1}}$ et $\omega_b=1/\tau\simeq1256\ \mathrm{rad\,s^{-1}}$.

Le gain asymptotique vaut $20\log_{10}(K/\omega)$ avant la cassure et $20\log_{10}(K\omega_b/\omega^2)$ après. Les pentes sont $-20$ puis $-40\ \text{dB/décade}$. **À la cassure : gain asymptotique $+3{,}01\ \mathrm{dB}$ ; gain réel pratiquement $0\ \mathrm{dB}$.**

$$\begin{aligned}
G(\omega)&=20\log_{10}(K/\omega)-10\log_{10}(1+\tau^2\omega^2),\\
\varphi(\omega)&=-90^\circ-\arctan(\tau\omega).
\end{aligned}$$
La phase a pour asymptotes $-90^\circ$ et $-180^\circ$ ; l’approximation linéaire raccorde ces niveaux de $\omega_b/10$ à $10\omega_b$. Points du tracé réel, avec l’arctangente en degrés :

| $\omega$ ($\mathrm{rad\,s^{-1}}$) | Gain ($\mathrm{dB}$) | Phase (°) |
|---:|---:|---:|
| $10$ | $45{,}0$ | $-90{,}5$ |
| $100$ | $25{,}0$ | $-94{,}6$ |
| $1000$ | $2{,}86$ | $-128{,}5$ |
| $1256$ | $0{,}00$ | $-135$ |
| $10^4$ | $-33{,}1$ | $-172{,}8$ |
| $10^5$ | $-73{,}0$ | $-179{,}3$ |

Les points `.` figurent les asymptotes, les étoiles `*` les courbes réelles et les `x` les portions confondues à l’échelle du tracé.

```text
Gain (dB)
       |xx
    40 |  xxx
       |     xx
       |       xxx
       |          xxx
    20 |             xxx
       |                xx
       |                  xxx
       |                     xx.
     0 |                       *.
       |                        *x
       |                          xx
       |                            x
   -20 |                             xx
       |                               x
       |                                x
       |                                 xx
   -40 |                                   x
       |                                    x
       |                                     xx
       |                                       x
   -60 |                                        xx
       |                                          x
       |                                           x
       |                                            x
       ++----------+----------+----------+----------+>
        10^1     10^2       10^3       10^4       10^5  ω (rad/s, log)

Phase (°)
   -90 |xxxxxxxxx....
       |         ****x
       |              xx
  -105 |                x*
       |                 .*
       |                  .*
  -120 |                   .x
       |                     x
       |                      x
  -135 |                       x
       |                        x
       |                         x.
  -150 |                          *.
       |                           *.
       |                            *.
  -165 |                             *x.
       |                               *x
       |                                 x*****
  -180 |                                  .....xxxxxx
       ++----------+----------+----------+----------+>
        10^1     10^2       10^3       10^4       10^5  ω (rad/s, log)
```

### Q32
#### Solution

Le gain réel passe par $0\ \mathrm{dB}$ vers $1{,}26\times10^3\ \mathrm{rad\,s^{-1}}$, où la phase vaut environ $-135^\circ$. Ainsi
$$\boxed{M_\varphi=180^\circ+\varphi(\omega_{0\,\mathrm{dB}})\simeq45^\circ}$$
**Le préréglage $a=43{,}4\ \mathrm{mV\,point^{-1}}$ convient.**

### Q33
#### Solution

Puisque $\varepsilon=c\mu$, la chaîne directe donne $\Theta=H_{\mathrm{bo}}\mu$. En reportant dans $\mu=\Theta_c-\Theta$ :
$$\boxed{\mu(p)=\frac{\Theta_c(p)}{1+H_{\mathrm{bo}}(p)}}$$

### Q34
#### Solution

Le dénominateur en boucle fermée est $\tau p^2+p+K$, stable puisque ses trois coefficients sont positifs. Le théorème de la valeur finale s’applique à l’erreur. Pour l’échelon, l’intégrateur de boucle donne
$$\boxed{\mu_p=\lim_{p\to0}\frac{\theta_0}{1+H_{\mathrm{bo}}(p)}=0}$$
Pour la rampe $\Theta_c(p)=\omega_0/p^2$ :
$$\boxed{\mu_v=\lim_{p\to0}\frac{\omega_0}{p(1+H_{\mathrm{bo}}(p))}=\frac{\omega_0}{abc}}$$
C’est une **erreur d’angle** : $\mu_v/\omega_0=1/K\simeq5{,}63\times10^{-4}\ \mathrm s$. Pour une pente unitaire en $\mathrm{rad\,s^{-1}}$, elle vaut $5{,}63\times10^{-4}\ \mathrm{rad}$.

**L’exigence statique est satisfaite.** Pour une rampe de pente non nulle, la référence du critère relatif est l’angle commandé $\theta_c(t)=\omega_0t$. En régime établi,
$$\frac{|\mu_v|}{|\theta_c(t)|}=\frac{1}{Kt}\simeq\frac{5{,}63\times10^{-4}\ \mathrm s}{t}.$$
Ce rapport tend vers zéro. **En régime établi, il est inférieur à $0{,}1\,\%$ dès que $t>0{,}563\ \mathrm s$ environ.**

## Partie VI — Synthèse

### Q35
#### Solution

**Figure E — tableau à compléter.**

| Critères | Robot à câbles | Robot portique |
|---|---|---|
| Nombre de degrés de liberté du robot | 6 | 3 |
| Performances dynamiques en translation | Élevées | Moindres |
| Coût de l’infrastructure génie civil | Faible | Élevé |
| Facilité de pilotage manuel | Difficile | Facile |

## Bilan

Sur la montée de $1\ \mathrm m$, le profil prescrit respecte les limites de vitesse et d’accélération. L’incertitude verticale due au jeu est voisine de $0{,}51\ \mathrm{mm}$ ; celle due à l’élasticité peut atteindre $11{,}6\ \mathrm{mm}$ et justifie une compensation. Le réseau permet d’alimenter les moteurs, mais le bus ne peut absorber seul l’énergie d’une descente. Le réglage de position donne une marge de phase voisine de $45^\circ$ et une erreur statique nulle. Cela valide la boucle angulaire dans son modèle, non la précision géométrique de la plate-forme sans correction de l’allongement des câbles.
