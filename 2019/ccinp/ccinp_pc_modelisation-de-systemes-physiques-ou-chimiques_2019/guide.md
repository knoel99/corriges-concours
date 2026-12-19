# CCINP PC — Modélisation de systèmes physiques ou chimiques 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2744b4ecd4bb0535a4a97ebe8ee9f6b47f5af613#diff-dc92e536c7301ad1a4b7473f8fecdf01776e19a9554e74b9c0c3ef33c1db0898) |

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2019 (PCMS006, jeudi 2 mai, 8 h – 12 h, durée 4 h, **calculatrices autorisées**). Le sujet comporte **trois parties partiellement indépendantes et 43 questions**, sur la **modélisation du mouvement d'une plateforme en mer** : sa partie supérieure rigide, de masse $m = 110$ tonnes $= 1{,}10\times10^5$ kg, est modélisée par une masse $m$ reliée à un ressort de raideur $k$ (rigidité du support) et à un amortisseur de constante $\gamma$ (effet de l'eau), soumise à une excitation externe $F_{exc}$ (vagues), et ne se déplaçant que selon $Ox$. Un aide-mémoire numpy est donné en annexe.

**Découpage et notions mobilisées** :

- **Partie I — Résolution analytique (Q1–Q20)** : PFD projeté sur $Ox$ (Q1), oscillateur harmonique libre (Q2–Q7 : équation différentielle du 2nd ordre, pulsation propre, amplitude/phase, énergie conservée), oscillateur amorti (Q8–Q15 : taux d'amortissement $\zeta$, régime pseudo-périodique, décrément logarithmique, détermination de $k$, $\zeta$, $\gamma$ sur un relevé expérimental), oscillateur forcé sinusoïdal (Q16–Q20 : représentation complexe, amplitude, facteur d'amplification $M$, résonance) ;
- **Partie II — Codage Python/numpy (Q21–Q35)** : discrétisation en temps, algorithmes d'Euler et de Leapfrog (schémas explicites), énergie discrète, fonctions `integration`, `force`, `force_exc`, `ema` (erreur maximale absolue) ;
- **Partie III — Analyse d'un cas simple (Q36–Q43)** : ordre des algorithmes (lecture du tableau 2), dérive d'énergie d'Euler, réversibilité en temps, erreur en longue durée (figure 5), choix d'algorithme pour une simulation de plusieurs heures.

**Difficulté et gestion du temps** : 4 h pour 43 questions, soit ~5–6 min par question en moyenne. Les questions de cours ou de calcul direct rapportent vite : Q1–Q4, Q6, Q8, Q12–Q14, Q16–Q19, Q21–Q24, Q26–Q27, Q31–Q34, Q36–Q38. Les questions de code (Q24–Q25, Q28–Q30, Q33) demandent de la précision mais suivent un schéma imposé. Q15 (lecture de deux points + trois inconnues) et Q40–Q41 (réversibilité) sont les questions de synthèse à ne pas bâcler. **Questions abordables à ne pas laisser passer** : Q2–Q4, Q6, Q8–Q10, Q13–Q14, Q17–Q19, Q21–Q23, Q27, Q34, Q36–Q38.

## Partie I — Résolution analytique et détermination des paramètres pour la modélisation

**Rappel de cours** : pour un oscillateur harmonique $m\ddot{x} + kx = 0$, la pulsation propre est $\omega_0 = \sqrt{k/m}$ et la période $T_0 = 2\pi/\omega_0$ ; la solution générale s'écrit $x(t) = R_0\cos(\omega_0 t - \varphi_0)$. Avec un frottement visqueux $-\gamma\dot{x}$, on pose $\zeta = \gamma/(2m\omega_0)$ : pour $\zeta < 1$ le régime est pseudo-périodique de pseudo-pulsation $\omega_d = \omega_0\sqrt{1-\zeta^2}$ et d'enveloppe $e^{-\zeta\omega_0 t}$ ; l'énergie mécanique $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$ vérifie $dE/dt = -\gamma\dot{x}^2 \leq 0$. En régime forcé sinusoïdal, la représentation complexe $\underline{x} = \hat{X}e^{i\omega t}$ transforme l'équation différentielle en équation algébrique.

### Q1
> [!INDICATION]
> Quelles sont les directions du poids $\vec{P}$ et de la réaction normale $\vec{R_N}$ par rapport à l'axe $Ox$ du mouvement ?

> [!INDICATION]
> Que vaut la projection d'un vecteur vertical sur l'axe horizontal $Ox$ ?

#### Solution
$\vec{P}$ et $\vec{R_N}$ sont verticaux (selon $Oz$), orthogonaux à $Ox$ ; leur projection sur $Ox$ est nulle :

$$\vec{P}\cdot\vec{e_x} = \vec{R_N}\cdot\vec{e_x} = 0$$

Ils n'interviennent donc pas dans le bilan des forces projeté sur $Ox$ (ils se compensent sur l'axe vertical).

### Q2
> [!INDICATION]
> Appliquer le principe fondamental de la dynamique projeté sur $Ox$. Quelles forces ont une composante non nulle sur $Ox$ dans ce cas (pas d'amortisseur, pas d'excitation) ?

> [!INDICATION]
> Exprimer la force de rappel du ressort en fonction de $x$ (position mesurée depuis l'équilibre).

#### Solution
Seule la force de rappel du ressort, $\vec{F_k} = -k\,x\,\vec{e_x}$, a une composante non nulle sur $Ox$. Le PFD donne $m\ddot{x} = -kx$, soit :

$$\boxed{m\ddot{x} + k\,x = 0}$$

### Q3
> [!INDICATION]
> Vérifier que la forme proposée est solution, et identifier $\omega_0$ par comparaison avec l'équation du mouvement. Que représente physiquement $\omega_0$ ?

> [!INDICATION]
> Appliquer les conditions initiales $x(0) = x_0$, $\dot{x}(0) = \dot{x}_0$ : dériver l'expression proposée avant de remplacer $t=0$.

#### Solution
En injectant $x(t) = A_0\sin(\omega_0 t) + B_0\cos(\omega_0 t)$ dans $m\ddot{x} + kx = 0$, il vient $m(-\omega_0^2) + k = 0$ :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$\omega_0$ est la **pulsation propre** de l'oscillateur non amorti (période $T_0 = 2\pi/\omega_0$). Les conditions initiales donnent $x(0) = B_0 = x_0$ et $\dot{x}(0) = A_0\omega_0 = \dot{x}_0$ :

$$B_0 = x_0$$

$$A_0 = \frac{\dot{x}_0}{\omega_0}$$

### Q4
> [!INDICATION]
> Développer $R_0\cos(\omega_0 t - \varphi_0)$ avec la formule d'addition, et identifier avec la forme de Q3.

#### Solution
$R_0\cos(\omega_0 t - \varphi_0) = R_0\cos\varphi_0\cos(\omega_0 t) + R_0\sin\varphi_0\sin(\omega_0 t)$, donc $B_0 = R_0\cos\varphi_0 = x_0$ et $A_0 = R_0\sin\varphi_0 = \dot{x}_0/\omega_0$ :

$$\boxed{R_0 = \sqrt{x_0^2 + \left(\frac{\dot{x}_0}{\omega_0}\right)^2}}$$

$$\tan\varphi_0 = \frac{\dot{x}_0}{\omega_0\,x_0} \quad (\cos\varphi_0 = x_0/R_0,\ \sin\varphi_0 = \dot{x}_0/(\omega_0 R_0))$$

### Q5
> [!INDICATION]
> C'est une sinusoïde : quels éléments la caractérisent (amplitude, période, valeur à $t=0$) ?

#### Solution
Allure : sinusoïde de pulsation $\omega_0$, d'amplitude $R_0$, de période $T_0 = 2\pi/\omega_0$ (à porter sur l'axe des temps), passant par $x_0$ à $t = 0$ avec la pente $\dot{x}_0$.

Tracé pour $0 < x_0 < R_0$ et $\dot{x}_0 > 0$ :

```text
      ^ x
   R0 |      * * *                                           * * *
      |  * *       * *                                   * *       * *
   x0 |o               *                               *               *
      |                  *                           *                   *
    0 +--------------------*-----------------------*-----------------------*--> t
      |                      *                   *
      |                        *               *
      |                          * *       * *
  -R0 |                              * * *
       |<---------------- T0 = 2π/ω0 ----------------->|
```

### Q6
> [!INDICATION]
> Quelles sont les expressions de $K(t)$ et $U(t)$ ? Exprimer $\dot{x}$ à partir de la forme (3), et utiliser $m\omega_0^2 = k$.

#### Solution
$K(t) = \frac{1}{2}m\dot{x}^2$ et $U(t) = \frac{1}{2}kx^2$. Avec $x = R_0\cos(\omega_0 t - \varphi_0)$, on a $\dot{x} = -\omega_0 R_0\sin(\omega_0 t - \varphi_0)$ :

$$K(t) = \frac{1}{2}k\,R_0^2\sin^2(\omega_0 t - \varphi_0)$$

$$U(t) = \frac{1}{2}k\,R_0^2\cos^2(\omega_0 t - \varphi_0)$$

$$\boxed{E(t) = K(t) + U(t) = \frac{1}{2}k\,R_0^2}$$

**Justification** : aucune force dissipative n'agit (pas d'amortisseur, pas de frottement) : l'énergie mécanique est conservée.

> [!METHODE]
> Pour un oscillateur harmonique, $K$ et $U$ s'écrivent toujours avec le même préfacteur $\frac{1}{2}kR_0^2$ (car $m\omega_0^2 = k$), ce qui fait apparaître la somme $\sin^2 + \cos^2 = 1$.

### Q7
> [!INDICATION]
> À quelle pulsation oscillent $K$ et $U$ (regarder $\sin^2$ et $\cos^2$) ? Quelles sont leurs valeurs extrêmes ? Sont-elles en phase ?

#### Solution
$E(t) = \frac{1}{2}kR_0^2$ est **constante** ; $K(t)$ et $U(t)$ oscillent à la pulsation $2\omega_0$ (période $T_0/2$) entre $0$ et $E$, **en opposition de phase** (quand $x=0$, $K$ est max et $U=0$, et réciproquement).

### Q8
> [!INDICATION]
> Projeter la force de l'amortisseur $\vec{F_d} = -\gamma\vec{v}$ sur $Ox$, écrire le PFD, et identifier avec la forme canonique $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = 0$.

#### Solution
Sur $Ox$ : $F_d = -\gamma\dot{x}$, donc $m\ddot{x} = -kx - \gamma\dot{x}$, d'où $\ddot{x} + \frac{\gamma}{m}\dot{x} + \frac{k}{m}x = 0$. Par identification ($\omega_0^2 = k/m$, $2\zeta\omega_0 = \gamma/m$) :

$$\boxed{\zeta = \frac{\gamma}{2m\omega_0} = \frac{\gamma}{2\sqrt{km}}}$$

### Q9
> [!INDICATION]
> $x(0)$ donne immédiatement un coefficient. Pour l'autre, dériver l'expression (6) et évaluer en $t=0$ (attention au produit : dérivée de l'exponentielle + dérivée du cosinus/sinus).

#### Solution
$x(0) = A_d$ et $\dot{x}(0) = -\zeta\omega_0 A_d + \omega_d B_d$ avec $\omega_d = \omega_0\sqrt{1-\zeta^2}$ :

$$\boxed{A_d = x_0}$$

$$\boxed{B_d = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}}$$

> [!PIEGE]
> Ne pas oublier le terme $-\zeta\omega_0 A_d$ dans la dérivée de $e^{-\zeta\omega_0 t}$ à $t=0$.

### Q10
> [!INDICATION]
> Même démarche qu'en Q4 : développer $R_d\cos(\omega_d t - \varphi_d)$ et identifier avec (6).

#### Solution
$A_d = R_d\cos\varphi_d$, $B_d = R_d\sin\varphi_d$ :

$$\boxed{R_d = \sqrt{x_0^2 + \left(\frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}\right)^2}}$$

$$\tan\varphi_d = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d\,x_0}$$

### Q11
> [!INDICATION]
> Quels sont les éléments caractéristiques du tracé : enveloppe, pseudo-période, valeur initiale ?

#### Solution
Oscillation de pseudo-pulsation $\omega_d$ (pseudo-période $\tau_d = 2\pi/\omega_d$) entre les enveloppes $\pm R_d e^{-\zeta\omega_0 t}$ ; à $t=0$, $x = x_0$.

```text
      ^ x
   Rd |. . . * * * . . . . .
      |  * *       * *       . . . . . . . . . . . . . . . . * * * . . . . .
   x0 |o               *                                 * *       * *
      |                  *                           * *               * *
    0 +--------------------*-----------------------*-----------------------*--> t
      |                      *                   *
      |                        * *           * *
      |                      . . . * * * * * . . . . . . . . . . . . . . . .
  -Rd |. . . . . . . . . . .
               |<---------------- τd = 2π/ωd ----------------->|
  * : x(t)    . : enveloppes ±Rd·exp(-ζω0·t)    o : x0 à t = 0
```

### Q12
> [!INDICATION]
> L'énergie totale est toujours $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$ : que devient-elle quand $\zeta = 0$ (retour à I.1) ? Et quand $\zeta = 1$ (régime critique) ?

> [!INDICATION]
> Dériver (7) en posant $\theta = \omega_d t - \varphi_d$, puis utiliser $m\omega_0^2 = k$. Pour $\zeta = 1$, que vaut $\omega_d$, et la forme (7) garde-t-elle un sens ?

#### Solution
$E(t) = \frac{1}{2}m\dot{x}(t)^2 + \frac{1}{2}k\,x(t)^2$ avec $x(t)$ donnée par (7). En posant $\theta = \omega_d t - \varphi_d$ :

$$\dot{x}(t) = -R_d\,\omega_0\,e^{-\zeta\omega_0 t}\left(\zeta\cos\theta + \sqrt{1-\zeta^2}\,\sin\theta\right)$$

d'où, avec $m\omega_0^2 = k$ :

$$\boxed{E(t) = \frac{1}{2}k\,R_d^2\,e^{-2\zeta\omega_0 t}\left[\cos^2\theta + \left(\zeta\cos\theta + \sqrt{1-\zeta^2}\,\sin\theta\right)^2\right]}$$

Le crochet vaut $1 + \zeta^2\cos 2\theta + \zeta\sqrt{1-\zeta^2}\,\sin 2\theta$ : $E$ décroît en moyenne comme $e^{-2\zeta\omega_0 t}$.

**Cas $\zeta = 0$**. Avec $\omega_d = \omega_0$ et $R_d = R_0$, $E = \frac{1}{2}kR_0^2$ est constante : c'est le régime conservatif de I.1. **Cas $\zeta = 1$** : $\omega_d = 0$, plus d'oscillation (régime critique). La forme (7) n'est plus utilisable telle quelle ($R_d$ infini) et devient à la limite $x(t) = \left[x_0 + (\dot{x}_0 + \omega_0 x_0)\,t\right]e^{-\omega_0 t}$. $E(t)$ décroît alors jusqu'à 0 sans osciller : toute l'énergie est dissipée par l'amortisseur, avec le retour à l'équilibre le plus rapide possible sans oscillation.

> [!PIEGE]
> Pour $\zeta = 1$, ne pas appliquer (6)–(7) telles quelles : $\omega_d = 0$ y rend $B_d$ et $R_d$ infinis.

### Q13
> [!INDICATION]
> Dériver $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$ par rapport au temps, faire apparaître $m\ddot{x} + kx$, et conclure avec l'équation du mouvement. Interpréter le signe.

#### Solution
$\frac{dE}{dt} = \dot{x}(m\ddot{x} + kx)$ et l'équation du mouvement donne $m\ddot{x} + kx = -\gamma\dot{x}$ :

$$\boxed{\frac{dE}{dt} = -\gamma\,\dot{x}^2 \leq 0}$$

$E$ est décroissante : c'est la **force de frottement visqueux** de l'amortisseur qui dissipe l'énergie mécanique en chaleur.

> [!METHODE]
> Pour montrer qu'une énergie décroît : dériver $E$ et utiliser l'équation du mouvement — le terme de rappel élastique ne travaille pas net, seul le frottement dissipe.

### Q14
> [!INDICATION]
> Exprimer $x(t_2)$ avec $t_2 = t_1 + \tau_d$ et $\tau_d = 2\pi/\omega_d$ : que devient le cosinus ? En déduire $x_2/x_1$, puis passer au logarithme. Que vaut $\omega_0\tau_d$ en fonction de $\zeta$ ? Pourquoi l'approximation $\zeta \ll 1$ ?

#### Solution
$\cos(\omega_d t_2 - \varphi_d) = \cos(\omega_d t_1 - \varphi_d + 2\pi) = \cos(\omega_d t_1 - \varphi_d)$, donc $x_2 = e^{-\zeta\omega_0\tau_d}x_1$ :

$$\ln\frac{x_1}{x_2} = \zeta\omega_0\tau_d = \frac{2\pi\zeta\,\omega_0}{\omega_d} = \frac{2\pi\zeta}{\sqrt{1-\zeta^2}} \approx 2\pi\zeta \quad (\zeta \ll 1)$$

($\omega_d \approx \omega_0$ quand $\zeta \ll 1$.)

### Q15
> [!INDICATION]
> Les deux points indiqués sont deux maxima successifs : leur écart temporel est la pseudo-période $\tau_d$. Le rapport des amplitudes donne le décrément logarithmique (Q14).

> [!INDICATION]
> En déduire $\zeta$, puis $\omega_d = 2\pi/\tau_d$ et $\omega_0 = \omega_d/\sqrt{1-\zeta^2}$, puis $k = m\omega_0^2$ et $\gamma = 2\zeta m\omega_0$. Ne pas oublier $m = 110$ tonnes $= 1{,}10\times10^5$ kg.

#### Solution
$(t_1, x_1) = (4{,}004004\ \text{s} ; 0{,}014602\ \text{m})$, $(t_2, x_2) = (8{,}008008\ \text{s} ; 0{,}010661\ \text{m})$ :

$$\tau_d = t_2 - t_1 = 4{,}004004\ \text{s}$$

$$\ln\frac{x_1}{x_2} = \ln\frac{0{,}014602}{0{,}010661} \approx 0{,}3146 = \frac{2\pi\zeta}{\sqrt{1-\zeta^2}}$$

$$\boxed{\zeta \approx 0{,}050}$$

$$\omega_d = \frac{2\pi}{\tau_d} \approx 1{,}569\ \text{rad/s}$$

$$\omega_0 = \frac{\omega_d}{\sqrt{1-\zeta^2}} \approx 1{,}571\ \text{rad/s}$$

$$\boxed{k = m\omega_0^2 \approx 2{,}72\times10^5\ \text{N/m}}$$

$$\boxed{\gamma = 2\zeta m\omega_0 \approx 1{,}73\times10^4\ \text{N·s/m}}$$

**Influence de $\zeta$** : pour $\zeta<1$, enveloppe $e^{-\zeta\omega_0 t}$ d'autant plus rapidement décroissante que $\zeta$ est grand, pseudo-période $\tau_d$ d'autant plus grande, donc moins d'oscillations visibles ; $\zeta = 1$ : retour le plus rapide sans oscillation (critique) ; $\zeta > 1$ : retour lent sans oscillation (suramorti) ; $\zeta = 0$ : oscillations entretenues.

> [!PIEGE]
> Convertir la masse en kg ($110$ t $= 1{,}10\times10^5$ kg) avant tout calcul numérique.

### Q16
> [!INDICATION]
> Reprendre le PFD de Q8 en ajoutant la force d'excitation $F_0\cos(\omega t)$ projetée sur $Ox$, puis diviser par $m$.

#### Solution
$m\ddot{x} = -kx - \gamma\dot{x} + F_0\cos(\omega t)$ :

$$\boxed{\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = \frac{F_0}{m}\cos(\omega t)}$$

### Q17
> [!INDICATION]
> Passer en représentation complexe : poser $\underline{x} = \hat{X}e^{i\omega t}$ avec $\hat{X} = Xe^{-i\varphi}$, remplacer les dérivées ($\dot{x} \to i\omega\underline{x}$, $\ddot{x} \to -\omega^2\underline{x}$), et prendre le module puis l'argument.

#### Solution
L'équation (11) devient $\left(\omega_0^2 - \omega^2 + 2i\zeta\omega_0\omega\right)\hat{X} = F_0/m$. Le module donne :

$$\boxed{X = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + (2\zeta\omega_0\omega)^2}}}$$

et l'argument :

$$\boxed{\tan\varphi = \frac{2\zeta\omega_0\omega}{\omega_0^2 - \omega^2}}$$

### Q18
> [!INDICATION]
> $F_0/k$ est le déplacement statique produit par la force $F_0$ ; utiliser $k = m\omega_0^2$ et poser $r = \omega/\omega_0$. Que représente alors $M$ ?

#### Solution
Avec $r = \omega/\omega_0$ et $k = m\omega_0^2$ :

$$\boxed{M = \frac{X}{F_0/k} = \frac{1}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}}$$

**Sens physique** : $M$ est le **facteur d'amplification dynamique**, rapport de l'amplitude de la réponse forcée au déplacement statique $F_0/k$ que produirait la même force appliquée lentement.

### Q19
> [!INDICATION]
> $M$ maximale ⇔ dénominateur minimal. Poser $u = r^2$ et annuler la dérivée de $(1-u)^2 + 4\zeta^2 u$ par rapport à $u$. Quelle condition sur $\zeta$ pour que ce maximum existe à $r > 0$ ?

#### Solution
$\frac{d}{du}[(1-u)^2 + 4\zeta^2 u] = -2(1-u) + 4\zeta^2 = 0$ donne $u = 1 - 2\zeta^2$, d'où la condition $\zeta < 1/\sqrt{2}$ :

$$\boxed{r_{res} = \sqrt{1-2\zeta^2}}$$

$$\boxed{\omega_{res} = \omega_0\sqrt{1-2\zeta^2}}$$

avec $M_{max} = \dfrac{1}{2\zeta\sqrt{1-\zeta^2}}$. Si $\zeta \geq 1/\sqrt{2}$, $M$ est maximale en $r = 0$ (pas de résonance).

### Q20
> [!INDICATION]
> Une période de vague de 8 s donne quelle pulsation d'excitation $\omega$ ? Calculer $r = \omega/\omega_0$ avec le $\omega_0$ de Q15, puis $M$. Comparer $r$ à $r_{res}$.

#### Solution
$\omega = 2\pi/8 \approx 0{,}785$ rad/s et $\omega_0 \approx 1{,}571$ rad/s :

$$r = \frac{\omega}{\omega_0} \approx 0{,}50$$

$$M = \frac{1}{\sqrt{(1-0{,}5^2)^2 + (2\times0{,}05\times0{,}5)^2}} \approx 1{,}33$$

**Conclusion** : $r \approx 0{,}5 \ll r_{res} \approx 0{,}997$ (résonance vers $T \approx T_0 \approx 4$ s) : **pas de résonance** ; la plateforme oscille à la période des vagues (8 s) avec amplitude $X \approx 1{,}33\,F_0/k$, soit ~1,3 fois le déplacement statique.

#### Compléments de cours — Partie I (oscillateur amorti et forcé)

**Régimes de l'oscillateur amorti.** L'équation $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = 0$ a pour polynôme caractéristique $r^2 + 2\zeta\omega_0 r + \omega_0^2 = 0$, de discriminant $\Delta = 4\omega_0^2(\zeta^2-1)$ : régime pseudo-périodique ($\zeta<1$, pseudo-pulsation $\omega_d = \omega_0\sqrt{1-\zeta^2}$), critique ($\zeta=1$) ou apériodique ($\zeta>1$). Le **décrément logarithmique** $\delta = \ln(x_n/x_{n+1}) = \zeta\omega_0\tau_d = 2\pi\zeta/\sqrt{1-\zeta^2} \approx 2\pi\zeta$ mesure l'amortissement expérimentalement (Q14–Q15).

**Réponse forcée sinusoïdale.** En complexe, $\left(\omega_0^2-\omega^2 + 2i\zeta\omega_0\omega\right)\hat{X} = F_0/m$ : amplitude $X$ et déphasage $\varphi = \arctan\frac{2\zeta\omega_0\omega}{\omega_0^2-\omega^2}$ (Q17). Le facteur d'amplification $M(r) = 1/\sqrt{(1-r^2)^2+(2\zeta r)^2}$ vaut 1 à basse fréquence ($r\to0$), diverge presque à la résonance pour $\zeta$ faible ($r_{res} = \sqrt{1-2\zeta^2}$, $M_{max} = 1/(2\zeta\sqrt{1-\zeta^2})$), et tend vers 0 à haute fréquence.

## Partie II — Modélisation : codage

**Rappel de cours** : discrétisation $t_n = n\Delta t$, tableaux numpy (`np.zeros(N)`, `np.linspace(0, tmax, N)`, `np.max`, `np.abs`). **Euler** (schéma explicite d'ordre 1) : $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n + a_n\Delta t$. **Leapfrog** (ordre 2, schéma décalé) : les vitesses sont évaluées aux demi-pas $t_{n+1/2}$, les positions aux pas entiers ; on approche $v_n \approx (v_{n+1/2}+v_{n-1/2})/2$ dans l'accélération, ce qui fait apparaître les facteurs $1 \pm \zeta\omega_0\Delta t$. L'énergie discrète est $E_i = \frac{1}{2}mv_i^2 + \frac{1}{2}kx_i^2$ ; pour Leapfrog, $v_i$ y est la moyenne des vitesses aux deux demi-pas voisins. Aide-mémoire numpy : `np.zeros(n)`, `np.linspace(debut, fin, n)`, `tab[i]`, `tab[:3]`, `np.max(tab)`.

### Q21
> [!INDICATION]
> Les $N$ points couvrent $N-1$ pas de temps sur la durée totale $t_{max}$ : quelle relation entre $N$, $t_{max}$ et $\Delta t$ ? Arrondir à l'entier inférieur et ajouter 1.

#### Solution
$t_{max} = (N-1)\Delta t$ :

```python
N = int(tmax/dt) + 1
```

### Q22
> [!INDICATION]
> Utiliser l'aide-mémoire : `np.linspace(debut, fin, n)` répartit uniformément `n` valeurs entre `debut` et `fin`. Quels bornes et quel nombre de points ?

#### Solution

```python
t = np.linspace(0, tmax, N)
```

(le pas vaut alors $t_{max}/(N-1) = \Delta t$ ; équivalent : `t = dt*np.arange(N)`).

### Q23
> [!INDICATION]
> Dans le cas général, quelle est l'accélération $a_n$ en fonction de $x_n$, $v_n$, $F_n$ (PFD sur $Ox$) ? Puis appliquer le schéma d'Euler (13).

#### Solution
$a_n = (F_n - \gamma v_n - k x_n)/m$, et le schéma (13) donne :

$$x_{n+1} = x_n + v_n\,\Delta t$$

$$v_{n+1} = v_n + \frac{F_n - \gamma v_n - k x_n}{m}\,\Delta t$$

### Q24
> [!INDICATION]
> Créer les tableaux `x`, `v`, `E` de dimension `N`, initialiser `x[0]`, `v[0]` et `E[0]`, puis boucler sur `i` de 0 à `N-2` en introduisant l'accélération intermédiaire `a`.

#### Solution
Variables introduites : `a` (accélération au point $i$) et `gamma` (constante $\gamma = 2\zeta m\omega_0$), supposée définie comme `x0` et `v0`.

```python
x = np.zeros(N); v = np.zeros(N); E = np.zeros(N)
x[0] = x0 ; v[0] = v0
E[0] = 0.5*m*v[0]**2 + 0.5*k*x[0]**2
for i in range(N-1):
    a = (F[i] - k*x[i] - gamma*v[i])/m
    x[i+1] = x[i] + v[i]*dt
    v[i+1] = v[i] + a*dt
    E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
```

### Q25
> [!INDICATION]
> Écrire $v_{n+1/2} - v_{n-1/2} = a_n\Delta t$ avec $a_n = (F_n - kx_n - \gamma v_n)/m$, approcher $v_n \approx (v_{n+1/2}+v_{n-1/2})/2$, et regrouper les termes en $v_{n+1/2}$ et $v_{n-1/2}$ (utiliser $\gamma/(2m) = \zeta\omega_0$).

#### Solution
Les développements de Taylor centrés donnent $x_{n+1} - x_n = v_{n+1/2}\,\Delta t + O(\Delta t^3)$ et $v_{n+1/2} - v_{n-1/2} = a_n\,\Delta t + O(\Delta t^3)$ : les termes d'ordre 2 se compensent. Avec $a_n = (F_n - kx_n - \gamma v_n)/m$ et $v_n \approx (v_{n+1/2}+v_{n-1/2})/2$, on obtient :

$$v_{n+1/2}\left(1+\zeta\omega_0\Delta t\right) = \left(1-\zeta\omega_0\Delta t\right)v_{n-1/2} - \omega_0^2\Delta t\,x_n + \frac{F_n}{m}\Delta t$$

soit :

$$\boxed{v_{n+1/2} = \frac{-\omega_0^2\Delta t\,x_n + (1-\zeta\omega_0\Delta t)\,v_{n-1/2} + \dfrac{F_n}{m}\Delta t}{1+\zeta\omega_0\Delta t}}$$

$$\boxed{x_{n+1} = x_n + v_{n+1/2}\,\Delta t}$$

> [!PIEGE]
> Dans Leapfrog, la mise à jour de $x$ utilise la **nouvelle** vitesse au demi-pas $v_{n+1/2}$ (schéma « kick puis drift »), et l'accélération contient le frottement évalué avec la vitesse moyenne aux deux demi-pas.

### Q26
> [!INDICATION]
> Quelles sont les dates auxquelles sont évalués $x[i+1]$ et $v[i+1]$ dans Leapfrog ? Pour l'énergie à l'instant $(i+1)\Delta t$, quelles vitesses encadrent cet instant, et sont-elles connues à l'itération $i$ ?

#### Solution
Dans Leapfrog, $x[i+1]$ est la position à l'instant $(i+1)\Delta t$. En revanche, $v[i+1]$ est la vitesse à l'instant $(i+1/2)\Delta t$. La vitesse à l'instant $(i+1)\Delta t$ est encadrée par $v[i+1]$ et $v[i+2]$. Or $v[i+2]$ n'est calculé qu'à l'itération suivante, et $v[N]$ n'existe pas. Utiliser $v[i+1]$ seul mélangerait deux instants décalés d'un demi-pas et ferait perdre l'ordre 2 du schéma. **On évalue donc plutôt $E[i]$**, dont les deux vitesses voisines sont connues à l'itération $i$.

### Q27
> [!INDICATION]
> L'énergie mécanique est la somme de l'énergie cinétique et de l'énergie potentielle élastique. Dans Leapfrog, à quels instants correspondent $x[i]$, $v[i]$ et $v[i+1]$ ? Comment estimer la vitesse à l'instant $i\Delta t$ ?

#### Solution
$x[i]$ est la position à l'instant $i\Delta t$. Les vitesses qui encadrent cet instant sont $v[i]$ et $v[i+1]$, prises aux demi-pas voisins. Leur moyenne donne la vitesse à l'instant $i\Delta t$, avec une erreur d'ordre 2 comme le schéma :

$$E_i = \frac{1}{2}m\left(\frac{v_{i-1/2} + v_{i+1/2}}{2}\right)^2 + \frac{1}{2}k\,x_i^2$$

```python
E[i] = 0.5*m*((v[i] + v[i+1])/2)**2 + 0.5*k*x[i]**2
```

Pour Euler, `x[i]` et `v[i]` sont au même instant : `E[i] = 0.5*m*v[i]**2 + 0.5*k*x[i]**2`.

> [!PIEGE]
> Écrire `0.5*m*v[i]**2 + 0.5*k*x[i]**2` pour Leapfrog associe une vitesse et une position décalées d'un demi-pas : l'erreur sur l'énergie devient d'ordre 1, en contradiction avec le tableau 2.

### Q28
> [!INDICATION]
> Traduire directement les deux équations (14) en code, en définissant `fac1 = 1 - zeta*om0*dt` et `fac2 = 1/(1 + zeta*om0*dt)` avant la boucle. Attention à l'ordre : d'abord `v[i+1]` (à partir de `x[i]`, `v[i]`), puis `x[i+1]` (à partir de `v[i+1]`).

#### Solution

```python
fac1 = 1 - zeta*om0*dt
fac2 = 1/(1 + zeta*om0*dt)
for i in range(N-1):
    v[i+1] = fac2*(-om0**2*dt*x[i] + fac1*v[i] + F[i]*dt/m)
    x[i+1] = x[i] + v[i+1]*dt
```

### Q29
> [!INDICATION]
> Ajouter dans la boucle, après le calcul de `v[i+1]`, la ligne de Q27 qui calcule `E[i]`. Quel élément de `E` reste alors non calculé ?

#### Solution

```python
for i in range(N-1):
    v[i+1] = fac2*(-om0**2*dt*x[i] + fac1*v[i] + F[i]*dt/m)
    x[i+1] = x[i] + v[i+1]*dt
    E[i] = 0.5*m*((v[i] + v[i+1])/2)**2 + 0.5*k*x[i]**2
```

`E[N-1]` n'est pas calculé, car il faudrait `v[N]` (voir Q35).

### Q30
> [!INDICATION]
> Écrire une fonction qui prend `F` en argument, crée les trois tableaux, initialise le cas $t=0$ (`x[0]`, `v[0]`, `E[0]`), puis applique la boucle d'Euler si `algo==0` et celle de Leapfrog si `algo==1`, et renvoie `x, v, E`. Utiliser $\gamma = 2\zeta m\omega_0$ pour éviter une variable de plus.

#### Solution

```python
def integration(F):
    x = np.zeros(N); v = np.zeros(N); E = np.zeros(N)
    x[0] = x0 ; v[0] = v0
    E[0] = 0.5*m*v[0]**2 + 0.5*k*x[0]**2
    if algo == 0:                      # Euler
        for i in range(N-1):
            a = (F[i] - k*x[i] - 2*zeta*om0*m*v[i])/m
            x[i+1] = x[i] + v[i]*dt
            v[i+1] = v[i] + a*dt
            E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
    elif algo == 1:                    # Leapfrog
        fac1 = 1 - zeta*om0*dt
        fac2 = 1/(1 + zeta*om0*dt)
        for i in range(N-1):
            v[i+1] = fac2*(-om0**2*dt*x[i] + fac1*v[i] + F[i]*dt/m)
            x[i+1] = x[i] + v[i+1]*dt
            E[i] = 0.5*m*((v[i] + v[i+1])/2)**2 + 0.5*k*x[i]**2
    return x, v, E
```

Pour Leapfrog, `v[0] = v0` tient lieu de $v_{-1/2}$ (figure 4) ; `E[0]` est recalculé dans la boucle, et `E[N-1]` reste non calculé (Q35).

### Q31
> [!INDICATION]
> La force d'excitation (9) est $F_{exc}(t) = F_0\cos(\omega t)$ : une seule ligne suffit, avec `cos` du module `math`.

#### Solution

```python
def force(F0, t, w):
    return F0*cos(w*t)
```

### Q32
> [!INDICATION]
> Créer un tableau `F` de zéros de dimension `N` ; si le booléen global `exc` est vrai, le remplir avec `force(F0, t[i], w)` ; sinon il reste nul. Retourner `F`.

#### Solution

```python
def force_exc():
    F = np.zeros(N)
    if exc:
        for i in range(N):
            F[i] = force(F0, t[i], w)
    return F
```

### Q33
> [!INDICATION]
> Deux lignes suffisent : construire le tableau des forces d'excitation, puis lancer l'intégration. (Les paramètres globaux — `dt`, `tmax`, `N`, `t`, `k`, `m`, `om0`, `zeta`, `x0`, `v0`, `algo`, `exc`, `F0`, `w` — sont définis avant.)

#### Solution

```python
F = force_exc()
x, v, E = integration(F)
```

### Q34
> [!INDICATION]
> Parcourir les `n` éléments des deux tableaux, calculer $|d[i]-dref[i]|$ à chaque fois, et garder le maximum (initialisé à 0). Variante vectorisée : `np.max(np.abs(d - dref))`.

#### Solution

```python
def ema(d, dref):
    n = len(d)
    emax = 0.0
    for i in range(n):
        e = abs(d[i] - dref[i])
        if e > emax:
            emax = e
    return emax
```

### Q35
> [!INDICATION]
> Pour Leapfrog, jusqu'à quel indice la boucle de Q29 renseigne-t-elle $E[i]$ ? Les tableaux gardent leur dimension $N$ : quel élément `ema` doit-elle ignorer ? Penser à la sélection `tab[:j]` de l'aide-mémoire.

#### Solution
Avec Leapfrog, $E[i]$ n'est calculé que pour $i = 0, \dots, N-2$, car $E[N-1]$ demanderait une vitesse `v[N]` qui n'existe pas. **L'indice maximal est donc $N-2$**, retenu aussi pour Euler afin de comparer les deux algorithmes sur les mêmes points. On réécrit `ema` sans le dernier élément :

```python
def ema(d, dref):
    n = len(d)
    return np.max(np.abs(d[:n-1] - dref[:n-1]))   # indices 0 à n-2
```

#### Compléments de cours — Partie II (schémas numériques)

**Schéma d'Euler explicite.** $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n + a_n\Delta t$ : développement de Taylor tronqué à l'ordre 1. Ordre global 1, **non réversible** et non conservatif : pour l'oscillateur non amorti, l'énergie est multipliée par $1+\omega_0^2\Delta t^2$ à chaque pas, si bien que le schéma est instable quel que soit $\Delta t$ (Q38).

**Schéma de Leapfrog.** Positions aux pas entiers, vitesses aux demi-pas : $v_{n+1/2} = v_{n-1/2} + a_n\Delta t$ (avec $v_n \approx (v_{n+1/2}+v_{n-1/2})/2$ dans $a_n$ pour le frottement), puis $x_{n+1} = x_n + v_{n+1/2}\Delta t$. Ordre global 2, **réversible en temps**, stable pour $\Delta t < 2/\omega_0$, erreur bornée en longue durée (comportement quasi conservatif). Contrepartie du décalage d'un demi-pas : l'énergie à $t_i$ demande la moyenne $(v[i]+v[i+1])/2$ (Q26–Q27).

**Aide-mémoire numpy utilisé.** `from math import *` et `import numpy as np` ; `tab = np.zeros(n)` ; `tab = np.linspace(debut, fin, n)` ; `tab[i]` ; `tab[:3]` ; `np.max(tab)`.

## Partie III — Modélisation : analyse des résultats d'un cas simple

**Rappel de cours** : l'erreur globale d'un schéma d'ordre $p$ varie comme $\Delta t^p$ (à pas « asymptotique », quand $\Delta t$ est assez petit) : diviser $\Delta t$ par $q$ divise l'erreur par $q^p$. Un algorithme est **réversible en temps** si, après un pas $+\Delta t$ suivi d'un pas $-\Delta t$, on retrouve exactement l'état initial. Pour un oscillateur conservatif, la réversibilité va de pair avec l'absence de dérive séculaire de l'énergie.

### Q36
> [!INDICATION]
> Calculer la période propre $T_0 = 2\pi/\omega_0$ avec le $\omega_0$ de Q15. À quelles fractions de $T_0$ correspondent les $\Delta t$ du tableau 2 ? Pour Euler, penser aussi à la dérive d'énergie sur les 10 s simulées (Q38).

#### Solution
$T_0 = 2\pi/\omega_0 \approx 2\pi/1{,}571 \approx 4{,}0$ s. Les $\Delta t$ du tableau (0,050 s à 0,001 s) valent de $T_0/80$ à $T_0/4000$, soit au moins ~80 points par période. On peut ainsi suivre l'oscillation et tester la convergence quand $\Delta t \to 0$. Pour Euler, cela ne suffit pas : sans amortissement, il est instable quel que soit $\Delta t$, l'énergie étant multipliée par $1+\omega_0^2\Delta t^2$ à chaque pas (Q38). Sa dérive sur 10 s ne reste faible que si $\omega_0^2\,t_{max}\,\Delta t \ll 1$, soit $\Delta t \ll 0{,}04$ s, d'où des pas jusqu'à $10^{-3}$ s.

$$T_0 = \frac{2\pi}{\omega_0} \approx 4{,}0\ \text{s}$$

> [!PIEGE]
> La condition $\Delta t < 2/\omega_0$ est la limite de stabilité de Leapfrog, pas celle d'Euler : sans amortissement, Euler explicite n'est stable pour aucun pas.

### Q37
> [!INDICATION]
> Comparer les EMA successives du tableau 2 aux rapports de $\Delta t$ correspondants : si $\Delta t$ est divisé par $q$, de combien l'erreur est-elle divisée ? Le rapport vaut-il $q$ (ordre 1) ou $q^2$ (ordre 2) ?

#### Solution
**Euler** : $128{,}02 \to 15{,}14 \to 7{,}12 \to 1{,}36$ J ; rapports $\approx 2{,}1$ (pour $\Delta t/2$) et $\approx 5{,}2$ (pour $\Delta t/5$) : l'erreur est **proportionnelle à $\Delta t$** → **ordre 1**. Le premier rapport, $\approx 8{,}5$ pour $\Delta t/5$, s'en écarte : à 0,050 s, l'erreur dépasse deux fois l'énergie initiale $E_0 \approx 54$ J et sort du régime linéaire (Q38). **Leapfrog** : $0{,}0837 \to 0{,}00335 \to 0{,}000837 \to 0{,}0000335$ J ; rapports $25$ (pour $\Delta t/5$) et $4$ (pour $\Delta t/2$), soit le carré du rapport sur $\Delta t$ : erreur **proportionnelle à $\Delta t^2$** → **ordre 2**.

> [!METHODE]
> Pour lire l'ordre d'un schéma sur un tableau d'erreurs : faire le rapport des erreurs et le rapporter au rapport des pas ; ordre $p$ si erreur divisée par $q^p$ quand $\Delta t$ est divisé par $q$.

### Q38
> [!INDICATION]
> Exprimer $E_{n+1}$ avec $x_{n+1} = x_n + v_n\Delta t$ et $v_{n+1} = v_n + a_n\Delta t$ (cas simple $a_n = -\omega_0^2 x_n$), développer, et faire disparaître les termes croisés grâce à $ma_n = -kx_n$. Quel est le signe du reste ? L'écrire enfin en fonction de $E_n$.

#### Solution
Avec $x_{n+1} = x_n + v_n\Delta t$ et $v_{n+1} = v_n + a_n\Delta t$ :

$$\begin{aligned} E_{n+1} - E_n &= \frac{1}{2}m\left(v_{n+1}^2-v_n^2\right) + \frac{1}{2}k\left(x_{n+1}^2-x_n^2\right) \\ &= \left(m\,v_n a_n + k\,x_n v_n\right)\Delta t + \frac{1}{2}\left(m\,a_n^2 + k\,v_n^2\right)\Delta t^2 \\ &= \frac{1}{2}\left(m\,a_n^2 + k\,v_n^2\right)\Delta t^2 \end{aligned}$$

car les termes en $\Delta t$ se compensent ($m a_n = -k x_n$). Comme $m\,a_n^2 = \omega_0^2\,k\,x_n^2$ et $k\,v_n^2 = \omega_0^2\,m\,v_n^2$, ce gain vaut $\omega_0^2\Delta t^2 E_n$ :

$$\boxed{E_{n+1} = \left(1 + \omega_0^2\Delta t^2\right)E_n}$$

**$E$ augmente à chaque pas, d'un même facteur $1 + \omega_0^2\Delta t^2 > 1$** : Euler injecte artificiellement de l'énergie, qui croît géométriquement. Après $n$ pas, $E_n = E_0\left(1 + \omega_0^2\Delta t^2\right)^n$, soit environ $E_0\,e^{\omega_0^2\Delta t\,t_n}$.

**Lien avec le tableau 2.** $\text{EMA} \approx E_0\left(e^{\omega_0^2\Delta t\,t_{max}} - 1\right)$, avec $E_0 = \frac{1}{2}kx_0^2 \approx 54$ J et $\omega_0^2 t_{max} \approx 24{,}7\ \text{s}^{-1}$. Pour $\Delta t$ petit, l'EMA vaut environ $E_0\,\omega_0^2 t_{max}\,\Delta t$ : elle est proportionnelle à $\Delta t$ (ordre 1, Q37). Elle vaut ainsi environ 1,36 J pour $\Delta t = 0{,}001$ s, comme dans le tableau. Pour $\Delta t = 0{,}050$ s, l'exposant vaut environ 1,23, d'où une EMA d'environ $1{,}3\times10^2$ J (128 J dans le tableau) et le premier rapport de 8,5 relevé en Q37. Cette dérive cumulative explique aussi la croissance de l'erreur en longue durée (Q42).

### Q39
> [!INDICATION]
> Quelles équations régissent le cas simple de la partie III ? Sont-elles invariantes par $t \to -t$ ? Que se passe-t-il pour un algorithme non réversible sur une longue simulation ?

#### Solution
Le cas simple (sans amortissement ni excitation) est un oscillateur **conservatif**, invariant par renversement du temps. Un algorithme non réversible introduit une irréversibilité artificielle : dérive systématique de l'énergie et de la phase, qui s'accumule avec la durée. La réversibilité est donc un test pertinent de la fidélité de l'intégrateur, crucial pour les longues simulations.

### Q40
> [!INDICATION]
> Appliquer un pas $+\Delta t$ puis un pas $-\Delta t$ à partir de $(x_n, v_n)$. Pour Euler, calculer $\bar{x}_n = x_{n+1} - v_{n+1}\Delta t$ et utiliser $a_n = -\omega_0^2 x_n$. Pour Leapfrog, la relation $x_{n+1} = x_n + v_{n+1/2}\Delta t$ s'inverse directement.

#### Solution
**Euler** : $\bar{x}_n = x_{n+1} - v_{n+1}\Delta t = x_n - a_n\Delta t^2 = x_n(1 + \omega_0^2\Delta t^2)$ :

$$\boxed{\text{Euler : } \bar{x}_n = x_n\left(1 + \omega_0^2\Delta t^2\right) \neq x_n}$$

**Leapfrog** :

$$\boxed{\text{Leapfrog : } \bar{x}_n = x_{n+1} - v_{n+1/2}\Delta t = x_n}$$

On peut déjà conclure pour Euler : il n'est pas réversible. Pour Leapfrog, $\bar{x}_n = x_n$ ne suffit pas : il faut encore examiner la vitesse (Q41).

### Q41
> [!INDICATION]
> Pour Euler, calculer aussi $\bar{v}_n = v_{n+1} - a_{n+1}\Delta t$ et utiliser $a_n - a_{n+1} = \omega_0^2 v_n\Delta t$. Pour Leapfrog, revenir sur la mise à jour de la vitesse : $\bar{v}_{n-1/2} = v_{n+1/2} - a_n\Delta t$. Conclure.

#### Solution
**Euler** :

$$\boxed{\bar{v}_n = v_n\left(1 + \omega_0^2\Delta t^2\right) \neq v_n}$$

**Leapfrog** :

$$\boxed{\bar{v}_{n-1/2} = v_{n+1/2} - a_n\Delta t = v_{n-1/2}}$$

**Conclusion** : Leapfrog est **réversible en temps** (position et vitesse retrouvées exactement), Euler **ne l'est pas** — cohérent avec la dérive d'énergie d'Euler (Q38 : le facteur $1+\omega_0^2\Delta t^2 > 1$ correspond au gain d'énergie).

### Q42
> [!INDICATION]
> Lire la figure 5 : quelle courbe croît avec $t$, et jusqu'à quelle valeur à 60 s ? Laquelle reste bornée ? Comparer à $x_0 = 0{,}02$ m, puis relier à la dérive d'énergie de Q38.

#### Solution
À $\Delta t = 0{,}001$ s sur 60 s, l'erreur $|e_x|$ d'**Euler** oscille et s'annule environ deux fois par période. Son **enveloppe croît linéairement** jusqu'à environ $1{,}5\times10^{-3}$ m à 60 s, soit 7 à 8 % de $x_0$. Celle de **Leapfrog reste bornée**, indiscernable de zéro à cette échelle (très inférieure à $10^{-4}$ m). On met en évidence la **dérive séculaire d'Euler** : l'amplitude croît comme $e^{\omega_0^2\Delta t\,t/2}$ (Q38), soit un écart d'environ $x_0\,\omega_0^2\Delta t\,t/2 \approx 1{,}5\times10^{-3}$ m à 60 s. L'erreur de Leapfrog, elle, ne s'accumule pas en longue durée.

> [!PIEGE]
> L'erreur d'Euler n'est pas une droite : $|e_x|$ s'annule deux fois par période, c'est son **enveloppe** qui croît linéairement. Et l'erreur de Leapfrog n'est pas nulle : elle est seulement bornée, et trop petite pour être visible à cette échelle.

### Q43
> [!INDICATION]
> Récapituler : ordre, réversibilité, comportement de l'énergie et de l'erreur en longue durée pour chaque algorithme. Lequel retient-on pour plusieurs heures, et à quelle condition sur $\Delta t$ ?

#### Solution
- **Euler** : ordre 1, non réversible, énergie qui croît à chaque pas (Q38), erreur séculaire en $x$ (Q42) → peu adapté aux longues simulations.
- **Leapfrog** : ordre 2, réversible en temps, erreur bornée en longue durée (énergie oscillant autour de la valeur exacte sans dérive) → **bien adapté à une simulation de plusieurs heures**, à condition de prendre $\Delta t \ll T_0$ pour la précision (l'énergie $E[i]$ étant calculée avec la vitesse moyenne des deux demi-pas voisins, Q27).

**Conclusion** : pour plusieurs heures de simulation, on retient **Leapfrog** avec un pas de temps suffisamment petit.

## Bilan

**Méthodes à retenir** :

- Oscillateur harmonique : $\omega_0 = \sqrt{k/m}$, $E = \frac{1}{2}kR_0^2$ conservée ; PFD projeté sur l'axe du mouvement (les forces perpendiculaires n'interviennent pas) (Q1–Q7) ;
- Amortissement visqueux : $\zeta = \gamma/(2\sqrt{km})$, régime pseudo-périodique $\omega_d = \omega_0\sqrt{1-\zeta^2}$ pour $\zeta<1$, décrément logarithmique $\ln(x_1/x_2) = 2\pi\zeta/\sqrt{1-\zeta^2} \approx 2\pi\zeta$, $dE/dt = -\gamma\dot{x}^2$ (Q8–Q15) ;
- Forçage sinusoïdal : représentation complexe, $X = \frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+(2\zeta\omega_0\omega)^2}}$, $\tan\varphi = \frac{2\zeta\omega_0\omega}{\omega_0^2-\omega^2}$, $M = 1/\sqrt{(1-r^2)^2+(2\zeta r)^2}$, résonance $r = \sqrt{1-2\zeta^2}$ si $\zeta<1/\sqrt{2}$ (Q16–Q20) ;
- Numérique : $N = int(tmax/dt)+1$, `np.linspace(0, tmax, N)` ; Euler (ordre 1) et Leapfrog (ordre 2, schéma décalé, facteurs `fac1`, `fac2`, énergie `E[i]` avec la vitesse moyenne `(v[i] + v[i+1])/2`) ; fonctions `integration`, `force`, `force_exc`, `ema` limitée aux indices 0 à $N-2$ (Q21–Q35) ;
- Analyse : ordre lu sur les rapports d'EMA ; Euler : $E_{n+1} = (1+\omega_0^2\Delta t^2)E_n$ et non réversible ; Leapfrog : réversible et erreur bornée en longue durée → choisi pour plusieurs heures (Q36–Q43).

**Pré-requis à revoir** : équations différentielles linéaires du 2nd ordre à coefficients constants, représentation complexe des régimes sinusoïdaux, développements de Taylor (schémas d'Euler), schémas numériques décalés (Leapfrog), numpy de base (`zeros`, `linspace`, `max`, `abs`).

**Questions classiques transposables** : Q3–Q4 (mise en amplitude/phase), Q6 (conservation de l'énergie), Q13–Q15 (décrément logarithmique et mesure d'amortissement), Q17–Q19 (réponse fréquentielle et résonance), Q25/Q28 (Leapfrog avec frottement), Q37 (lecture d'ordre sur un tableau), Q38/Q40–Q41 (dérive d'énergie et réversibilité), Q43 (choix d'un intégrateur pour longue durée).