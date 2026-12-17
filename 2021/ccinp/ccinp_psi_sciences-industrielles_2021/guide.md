# CCINP PSI — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ec6c5b48bd0cfdeb2f5fab64535c6a62b725d60a#diff-ea56d6eebb03c0ed21ddeb47ac25aefbc85a9d598922c2ceb4f5747a9c252c56) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2021 (épreuve mutualisée avec e3a-Polytech, PSI7SI, **durée 4 h, calculatrices interdites**). Le sujet (15 pages + document réponse de 12 pages) étudie le **robot TROOPER** (INSTAR ROBOTICS), destiné à déplacer des pots en culture hors-sol : tâche de référence = 4 rangées de 6 pots d'une zone à une autre (distance entre rangées correspondantes $L = 10$ m, rangées espacées de $\ell = 50$ cm, prise/dépose d'une rangée $T_p = 30$ s).

**Découpage et notions mobilisées** — cinq parties, **34 questions** :

- **Partie I — Problématique et objectif** (sans question) : besoin des pépiniéristes et rôle du robot TROOPER.
- **Partie II — Cahier des charges (Q1–Q2)** : modélisation temporelle d'une tâche logistique (somme de durées et de distances), chaînes d'énergie et d'information (SysML) ;
- **Partie III — Déplacement du robot (Q3–Q18)** : chaîne de transmission ($k_t = k_r r$), profil de vitesse en trapèze, modèle du moteur à courant continu (équations (1)–(4)), réponse à une rampe, fonction de transfert et schéma-bloc d'asservissement, correcteur PI, temps de réponse à 5 %, théorème de l'énergie cinétique en pente, torseurs cinématiques et roulement sans glissement en virage ;
- **Partie IV — Prise des pots (Q19–Q31)** : mécanisme d'indexage, degré d'hyperstatisme (modèle spatial), statique et frottement de Coulomb, torseurs d'action mécanique, basculement (moment de la statique), PFD/TMD et loi de Coulomb (glissement) ;
- **Partie V — Synthèse (Q32–Q34)** : lecture et complétion d'un diagramme d'état.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 min par question. Les questions de calcul direct rapportent vite : Q1, Q3, Q4, Q7, Q10, Q13, Q14, Q16–Q17, Q23, Q26–Q31. Réserver du temps aux tracés et aux diagrammes à compléter sur le document réponse (Q6, Q11, Q18, Q32–Q34). **Questions abordables à ne pas manquer** : Q1–Q4, Q9–Q10, Q15–Q17, Q21, Q23, Q26–Q27, Q29–Q31.

## Partie I — Problématique et objectif

Le déplacement répété des pots est une tâche pénible en culture hors-sol. Le sujet étudie les solutions retenues pour l'automatiser.

## Partie II — Cahier des charges

Cette partie pose le cahier des charges chiffré : déplacer 4 rangées de 6 pots entre deux zones dont les rangées correspondantes sont distantes de $L = 10$ m, rangées espacées de $\ell = 0{,}5$ m, en un temps au plus égal à celui d'un employé ($T_m = 320$ s), avec des prises/déposes de $T_p = 30$ s. **Rappel de cours** : une chaîne d'énergie se lit Alimenter → distribuer → convertir → transmettre → agir ; une chaîne d'information : acquérir → traiter → communiquer.

### Q1
> [!INDICATION]
> Compter d'abord les opérations de prise/dépose (combien de fois $T_p$ intervient-il sur les 4 rangées ?), puis les distances parcourues à vitesse $V$ : allers chargés, retours à vide, déplacements inter-rangées.

> [!INDICATION]
> La durée totale s'écrit $T = 8T_p + D/V$ avec $D$ la distance totale ; isoler $V$ dans $T \le T_m$. Ne pas oublier que le robot ne revient pas après la dernière rangée.

#### Solution
Pour chaque rangée : prise ($T_p$), trajet chargé zone 1 → zone 2 ($L$), dépose ($T_p$). Sur la figure 3, le retour à vide vers la rangée suivante mesure $L+\ell$, car celle-ci est décalée vers la gauche dans les deux zones. Au total : 8 opérations de prise/dépose et une distance

$$D = 4L + 3L + 3\ell = 7L + 3\ell$$

La durée de la tâche est $T = 8T_p + D/V \le T_m$. Pour $T_m>8T_p$, on obtient

$$\boxed{V \ge \frac{7L + 3\ell}{T_m - 8T_p}}$$

Application numérique ($L = 10$ m, $\ell = 0{,}5$ m, $T_m = 320$ s, $T_p = 30$ s) :

$$V \ge \frac{71{,}5}{320 - 240} = \frac{71{,}5}{80}\ \text{m·s}^{-1}$$

$$\boxed{V_{\min} = 0{,}89375\ \text{m·s}^{-1} \approx 3{,}22\ \text{km·h}^{-1}}$$

Au centième de mètre par seconde, il faut choisir au moins $0{,}90$ m/s pour tenir le délai.

Cohérence : à $V_{max} = 1{,}1$ m/s, la tâche dure $240 + 71{,}5/1{,}1 \approx 305$ s $\le 320$ s.

> [!METHODE]
> Pour une tâche logistique cyclique : compter séparément les temps fixes (manutention) et les temps de déplacement (distance/vitesse), puis confronter à la durée imposée.

> [!PIEGE]
> Oublier les retours à vide (compter seulement 4 allers) ou compter un retour après la dernière rangée : la distance totale n'est pas $4L$ mais $7L + 3\ell$.

### Q2
> [!INDICATION]
> Suivre les transformations de l'énergie depuis la batterie jusqu'aux roues. Quel composant module la tension et lequel adapte la vitesse de rotation ?

> [!INDICATION]
> Distinguer les deux entrées « environnement » et « position ». Repérer quel organe envoie les consignes et quel autre commande chaque hacheur.

#### Solution
Chaîne d'énergie : **Alimenter** = batterie 100 V (énergie électrique) → **Distribuer** = hacheur (énergie électrique modulée) → **Convertir** = moteur (énergie mécanique de rotation) → **Transmettre** = réducteur $k_r = 1/40$ → **Agir** = roues motrices (robot déplacé).

Chaîne d'information, de haut en bas sur le document réponse :

- **Acquérir** l'environnement avec le LIDAR → **Traiter** avec le micro-ordinateur, qui reçoit aussi la commande de l'utilisateur et envoie les consignes aux cartes. La liaison Bluetooth assure la fonction **Communiquer** avec la tablette.
- **Acquérir** la position de chaque axe moteur avec son codeur incrémental → **Traiter** avec la carte de commande du moteur. La carte transmet l'ordre au hacheur correspondant.

> [!METHODE]
> Suivre séparément le trajet des consignes, celui des mesures et celui des ordres envoyés aux préactionneurs.

## Partie III — Déplacement du robot

**III.1 — Nécessité d'un asservissement en vitesse.** Données : $r = 15$ cm, $k_r = 1/40$ (donc $k_t = k_r r = 3{,}75 \cdot 10^{-3}$ m), moteur : $J_m = 3{,}4 \cdot 10^{-3}$ kg·m², $k_m = 0{,}2$ N·m·A⁻¹, $R_m = 1$ Ω, 3 000 tr/min max.

**Rappels de cours** : vitesse linéaire du robot $v = k_t\omega_m$ ; profil en trapèze = accélération constante, palier de vitesse, décélération constante, l'aire du trapèze est la distance parcourue ; équations d'un moteur à courant continu : $u_m = R_m i_m + k_m\omega_m$, $C_m = k_m i_m$, principe fondamental de la dynamique (PFD) appliqué à l'ensemble en mouvement.

### Q3
> [!INDICATION]
> La vitesse maximale du robot s'obtient à la vitesse maximale du moteur, à travers le réducteur et la roue : $v_{max} = k_t\,\omega_{m,max}$ avec $k_t = k_r r$. Convertir 3 000 tr/min en rad/s.

#### Solution
$$\omega_{m,max} = 3\,000 \times \frac{2\pi}{60} = 100\pi \approx 314\ \text{rad·s}^{-1}$$

$$v_{max} = k_t\,\omega_{m,max} = 3{,}75 \cdot 10^{-3} \times 100\pi \approx 1{,}18\ \text{m·s}^{-1}$$

$$\boxed{v_{max} \approx 4{,}24\ \text{km·h}^{-1} \ge 4\ \text{km·h}^{-1}}$$

**Le critère de vitesse maximale (Id 1.5.2) est respecté.**

> [!PIEGE]
> Ne pas oublier le réducteur : la vitesse de la roue vaut $k_r\omega_m$, pas $\omega_m$ (sinon on trouverait 47 m/s, absurde).

### Q4
> [!INDICATION]
> La distance parcourue est l'aire du trapèze de vitesse. Exprimer cette aire en fonction de $V_{max}$, $T$ et $\delta t$ (grande base $T$, petite base $T - 2\delta t$).

> [!INDICATION]
> $V_{max}$ est celle du diagramme des exigences (4 km/h) ; convertir en m/s (diviser par 3,6).

#### Solution
Aire du trapèze :

$$D = \frac{T + (T - 2\delta t)}{2}\,V_{max} = V_{max}(T - \delta t)$$

d'où :

$$\boxed{\delta t = T - \frac{D}{V_{max}}}$$

Avec $V_{max} = 4$ km/h $= \frac{10}{9}$ m/s, $D = 10$ m, $T = 10$ s :

$$\delta t = 10 - \frac{10}{10/9} = 10 - 9\ \text{(en secondes)}$$

$$\boxed{\delta t = 1\ \text{s}}$$

(avec $V_{max} = 1{,}1$ m/s arrondi : $\delta t \approx 0{,}91$ s.)

> [!METHODE]
> Trapèze de vitesse : distance = aire = hauteur × (grande base + petite base)/2 ; ici la petite base vaut $T - 2\delta t$ car accélération et décélération ont même durée $\delta t$.

### Q5
> [!INDICATION]
> Éliminer $i_m$ et $C_m$ entre (1) et (3), reporter dans (2) avec $C_r = 0$, puis remplacer $\omega_m$ par $v/k_t$ grâce à (4).

> [!INDICATION]
> Mettre l'équation sous la forme $\tau_m\,\dot v + v = K u_m$ ; pour vérifier la solution proposée, calculer $\dot v$, injecter, et identifier le coefficient de $t$.

#### Solution
De (1) et (3) : $C_m = k_m(u_m - k_m\omega_m)/R_m$. Dans (2) avec $C_r = 0$ et $\omega_m = v/k_t$ :

$$2\,\frac{k_m}{R_m}\left(u_m - \frac{k_m}{k_t}v\right) = \frac{J}{k_t}\frac{dv}{dt}$$

$$\boxed{\tau_m\,\frac{dv}{dt} + v = \frac{k_t}{k_m}\,u_m}$$

$$\boxed{\tau_m = \frac{J R_m}{2k_m^2}}$$

Vérification pour $u_m = (u_0/\delta t)\,t$ : avec $v = \alpha_0(t - \tau_m + \tau_m e^{-t/\tau_m})$, on a $v(0) = 0$, $\dot v = \alpha_0(1 - e^{-t/\tau_m})$, donc

$$\tau_m\dot v + v = \alpha_0\left[\tau_m(1 - e^{-t/\tau_m}) + t - \tau_m + \tau_m e^{-t/\tau_m}\right] = \alpha_0\,t$$

Il vient $\alpha_0 = (k_t/k_m)(u_0/\delta t)$ :

$$\boxed{\alpha_0 = \frac{k_t\,u_0}{k_m\,\delta t}}$$

$$\boxed{\tau_m = \frac{J R_m}{2k_m^2}}$$

> [!METHODE]
> Pour vérifier qu'une fonction est solution d'une équation différentielle linéaire : calculer sa dérivée, substituer, simplifier — les exponentielles doivent se compenser.

### Q6
> [!INDICATION]
> En régime de rampe, la solution de Q5 se comporte comme $v \approx \alpha_0(t - \tau_m)$ : tracer le prolongement de la partie linéaire de la courbe simulée et lire son intersection avec l'axe des temps.

> [!INDICATION]
> C'est aussi le retard horizontal entre la consigne en rampe et la courbe simulée sur la figure 5.

#### Solution
Pour $t$ grand devant $\tau_m$, le terme exponentiel de Q5 devient négligeable. La droite $v = \alpha_0(t-\tau_m)$ coupe donc l'axe des temps en $\tau_m$.

Sur le document réponse (p. 3), tracer la parallèle à la consigne passant par le point de la courbe réelle à $t \simeq 0{,}60$ s et $v = 2$ km/h. À cette même vitesse, la consigne passe à $0{,}50$ s. Le prolongement coupe l'axe des temps à $0{,}60-0{,}50$ s.

$$\boxed{\tau_m \approx 0{,}1\ \text{s}}$$

Cette lecture concorde avec la valeur $\tau_m = 0{,}1$ s utilisée en Q10.

> [!PIEGE]
> Ne pas confondre $\tau_m$ avec le temps de montée de la consigne ($\delta t$) : la constante de temps se lit sur la réponse, pas sur la consigne.

### Q7
> [!INDICATION]
> Passer en Laplace (conditions initiales nulles) sur (1), (2), (3) ; éliminer $I_m(p)$ et $C_m(p)$ pour exprimer $\Omega_m(p)$ en fonction de $U_m(p)$ et $C_r(p)$.

> [!INDICATION]
> Mettre chaque fonction de transfert sous forme canonique $K/(1+\tau p)$ en faisant apparaître $\tau_m = JR_m/(2k_m^2)$.

#### Solution
(1) et (3) : $C_m = k_m(U_m - k_m\Omega_m)/R_m$ ; (2) : $2C_m - C_r = Jp\,\Omega_m$. D'où :

$$\left(Jp + \frac{2k_m^2}{R_m}\right)\Omega_m = \frac{2k_m}{R_m}U_m - C_r$$

$$\boxed{\Omega_m(p) = H_m(p)\,U_m(p) + H_r(p)\,C_r(p)}$$

$$\boxed{H_m(p) = \frac{1/k_m}{1 + \tau_m p} = \frac{5}{1 + 0{,}1\,p}\ \text{(rad·s}^{-1}\text{)·V}^{-1}}$$

$$\boxed{H_r(p) = -\frac{R_m/(2k_m^2)}{1 + \tau_m p} = -\frac{12{,}5}{1 + 0{,}1\,p}\ \text{(rad·s}^{-1}\text{)·(N·m)}^{-1}}$$

> [!METHODE]
> Dans le modèle sans inductance du sujet, le moteur à courant continu se comporte comme un passe-bas du premier ordre entre tension et vitesse (constante de temps électromécanique $\tau_m$), avec une entrée perturbatrice couple résistant (signe −).

### Q8
> [!INDICATION]
> Convertir le nombre d'incréments par tour en incréments par radian. Repérer sur le schéma où s'additionnent les deux contributions de Q7.

> [!INDICATION]
> Pour que l'écart soit nul si $v_c=v$, comparer les deux signaux numériques dans la même unité.

#### Solution
$$\boxed{K_c = \frac{628}{2\pi} \approx 100\ \text{inc·rad}^{-1}}$$

Le signal de retour vaut $n_m = K_c\omega_m=(K_c/k_t)v$ en incréments par seconde. Pour que $n_c = K_a v_c$ coïncide avec $n_m$ lorsque $v_c=v$, on choisit

$$\boxed{K_a = \frac{K_c}{k_t} \approx 2{,}67 \cdot 10^{4}\ \text{inc·m}^{-1}}$$

Le second sommateur additionne les deux sorties de Q7, le signe négatif étant inclus dans $H_r(p)$. Le retour se prend sur $\Omega_m$ avant $k_t$.

```text
                            Cr → [Hr(p)] → ┐
                                           ↓ (+)
Vc → [Ka] → (+) → [C(p)] → Um → [Hm(p)] → (+) → Ωm ─┬→ [kt] → V
             ↑ (−)                                  │
             └──────────← [Kc] ←────────────────────┘
```

> [!METHODE]
> Distinguer la chaîne directe et la chaîne de retour. Le point de prélèvement dépend de la grandeur mesurée par le capteur.

### Q9
> [!INDICATION]
> Séparer les deux termes de $C(p)$ et identifier l'action de chacun sur l'écart de vitesse.

> [!INDICATION]
> Pour une consigne et un couple résistant constants, que deviendrait la sortie d'un intégrateur si l'écart restait non nul ?

#### Solution
$$C(p) = K_p\left(1 + \frac{1}{\tau_i p}\right)$$

C'est un **correcteur proportionnel-intégral (PI)**. Pour une consigne et un couple résistant constants, tout écart permanent non nul ferait croître en valeur absolue la sortie de l'intégrateur. En boucle fermée stable, l'**erreur statique est donc nulle**. Le choix $\tau_i = \tau_m$ **compense le pôle du moteur**, la FTBO devenant $K_p K_m K_c/(\tau_m p)$ (intégrateur pur) et la FTBF un premier ordre réglable directement.

> [!PIEGE]
> Ne pas confondre PI et PID : il n'y a pas de terme dérivé ici ; et l'intérêt du réglage $\tau_i = \tau_m$ est la compensation exacte du pôle moteur (pas une valeur « au hasard »).

### Q10
> [!INDICATION]
> Avec $\tau_i = \tau_m$, calculer $FTBO = C(p)\,K_mK_c/(1+\tau_m p)$ : que reste-t-il ? En déduire la FTBF (premier ordre) et sa constante de temps.

> [!INDICATION]
> Pour un premier ordre, $T_{r5\%} \simeq 3\tau$. Exprimer $\tau$ en fonction de $K_p$, $\tau_m$, $K_mK_c$, puis résoudre $T_{r5\%} = 0{,}3$ s.

#### Solution
$$FTBO(p) = \frac{K_p K_m K_c}{\tau_m p}$$

$$FTBF(p) = \frac{1}{1 + \dfrac{\tau_m}{K_p K_m K_c}p}$$

La boucle fermée est du premier ordre, de constante de temps $\tau_{BF} = \dfrac{\tau_m}{K_p K_m K_c}$. Pour une réponse indicielle, l'écart relatif atteint $5\,\%$ lorsque $e^{-T_{r5\%}/\tau_{BF}}=0{,}05$.

$$T_{r5\%} = \tau_{BF}\ln 20 \simeq 3\tau_{BF}$$

Avec $T_{r5\%} = 0{,}3$ s, $\tau_m = 0{,}1$ s et $K_m K_c = 500\ \text{inc·s}^{-1}\text{·V}^{-1}$, on obtient

$$\boxed{K_p = \frac{\tau_m\ln 20}{K_m K_c\,T_{r5\%}} \approx 2{,}0 \cdot 10^{-3}\ \text{V·s·inc}^{-1}}$$

> [!METHODE]
> Correcteur PI + pôle compensé = FTBO intégrateur pur → FTBF du 1er ordre : le réglage du temps de réponse se fait en une ligne ($T_{r5\%} \simeq 3\tau_{BF}$).

### Q11
> [!INDICATION]
> Examiner les premiers instants sur l'agrandissement du document réponse. La vitesse réelle augmente-t-elle dès que la consigne devient positive ?

> [!INDICATION]
> Distinguer le comportement au démarrage de l'écart de suivi sur la rampe. Comparer ensuite les vitesses au palier.

#### Solution
Sur le document réponse (p. 5), entourer **le segment horizontal à vitesse nulle**, de $t=0$ à environ $0{,}08$ s, alors que la consigne croît déjà. Le couple moteur doit dépasser un **seuil** pour vaincre le frottement sec et démarrer.

L'écart qui subsiste sur la rampe est aussi lié à la dynamique de la boucle. Au palier, la figure 6 montre que la vitesse rejoint **4 km/h** sans erreur permanente grâce à l'action intégrale. L'asservissement est donc pertinent pour maintenir la vitesse demandée malgré le frottement.

> [!PIEGE]
> Un simple retard de suivi sur une rampe existe aussi avec le modèle linéaire de Q5. Ici, c'est l'immobilité initiale qui révèle le seuil.

**III.2 — Comportement en pente.** **Rappels de cours** : TEC : $dE_c/dt = P_{ext} + P_{int}$ ; roulement sans glissement → puissance des actions de contact nulle ; puissance d'un couple $C$ sur un arbre tournant à $\omega$ : $C\omega$. En pente d'angle $\alpha$, la puissance du poids est $-mgv\sin\alpha$.

### Q12
> [!INDICATION]
> Appliquer le TEC au robot chargé (masse $M + 6m$) ; distinguer la translation d'ensemble et la rotation des deux rotors. Quelles sont $E_c$, $P_{int}$ (les deux moteurs) et $P_{ext}$ (poids seul) ?

> [!INDICATION]
> Remplacer $\omega_m$ par $v/k_t$ dans l'énergie et dans la puissance. Identifier les coefficients de l'équation demandée.

#### Solution
L'énoncé néglige l'inertie des roues et des réducteurs. En conservant celle des deux rotors, notée $J_m$ par moteur puisque l'inertie du réducteur est négligée, on obtient

$$E_c = \frac{1}{2}(M+6m)v^2 + 2\,\frac{1}{2}J_m\left(\frac{v}{k_t}\right)^2$$

Le roulement sans glissement annule la puissance des contacts au sol. Les deux moteurs fournissent la puissance intérieure $P_{int} = 2C_m\omega_m = 2C_m v/k_t$. La puissance extérieure est celle du poids, $P_{ext} = -(M+6m)gv\sin\alpha$. En dérivant $E_c$ et en divisant le bilan de puissance par $v>0$, on obtient

$$\boxed{M_{eq}\dot v = \frac{C_m}{r_{eq}} - F_{r,eq}}$$

avec :

$$\boxed{M_{eq} = M + 6m + \frac{2J_m}{k_t^2} \approx 604\ \text{kg}}$$

$$\boxed{r_{eq}=\frac{k_t}{2}=1{,}875\cdot 10^{-3}\ \text{m}}$$

$$\boxed{F_{r,eq} = (M+6m)g\sin\alpha}$$

À la pente maximale $\alpha=10^\circ$ (exigence 1.2.1), on trouve environ $208$ N avec $g=10$ m/s². Le sujet retient $200$ N et $r_{eq}\simeq 2$ mm pour la suite.

**La valeur imposée $M_{eq}=120$ kg suppose de négliger aussi l'inertie de rotation des moteurs.** On a alors $E_c=\tfrac12(M+6m)v^2$. Avec le $J_m$ indiqué en III.1, le terme omis vaut environ $484$ kg. On adopte les valeurs imposées pour les Q13 et Q14.

> [!METHODE]
> TEC avec moteur embarqué : la puissance du couple moteur est intérieure au système ($P_{int} = C\omega$), celle du poids lui est extérieure. Diviser par $v$ en mouvement pour faire apparaître l'équation du mouvement.

### Q13
> [!INDICATION]
> Inverser la relation de Q12 : $C_m = r_{eq}(M_{eq}\dot v + F_{r,eq})$. Découper le profil trapèze en trois phases et calculer $\dot v$ sur chacune.

> [!INDICATION]
> Utiliser les trois constantes numériques imposées après Q12. Comparer la valeur absolue du terme d'inertie à l'effort dû à la pente.

#### Solution
Les pentes successives du profil de vitesse sont $+1{,}1$, $0$ et $-1{,}1$ m/s². On utilise $M_{eq}=120$ kg, $r_{eq}=2\cdot10^{-3}$ m et $F_{r,eq}=200$ N.

$$C_{m,acc} = r_{eq}\left(M_{eq}\frac{V_{max}}{\delta t} + F_{r,eq}\right) = \boxed{0{,}664\ \text{N·m}}$$

$$C_{m,palier} = r_{eq}F_{r,eq} = \boxed{0{,}40\ \text{N·m}}$$

$$C_{m,dec} = r_{eq}\left(F_{r,eq} - M_{eq}\frac{V_{max}}{\delta t}\right) = \boxed{0{,}136\ \text{N·m}}$$

Allure en créneaux :

```text
Cm (N·m)
0,66 ┤───┐
0,40 ┤   └───────────────────────────────┐
0,14 ┤                                   └────
   0 └───┬───────────────────────────────┬───┬──→ t (s)
     0   1                               9  10
```

> [!PIEGE]
> Le poids seul freinerait trop le robot. On a $F_{r,eq}=200$ N contre $M_{eq}|\dot v|=132$ N. Le couple moteur reste donc positif même pendant la décélération.

### Q14
> [!INDICATION]
> Exprimer le couple sous tension constante en fonction de la vitesse angulaire. À quelle vitesse est-il maximal en marche avant ?

> [!INDICATION]
> Comparer le couple demandé à celui disponible au même régime, ou calculer la tension requise juste avant la fin de l'accélération.

#### Solution
D'après (1) et (3), $C_m=k_m(U-k_m\omega_m)/R_m$ décroît avec la vitesse. Pour $\omega_m\geq 0$, le maximum est obtenu rotor bloqué.

$$C_{max} = k_m\frac{U}{R_m} = \boxed{20\ \text{N·m}}$$

Le couple maximal demandé est $0{,}664$ N·m (Q13). Juste avant la fin de l'accélération, les besoins en couple et en vitesse sont simultanément maximaux. La vitesse moteur atteint $V_{max}/k_t \simeq 293$ rad/s, sous la limite de $314$ rad/s.

$$u_m = R_m\frac{C_{m,acc}}{k_m} + k_m\frac{V_{max}}{k_t} \approx 3{,}32 + 58{,}67 \approx 62\ \text{V}$$

Au palier, $C_m=0{,}40$ N·m donne $i_m=2$ A et $u_m\simeq60{,}7$ V. La tension requise reste inférieure à $100$ V. **La motorisation est adaptée à la montée.**

> [!METHODE]
> Le couple maximal à l'arrêt ne suffit pas à valider le choix du moteur. Vérifier aussi la tension nécessaire au point de fonctionnement le plus exigeant.

**III.3 — Pilotage du robot.** **Rappels de cours** : pour un solide, $\vec V(M)=\vec V(O)+\vec\Omega \wedge \overrightarrow{OM}$. La composition des vitesses s'applique au même point dans les deux mouvements. En roulement sans glissement sur le sol fixe, la vitesse du point de contact de la roue par rapport au sol est nulle.

### Q15
> [!INDICATION]
> Transporter la vitesse de $O$ au centre $A$, puis au contact $A'$. Ajouter la contribution de la rotation de la roue autour de son axe.

#### Solution
Avec $\overrightarrow{OA}=-e\vec x_1$, la vitesse du centre de la roue gauche est

$$\vec V(A \in 1/0) = V\,\vec y_1 + \dot\theta\,\vec z \wedge (-e\,\vec x_1) = (V - e\dot\theta)\,\vec y_1$$

Comme $\overrightarrow{AA'}=-r\vec z$ est parallèle à $\dot\theta\,\vec z$, la vitesse d'entraînement en $A'$ est celle de $A$. Le centre est fixe dans le châssis, donc

$$\vec V(A'\in g/1) = \omega_g\vec x_1 \wedge (-r\vec z) = r\omega_g\vec y_1$$

En composant les vitesses au **contact** $A'$, on obtient

$$\boxed{\vec V(A'\in g/0) = (V - e\dot\theta + r\omega_g)\vec y_1}$$

De même, avec $\overrightarrow{OB} = +e\,\vec x_1$ :

$$\boxed{\vec V(B'\in d/0) = (V + e\dot\theta + r\omega_d)\vec y_1}$$

### Q16
> [!INDICATION]
> Annuler les deux vitesses de contact de Q15. Quelle combinaison des deux équations élimine $V$ ?

#### Solution
Le roulement sans glissement en $A'$ et $B'$ impose

$$V - e\dot\theta + r\omega_g = 0$$

$$V + e\dot\theta + r\omega_d = 0$$

La demi-différence donne la vitesse angulaire et la demi-somme la vitesse d'avance.

$$\boxed{\dot\theta = C_1(\omega_g - \omega_d)}$$

$$\boxed{C_1 = \frac{r}{2e}}$$

$$\boxed{V = -C_2(\omega_g + \omega_d)}$$

$$\boxed{C_2 = \frac{r}{2}}$$

> [!METHODE]
> Pour des roues motrices indépendantes, l'avance est proportionnelle à la somme des vitesses angulaires et la rotation à leur différence. Les signes dépendent de l'orientation choisie pour les axes.

### Q17
> [!INDICATION]
> Inverser les deux relations de Q16 : exprimer $\omega_g$ et $\omega_d$ en fonction de $V$ et $\dot\theta$, puis remplir les 4 cas du tableau.

#### Solution
$$\omega_g = \frac{e\dot\theta - V}{r}$$

$$\omega_d = -\frac{e\dot\theta + V}{r}$$

On remplace $1/r$ par $1/(2C_2)$ et $e/r$ par $1/(2C_1)$.

| Mouvement | $V$ | $\dot\theta$ | $\omega_g$ | $\omega_d$ |
|---|---|---|---|---|
| Avant | $V_c$ | $0$ | $-V_c/(2C_2)$ | $-V_c/(2C_2)$ |
| Arrière | $-V_c$ | $0$ | $+V_c/(2C_2)$ | $+V_c/(2C_2)$ |
| Gauche | $0$ | $+\omega_c$ | $+\omega_c/(2C_1)$ | $-\omega_c/(2C_1)$ |
| Droite | $0$ | $-\omega_c$ | $-\omega_c/(2C_1)$ | $+\omega_c/(2C_1)$ |

> [!PIEGE]
> Le signe − devant $V_c/r$ vient de la convention de Q16 ($V = -C_2(\omega_g+\omega_d)$) : une avance positive correspond à des vitesses de roues négatives. L'important est la cohérence avec Q16.

### Q18
> [!INDICATION]
> Reprendre les lignes « Gauche » et « Avant » du tableau de Q17 et distinguer les deux vitesses de roue notées $\omega_1$ et $\omega_2$.

> [!INDICATION]
> L'une des transitions dépend de la durée du mouvement, l'autre d'une mesure du LIDAR. Retrouver la condition d'arrêt dans l'énoncé.

#### Solution
On pose $\omega_1=e\omega_c/r$ pour la rotation sur place et $\omega_2=V/r$ pour l'avance à la vitesse $V>0$. D'après Q17,

- Rotation à gauche : $\omega_g = +\omega_1$, $\omega_d = -\omega_1$ ;
- Arrêt temporaire 2 : $\omega_g = \omega_d = 0$ ;
- Avance : $\omega_g = \omega_d = -\omega_2$ ;
- Arrêt : $\omega_g = \omega_d = 0$.

Les deux transitions manquantes sont les suivantes.

- De « Rotation à gauche » à « Arrêt temporaire 2 » : **after($t_c$)** avec $t_c=\theta_c/\omega_c$.
- De « Avance » à « Arrêt » : **$[\ell\leq\ell_c]$** dès que la distance mesurée par le LIDAR atteint le seuil ou passe en dessous.

## Partie IV — Prise des pots

**IV.1 — Solution brevetée.** Pour $n$ solides, bâti compris, le degré d'hyperstatisme spatial est $h=\sum c_i-6(n-1)+m_u+m_i$. On compte la mobilité utile $m_u$ et la mobilité interne $m_i$.

Les nombres de contraintes sont 5 pour un pivot, 4 pour un pivot glissant, 3 pour une sphérique ou un appui plan, 2 pour une linéaire annulaire ou rectiligne, 1 pour une ponctuelle. En adhérence, la loi de Coulomb donne $|T|\leq fN$, avec égalité à la limite du glissement.

### Q19
> [!INDICATION]
> On veut 1/6 de tour précis par pot, sans asservissement : penser « mécanisme d'indexage » (un tour moteur = une fraction de tour de sortie, positionnement mécanique).

#### Solution
Une **croix de Malte à six rainures**.

### Q20
> [!INDICATION]
> Sur la figure 11 : quel moteur attaque la crémaillère (via le pignon) ? Quel moteur attaque l'arbre cannelé (qui fait tourner la biellette) ?

> [!INDICATION]
> Sur la figure 13, reconnaître le quadrilatère articulé. Comment s'orientent deux côtés opposés pendant le mouvement ?

#### Solution
**M1** (pignon-crémaillère) = **rapprochement/écartement des bras** ; **M2** (arbre/noyau cannelé + biellette) = **élévation/abaissement**.

Lors du serrage, les crémaillères sont guidées en translation. Lors du levage, les deux biellettes de même longueur, le support et la main forment un **parallélogramme déformable** (figures 11 et 13). La main reste parallèle au côté fixe du parallélogramme et effectue une translation circulaire. Les surfaces de prise restent parallèles au sol et **le pot reste droit**, son axe vertical.

> [!METHODE]
> Distinguer la trajectoire d'un point et l'orientation du solide. Les points de la main décrivent des arcs de cercle alors que la main conserve son orientation.

### Q21
> [!INDICATION]
> Combien de mouvements indépendants autorise un pivot glissant isolé ? En déduire le nombre de contraintes qu'il impose dans l'espace.

> [!INDICATION]
> Examiner les mouvements compatibles avec les deux axes de guidage distincts de la figure 12. Quelles conditions géométriques le montage doit-il respecter ?

#### Solution
La figure 12 comporte deux solides, le châssis $S_0$ et la crémaillère $S_1$. Un pivot glissant autorise une translation et une rotation suivant le même axe, soit $6-2=4$ contraintes. Les deux axes parallèles distincts interdisent ensemble la rotation. Seule subsiste la translation suivant $\vec x$, donc $m_u=1$ et $m_i=0$.

$$h = \sum c_i - 6(n-1) + m_u + m_i = 4 \times 4 - 6 + 1$$

$$\boxed{h = 11}$$

Le montage exige la **coaxialité des deux paliers de chaque ligne**, le parallélisme des deux lignes et le respect de leur entraxe. Un défaut géométrique risque de provoquer un **coincement** ou des efforts parasites.

> [!PIEGE]
> Compter séparément les libertés de chaque liaison et la mobilité de l'ensemble. Une rotation permise par un seul pivot glissant peut être empêchée par les autres.

### Q22
> [!INDICATION]
> Suivre la boucle de la figure 13 de proche en proche. Compter les contraintes des quatre pivots et déterminer combien il faut en supprimer à mobilité inchangée.

> [!INDICATION]
> Ouvrir la boucle à une articulation de la main. Si les trois autres pivots ont des axes parallèles, quelles coordonnées faut-il encore faire coïncider pour refermer la boucle ?

#### Solution
Le parallélogramme de la figure 13 relie successivement $S_0$, $S_1$, $S_3$, $S_2$ et $S_0$ par quatre pivots d'axes parallèles à $\vec x$. Hors position alignée, une rotation de biellette commande tout le mouvement. Avec une mobilité utile et aucune mobilité interne, on a

$$h = 20 - 18 + 1 = 3$$

On conserve les pivots entre $S_0$ et $S_1$, entre $S_1$ et $S_3$ et entre $S_0$ et $S_2$.

On remplace le pivot entre $S_2$ et la main $S_3$ par une **liaison linéaire annulaire d'axe parallèle à $\vec x$**, passant par l'ancien centre du pivot.

Les trois pivots laissent trois rotations indépendantes avant fermeture et maintiennent le mouvement dans le plan de la figure. La linéaire annulaire autorise trois rotations et une translation axiale. Elle impose seulement la coïncidence des coordonnées suivant $\vec y$ et $\vec z$ au point de fermeture. Ces deux conditions sont indépendantes hors alignement. Il reste donc $3-2=1$ mobilité utile et aucune mobilité interne.

$$h = (3\times 5 + 2) - 6\times 3 + 1 = 0$$

$$\boxed{h = 0\ \text{(isostatique)}}$$

Schéma cinématique dans le plan $(O,\vec y,\vec z)$. Les trois pivots (P) et la linéaire annulaire (LA) ont leurs axes perpendiculaires au plan.

```text
 z ↑                        S2
   │             (P)──────────────────(LA)
   │               \                     \
   │    S0 (bâti)   \                     \  S3 (main)
   │                 \                     \
   │                 (P)───────────────────(P)
 O └────→ y                     S1
```

> [!METHODE]
> Supprimer des contraintes redondantes permet de réduire l'hyperstatisme. Vérifier que la fermeture conserve le mouvement utile et ne crée aucune mobilité interne avant de conclure par le décompte.

### Q23
> [!INDICATION]
> Isoler le pot, projeter le bilan des forces sur les deux directions de contact, puis appliquer la loi de Coulomb. Utiliser la symétrie pour vérifier que le minimum peut être atteint.

#### Solution
Le pot isolé est soumis à son poids et aux actions des deux mains. La résultante nulle suivant $\vec x$ impose $N_1=N_2=N$ et suivant $\vec z$ donne $T_1+T_2=mg$.

La condition d'adhérence $|T_i| \le f_p N_i$ impose $mg=T_1+T_2\le 2f_p N$. La borne est atteignable pour un pot centré. En effet, dans la géométrie symétrique, le bilan des moments au milieu de $I_1I_2$ suivant $\vec y$ donne $T_1=T_2=mg/2$. Les deux contacts sont donc simultanément à la limite d'adhérence pour

$$\boxed{N_{1,\min}=N_{2,\min}=\frac{mg}{2f_p}\approx 167\ \text{N}}$$

> [!METHODE]
> Les deux forces normales se compensent. Elles déterminent la valeur maximale des efforts tangentiels qui soutiennent le pot.

### Q24
> [!INDICATION]
> Après le pot, isoler tout ce qui se déplace avec chaque crémaillère lors du serrage, puis le pignon. Quelle projection élimine les réactions de guidage ?

> [!INDICATION]
> Comparer les sens des moments des efforts exercés par les deux crémaillères. Relier ensuite la circonférence primitive au nombre de dents et au pas.

#### Solution
1. L'équilibre du **pot** donne, à la limite de l'adhérence, $N_1+N_2=mg/f_p$ (Q23).
2. Pour chaque côté, isoler **la crémaillère et tout le bras associé** (noyau, biellettes et main). Les guidages et les cannelures supposés parfaits laissent libre la translation suivant $\vec x$. La résultante statique projetée sur cet axe donne donc $F_i=N_i$ en valeur absolue, où $F_i$ est l'effort du pignon sur la crémaillère.
3. Isoler **le pignon**. Par actions réciproques, les efforts des crémaillères sont opposés et s'appliquent de part et d'autre de son axe. Leurs moments sont de même sens. Le théorème du moment statique en $O$ projeté sur l'axe du pignon donne $C=r_p(F_1+F_2)$.

$$C_{min} = r_p\,\frac{mg}{f_p} = r_0\,mg$$

$$\boxed{r_0 = \frac{r_p}{f_p}}$$

$$r_p=\frac{Zp}{2\pi}=\frac{20\times 10}{2\pi}\ \text{mm}\approx 31{,}8\ \text{mm}$$

$$\boxed{r_0 \approx \frac{31{,}8}{0{,}3}\ \text{mm} = 106\ \text{mm}}$$

$$C_{min} = 0{,}106 \times 100 = \boxed{10{,}6\ \text{N·m} < 12\ \text{N·m}}$$

**Le motoréducteur convient** (marge ≈ 13 %).

> [!PIEGE]
> Les deux efforts sur le pignon ont une résultante nulle, mais leurs moments s'ajoutent. Oublier l'une des crémaillères diviserait par deux le couple calculé.

**IV.2 — Basculement.** **Rappels de cours** : principe fondamental de la statique (PFS, trois équations dans le plan), théorème du moment dynamique (TMD) ; pour un solide en translation, le moment dynamique en un point P quelconque vaut $\overrightarrow{PG} \wedge m\vec a_G$ ; basculement quand la réaction normale d'un appui s'annule.

### Q25
> [!INDICATION]
> Prendre comme axe de basculement la droite des contacts avant. De quel côté de cet axe se trouvent le pot tenu et les pots déjà rangés ? Quelle distance détermine le moment d'un poids ?

#### Solution
La situation la plus défavorable est la prise du **premier pot, magasin vide**, les **bras tendus horizontalement vers l'avant** et le pot sans appui au sol (figure 14). Le bras de levier horizontal $c$ du poids du pot est alors maximal. Les pots déjà rangés en arrière de l'appui avant auraient un effet stabilisateur.

Le basculement se produit autour de la droite des contacts avant passant par $D$ lorsque l'effort normal sur les roues arrière s'annule.

### Q26
> [!INDICATION]
> Choisir un point de réduction et une projection du moment qui éliminent simultanément les deux efforts tangentiels et la réaction normale avant.

#### Solution
On isole le demi-robot et le demi-pot, de masses $M/2$ et $m/2$.

Le moment statique en $D$ projeté sur $\vec x$ élimine les efforts appliqués en $D$ et la composante tangentielle en $C$ portée par la droite $(CD)$. Il reste

$$-bN_C + (b-a)\frac{M}{2}g - c\frac{m}{2}g = 0$$

$$\boxed{N_C = \frac{g[(b-a)M - cm]}{2b}}$$

AN : $N_C = \dfrac{10 \times (0{,}15 \times 60 - 0{,}40 \times 10)}{0{,}9} \approx \boxed{55{,}6\ \text{N}}$

> [!METHODE]
> Pour un problème de basculement : prendre le moment au point de l'appui autour duquel on bascule (ici D) — la réaction en ce point disparaît de l'équation.

### Q27
> [!INDICATION]
> Le basculement a lieu quand $N_C = 0$ : résoudre l'équation de Q26 avec $N_C = 0$ pour trouver $m_{max}$, puis comparer à 10 kg (Id 1.5.3).

#### Solution
Le basculement a lieu quand $N_C = 0$, soit :

$$(b-a)M = c\,m_{max}$$

$$\begin{aligned}
m_{max} &= \frac{M(b-a)}{c}\\
&= \frac{60 \times 0{,}15}{0{,}40}\\
&= \boxed{22{,}5\ \text{kg}}
\end{aligned}$$

Un pot de 10 kg est bien en dessous de 22,5 kg : **pas de basculement**, l'exigence est respectée (marge ×2,25) — ce qui justifie le décalage du centre de gravité vers l'arrière (batterie à l'arrière).

### Q28
> [!INDICATION]
> Pour chaque équation, examiner les unités des termes et les directions des efforts. Dans le bilan des moments, repérer quelle réaction disparaît entièrement.

#### Solution
On applique le principe fondamental de la dynamique au demi-robot à vide, dont le centre d'inertie $G$ a pour accélération $\gamma\vec y$.

- (5) **Théorème de la résultante dynamique**, projeté sur $\vec y$.
- (6) **Théorème de la résultante dynamique**, projeté sur $\vec z$, avec une accélération verticale nulle.
- (7) **Théorème du moment dynamique en $D$**, projeté sur $\vec x$. En négligeant l'inertie de rotation des roues, le moment dynamique projeté vaut

$$\left(\overrightarrow{DG}\wedge\frac{M}{2}\gamma\vec y\right)\cdot\vec x=-h\,\frac{M}{2}\gamma.$$

### Q29
> [!INDICATION]
> Isoler la roue arrière folle. Écrire le bilan des moments autour de son axe en utilisant l'hypothèse sur l'inertie des roues.

#### Solution
On isole la roue arrière folle. Son pivot supposé parfait ne transmet aucun couple suivant l'axe de rotation et son inertie de rotation est négligée. Le moment dynamique suivant cet axe est donc nul. Seul $T_C$ produit un moment suivant cet axe, d'où $T_C=0$. L'équation (5) donne alors

$$\boxed{T_D = \frac{M\gamma}{2}}$$

### Q30
> [!INDICATION]
> Utiliser Q29 avec l'accélération retenue. Pour trouver $N_D$, éliminer $N_C$ entre (6) et (7), puis vérifier la condition d'adhérence en $D$.

#### Solution
$$T_D = \frac{60 \times 1{,}1}{2} = \boxed{33\ \text{N}}$$

(6) : $N_C + N_D = 300$ ; (7) : $-0{,}45N_C + 45 = -0{,}30 \times 33 = -9{,}9$ → $N_C = 122$ N, donc :

$$\boxed{N_D \approx 178\ \text{N}}$$

Non-glissement : $|T_D| = 33 \le fN_D = 0{,}5 \times 178 = 89$ N → **la roue avant ne glisse pas**.

### Q31
> [!INDICATION]
> À la limite du glissement : $T_D = fN_D$. Avec $T_D = M\gamma/2$ et (6), exprimer $N_C$ en fonction de $\gamma$, injecter dans (7), résoudre en $\gamma$.

> [!INDICATION]
> Au départ du repos, relier la variation de vitesse à la durée d'une accélération constante.

#### Solution
$T_D = fN_D$ avec $T_D = M\gamma/2$ → $N_D = M\gamma/(2f)$, $N_C = Mg/2 - M\gamma/(2f)$. Dans (7), après division par $M/2$ :

$$-b\left(g - \frac{\gamma}{f}\right) + (b-a)g = -h\gamma$$

$$\gamma\left(h + \frac{b}{f}\right) = ag$$

$$\begin{aligned}
\gamma_{max} &= \frac{agf}{b + hf}\\
&= \frac{0{,}30 \times 10 \times 0{,}5}{0{,}45 + 0{,}15}\\
&= \boxed{2{,}5\ \text{m·s}^{-2}}
\end{aligned}$$

$$\begin{aligned}
\delta t &= \frac{V_{max}}{\gamma_{max}}\\
&= \frac{1{,}1}{2{,}5}\\
&= \boxed{0{,}44\ \text{s}}
\end{aligned}$$

> [!PIEGE]
> $\gamma_{max} = 2{,}5$ m/s² est supérieure à l'accélération retenue 1,1 m/s² : c'est cohérent avec l'absence de glissement trouvée en Q30 (on n'est pas à la limite).

## Partie V — Synthèse

Le diagramme d'état du document réponse décrit le cycle complet. Pour la prise d'un pot, distinguer les transitions internes à l'état composite et le choix effectué au losange après sa sortie.

### Q32
> [!INDICATION]
> En IV.1, identifier le geste qui dépose effectivement le pot dans le magasin. Observer aussi quelle transition est déjà inscrite juste avant « Recul robot ».

#### Solution
Le pot serré doit d'abord être levé. En position haute, l'ouverture des bras le dépose dans le magasin (IV.1). Les bras redescendent avant que le magasin présente la place suivante. On remplit donc les cinq cases de haut en bas.

**Rapprochement des bras → élévation des bras → écartement des bras → abaissement des bras → rotation magasin de 60°**.

La transition « rotation magasin ok » conduit ensuite à « Recul robot », déjà inscrit.

### Q33
> [!INDICATION]
> Repérer les quatre flèches à compléter dans « Prise d'un pot » et les deux branches du losange extérieur. Choisir un seul instant pour compter chaque pot déposé.

#### Solution
Dans « Prise d'un pot », on complète les quatre premières transitions. On choisit de compter le pot dès qu'il est déposé.

1. Rapprochement → élévation : $[i>i_0]$ (serrage suffisant).
2. Élévation → écartement : **haut**.
3. Écartement → abaissement : **écartés** $/\,N\leftarrow N+1$.
4. Abaissement → rotation du magasin : **bas**.

Après la rotation, le robot recule jusqu'à $[d>d_1]$. La prise d'un pot est alors terminée. Les deux gardes manquantes se placent au losange de sortie.

5. $[N<6]$ vers « Déplacement vers autre pot » (branche montante).
6. $[N=6]$ vers « Rotation 180° » (branche de gauche).

### Q34
> [!INDICATION]
> Suivre chaque trait discontinu jusqu'au bord de l'état visé. Celui de gauche traverse une case avant d'atteindre sa cible.

#### Solution
- **En haut à droite, « Prise d'un pot » — IV**. La sous-partie IV.1 traite le mécanisme de prise et le magasin, IV.2 étudie le risque de basculement pendant la prise.
- **En bas au centre, « Déplacement vers autre pot » — III.3** pour le repérage au LIDAR et les consignes de rotation et d'avance.
- **En bas à gauche, « Avance rapide » — III.1 et III.2** pour le suivi de vitesse en ligne droite et la motorisation en pente. La vitesse visée vient de II et la limite d'adhérence à l'accélération est étudiée en IV.2 (Q28 à Q31).

## Bilan

**Méthodes à retenir** :

- **Modélisation temporelle** : compter temps fixes et distances, $T = 8T_p + (7L+3\ell)/V$ → $V \ge 0{,}89375$ m/s (Q1) ; chaînes d'énergie/d'information (Q2).
- **Moteur à CC et asservissement** : $v = k_t\omega_m$ avec $k_t = k_r r$ ; $v_{max} = k_t\omega_{m,max} \approx 1{,}18$ m/s (Q3) ; trapèze $\delta t = T - D/V_{max}$ (Q4).
  $\tau_m\dot v + v = (k_t/k_m)u_m$, $\tau_m = JR_m/(2k_m^2)$, réponse à une rampe avec asymptote décalée de $\tau_m$ (Q5–Q6) ; $\Omega_m = H_mU_m + H_rC_r$, $H_m = (1/k_m)/(1+\tau_m p)$ (Q7).
  $K_c = 628/(2\pi) \approx 100$ inc/rad, $K_a = K_c/k_t$ (Q8) ; correcteur PI, $\tau_i = \tau_m$ → FTBF 1er ordre, $T_{r5\%} \simeq 3\tau_m/(K_pK_mK_c)$, $K_p \approx 2\cdot10^{-3}$ V·s/inc (Q9–Q10) ; seuil de démarrage et erreur statique nulle au palier (Q11).
- **Énergétique et pente** : TEC → $M_{eq}\dot v = C_m/r_{eq} - F_{r,eq}$ ($M_{eq} = 120$ kg en négligeant aussi l'inertie des rotors, $r_{eq} = k_t/2$, $F_{r,eq} = (M+6m)g\sin\alpha \approx 200$ N) ; $C_m$ en créneaux (Q12–Q13) ; $C_{max} = k_mU/R_m = 20$ N·m (Q14).
- **Cinématique du virage** : $\dot\theta = (r/2e)(\omega_g - \omega_d)$, $V = -(r/2)(\omega_g + \omega_d)$ ; consignes des 4 déplacements (Q15–Q17), transitions du diagramme d'état (Q18).
- **Prise des pots et liaisons** : croix de Malte à six rainures (Q19) ; $h = \sum c_i - 6(n-1) + m_u+m_i$ : 11 (Q21), 3 → 0 par linéaire annulaire (Q22) ; serrage : $N_{\min} = mg/(2f_p) \approx 167$ N, $C_{min} = r_0mg$, $r_0 = r_p/f_p \approx 106$ mm → 10,6 N·m < 12 N·m (Q23–Q24).
- **Statique, basculement, glissement** : moment en D → $N_C = g[(b-a)M - cm]/(2b)$, $m_{max} = M(b-a)/c = 22{,}5$ kg (Q26–Q27) ; PFD/TMD (Q28) ; $T_D = M\gamma/2 = 33$ N, $N_D \approx 178$ N, pas de glissement (Q29–Q30) ; $\gamma_{max} = agf/(b+hf) = 2{,}5$ m/s², $\delta t = 0{,}44$ s (Q31).
- **Diagramme d'état**. Rapprochement → élévation → écartement → abaissement → rotation du magasin de 60° → recul. Le compteur est incrémenté une fois par pot et testé au losange après le recul (Q32–Q34).

**Pré-requis à revoir** : réducteurs et roulement sans glissement, équations du moteur à CC et fonctions de transfert du 1er ordre, correcteur PI et temps de réponse à 5 %, TEC, torseurs cinématiques et composition des vitesses, degré d'hyperstatisme (modèle spatial), loi de Coulomb, PFS/PFD/TMD, basculement (réaction nulle), diagrammes d'état.

**Questions classiques transposables** : Q1 (modélisation de tâche), Q4 (trapèze), Q5–Q6 (réponse à une rampe, constante de temps), Q10 (réglage d'un PI), Q12 (TEC en pente), Q16–Q17 (pilotage différentiel), Q21–Q22 (hyperstatisme), Q23–Q24 (serrage par frottement), Q26–Q27 (basculement), Q31 (limite de glissement).

#### Compléments de cours — Mécanique et asservissement mobilisés dans ce sujet

**Chaîne de transmission.** En valeurs absolues, pour un réducteur de rapport $k_r$ : $\omega_{roue} = k_r\omega_m$ ; roulement sans glissement roue/sol : $v = r\omega_{roue}$ ; d'où $v = k_t\omega_m$ avec $k_t = k_r r$.

Dans un réducteur parfait sans inertie, $C_{roue}\omega_{roue}=C_{\text{entrée}}\omega_m$, où $C_{\text{entrée}}$ est le couple transmis au réducteur.

**Moteur à courant continu.** $u_m = R_m i_m + k_m\omega_m$, $C_m = k_m i_m$ (constante de couple = constante de f.c.é.m.).

Sans couple résistant, le modèle en vitesse donne $\tau_m\dot\omega_m + \omega_m = u_m/k_m$ avec $\tau_m = JR_m/k_m^2$ (un seul moteur) ; ici deux moteurs couplés : $\tau_m = JR_m/(2k_m^2)$. Couple maximal sous tension $U$ : $C_{max} = k_mU/R_m$ (rotor bloqué).

**Asservissement.** En retour unitaire, $FTBF = FTBO/(1+FTBO)$. Le correcteur PI $C(p) = K_p(1+\tau_i p)/(\tau_i p)$ annule l'erreur statique pour une consigne et une perturbation constantes en boucle stable.

Avec $\tau_i=\tau_m$ et $K=K_p K_m K_c$, la compensation donne $FTBO=K/(\tau_m p)$. La boucle fermée est du premier ordre, de constante $\tau_m/K$, et $T_{r5\%}=(\ln 20)\tau_m/K$. Le gain du codeur vaut $K_c = N_{inc}/(2\pi)$ inc/rad.

**Théorèmes de la mécanique.** TEC : $dE_c/dt = P_{ext} + P_{int}$ (la puissance du couple moteur embarqué est intérieure au système). PFD : $m\vec a_G = \sum\vec F_{ext}$. TMD en P : $\vec\delta_P = \sum\vec{\mathcal M}_{P,\mathrm{ext}}$, avec pour un solide en translation $\vec\delta_P = \overrightarrow{PG}\wedge m\vec a_G$.

Roulement sans glissement : $\vec V(I\in solide/0) = \vec 0$. Basculement : la réaction normale de l'appui « arrière » s'annule. La loi de Coulomb impose $|T|\le fN$ en adhérence, avec égalité à la limite du glissement.

**Degré d'hyperstatisme (spatial).** $h = \sum c_i - 6(n-1) + m_u + m_i$ ; pivot : $c = 5$, pivot glissant : $c = 4$ ; linéaire annulaire : $c = 2$. Un mécanisme isostatique ($h = 0$) se règle sans contrainte parasite ; un $h > 0$ impose des ajustements précis (risque de coincement).

**Diagrammes d'état.** Distinguer l'événement déclencheur, la garde entre crochets et l'action après la barre oblique. Ici, « Prise d'un pot » s'achève après chaque recul. Le compteur $N$ détermine ensuite la branche à prendre.
