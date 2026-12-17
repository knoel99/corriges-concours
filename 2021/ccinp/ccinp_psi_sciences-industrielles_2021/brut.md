# CCINP PSI — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ec6c5b48bd0cfdeb2f5fab64535c6a62b725d60a#diff-61ee3c2956e6cd0138d65ab06876594f4c6d86de1b1386489dfa27c5a464faf8) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2021 (épreuve mutualisée avec e3a-Polytech, PSI7SI, durée 4 h, calculatrices interdites). Le sujet (15 pages, document réponse de 12 pages) porte sur l'étude du **robot TROOPER** de la société INSTAR ROBOTICS, conçu pour déplacer des pots en culture hors-sol : tâche de référence = déplacer 4 rangées de 6 pots d'une zone à une autre (distance entre rangées correspondantes $L = 10$ m, pas des rangées $\ell = 50$ cm).

Le sujet comporte **cinq parties et 34 questions** :

- **Partie I — Problématique et objectif** : contexte (pénibilité du déplacement manuel des pots) ;
- **Partie II — Cahier des charges** (Q1–Q2) : vitesse minimale du robot pour tenir le temps d'un employé (Q1), chaînes d'énergie et d'information du déplacement (Q2) ;
- **Partie III — Déplacement du robot** (Q3–Q18) : vérification de la vitesse maximale (Q3), profil de vitesse en trapèze (Q4), équation différentielle du moteur et réponse à une rampe (Q5–Q6), fonction de transfert du moteur (Q7), schéma-bloc de l'asservissement et gains des capteurs (Q8), correcteur PI et réglage du temps de réponse à 5 % (Q9–Q10), prise en compte du frottement sec (Q11), comportement en pente (Q12–Q14), cinématique du virage et consignes des roues (Q15–Q18) ;
- **Partie IV — Prise des pots** (Q19–Q31) : indexation du magasin (Q19), rôles des moteurs et parallélisme des mains (Q20), hyperstatisme des guidages (Q21–Q22), serrage du pot et couple du motoréducteur (Q23–Q24), basculement (Q25–Q27), accélération et glissement de la roue motrice (Q28–Q31) ;
- **Partie V — Synthèse** (Q32–Q34) : complétion du diagramme d'état du cycle complet.

## Partie I — Problématique et objectif

Pas de question dans cette partie : elle justifie le besoin (déplacer constamment les pots en culture hors-sol) et présente le robot TROOPER à deux roues motrices avant et deux roues folles arrière, batterie 100 V, pilotage par LIDAR et tablette Bluetooth.

## Partie II — Cahier des charges

### Q1
#### Solution
Modélisation retenue : 4 rangées à déplacer ; pour chaque rangée, une prise d'une durée $T_p$, un trajet chargé zone 1 → zone 2 de longueur $L$, une dépose d'une durée $T_p$ ; entre deux rangées, le robot revient à vide sur $L+\ell$ car, sur la figure 3, la rangée suivante est décalée de $\ell$ vers la gauche dans les deux zones. La durée totale est :

$$T = 8\,T_p + \frac{7L + 3\ell}{V} \le T_m$$

Pour $T_m > 8T_p$, on obtient

$$\boxed{V \ge \frac{7L + 3\ell}{T_m - 8\,T_p}}$$

Application numérique ($L = 10$ m, $\ell = 0{,}5$ m, $T_m = 320$ s, $T_p = 30$ s) :

$$V \ge \frac{7 \times 10 + 3 \times 0{,}5}{320 - 8 \times 30} = \frac{71{,}5}{80}$$

$$\boxed{V_{\min} = 0{,}89375\ \text{m·s}^{-1} \approx 3{,}22\ \text{km·h}^{-1}}$$

Au centième de mètre par seconde, il faut choisir au moins $0{,}90$ m/s pour tenir le délai.

Cohérence : à la vitesse maximale du robot $V_{max} = 1{,}1$ m/s (4 km/h), la tâche dure $240 + 71{,}5/1{,}1 \approx 305$ s $\le 320$ s : le cahier des charges est atteignable.

### Q2
#### Solution
Chaîne d'énergie du déplacement : **Alimenter** = batterie (énergie électrique, 100 V) → **Distribuer** = hacheur piloté par la carte de commande (énergie électrique modulée) → **Convertir** = moteur électrique (énergie mécanique de rotation) → **Transmettre** = réducteur de rapport $k_r = 1/40$ (énergie mécanique de rotation) → **Agir** = roues motrices (robot déplacé).

Chaîne d'information, de haut en bas sur le document réponse :

- **Acquérir** l'environnement avec le LIDAR → **Traiter** avec le micro-ordinateur, qui reçoit aussi la commande de l'utilisateur et envoie les consignes aux cartes. La liaison Bluetooth assure la fonction **Communiquer** avec la tablette.
- **Acquérir** la position de chaque axe moteur avec son codeur incrémental → **Traiter** avec la carte de commande du moteur. La carte transmet l'ordre au hacheur correspondant.

## Partie III — Déplacement du robot

**III.1 — Nécessité d'un asservissement en vitesse.** Rayon des roues $r = 15$ cm, rapport de réduction $k_r = 1/40$, d'où $k_t = k_r r = 3{,}75 \cdot 10^{-3}$ m avec $v = k_t\,\omega_m$.

Moteur : $J_m = 3{,}4 \cdot 10^{-3}$ kg·m², $k_m = 0{,}2$ N·m·A⁻¹, $R_m = 1$ Ω, vitesse maximale 3 000 tr/min.

### Q3
#### Solution
Vitesse maximale du moteur :

$$\omega_{m,max} = 3\,000 \times \frac{2\pi}{60} = 100\pi \approx 314\ \text{rad·s}^{-1}$$

Vitesse maximale du robot (réducteur inclus) :

$$v_{max} = k_t\,\omega_{m,max} = 3{,}75 \cdot 10^{-3} \times 100\pi$$

$$\boxed{v_{max} \approx 1{,}18\ \text{m·s}^{-1} \approx 4{,}24\ \text{km·h}^{-1}}$$

L'exigence du diagramme (Id 1.5.2) est $V_{max} = 4$ km/h $\approx 1{,}1$ m/s : comme $4{,}24 > 4$ km/h, **le critère de vitesse maximale est respecté** (le robot peut atteindre 1,1 m/s).

### Q4
#### Solution
La distance parcourue est l'aire du trapèze de vitesse :

$$D = V_{max}\,(T - \delta t)$$

d'où :

$$\boxed{\delta t = T - \frac{D}{V_{max}}}$$

Application numérique ($D = 10$ m, $T = 10$ s, $V_{max} = 4$ km/h $= \frac{10}{9}$ m/s) :

$$\delta t = 10 - \frac{10}{10/9} = 10 - 9\ \text{(en secondes)}$$

$$\boxed{\delta t = 1\ \text{s}}$$

(avec la valeur arrondie $V_{max} = 1{,}1$ m/s, on trouve $\delta t \approx 0{,}91$ s ; le sujet retient $\delta t = 1$ s).

### Q5
#### Solution
En combinant (1), (3), (2) avec $C_r = 0$ et (4) ($\omega_m = v/k_t$) :

$$2\,\frac{k_m}{R_m}\left(u_m - \frac{k_m}{k_t}v\right) = \frac{J}{k_t}\frac{dv}{dt}$$

soit, après multiplication par $k_t R_m/(2k_m^2)$,

$$\boxed{\tau_m\,\frac{dv}{dt} + v = \frac{k_t}{k_m}\,u_m}$$

$$\boxed{\tau_m = \frac{J\,R_m}{2k_m^2}}$$

Pour $t\ge 0$, la rampe s'écrit $u_m(t) = \dfrac{u_0}{\delta t}\,t$. On vérifie que $v(t) = \alpha_0\left(t - \tau_m + \tau_m e^{-t/\tau_m}\right)$ convient : $v(0) = 0$ et

$$\frac{dv}{dt} = \alpha_0\left(1 - e^{-t/\tau_m}\right)$$

$$\tau_m\frac{dv}{dt} + v = \alpha_0\,t$$

La relation $\tau_m\,dv/dt + v = (k_t/k_m)(u_0/\delta t)\,t$ impose :

$$\boxed{\alpha_0 = \frac{k_t\,u_0}{k_m\,\delta t}}$$

$$\boxed{\tau_m = \frac{J\,R_m}{2k_m^2}}$$

### Q6
#### Solution
Lorsque $t$ est grand devant $\tau_m$ pendant la rampe, $v(t) \simeq \alpha_0(t-\tau_m)$. Sur le document réponse (p. 3), prolonger la partie rectiligne de la courbe réelle, parallèle à la consigne, jusqu'à l'axe des temps. À $2$ km/h, on lit $0{,}60$ s sur la réponse et $0{,}50$ s sur la consigne. L'abscisse à l'origine vaut donc

$$\boxed{\tau_m \approx 0{,}1\ \text{s}}$$

Cette lecture concorde avec la valeur utilisée en Q10.

### Q7
#### Solution
En régime linéaire (transformée de Laplace, conditions initiales nulles), (1) et (3) donnent $C_m = k_m(U_m - k_m\Omega_m)/R_m$, puis (2) :

$$\left(Jp + \frac{2k_m^2}{R_m}\right)\Omega_m = \frac{2k_m}{R_m}\,U_m - C_r$$

D'où la relation demandée

$$\boxed{\Omega_m(p) = H_m(p)\,U_m(p) + H_r(p)\,C_r(p)}$$

avec, sous forme canonique,

$$\boxed{H_m(p) = \frac{K_m}{1 + \tau_m p}}$$

$$\boxed{K_m = \frac{1}{k_m} = 5\ \text{(rad·s}^{-1}\text{)·V}^{-1}}$$

$$\boxed{H_r(p) = -\frac{R_m}{2k_m^2}\,\frac{1}{1 + \tau_m p} = -\frac{12{,}5}{1 + 0{,}1\,p}\ \text{(rad·s}^{-1}\text{)·(N·m)}^{-1}}$$

### Q8
#### Solution
Le codeur délivre 628 inc par tour de $2\pi$ rad :

$$\boxed{K_c = \frac{628}{2\pi} \approx 100\ \text{inc·rad}^{-1}}$$

Pour que la comparaison $n_c - n_m$ soit équivalente à un retour unitaire sur la vitesse $v$, il faut $K_a = K_c/k_t$ (car $n_m = K_c\,\omega_m = (K_c/k_t)\,v$ en incréments par seconde) :

$$\boxed{K_a = \frac{K_c}{k_t} \approx 2{,}67 \cdot 10^{4}\ \text{inc·m}^{-1}}$$

Le second sommateur additionne les deux sorties de Q7, le signe négatif étant inclus dans $H_r(p)$. Le retour se prend sur $\Omega_m$ avant $k_t$.

```text
                            Cr → [Hr(p)] → ┐
                                           ↓ (+)
Vc → [Ka] → (+) → [C(p)] → Um → [Hm(p)] → (+) → Ωm ─┬→ [kt] → V
             ↑ (−)                                  │
             └──────────← [Kc] ←────────────────────┘
```

### Q9
#### Solution
$$C(p) = K_p\,\frac{1 + \tau_i p}{\tau_i p} = K_p\left(1 + \frac{1}{\tau_i p}\right)$$

C'est un **correcteur PI** (proportionnel-intégral). Justification : en boucle fermée stable, l'action intégrale assure une **erreur statique nulle** pour une consigne et un couple résistant constants (frottement en marche, pente) ; avec $\tau_i = \tau_m$, le pôle du moteur est compensé et la FTBO devient purement intégrale $K_p K_m K_c/(\tau_m p)$, ce qui donne une FTBF du premier ordre réglée directement par $K_p$.

### Q10
#### Solution
Avec $\tau_i = \tau_m$ :

$$FTBO(p) = C(p)\,\frac{K_m K_c}{1 + \tau_m p} = \frac{K_p K_m K_c}{\tau_m p}$$

$$FTBF(p) = \frac{1}{1 + \dfrac{\tau_m}{K_p K_m K_c}\,p}$$

La boucle fermée est du premier ordre, de constante de temps $\tau_{BF} = \dfrac{\tau_m}{K_p K_m K_c}$. Pour une réponse indicielle, l'écart relatif atteint $5\,\%$ lorsque $e^{-T_{r5\%}/\tau_{BF}}=0{,}05$.

$$T_{r5\%} = \tau_{BF}\ln 20 \simeq 3\tau_{BF}$$

Avec $T_{r5\%} = 0{,}3$ s, $\tau_m = 0{,}1$ s et $K_m K_c = 500\ \text{inc·s}^{-1}\text{·V}^{-1}$, on obtient

$$\boxed{K_p = \frac{\tau_m\ln 20}{K_m K_c\,T_{r5\%}} \approx 2{,}0 \cdot 10^{-3}\ \text{V·s·inc}^{-1}}$$

### Q11
#### Solution
Sur le document réponse (p. 5), entourer **le segment horizontal à vitesse nulle**, de $t=0$ à environ $0{,}08$ s, alors que la consigne croît déjà. Le couple moteur doit dépasser un **seuil** pour vaincre le frottement sec et démarrer.

L'écart qui subsiste sur la rampe est aussi lié à la dynamique de la boucle. Au palier, la figure 6 montre que la vitesse rejoint **4 km/h** sans erreur permanente grâce à l'action intégrale. L'asservissement est donc pertinent pour maintenir la vitesse demandée malgré le frottement.

**III.2 — Comportement en pente**

### Q12
#### Solution
Théorème de l'énergie cinétique appliqué au robot chargé de 6 pots (masse totale $M + 6m$), roues et réducteurs d'inertie négligée, liaisons parfaites, roulement sans glissement :

L'énoncé néglige l'inertie des roues et des réducteurs. En conservant celle des deux rotors, notée $J_m$ par moteur puisque l'inertie du réducteur est négligée, on obtient

$$E_c = \frac{1}{2}(M+6m)v^2 + 2\,\frac{1}{2}J_m\left(\frac{v}{k_t}\right)^2$$

La puissance des actions de contact est nulle (roulement sans glissement) ; la puissance intérieure vaut celle des deux moteurs $P_{int} = 2\,C_m\,\omega_m = 2\,C_m\,v/k_t$ ; la puissance extérieure se réduit au poids $P_{ext} = -(M+6m)\,g\,v\sin\alpha$. Le TEC $dE_c/dt = P_{int} + P_{ext}$ donne, après division par $v$ en phase de montée ($v>0$),

$$\boxed{M_{eq}\,\frac{dv}{dt} = \frac{C_m}{r_{eq}} - F_{r,eq}}$$

avec :

$$\boxed{M_{eq} = M + 6m + \frac{2J_m}{k_t^2} \approx 604\ \text{kg}}$$

$$\boxed{r_{eq}=\frac{k_t}{2}=1{,}875\cdot 10^{-3}\ \text{m}}$$

$$\boxed{F_{r,eq} = (M + 6m)\,g\sin\alpha}$$

À la pente maximale $\alpha=10^\circ$ (exigence 1.2.1), on trouve environ $208$ N avec $g=10$ m/s². Le sujet retient $200$ N et $r_{eq}\simeq 2$ mm pour la suite.

**La valeur imposée $M_{eq}=120$ kg suppose de négliger aussi l'inertie de rotation des moteurs.** On a alors $E_c=\tfrac12(M+6m)v^2$. Avec le $J_m$ indiqué en III.1, le terme omis vaut environ $484$ kg. On adopte les valeurs imposées pour les Q13 et Q14.

### Q13
#### Solution
D'après Q12, $C_m = r_{eq}\left(M_{eq}\dfrac{dv}{dt} + F_{r,eq}\right)$. Pour $V_{max} = 1{,}1$ m/s, $\delta t = 1$ s et $T = 10$ s, les pentes du profil de vitesse sont constantes par morceaux.

On a $\dot v = +1{,}1$ m/s² entre 0 et 1 s, puis $0$ entre 1 et 9 s et $-1{,}1$ m/s² entre 9 et 10 s. Avec $M_{eq} = 120$ kg, $r_{eq} = 2 \cdot 10^{-3}$ m et $F_{r,eq} = 200$ N, il vient

$$C_{m,acc} = r_{eq}\left(M_{eq}\frac{V_{max}}{\delta t} + F_{r,eq}\right) = 2 \cdot 10^{-3}(120 \times 1{,}1 + 200)$$

$$\boxed{C_{m,acc} = 0{,}664\ \text{N·m} \approx 0{,}66\ \text{N·m}}$$

$$C_{m,palier} = r_{eq}\,F_{r,eq}$$

$$\boxed{C_{m,palier} = 0{,}40\ \text{N·m}}$$

$$C_{m,dec} = r_{eq}\left(F_{r,eq} - M_{eq}\frac{V_{max}}{\delta t}\right)$$

$$\boxed{C_{m,dec} = 0{,}136\ \text{N·m} \approx 0{,}14\ \text{N·m}}$$

Allure de $C_m(t)$ (créneaux) :

```text
Cm (N·m)
0,66 ┤───┐
0,40 ┤   └───────────────────────────────┐
0,14 ┤                                   └────
   0 └───┬───────────────────────────────┬───┬──→ t (s)
     0   1                               9  10
```

### Q14
#### Solution
Le couple maximal d'un moteur alimenté sous $U = 100$ V est obtenu rotor bloqué car $C_m=k_m(U-k_m\omega_m)/R_m$ décroît avec $\omega_m\ge 0$. À l'arrêt ($\omega_m = 0$) : (1) donne $i_m = U/R_m$, puis (3) :

$$C_{max} = k_m\,\frac{U}{R_m} = 0{,}2 \times \frac{100}{1}$$

$$\boxed{C_{max} = 20\ \text{N·m}}$$

Le couple maximal demandé est $0{,}664$ N·m (Q13). Juste avant la fin de l'accélération, les besoins en couple et en vitesse sont simultanément maximaux. La vitesse moteur atteint $V_{max}/k_t \simeq 293$ rad/s, sous la limite de $314$ rad/s.

$$u_m = R_m\frac{C_{m,acc}}{k_m} + k_m\frac{V_{max}}{k_t} \approx 3{,}32 + 58{,}67 \approx 62\ \text{V}$$

Au palier, $C_m=0{,}40$ N·m donne $i_m=2$ A et $u_m\simeq60{,}7$ V. La tension requise reste inférieure à $100$ V. **La motorisation est adaptée à la montée.**

**III.3 — Pilotage du robot**

### Q15
#### Solution
Le torseur cinématique de 1/0 s'écrit $\mathcal{V}(1/0) = \begin{pmatrix} \dot\theta\,\vec z \\ V\,\vec y_1 \end{pmatrix}_O$. Au centre $A$ de la roue gauche ($\overrightarrow{OA} = -e\,\vec x_1$) :

$$\vec V(A \in 1/0) = V\,\vec y_1 + \dot\theta\,\vec z \wedge (-e\,\vec x_1) = (V - e\dot\theta)\,\vec y_1$$

Comme $\overrightarrow{AA'}=-r\vec z$ est parallèle à $\dot\theta\,\vec z$, la vitesse d'entraînement en $A'$ est celle de $A$. Le centre est fixe dans le châssis, donc

$$\vec V(A'\in g/1) = \omega_g\vec x_1 \wedge (-r\vec z) = r\omega_g\vec y_1$$

En composant les vitesses au **contact** $A'$, on obtient

$$\boxed{\vec V(A' \in g/0) = \left(V - e\dot\theta + r\,\omega_g\right)\vec y_1}$$

De même, avec $\overrightarrow{OB} = +e\,\vec x_1$ :

$$\boxed{\vec V(B' \in d/0) = \left(V + e\dot\theta + r\,\omega_d\right)\vec y_1}$$

### Q16
#### Solution
Roulement sans glissement en $A'$ et $B'$ : $\vec V(A' \in g/0) = \vec 0$ et $\vec V(B' \in d/0) = \vec 0$, soit :

$$V - e\dot\theta + r\,\omega_g = 0$$

$$V + e\dot\theta + r\,\omega_d = 0$$

Par demi-différence et demi-somme :

$$\boxed{\dot\theta = C_1\,(\omega_g - \omega_d)}$$

$$\boxed{C_1 = \frac{r}{2e}}$$

$$\boxed{V = -C_2\,(\omega_g + \omega_d)}$$

$$\boxed{C_2 = \frac{r}{2}}$$

### Q17
#### Solution
En inversant Q16 : $\omega_g = \dfrac{e\dot\theta - V}{r}$ et $\omega_d = -\dfrac{e\dot\theta + V}{r}$. Comme $1/r=1/(2C_2)$ et $e/r=1/(2C_1)$, le tableau demandé est

| Mouvement | $V$ | $\dot\theta$ | $\omega_g$ | $\omega_d$ |
|---|---|---|---|---|
| Avant | $V_c$ | $0$ | $-V_c/(2C_2)$ | $-V_c/(2C_2)$ |
| Arrière | $-V_c$ | $0$ | $+V_c/(2C_2)$ | $+V_c/(2C_2)$ |
| Gauche | $0$ | $+\omega_c$ | $+\omega_c/(2C_1)$ | $-\omega_c/(2C_1)$ |
| Droite | $0$ | $-\omega_c$ | $-\omega_c/(2C_1)$ | $+\omega_c/(2C_1)$ |

### Q18
#### Solution
D'après Q17, avec $V = 0$ et $\dot\theta = \omega_c$ pour la rotation à gauche, puis avance en ligne droite à la vitesse $V$ (on pose $\omega_1 = e\omega_c/r$ et $\omega_2 = V/r$) :

- **Rotation à gauche** : $\omega_g = +\omega_1$, $\omega_d = -\omega_1$ ;
- **Arrêt temporaire 2** : $\omega_g = 0$, $\omega_d = 0$ ;
- **Avance** : $\omega_g = \omega_d = -\omega_2$ ;
- **Arrêt** : $\omega_g = 0$, $\omega_d = 0$.

Les deux transitions manquantes sont les suivantes.

- De « Rotation à gauche » à « Arrêt temporaire 2 » : **after($t_c$)** avec $t_c=\theta_c/\omega_c$.
- De « Avance » à « Arrêt » : **$[\ell\leq\ell_c]$** dès que la distance mesurée par le LIDAR atteint le seuil ou passe en dessous.

## Partie IV — Prise des pots

**IV.1 — Solution brevetée**

### Q19
#### Solution
Une **croix de Malte à six rainures**.

### Q20
#### Solution
- **M1** (pignon-crémaillère) entraîne le **rapprochement/écartement des bras** (translation horizontale des mains) ;
- **M2** (arbre cannelé + noyau cannelé + biellette) réalise **l'élévation/l'abaissement** du pot.

Lors du serrage, les crémaillères sont guidées en translation. Lors du levage, les deux biellettes de même longueur, le support et la main forment un **parallélogramme déformable** (figures 11 et 13). La main reste parallèle au côté fixe du parallélogramme et effectue une translation circulaire. Les surfaces de prise restent parallèles au sol et **le pot reste droit**, son axe vertical.

### Q21
#### Solution
La figure 12 comporte deux solides, le châssis $S_0$ et la crémaillère $S_1$. Un pivot glissant autorise une translation et une rotation suivant le même axe, soit $6-2=4$ contraintes. Les deux axes parallèles distincts interdisent ensemble la rotation. Seule subsiste la translation suivant $\vec x$, donc $m_u=1$ et $m_i=0$.

$$h = \sum c_i - 6(n-1) + m_u + m_i = 4 \times 4 - 6 + 1$$

$$\boxed{h = 11}$$

Le montage exige la **coaxialité des deux paliers de chaque ligne**, le parallélisme des deux lignes et le respect de leur entraxe. Un défaut géométrique risque de provoquer un **coincement** ou des efforts parasites.

### Q22
#### Solution
Le parallélogramme de la figure 13 relie successivement $S_0$, $S_1$, $S_3$, $S_2$ et $S_0$ par quatre pivots d'axes parallèles à $\vec x$. Hors position alignée, une rotation de biellette commande tout le mouvement. Avec une mobilité utile et aucune mobilité interne, on a

$$h = 4 \times 5 - 6 \times 3 + 1 = 3$$

On conserve les pivots entre $S_0$ et $S_1$, entre $S_1$ et $S_3$ et entre $S_0$ et $S_2$.

On remplace le pivot entre $S_2$ et la main $S_3$ par une **liaison linéaire annulaire d'axe parallèle à $\vec x$**, passant par l'ancien centre du pivot.

Les trois pivots laissent trois rotations indépendantes avant fermeture et maintiennent le mouvement dans le plan de la figure. La linéaire annulaire autorise trois rotations et une translation axiale. Elle impose seulement la coïncidence des coordonnées suivant $\vec y$ et $\vec z$ au point de fermeture. Ces deux conditions sont indépendantes hors alignement. Il reste donc $3-2=1$ mobilité utile et aucune mobilité interne.

$$h = (3\times 5 + 2) - 6\times 3 + 1 = 0$$

$$\boxed{h = 0\ \text{: le modèle proposé est isostatique}}$$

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

### Q23
#### Solution
On isole le pot, soumis à son poids $-mg\,\vec z$ et aux deux glisseurs de moments nuls en leurs points d'application $I_1$ et $I_2$. Leurs résultantes sont respectivement $N_1\vec x+T_1\vec z$ et $-N_2\vec x+T_2\vec z$. L'équilibre des forces donne

$$N_1 = N_2 = N$$

$$T_1 + T_2 = mg$$

La condition d'adhérence $|T_i| \le f_p N_i$ impose $mg=T_1+T_2\le 2f_p N$. La borne est atteignable pour un pot centré. En effet, dans la géométrie symétrique, le bilan des moments au milieu de $I_1I_2$ suivant $\vec y$ donne $T_1=T_2=mg/2$. Les deux contacts sont donc simultanément à la limite d'adhérence pour

$$\boxed{N_{1,\min}=N_{2,\min}=\frac{mg}{2f_p}\approx 167\ \text{N}}$$

### Q24
#### Solution
1. L'équilibre du **pot** donne, à la limite de l'adhérence, $N_1+N_2=mg/f_p$ (Q23).
2. Pour chaque côté, isoler **la crémaillère et tout le bras associé** (noyau, biellettes et main). Les guidages et les cannelures supposés parfaits laissent libre la translation suivant $\vec x$. La résultante statique projetée sur cet axe donne donc $F_i=N_i$ en valeur absolue, où $F_i$ est l'effort du pignon sur la crémaillère.
3. Isoler **le pignon**. Par actions réciproques, les efforts des crémaillères sont opposés et s'appliquent de part et d'autre de son axe. Leurs moments sont de même sens. Le théorème du moment statique en $O$ projeté sur l'axe du pignon donne $C=r_p(F_1+F_2)$.

$$C_{min} = r_p\,\frac{mg}{f_p} = r_0\,mg$$

$$\boxed{r_0 = \frac{r_p}{f_p}}$$

Avec $r_p = Zp/(2\pi) = (20 \times 10)/(2\pi)\ \text{mm}\simeq 31{,}8$ mm, il vient

$$\boxed{r_0 \approx \frac{31{,}8}{0{,}3}\ \text{mm} = 106\ \text{mm}}$$

$$C_{min} = 0{,}106 \times 10 \times 10$$

$$\boxed{C_{min} = 10{,}6\ \text{N·m} < 12\ \text{N·m}}$$

**Le motoréducteur retenu (12 N·m) est satisfaisant** (marge d'environ 1,4 N·m, soit 13 %).

**IV.2 — Basculement**

### Q25
#### Solution
La situation la plus défavorable est la prise du **premier pot, magasin vide**, les **bras tendus horizontalement vers l'avant** et le pot sans appui au sol (figure 14). Le bras de levier horizontal $c$ du poids du pot est alors maximal. Les pots déjà rangés en arrière de l'appui avant auraient un effet stabilisateur.

Le basculement se produit autour de la droite des contacts avant passant par $D$ lorsque l'effort normal sur les roues arrière s'annule.

### Q26
#### Solution
Système isolé : le demi-robot (masse $M/2$) portant le demi-pot (masse $m/2$), en contact avec le sol en C (roue arrière) et D (roue avant).

Une seule équation de la statique : le **moment en D selon $\vec x$** (les efforts tangentiels $T_C$, $T_D$ selon $\vec y$ et la normale $N_D$ ont un moment nul en D) :

$$-b\,N_C + (b-a)\,\frac{M}{2}\,g - c\,\frac{m}{2}\,g = 0$$

d'où :

$$\boxed{N_C = \frac{g\,[(b-a)\,M - c\,m]}{2b}}$$

Application numérique ($a = 0{,}30$ m, $b = 0{,}45$ m, $c = 0{,}40$ m, $M = 60$ kg, $m = 10$ kg, $g = 10$ m/s²) :

$$N_C = \frac{10 \times (0{,}15 \times 60 - 0{,}40 \times 10)}{2 \times 0{,}45} = \frac{10 \times 5}{0{,}9}$$

$$\boxed{N_C \approx 55{,}6\ \text{N}}$$

### Q27
#### Solution
Le basculement vers l'avant a lieu quand $N_C = 0$ :

$$(b-a)\,M = c\,m_{max}$$

$$\begin{aligned}
m_{max} &= \frac{M(b-a)}{c}\\
&= \frac{60 \times 0{,}15}{0{,}40}\\
&= \boxed{22{,}5\ \text{kg}}
\end{aligned}$$

**Conclusion** : la masse d'un pot exigée au cahier des charges (Id 1.5.3 : 10 kg) est inférieure à 22,5 kg → **pas de basculement** (marge d'un facteur ≈ 2,25) ; l'exigence est respectée, ce qui justifie le placement de la batterie à l'arrière (centre de gravité du robot décalé vers l'arrière).

### Q28
#### Solution
On applique le principe fondamental de la dynamique au demi-robot à vide, dont le centre d'inertie $G$ a pour accélération $\gamma\vec y$.

- (5) **Théorème de la résultante dynamique**, projeté sur $\vec y$.
- (6) **Théorème de la résultante dynamique**, projeté sur $\vec z$, avec une accélération verticale nulle.
- (7) **Théorème du moment dynamique en $D$**, projeté sur $\vec x$. En négligeant l'inertie de rotation des roues, le moment dynamique projeté vaut

$$\left(\overrightarrow{DG}\wedge\frac{M}{2}\gamma\vec y\right)\cdot\vec x=-h\,\frac{M}{2}\gamma.$$

### Q29
#### Solution
On isole la roue arrière folle. Son pivot supposé parfait ne transmet aucun couple suivant l'axe de rotation et son inertie de rotation est négligée. Le moment dynamique suivant cet axe est donc nul. Seul $T_C$ produit un moment suivant cet axe, d'où $T_C=0$. L'équation (5) donne alors

$$\boxed{T_D = \frac{M\,\gamma}{2}}$$

### Q30
#### Solution
Avec $\gamma = 1{,}1$ m/s² : $T_D = \dfrac{60 \times 1{,}1}{2}$ :

$$\boxed{T_D = 33\ \text{N}}$$

(6) donne $N_C + N_D = 300$ N ; (7) donne $-0{,}45\,N_C + 0{,}15 \times 300 = -0{,}30 \times 33$, soit $-0{,}45 N_C = -9{,}9 - 45$, d'où :

$$\boxed{N_C \approx 122\ \text{N}}$$

$$\boxed{N_D = 300 - 122 \approx 178\ \text{N}}$$

Condition de non-glissement en D : $|T_D| \le f\,N_D$, soit $33 \le 0{,}5 \times 178 = 89$ N. **La roue avant ne glisse pas** dans cette situation.

### Q31
#### Solution
À la limite du glissement en D : $T_D = f\,N_D$. Avec $T_D = M\gamma/2$ (Q29), (6) donne $N_C = Mg/2 - M\gamma/(2f)$. En injectant dans (7) et en divisant par $M/2$ :

$$-b\left(g - \frac{\gamma}{f}\right) + (b-a)g = -h\,\gamma$$

$$\gamma\left(h + \frac{b}{f}\right) = a\,g$$

$$\begin{aligned}
\gamma_{max} &= \frac{a\,g\,f}{b + h\,f}\\
&= \frac{0{,}30 \times 10 \times 0{,}5}{0{,}45 + 0{,}30 \times 0{,}5} = \frac{1{,}5}{0{,}60}\\
&= \boxed{2{,}5\ \text{m·s}^{-2}}
\end{aligned}$$

Durée de la phase d'accélération pour atteindre $V_{max} = 1{,}1$ m/s à cette accélération :

$$\begin{aligned}
\delta t &= \frac{V_{max}}{\gamma_{max}}\\
&= \frac{1{,}1}{2{,}5}\\
&= \boxed{0{,}44\ \text{s}}
\end{aligned}$$

($\gamma_{max} = 2{,}5$ m/s² $> 1{,}1$ m/s² : l'accélération retenue est bien en deçà de la limite de glissement, cohérent avec Q30.)

## Partie V — Synthèse

### Q32
#### Solution
Les cinq cases de « Prise d'un pot » se complètent de haut en bas dans l'ordre suivant.

1. **rapprochement des bras** ;
2. **élévation des bras** ;
3. **écartement des bras** ;
4. **abaissement des bras** ;
5. **rotation magasin de 60°**.

En position haute, l'ouverture des bras dépose le pot. Le magasin tourne une fois les bras redescendus, puis « rotation magasin ok » déclenche le recul déjà inscrit.

### Q33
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
#### Solution
Les trois info-bulles du diagramme d'état renvoient aux parties du sujet qui traitent les actions :

- **En haut à droite, « Prise d'un pot » — IV**. La sous-partie IV.1 traite le mécanisme de prise et le magasin, IV.2 étudie le risque de basculement pendant la prise.
- **En bas au centre, « Déplacement vers autre pot » — III.3** pour le repérage au LIDAR et les consignes de rotation et d'avance.
- **En bas à gauche, « Avance rapide » — III.1 et III.2** pour le suivi de vitesse en ligne droite et la motorisation en pente. La vitesse visée vient de II et la limite d'adhérence à l'accélération est étudiée en IV.2 (Q28 à Q31).

## Bilan

- **Partie II (cahier des charges)** : modélisation d'une tâche cyclique (8 prises/déposes de 30 s, trajets $7L + 3\ell$) → $V \ge (7L+3\ell)/(T_m - 8T_p) = 0{,}89375$ m/s ; chaînes d'énergie (batterie → hacheur → moteur → réducteur → roues) et d'information (LIDAR et tablette → micro-ordinateur, codeurs et consignes → cartes de commande) (Q1–Q2).
- **Partie III (déplacement)** : $v_{max} = k_t\omega_{m,max} \approx 1{,}18$ m/s $> 1{,}1$ m/s (Q3) ; trapèze : $\delta t = T - D/V_{max} = 1$ s (Q4).
  Moteur : $\tau_m\dot v + v = (k_t/k_m)u_m$, $\tau_m = JR_m/(2k_m^2) \approx 0{,}1$ s, réponse à une rampe $v = \alpha_0(t - \tau_m + \tau_m e^{-t/\tau_m})$ (Q5–Q6).
  $\Omega_m = H_m U_m + H_r C_r$ avec $H_m = K_m/(1+\tau_m p)$, $K_m = 1/k_m$ (Q7).
  Asservissement : $K_c \approx 100$ inc/rad, $K_a = K_c/k_t$, correcteur PI avec $\tau_i = \tau_m$ → FTBF du 1er ordre, $T_{r5\%} \simeq 3\tau_m/(K_p K_m K_c) \simeq 0{,}3$ s → $K_p \approx 2\cdot10^{-3}$ V·s/inc (Q8–Q10).
  Frottement sec modélisé par un seuil au démarrage, erreur statique nulle au palier (Q11).
  Pente : TEC → $M_{eq}\dot v = C_m/r_{eq} - F_{r,eq}$ avec $M_{eq} = 120$ kg en négligeant aussi l'inertie des rotors, $r_{eq} = k_t/2 \approx 2$ mm, $F_{r,eq} \approx 200$ N, $C_m$ en créneaux (0,66 / 0,40 / 0,14 N·m) (Q12–Q13) ; couple max moteur 20 N·m $\gg$ besoin (Q14).
  Virage : $\dot\theta = (r/2e)(\omega_g - \omega_d)$, $V = -(r/2)(\omega_g + \omega_d)$, consignes des 4 déplacements (Q15–Q17), diagramme d'état (Q18).
- **Partie IV (prise des pots)** : indexation par croix de Malte à six rainures (Q19) ; M1 = translation des bras, M2 = élévation, mains parallèles au sol (Q20) ; hyperstatisme $h = 11$ (4 pivots glissants), puis $h = 3$ sur le modèle de la figure 13, rendu isostatique ($h = 0$) en remplaçant un pivot par une linéaire annulaire (Q21–Q22).
  Serrage : $N_{1,\min} = N_{2,\min} = mg/(2f_p) \approx 167$ N, $C_{min} = r_0 mg$ avec $r_0 = r_p/f_p \approx 106$ mm → 10,6 N·m < 12 N·m (Q23–Q24).
  Basculement à la première prise, bras déployés : $N_C = g[(b-a)M - cm]/(2b)$, $m_{max} = M(b-a)/c = 22{,}5$ kg $> 10$ kg (Q25–Q27).
  Accélération : $T_D = M\gamma/2 = 33$ N, $N_D \approx 178$ N, pas de glissement ($f N_D = 89$ N), $\gamma_{max} = agf/(b+hf) = 2{,}5$ m/s², $\delta t = 0{,}44$ s (Q28–Q31).
- **Partie V (synthèse)**. Rapprochement → élévation → écartement → abaissement → rotation du magasin de 60° → recul. Le compteur est incrémenté une fois par pot et testé au losange après le recul (Q32–Q34).
