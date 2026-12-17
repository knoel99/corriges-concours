# CCINP TSI — Modélisation 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation du concours CCINP, filière TSI, session 2016 (jeudi 5 mai, 8 h – 11 h, calculatrices autorisées). Le sujet, « Génération de vagues dans un bassin », étudie la « boule à vagues » de la société Wow Company : un dispositif sphérique immergé qui crée et entretient des vagues dans un bassin, déplacé au-dessus de l'eau par un chariot et un treuil avant sa mise à l'eau. Il comporte **quatre parties et 41 questions** :

- **Partie I** : présentation du dispositif (aucune question) ;
- **Partie II — mise à l'eau de la boule** (Q1–Q18), en deux temps : **II.1 (Q1–Q9)** estimation du coefficient de frottement visqueux $b$ à partir d'un essai en oscillations libres (pendule pesant amorti) ; **II.2 (Q10–Q18)** mouvement forcé par les quatre phases du chariot et vérification des deux critères de mise en place (amplitude < 5°, position à ± 10 cm) ;
- **Partie III — temps réel d'utilisation** (Q19–Q29) : chaîne de Markov à trois états (arrêt, réparation, fonctionnement), spectre, forme explicite de $f_n$ et position stable ;
- **Partie IV — commande de la boule** (Q30–Q41) : mécanisme bielle-manivelle et effort d'excitation (Q30–Q31), poussée d'Archimède sur la sphère et linéarisation (Q32–Q37), puis modèle masse-ressort à retard, transformée de Laplace et lecture du diagramme de gain (Q38–Q41).

**Notions mobilisées** : théorème de la puissance cinétique, pendule amorti et régimes (pseudo-périodique), DL, équations différentielles linéaires du second ordre, chaînes de Markov et diagonalisation, fermeture géométrique d'un mécanisme, calcul intégral d'un volume de révolution (disques), linéarisation d'une force, transformée de Laplace (retard) et fonction de transfert.

**Difficulté et gestion du temps** : 3 h pour 41 questions, moins de 4,5 minutes par question en moyenne — avancer sans s'arrêter. Questions rapides et sûres : Q1–Q6, Q11–Q15, Q19–Q26, Q30, Q32–Q34, Q38–Q39. Questions de lecture graphique (Q7, Q16–Q18, Q40) : répondre par la méthode même si la valeur lue est approchée.

**Limite de la source** : extraction texte sans OCR des courbes ; les figures 5, 7, 8 et 14 ne donnent pas de valeurs précises. Pour les questions appuyées sur ces figures, la méthode est donnée, la réponse déductible du texte est indiquée, et la limite est signalée (voir la revue).

## Partie II — Étude de la phase précédant la mise à l'eau de la boule à vagues

Cette partie modélise la boule suspendue au chariot immobile comme un **pendule pesant amorti** (II.1), puis étudie le **mouvement forcé** lorsque le chariot se déplace en quatre phases (II.2). **Rappels de cours** : théorème de la puissance cinétique $\frac{dE_c}{dt} = P_{ext} + P_{int}$ ; énergie cinétique d'une masse ponctuelle en rotation autour d'un axe fixe : $E_c = \frac{1}{2} m d^2 \dot\theta^2$ ; équation du pendule amorti $m d^2 \ddot\theta + b\dot\theta + mgd\sin\theta = 0$ ; après linéarisation, équation caractéristique $r^2 + \frac{b}{md^2}r + \frac{g}{d} = 0$, de discriminant $\Delta = \frac{b^2 - 4m^2d^3g}{m^2d^4}$ : régime pseudo-périodique si $\Delta < 0$, avec $r = \mu \pm i\omega$.

**II.1 — Estimation du coefficient de frottement visqueux b** (données : $m = 160$ kg, $d = 3{,}00$ m, $g = 9{,}81$ m·s⁻² ; couple de frottement $\vec{C}_f = -b\dot\theta\,\vec{z}$ ; chariot immobile pendant l'essai).

### Q1
> [!INDICATION]
> Appliquer le théorème de la puissance cinétique au solide {câble ; boule} en rotation autour de l'axe fixe (A, z⃗) : écrire dE_c/dt = somme des puissances.

> [!INDICATION]
> Quels sont les efforts extérieurs ? La liaison pivot en A est parfaite : que vaut sa puissance ?

#### Solution
Loi de la puissance cinétique dans le référentiel galiléen R0 :

$$
\frac{dE_c(\{c;b\}/0)}{dt} = P_{ext\to\{c;b\}} + P_{int}
$$

Les efforts intérieurs (liaison pivot parfaite en A) ont une puissance nulle, donc $P_{int} = 0$ et :

$$
\frac{dE_c}{dt} = P(\text{pesanteur}) + P(\text{frottements visqueux})
$$

> [!METHODE]
> Dès qu'un solide tourne autour d'un axe fixe, le théorème de la puissance cinétique (ou le théorème du moment cinétique) fournit l'équation du mouvement sans passer par les inconnues de liaison.

### Q2
> [!INDICATION]
> Le point A est fixe dans R0 et AG⃗ = −d y⃗ : dériver AG⃗ dans R0 en utilisant la base tournante (x⃗, y⃗, z⃗).

> [!INDICATION]
> La dérivée de y⃗ dans R0 fait intervenir θ̇ et x⃗ ; en déduire V⃗_G puis E_c = ½ m ‖V⃗_G‖².

#### Solution
$$\vec{V}_{G/0} = \frac{d\overrightarrow{AG}}{dt}\Big/_{R0} = d\,\dot{\theta}(t)\,\vec{x}$$

$$
\boxed{\vec{V}_{G/0} = d\,\dot{\theta}(t)\,\vec{x}}
$$

La boule étant assimilée à une masse ponctuelle $m$ en G :

$$
\boxed{E_c = \frac{1}{2}\,m\,d^2\,\dot{\theta}^{\,2}}
$$

### Q3
> [!INDICATION]
> Puissance d'une force = F⃗ · V⃗ du point d'application ; puissance d'un couple = C⃗ · ω⃗. Calculer chaque terme.

> [!INDICATION]
> Attention au signe : x⃗ · y⃗0 = sin θ, et le couple de frottement s'oppose à la rotation.

#### Solution
Puissance de la pesanteur :

$$
P_g = m\vec{g}\cdot\vec{V}_{G/0} = -m\,g\,d\,\dot{\theta}\,\sin\theta
$$

Puissance du couple de frottement visqueux ($\vec{\omega}_{/0} = \dot{\theta}\,\vec{z}$) :

$$
P_f = \vec{C}_f\cdot\vec{\omega}_{/0} = -b\,\dot{\theta}^{\,2}
$$

Puissance de la liaison pivot en A : nulle car $\vec{V}_{A/0} = \vec{0}$ :

$$
P_{liaison} = 0
$$

> [!PIEGE]
> Ne pas oublier le terme en $\dot\theta^2$ des frottements : la puissance d'un couple visqueux est toujours négative.

### Q4
> [!INDICATION]
> Écrire dE_c/dt = P_g + P_f, puis diviser par θ̇ (justifier la division : θ est C², l'équation se prolonge par continuité).

#### Solution
$\frac{dE_c}{dt} = m\,d^2\,\dot{\theta}\,\ddot{\theta}$ et :

$$
m\,d^2\,\dot{\theta}\,\ddot{\theta} = -m\,g\,d\,\dot{\theta}\,\sin\theta - b\,\dot{\theta}^{\,2}
$$

Après division par $\dot{\theta}$ :

$$
\boxed{m\,d^2\,\ddot{\theta} + b\,\dot{\theta} + m\,g\,d\,\sin\theta = 0}
$$

### Q5
> [!INDICATION]
> DL de sin θ et cos θ à l'ordre 1 en 0 : quelles sont les approximations ?

#### Solution
Aux petits angles, $\sin\theta \approx \theta$ et $\cos\theta \approx 1$ (DL à l'ordre 1 en 0) ; l'équation de Q4 devient :

$$
\boxed{m\,d^2\,\ddot{\theta} = -m\,g\,d\,\theta - b\,\dot{\theta}}
$$

soit la forme (1) de l'énoncé.

### Q6
> [!INDICATION]
> Chercher les solutions sous la forme θ(t) = e^{rt} : quelle équation du second degré obtient-on ? Exprimer son discriminant.

#### Solution
L'équation caractéristique est :

$$
\boxed{m\,d^2\,r^2 + b\,r + m\,g\,d = 0}
$$

de discriminant :

$$
\boxed{\Delta = b^2 - 4\,m^2\,d^3\,g}
$$

### Q7
> [!INDICATION]
> Quel régime reconnaît-on sur la figure 5 (oscillations amorties) ? Quel est alors le signe du discriminant ?

> [!INDICATION]
> En déduire l'inégalité sur b, puis la valeur maximale de b (expression littérale, puis application numérique).

#### Solution
La figure 5 montre des oscillations amorties, de forme pseudo-périodique : les racines sont complexes conjuguées, donc $\Delta < 0$, soit $b^2 < 4m^2d^3g$. D'où :

$$
\boxed{b < b_{max} = 2\,m\,d\,\sqrt{g\,d}}
$$

$$
b_{max} = 2\times160\times3{,}00\times\sqrt{9{,}81\times3{,}00} \approx 5\,208\ \text{N·m·s}
$$

$$
\boxed{b_{max} \approx 5{,}2\times10^{3}\ \text{N·m·s}}
$$

> [!METHODE]
> Régime pseudo-périodique ⇔ Δ < 0 : c'est le critère rapide pour borner un coefficient d'amortissement à partir d'une courbe expérimentale.

### Q8
> [!INDICATION]
> Réécrire (1) sous la forme θ̈ − 2μθ̇ + (ω²+μ²)θ = 0 avec μ = −b/(2md²) et ω = √(−b²+4m²d³g)/(2md²) ; racines μ ± iω.

> [!INDICATION]
> Solution générale e^{μt}(A cos ωt + B sin ωt) ; conditions initiales θ(0) = θ0, θ̇(0) = 0 pour fixer A et B.

#### Solution
Avec $\mu = -\frac{b}{2md^2} < 0$ et $\omega^2 = \frac{-b^2+4m^2d^3g}{4m^2d^4}$, les racines sont $\mu \pm i\omega$. La solution générale est $\theta(t) = e^{\mu t}(A\cos\omega t + B\sin\omega t)$ ; $\theta(0) = \theta_0$ donne $A = \theta_0$, et $\dot{\theta}(0) = 0$ donne $\mu A + \omega B = 0$, soit $B = -\frac{\mu\theta_0}{\omega}$ :

$$
\boxed{\theta(t) = \theta_0\,e^{\mu t}\left(\cos\omega t - \frac{\mu}{\omega}\sin\omega t\right)}
$$

> [!PIEGE]
> Le signe de μ : comme b > 0, μ < 0 et l'exponentielle décroît bien (amortissement).

### Q9
> [!INDICATION]
> Quelles valeurs l'angle θ atteint-il sur les figures 5 et 7 ? La linéarisation sin θ ≈ θ y est-elle valable pour de telles amplitudes ?

#### Solution
Sur les figures 5 et 7, l'angle atteint $\pm 30°$ : ce n'est pas un petit angle, donc le DL $\sin\theta \approx \theta$ (erreur relative ≈ θ²/6 ≈ 14 % à 30°) n'est plus valable. C'est la **linéarisation du modèle**, valable seulement aux petits angles, qui explique l'écart entre les mesures et la courbe issue de l'équation (1) ; un frottement réel non purement visqueux peut aussi contribuer.

> [!METHODE]
> Toujours vérifier le domaine de validité d'une linéarisation : comparer l'amplitude réelle à la plage des petits angles (quelques degrés).

**II.2 — Vérification du critère d'amplitude maximale et détermination du temps de stabilisation.** L'équation du mouvement forcé (chariot d'accélération $\ddot{\lambda}$) est :

$$
m\,d^2\,\ddot{\theta} + m\,g\,d\,\sin\theta + b\,\dot{\theta} = -m\,d\,\ddot{\lambda}\cos\theta \tag{2}
$$

**Rappel de cours** : la vitesse du chariot a un profil en trapèze (accélération constante, palier, décélération constante de même durée, arrêt) ; l'accélération $\ddot\lambda$ n'intervient que dans le second membre. En phase 1, après linéarisation ($\sin\theta\approx\theta$, $\cos\theta\approx1$) : $1440\ddot\theta + 1500\dot\theta + 4710\theta = -384$.

### Q10
> [!INDICATION]
> Tracer λ̇(t) : montée linéaire, palier, descente linéaire symétrique (t3 − t2 = t1), puis zéro. Légender les axes et les temps t1, t2, t3.

#### Solution
Profil en trapèze :

```text
 λ̇
 ^
 |      λ̇max  ______________
 |            /|             |\
 |           / |             | \
 |          /  |             |  \
 |         /   |             |   \
 +--------/----+-------------+----+----> t
          0    t1            t2   t3
```

### Q11
> [!INDICATION]
> Sur chaque phase, λ̇ est affine (ou constante) ; utiliser λ̇(0) = 0, λ̇(t1) = λ̇max, λ̇(t3) = 0 et t3 − t2 = t1.

#### Solution
- Phase 1, $t\in[0;t_1]$ : $\dot{\lambda}(t) = \dot{\lambda}_{max}\,\dfrac{t}{t_1}$
- Phase 2, $t\in[t_1;t_2]$ : $\dot{\lambda}(t) = \dot{\lambda}_{max}$
- Phase 3, $t\in[t_2;t_3]$ : $\dot{\lambda}(t) = \dot{\lambda}_{max}\,\dfrac{t_3-t}{t_1}$
- Phase 4, $t\geq t_3$ : $\dot{\lambda}(t) = 0$

### Q12
> [!INDICATION]
> Dériver les expressions de Q11 phase par phase.

#### Solution
- Phase 1 : $\ddot{\lambda} = \dfrac{\dot{\lambda}_{max}}{t_1}$
- Phase 2 : $\ddot{\lambda} = 0$
- Phase 3 : $\ddot{\lambda} = -\dfrac{\dot{\lambda}_{max}}{t_1}$
- Phase 4 : $\ddot{\lambda} = 0$

### Q13
> [!INDICATION]
> Équation homogène 1440θ̈ + 1500θ̇ + 4710θ = 0 : équation caractéristique, discriminant, racines (valeurs approchées acceptables).

> [!INDICATION]
> Mettre la solution sous la forme e^{μt}(A cos ωt + B sin ωt).

#### Solution
Soit $\ddot{\theta} + \frac{25}{24}\dot{\theta} + \frac{157}{48}\theta = 0$. Équation caractéristique $r^2 + \frac{25}{24}r + \frac{157}{48} = 0$, de discriminant :

$$
\Delta = \left(\frac{25}{24}\right)^2 - 4\times\frac{157}{48} = -\frac{6911}{576} < 0
$$

Racines $r = -\frac{25}{48} \pm i\frac{\sqrt{6911}}{48} \approx -0{,}521 \pm 1{,}732\,i$. Solution sans second membre :

$$
\boxed{\theta_h(t) = e^{-0{,}521\,t}\left(A\cos(1{,}732\,t) + B\sin(1{,}732\,t)\right)}
$$

### Q14
> [!INDICATION]
> Chercher une solution particulière constante θp : remplacer dans l'équation avec second membre.

#### Solution
$4710\,\theta_p = -384$, donc :

$$
\boxed{\theta_p = -\frac{384}{4710} = -\frac{64}{785} \approx -0{,}0815\ \text{rad} \approx -4{,}7°}
$$

### Q15
> [!INDICATION]
> Solution générale = solution sans second membre + solution particulière.

#### Solution
$$
\boxed{\theta(t) = -\frac{64}{785} + e^{-0{,}521\,t}\left(A\cos(1{,}732\,t) + B\sin(1{,}732\,t)\right)}
$$

### Q16
> [!INDICATION]
> Sur la figure 8, repérer les quatre phases (forçage négatif, oscillations libres, forçage positif, décroissance) et lire t1, t2, t3.

> [!INDICATION]
> Vérifier t1 par le calcul : le second membre −384 = −m d λ̈ donne λ̈, puis t1 = λ̇max/λ̈ ; utiliser t3 − t2 = t1.

#### Solution
Le second membre $-384 = -m\,d\,\ddot{\lambda}$ donne $\ddot{\lambda} = \frac{384}{160\times3{,}00} = 0{,}8$ m·s⁻², d'où $t_1 = \frac{4}{0{,}8} = 5$ s. La lecture de la figure 8 (changements de régime de la courbe) donne $t_2 \approx 10$ s et $t_3 = t_2 + t_1 \approx 15$ s :

$$
\boxed{t_1 = 5\ \text{s},\qquad t_2 \approx 10\ \text{s},\qquad t_3 \approx 15\ \text{s}}
$$

($t_1$ est certaine ; $t_2$, $t_3$ lus graphiquement à ± 1 s près sur une figure non OCR-isée.)

### Q17
> [!INDICATION]
> Lire sur la figure 8 la valeur maximale atteinte par |θ| et comparer à 5°.

#### Solution
L'amplitude maximale lue est d'environ 7° (pic vers $t\approx15$ s, creux vers −6°) :

$$
\theta_{max} \approx 7° > 5°
$$

**Le critère d'amplitude maximale de 5° n'est pas vérifié.**

### Q18
> [!INDICATION]
> En phase 4, la position horizontale de la boule est x_G = λ + d sin θ : traduire la précision de 10 cm en une condition sur |θ|.

> [!INDICATION]
> Sur la figure 8, à quel instant l'amplitude des oscillations passe-t-elle sous ce seuil ?

#### Solution
L'imprécision horizontale vaut $d\,|\sin\theta| \approx d\,|\theta| \leq 0{,}10$ m, donc :

$$
|\theta| \leq \frac{0{,}10}{3{,}00} = 0{,}0333\ \text{rad} \approx 1{,}9°
$$

Sur la figure 8, cette amplitude est atteinte vers $t \approx 30$ s. **Il faut attendre environ 30 s au total, soit environ 15 s après l'arrêt du chariot ($t_3 \approx 15$ s).**

> [!METHODE]
> Critère de précision en position : convertir la tolérance de position en tolérance d'angle via la longueur du câble (d sin θ ≈ dθ).

#### Compléments de cours — Partie II (pendule amorti et mouvement forcé)

**Pendule pesant amorti.** Pour une masse ponctuelle m à la distance d d'un axe fixe, avec un couple de frottement visqueux $-b\dot\theta$ : $m d^2 \ddot\theta + b\dot\theta + mgd\sin\theta = 0$. Après linéarisation (Q5), l'équation caractéristique a pour discriminant $\Delta = b^2 - 4m^2d^3g$ : régime pseudo-périodique si $\Delta<0$ (racines $\mu\pm i\omega$ avec $\mu = -b/(2md^2)$, $\omega^2 = g/d - \mu^2$), critique si $\Delta = 0$, apériodique si $\Delta > 0$. La solution pseudo-périodique avec $\theta(0)=\theta_0$, $\dot\theta(0)=0$ est $\theta(t) = \theta_0 e^{\mu t}(\cos\omega t - \frac{\mu}{\omega}\sin\omega t)$ (Q8) ; la pseudo-période vaut $T = 2\pi/\omega$.

**Validité de la linéarisation (Q9).** Le DL $\sin\theta \approx \theta$ exige $|\theta| \ll 1$ rad (quelques degrés) ; à 30° = 0,52 rad, l'erreur relative atteint ≈ 14 %, ce qui explique l'écart entre mesures et modèle linéarisé.

**Mouvement forcé par le chariot (Q10–Q18).** Lorsque le point d'attache A a une accélération horizontale $\ddot\lambda$, le PFD (ou Lagrange) donne le second membre $-m d\,\ddot\lambda\cos\theta$ (équation (2)). Le profil de vitesse en trapèze (Q10–Q11) fournit une accélération constante par phase (Q12) : en phase 1, l'équation linéarisée $1440\ddot\theta + 1500\dot\theta + 4710\theta = -384$ a pour solution particulière constante $\theta_p = -64/785$ rad (Q14) et pour partie homogène $e^{-0{,}521t}(A\cos1{,}732t + B\sin1{,}732t)$ (Q13, Q15). Le second membre $-384 = -md\ddot\lambda$ fixe $\ddot\lambda = 0{,}8$ m·s⁻² et donc $t_1 = \dot\lambda_{max}/\ddot\lambda = 5$ s (Q16).

## Partie III — Estimation du temps réel d'utilisation de la boule à vagues

Cette partie est une **chaîne de Markov** à trois états (A, R, F) : **rappel de cours** : si $Z_n = (a_n, r_n, f_n)^T$ est la loi de l'état à l'instant n, alors $Z_{n+1} = U Z_n$ où la colonne j de U donne la loi de l'état n+1 sachant l'état j (matrice stochastique : colonnes de somme 1) ; d'où $Z_n = U^n Z_0$. Pour calculer $U^n$ : polynôme caractéristique, valeurs propres, diagonalisation $U = PDP^{-1}$, puis $U^n = PD^nP^{-1}$ ; la position stable est le vecteur propre normé associé à la valeur propre 1.

### Q19
> [!INDICATION]
> À l'instant initial, la boule est dans l'état A avec probabilité 1.

#### Solution
$$
\boxed{Z_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}}
$$

### Q20
> [!INDICATION]
> Théorème des probabilités totales : sommer sur l'état à l'instant n (A_n, R_n, F_n forment un système complet).

> [!INDICATION]
> Lire les coefficients de la première ligne de U : u_{1,1}, u_{1,2}, u_{1,3}.

#### Solution
$$
a_{n+1} = \sum_{j} p(A_{n+1}\,|\,Y_n^j)\,p(Y_n^j)
$$

$$
\boxed{a_{n+1} = 0{,}1\,a_n + 0{,}8\,r_n + 0{,}5\,f_n}
$$

### Q21
> [!INDICATION]
> Écrire les trois relations (une par composante) sous forme matricielle, puis conclure par récurrence.

#### Solution
$$
Z_{n+1} = U\,Z_n
$$

$$
\boxed{Z_n = U^n\,Z_0 \quad \text{pour tout entier } n}
$$

### Q22
> [!INDICATION]
> Calculer det(λI − U) en développant par rapport à la première ligne (ou colonne).

> [!INDICATION]
> Vérifier avec la trace (coefficient de λ²) et le déterminant (terme constant).

#### Solution
$$
P(\lambda) = (\lambda-0{,}1)(\lambda-0{,}2)(\lambda-0{,}4) - 0{,}48\,\lambda + 0{,}048
$$

$$
\boxed{P(\lambda) = \lambda^3 - 0{,}7\,\lambda^2 - 0{,}34\,\lambda + 0{,}04}
$$

(Vérifications : trace(U) = 0,7 et det(U) = −0,04.)

### Q23
> [!INDICATION]
> Une matrice stochastique admet toujours 1 comme valeur propre (les colonnes somment à 1) : factoriser P(λ) par (λ − 1).

> [!INDICATION]
> Résoudre le trinôme restant.

#### Solution
$P(1) = 0$, et :

$$
P(\lambda) = (\lambda - 1)(\lambda^2 + 0{,}3\,\lambda - 0{,}04)
$$

$$
\lambda = \frac{-0{,}3 \pm 0{,}5}{2}
$$

$$
\boxed{\lambda_1 = 1,\qquad \lambda_2 = 0{,}1,\qquad \lambda_3 = -0{,}4}
$$

### Q24
> [!INDICATION]
> Trois valeurs propres réelles distinctes dans ℝ³ : que peut-on conclure sur la diagonalisabilité ?

#### Solution
Les trois valeurs propres sont réelles et distinctes : **oui, U est diagonalisable sur ℝ** (trois vecteurs propres indépendants).

### Q25
> [!INDICATION]
> Pour chaque valeur propre, résoudre (U − λI)v = 0 pour obtenir une matrice de passage P ; poser D = diag(λ1, λ2, λ3).

> [!INDICATION]
> Vérifier que det P ≠ 0.

#### Solution
- $\lambda_1 = 1$ : $v_1 = (24,\ 7,\ 32)^T$
- $\lambda_2 = 0{,}1$ : $v_2 = (-3,\ -5,\ 8)^T$
- $\lambda_3 = -0{,}4$ : $v_3 = (1,\ 0,\ -1)^T$

$$
P = \begin{pmatrix}
24 & -3 & 1 \\
7 & -5 & 0 \\
32 & 8 & -1
\end{pmatrix}
\qquad
D = \begin{pmatrix}
1 & 0 & 0 \\
0 & 0{,}1 & 0 \\
0 & 0 & -0{,}4
\end{pmatrix}
$$

$\det P = 195 \neq 0$, donc :

$$
\boxed{D = P^{-1}\,U\,P}
$$

### Q26
> [!INDICATION]
> De U = PDP⁻¹, élever à la puissance n (les P et P⁻¹ se télescopent).

#### Solution
$$
\boxed{U^n = P\,D^n\,P^{-1}}
$$

### Q27
> [!INDICATION]
> Décomposer Z0 sur la base de vecteurs propres : résoudre P c = Z0. Puis U^n Z0 = Σ c_i λ_i^n v_i ; prendre la troisième composante.

#### Solution
$P\,c = Z_0$ donne $c = \left(\frac{1}{63},\ \frac{1}{45},\ \frac{24}{35}\right)^T$. Alors :

$$
Z_n = \frac{1}{63}\,v_1 + \frac{1}{45}(0{,}1)^n\,v_2 + \frac{24}{35}(-0{,}4)^n\,v_3
$$

et la troisième composante (8, 8 et −1 respectivement) donne :

$$
\boxed{f_n = \frac{32}{63} + \frac{8}{45}\,(0{,}1)^n - \frac{24}{35}\,(-0{,}4)^n}
$$

> [!PIEGE]
> Ne pas oublier que la troisième composante de v3 = (1, 0, −1) est −1, d'où le signe − devant (24/35)(−0,4)^n.

### Q28
> [!INDICATION]
> T = UT avec a + r + f = 1 : T est le vecteur propre de U associé à 1, normé.

#### Solution
$$
T = \frac{1}{63}\begin{pmatrix} 24 \\ 7 \\ 32 \end{pmatrix}
$$

$$
\boxed{T = \begin{pmatrix} 8/21 \\ 1/9 \\ 32/63 \end{pmatrix} \approx \begin{pmatrix} 0{,}381 \\ 0{,}111 \\ 0{,}508 \end{pmatrix}}
$$

### Q29
> [!INDICATION]
> Faire tendre n → ∞ dans f_n (que deviennent (0,1)^n et (−0,4)^n ?) ; interpréter.

#### Solution
Quand $n\to\infty$, $f_n \to 32/63 \approx 0{,}508$. **En régime permanent, la boule est en fonctionnement environ 50,8 % du temps** (≈ 38 % à l'arrêt, ≈ 11 % en réparation) : le temps réel d'utilisation est d'environ la moitié du temps total.

#### Compléments de cours — Partie III (chaînes de Markov)

**Matrice de transition.** $u_{i,j} = p(X_{n+1}^i \,|\, Y_n^j)$ : la **colonne** j donne la loi conditionnelle de l'état suivant sachant l'état courant j ; les colonnes somment à 1, donc 1 est toujours valeur propre. La récurrence $Z_{n+1} = U Z_n$ se lit composante par composante avec le théorème des probabilités totales (Q20–Q21).

**Diagonalisation et puissance n-ième.** Si U = PDP⁻¹ avec D = diag(λᵢ), alors $U^n = P D^n P^{-1}$ (Q26) : il suffit de décomposer $Z_0$ sur les vecteurs propres (résoudre $Pc = Z_0$) puis de lire la composante voulue (Q27).

**Position stable.** Le vecteur propre normé associé à λ = 1 (unique ici car les autres valeurs propres sont de module < 1) est la limite de $Z_n$ quand $n\to\infty$ (Q28–Q29) : ici (8/21, 1/9, 32/63).

## Partie IV — Modèle pour la réalisation de la commande de la boule à vagues

Cette partie construit un **modèle approché** de la boule à la surface de l'eau : mécanisme bielle-manivelle (Q30–Q31), poussée d'Archimède par calcul du volume immergé (Q32–Q37), puis modèle masse-ressort à retard et transformée de Laplace (Q38–Q41). **Rappels de cours** : fermeture géométrique d'un mécanisme $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ projetée sur une base fixe ; PFD sur un système dont seul un sous-ensemble mobile de masse m₂ bouge (le CG du système a pour accélération $\frac{m_2}{m}\ddot\delta$) ; poussée d'Archimède = poids du volume déplacé ; volume par tranches (disques) ; linéarisation d'une fonction en un point (tangente) ; transformée de Laplace d'un retard : $\mathcal{L}(f(t-a)) = e^{-ap}F(p)$ (fonction causale).

**IV.1 — Effort d'excitation** (mécanisme bielle-manivelle : $l_3 = 0{,}25$ m, $l_4 = 0{,}75$ m, $\overrightarrow{AB} = l_3\vec{x_3}$, $\overrightarrow{BC} = l_4\vec{x_4}$, $\overrightarrow{AC} = \delta\vec{y_1}$).

### Q30
> [!INDICATION]
> Écrire la fermeture géométrique AB⃗ + BC⃗ = AC⃗ et la projeter sur x⃗1 et y⃗1 avec les angles α et β.

> [!INDICATION]
> Éliminer β (cos β s'exprime en fonction de cos α) ; comme β ≈ π/2, sin β > 0 : choisir la bonne racine. Conclure sur l'approximation δ ≈ l4 + l3 sin α.

#### Solution
Projection sur $(\vec{x_1},\vec{y_1})$ :

$$
l_3\cos\alpha + l_4\cos\beta = 0
$$

$$
l_3\sin\alpha + l_4\sin\beta = \delta
$$

D'où $\cos\beta = -\frac{l_3}{l_4}\cos\alpha$ et, avec $\sin\beta = \sqrt{1-\frac{l_3^2}{l_4^2}\cos^2\alpha}$ (racine positive car $\beta \approx \pi/2$) :

$$
\boxed{\delta = l_3\sin\alpha + \sqrt{l_4^2 - l_3^2\cos^2\alpha}}
$$

Si $\beta \approx \frac{\pi}{2}$, $\sin\beta \approx 1$ et :

$$
\boxed{\delta \approx l_4 + l_3\sin\alpha}
$$

### Q31
> [!INDICATION]
> La sphère est immobile, mais son CG bouge car le plateau 2 (masse m2) a pour accélération δ̈ : a_G = (m2/m) δ̈ y⃗1. Appliquer le PFD à la sphère entière.

> [!INDICATION]
> L'effort de la sphère sur l'eau est l'opposé de l'effort de l'eau sur la sphère (action-réaction).

#### Solution
PFD sur la sphère : $m\,\vec{a}_G = m\vec{g} + \vec{F}_{eau\to sph\grave{e}re}$ avec $\vec{a}_G = \frac{m_2}{m}\ddot{\delta}\vec{y_1}$, donc par action-réaction :

$$
\boxed{F_{sph\grave{e}re\to eau} = m\,g + m_2\,\ddot{\delta}}
$$

(vertical, vers le bas ; la partie variable $m_2\ddot\delta$ est l'effort d'excitation).

> [!METHODE]
> Pour un système dont une partie seulement bouge, le PFD sur le système entier fait apparaître m a_G = (m2/m) δ̈ : c'est le seul moyen d'obtenir l'effort transmis sans écrire les inconnues de liaison.

**IV.2 — Action mécanique de l'eau sur la boule (poussée d'Archimède).** Sphère de rayon R = 0,7 m enfoncée de e ; m = 160 kg ; μ_eau = 1000 kg·m⁻³.

### Q32
> [!INDICATION]
> À la hauteur y (mesurée depuis le point le plus bas de la sphère), le disque a pour rayon r(y) ; le centre de la sphère est à la hauteur R : écrire r(y)² = R² − (y − R)².

#### Solution
$$
\boxed{r(y) = \sqrt{R^2 - (y-R)^2} = \sqrt{y\,(2R-y)}}
$$

### Q33
> [!INDICATION]
> Le volume immergé est la somme des disques de rayon r(y) et d'épaisseur dy, pour y de 0 à e : V = ∫ π r(y)² dy.

#### Solution
$$
V(e) = \int_0^e \pi\,r(y)^2\,dy = \int_0^e \pi\,y\,(2R-y)\,dy
$$

$$
\boxed{V(e) = \int_0^e \pi\,y\,(2R-y)\,dy}
$$

### Q34
> [!INDICATION]
> Calculer l'intégrale de Q33 (primitive de 2Ry − y²), puis appliquer Archimède : F = μ g V.

#### Solution
$$
V(e) = \pi\left[R\,y^2 - \frac{y^3}{3}\right]_0^e = \pi\left(R\,e^2 - \frac{e^3}{3}\right)
$$

$$
\boxed{F_{Arch} = \mu_{eau}\,g\,\pi\left(R\,e^2 - \frac{e^3}{3}\right)}
$$

### Q35
> [!INDICATION]
> Équilibre : poussée = poids (mg = F_Arch(e_eq)). Diviser par μπ e_eq² et réarranger pour obtenir C − e_eq = D/e_eq².

#### Solution
$$m = \mu\,\pi\left(R\,e_{eq}^2 - \frac{e_{eq}^3}{3}\right)$$

En divisant par $\mu\pi e_{eq}^2$ et en multipliant par 3 :

$$
\boxed{3R - e_{eq} = \frac{3m}{\mu\,\pi\,e_{eq}^2}}
$$

$$
\boxed{C = 3R = 2{,}1\ \text{m},\qquad D = \frac{3m}{\mu\pi} = \frac{480}{1000\pi} \approx 0{,}153\ \text{m}^3}
$$

### Q36
> [!INDICATION]
> Dériver w(e) = K(Re² − e³/3), puis écrire l'équation de la tangente T(e) = w(e_eq) + w'(e_eq)(e − e_eq).

#### Solution
$w'(e) = K(2R\,e - e^2)$, donc :

$$
\boxed{T(e) = K\left(R\,e_{eq}^2 - \frac{e_{eq}^3}{3}\right) + K\,(2R\,e_{eq} - e_{eq}^2)\,(e - e_{eq})}
$$

### Q37
> [!INDICATION]
> La poussée d'Archimède F_Arch = μ g π(Re² − e³/3) est (à μ g près) la fonction w de Q36 : linéariser F_Arch en e_eq (tangente) et identifier k = F'_Arch(e_eq).

> [!INDICATION]
> Application numérique avec μ = 1000, g = 9,81, R = 0,7, e_eq = 0,29.

#### Solution
$$
F_{Arch} \approx k\,e + F_0
$$

avec :

$$
\boxed{k = \mu\,g\,\pi\,(2R\,e_{eq} - e_{eq}^2) = \mu\,g\,\pi\,e_{eq}(2R - e_{eq})}
$$

$$
k = 1000\times9{,}81\times\pi\times0{,}29\times1{,}11 \approx 9\,921\ \text{N/m}
$$

$$
\boxed{k \approx 9{,}9\times10^{3}\ \text{N/m}}
$$

(et $F_0 = mg - k\,e_{eq} \approx -1{,}3\times10^3$ N.)

> [!METHODE]
> Linéariser une force autour de la position d'équilibre = prendre la tangente de sa courbe ; la pente est la raideur équivalente du « ressort » d'Archimède.

**IV.3 — Modèle de comportement et exploitation.** Équation à retard :

$$
m\,\ddot{y_G}(t) = f_{exc}(t) - k\,(y_G(t) - y_G(t-\tau)) \tag{3}
$$

### Q38
> [!INDICATION]
> Par définition, F_a(p) = ∫₀^∞ f(t−a) e^{−pt} dt ; poser u = t − a.

> [!INDICATION]
> Justifier que l'intégrale de −a à 0 est nulle (convention causale f(u) = 0 pour u < 0).

#### Solution
$$
F_a(p) = \int_0^{+\infty} f(t-a)\,e^{-pt}\,dt = e^{-pa}\int_{-a}^{+\infty} f(u)\,e^{-pu}\,du
$$

Comme $f(u) = 0$ pour $u<0$ :

$$
\boxed{F_a(p) = e^{-ap}\,F(p)}
$$

### Q39
> [!INDICATION]
> Transformer (3) terme à terme : L(ÿ_G) = p²Y_G (CI nulles), et utiliser Q38 pour le retard τ.

> [!INDICATION]
> Isoler Y_G(p)/F_exc(p).

#### Solution
$$
m\,p^2\,Y_G(p) = F_{exc}(p) - k\,(Y_G(p) - e^{-p\tau}Y_G(p))
$$

$$
\boxed{\bigl(m\,p^2 + k(1 - e^{-p\tau})\bigr)Y_G(p) = F_{exc}(p)}
$$

$$
\boxed{H(p) = \frac{Y_G(p)}{F_{exc}(p)} = \frac{1}{m\,p^2 + k(1 - e^{-p\tau})}}
$$

### Q40
> [!INDICATION]
> Pour une amplitude d'effort fixée, l'amplitude de y_G est maximale quand le gain |H(jω)| est maximal : lire le maximum du diagramme de gain de la figure 14.

> [!INDICATION]
> Le diagramme est décroissant de −40 dB (ω = 1) à −90 dB (ω = 10) : où est le maximum ?

#### Solution
$$
\boxed{\omega = 1\ \text{rad/s}}
$$

(gain maximal ≈ −40 dB à la borne inférieure ; pas de résonance sur [1 ; 10] rad/s.)

### Q41
> [!INDICATION]
> Le modèle à retard τ ne décrit que le déphasage de la réflexion. Quels phénomènes réels accompagnent la propagation et la réflexion d'une vague dans un bassin ?

#### Solution
Il faudrait tenir compte des **interférences entre vague incidente et vague réfléchie** (clapotis, ondes quasi stationnaires) et de **l'atténuation de l'onde** (pertes par viscosité, frottement au fond et aux parois) : le modèle suppose une réflexion parfaite, d'amplitude inchangée.

#### Compléments de cours — Partie IV (modélisation)

**Mécanisme bielle-manivelle (Q30).** Fermeture géométrique projetée, élimination de l'angle de la bielle ; pour β ≈ π/2, δ ≈ l4 + l3 sin α : le déplacement du plateau est sinusoïdal en α, d'où des efforts d'excitation de profils variés en pilotant la manivelle (Q31 : effort vertical total mg + m2δ̈).

**Poussée d'Archimède d'une sphère partiellement immergée (Q32–Q37).** Volume par tranches : $V(e) = \int_0^e \pi y(2R-y)dy = \pi(Re^2 - e^3/3)$ ; poussée $F = \mu g V$. Équilibre : $3R - e_{eq} = \frac{3m}{\mu\pi e_{eq}^2}$ (Q35). Linéarisation en e_eq : $F_{Arch} = k e + F_0$ avec $k = \mu g\pi e_{eq}(2R-e_{eq}) \approx 9{,}9\times10^3$ N/m (Q37).

**Transformée de Laplace et retard (Q38–Q39).** $\mathcal{L}(f(t-a)) = e^{-ap}F(p)$ pour une fonction causale ; l'équation à retard (3) se transforme en $(mp^2 + k(1-e^{-p\tau}))Y_G = F_{exc}$, d'où $H(p) = 1/(mp^2 + k(1-e^{-p\tau}))$. Le terme $e^{-p\tau}$ modélise la vague réfléchie par le bord du bassin.

## Bilan

**Méthodes à retenir** :

- **Pendule amorti (Q1–Q9)** : théorème de la puissance cinétique → $md^2\ddot\theta + b\dot\theta + mgd\sin\theta = 0$ ; linéarisation ; discriminant $\Delta = b^2 - 4m^2d^3g$ ; régime pseudo-périodique si $\Delta<0$ (borne $b_{max} = 2md\sqrt{gd} \approx 5{,}2\times10^3$ N·m·s) ; solution $\theta_0 e^{\mu t}(\cos\omega t - \frac{\mu}{\omega}\sin\omega t)$ ; la linéarisation n'est valable qu'aux petits angles (écart mesures/modèle à 30°).
- **Mouvement forcé (Q10–Q18)** : profil de vitesse en trapèze → accélération constante par phase ; phase 1 : $1440\ddot\theta+1500\dot\theta+4710\theta = -384$, racines $-0{,}521\pm1{,}732i$, $\theta_p = -64/785$ ; $t_1 = 5$ s, $t_2\approx10$ s, $t_3\approx15$ s ; amplitude max ≈ 7° > 5° (critère non vérifié) ; attente ≈ 30 s pour $|\theta| < 0{,}10/d \approx 1{,}9°$.
- **Chaîne de Markov (Q19–Q29)** : $Z_{n+1} = UZ_n$, $Z_n = U^nZ_0$ ; spectre $\{1; 0{,}1; -0{,}4\}$ ; diagonalisation ; $f_n = \frac{32}{63} + \frac{8}{45}(0{,}1)^n - \frac{24}{35}(-0{,}4)^n$ ; position stable $(8/21, 1/9, 32/63)$ → fonctionnement ≈ 50,8 % du temps.
- **Modélisation de la boule (Q30–Q41)** : fermeture géométrique → $\delta \approx l_4 + l_3\sin\alpha$ ; effort d'excitation $mg + m_2\ddot\delta$ ; $F_{Arch} = \mu g\pi(Re^2 - e^3/3)$ ; équilibre $3R - e_{eq} = \frac{3m}{\mu\pi e_{eq}^2}$ ; raideur $k = \mu g\pi e_{eq}(2R-e_{eq}) \approx 9{,}9\times10^3$ N/m ; $\mathcal{L}(f_a) = e^{-ap}F(p)$ ; $H(p) = 1/(mp^2 + k(1-e^{-p\tau}))$ ; gain maximal à $\omega = 1$ rad/s ; phénomènes réels à ajouter : interférences (clapotis) et atténuation de l'onde réfléchie.

**Pré-requis à revoir** : théorème de la puissance cinétique et pendule amorti (discriminant, régimes), équations différentielles linéaires du second ordre, DL et domaine de validité, chaînes de Markov (matrice de transition, diagonalisation, limite), fermetures géométriques de mécanismes, calcul intégral de volumes par tranches, linéarisation d'une force, transformée de Laplace (propriété du retard).

**Questions classiques transposables à d'autres sujets** : Q6–Q8 (pendule amorti, discriminant, solution pseudo-périodique), Q13–Q15 (équation linéaire forcée, solution particulière constante), Q22–Q27 (spectre et puissance n-ième d'une matrice stochastique, formule explicite), Q30 (bielle-manivelle), Q33–Q37 (volume immergé et raideur d'Archimède), Q38–Q39 (Laplace d'un retard, fonction de transfert).

**Limites** : figures 5, 7, 8, 14 non OCR-isées → lectures graphiques approchées (Q7, Q9, Q16, Q17, Q18, Q40) ; équation (2) lue avec le second membre $-m\,d\,\ddot\lambda\cos\theta$ (homogénéité + équation numérique de la phase 1). La revue détaille ces points.
