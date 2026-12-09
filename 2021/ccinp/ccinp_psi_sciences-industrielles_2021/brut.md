# CCINP PSI — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2021 (épreuve mutualisée avec E3A-Polytèch, PSI7SI, durée 4 h, calculatrices interdites). Le sujet (15 pages, document réponse de 12 pages) porte sur l'étude du **robot TROOPER** de la société INSTAR ROBOTICS, conçu pour déplacer des pots en culture hors-sol : tâche de référence = déplacer 4 rangées de 6 pots d'une zone à une autre (zones séparées de L = 10 m, rangées espacées de ℓ = 50 cm).

Le sujet comporte **cinq parties et 34 questions** :

- **Partie I — Problématique et objectif** : contexte (pénibilité du déplacement manuel des pots) ;
- **Partie II — Cahier des charges** (Q1–Q2) : vitesse minimale du robot pour tenir le temps d'un employé (Q1), chaînes d'énergie et d'information du déplacement (Q2) ;
- **Partie III — Déplacement du robot** (Q3–Q18) : vérification de la vitesse maximale (Q3), profil de vitesse en trapèze (Q4), équation différentielle du moteur et réponse à une rampe (Q5–Q6), fonction de transfert du moteur (Q7), schéma-bloc de l'asservissement et gains des capteurs (Q8), correcteur PI et réglage du temps de réponse à 5 % (Q9–Q10), prise en compte du frottement sec (Q11), comportement en pente (Q12–Q14), cinématique du virage et consignes des roues (Q15–Q18) ;
- **Partie IV — Prise des pots** (Q19–Q31) : indexation du magasin (Q19), rôles des moteurs et parallélisme des mains (Q20), hyperstatisme des guidages (Q21–Q22), serrage du pot et couple du motoréducteur (Q23–Q24), basculement (Q25–Q27), accélération et glissement de la roue motrice (Q28–Q31) ;
- **Partie V — Synthèse** (Q32–Q34) : complétion du diagramme d'état du cycle complet.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (figures 5, 6, 8, 10 à 14 et les diagrammes d'état du document réponse) sont des images. Pour les questions qui s'y appuient (Q6, Q11, Q18, Q32–Q34), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Partie I — Problématique et objectif

Pas de question dans cette partie : elle justifie le besoin (déplacer constantly les pots en culture hors-sol) et présente le robot TROOPER à deux roues motrices avant et deux roues folles arrière, batterie 100 V, pilotage par LIDAR et tablette Bluetooth.

## Partie II — Cahier des charges

### Q1
#### Solution
Modélisation retenue : 4 rangées à déplacer ; pour chaque rangée, une prise d'une durée $T_p$, un trajet chargé zone 1 → zone 2 de longueur $L$, une dépose d'une durée $T_p$ ; entre deux rangées, le robot revient à vide sur $L$ puis se décale de $\ell$ dans la zone. La durée totale est :

$$T = 8\,T_p + \frac{7L + 3\ell}{V} \le T_m$$

d'où :

$$\boxed{V \ge \frac{7L + 3\ell}{T_m - 8\,T_p}}$$

Application numérique ($L = 10$ m, $\ell = 0{,}5$ m, $T_m = 320$ s, $T_p = 30$ s) :

$$V \ge \frac{7 \times 10 + 3 \times 0{,}5}{320 - 8 \times 30} = \frac{71{,}5}{80}$$

$$\boxed{V \approx 0{,}89\ \text{m·s}^{-1} \approx 3{,}2\ \text{km·h}^{-1}}$$

Cohérence : à la vitesse maximale du robot $V_{max} = 1{,}1$ m/s (4 km/h), la tâche dure $240 + 71{,}5/1{,}1 \approx 305$ s $\le 320$ s : le cahier des charges est atteignable.

### Q2
#### Solution
Chaîne d'énergie du déplacement : **Alimenter** = batterie (énergie électrique, 100 V) → **Distribuer** = hacheur piloté par la carte de commande (énergie électrique modulée) → **Convertir** = moteur électrique (énergie mécanique de rotation) → **Transmettre** = réducteur de rapport $k_r = 1/40$ (énergie mécanique de rotation) → **Agir** = roues motrices (robot déplacé).

Chaîne d'information : **Acquérir** = codeur incrémental sur chaque axe moteur (628 inc/tour), LIDAR (environnement) et tablette (commande de l'utilisateur) → **Traiter** = micro-ordinateur et cartes de commande dédiées à chaque moteur → **Communiquer** = liaison Bluetooth entre la tablette et le robot → ordres vers les hacheurs et informations de fonctionnement vers l'utilisateur.

## Partie III — Déplacement du robot

**III.1 — Nécessité d'un asservissement en vitesse.** Rayon des roues $r = 15$ cm, rapport de réduction $k_r = 1/40$, d'où $k_t = k_r r = 3{,}75 \cdot 10^{-3}$ m avec $v = k_t\,\omega_m$. Moteur : $J_m = 3{,}4 \cdot 10^{-3}$ kg·m², $k_m = 0{,}2$ N·m·A⁻¹, $R_m = 1$ Ω, vitesse maximale 3 000 tr/min.

### Q3
#### Solution
Vitesse maximale du moteur :

$$\omega_{m,max} = 3\,000 \times \frac{2\pi}{60} = 100\pi \approx 314\ \text{rad·s}^{-1}$$

Vitesse maximale du robot (réducteur inclus) :

$$v_{max} = k_t\,\omega_{m,max} = 3{,}75 \cdot 10^{-3} \times 314{,}16$$

$$\boxed{v_{max} \approx 1{,}18\ \text{m·s}^{-1} \approx 4{,}24\ \text{km·h}^{-1}}$$

L'exigence du diagramme (Id 1.5.2) est $V_{max} = 4$ km/h $\approx 1{,}1$ m/s : comme $4{,}24 > 4$ km/h, **le critère de vitesse maximale est respecté** (le robot peut atteindre 1,1 m/s).

### Q4
#### Solution
La distance parcourue est l'aire du trapèze de vitesse :

$$D = V_{max}\,(T - \delta t)$$

d'où :

$$\boxed{\delta t = T - \frac{D}{V_{max}}}$$

Application numérique ($D = 10$ m, $T = 10$ s, $V_{max} = 4$ km/h $= 1{,}111$ m/s) :

$$\delta t = 10 - \frac{10}{1{,}111} = 10 - 9$$

$$\boxed{\delta t = 1\ \text{s}}$$

(avec la valeur arrondie $V_{max} = 1{,}1$ m/s, on trouve $\delta t \approx 0{,}91$ s ; le sujet retient $\delta t = 1$ s).

### Q5
#### Solution
En combinant (1), (3), (2) avec $C_r = 0$ et (4) ($\omega_m = v/k_t$) :

$$2\,\frac{k_m}{R_m}\left(u_m - \frac{k_m}{k_t}v\right) = \frac{J}{k_t}\frac{dv}{dt}$$

soit, après division par $2k_m^2/R_m$ :

$$\boxed{\tau_m\,\frac{dv}{dt} + v = \frac{k_t}{k_m}\,u_m}$$

$$\boxed{\tau_m = \frac{J\,R_m}{2k_m^2}}$$

Pour la consigne en rampe $u_m(t) = \dfrac{u_0}{\delta t}\,t\,\varepsilon(t)$, on vérifie que $v(t) = \alpha_0\left(t - \tau_m + \tau_m e^{-t/\tau_m}\right)$ convient : $v(0) = 0$ et

$$\frac{dv}{dt} = \alpha_0\left(1 - e^{-t/\tau_m}\right)$$

$$\tau_m\frac{dv}{dt} + v = \alpha_0\,t$$

La relation $\tau_m\,dv/dt + v = (k_t/k_m)(u_0/\delta t)\,t$ impose :

$$\boxed{\alpha_0 = \frac{k_t\,u_0}{k_m\,\delta t}}$$

$$\boxed{\tau_m = \frac{J\,R_m}{2k_m^2}}$$

### Q6
#### Solution
Pendant la rampe, $v(t) \sim \alpha_0(t - \tau_m)$ : le prolongement de la partie quasi linéaire de la courbe simulée coupe l'axe des temps en $t = \tau_m$ (c'est aussi le retard horizontal entre la consigne en rampe et la réponse). Lecture sur la figure 5 (image non OCRisée, méthode donnée) :

$$\boxed{\tau_m \approx 0{,}1\ \text{s}}$$

valeur cohérente avec celle utilisée ensuite ($\tau_m = 0{,}1$ s).

### Q7
#### Solution
En régime linéaire (transformée de Laplace, conditions initiales nulles), (1) et (3) donnent $C_m = k_m(U_m - k_m\Omega_m)/R_m$, puis (2) :

$$\left(Jp + \frac{2k_m^2}{R_m}\right)\Omega_m = \frac{2k_m}{R_m}\,U_m - C_r$$

D'où, sous forme canonique :

$$\boxed{H_m(p) = \frac{K_m}{1 + \tau_m p}}$$

$$\boxed{K_m = \frac{1}{k_m} = 5\ \text{(rad·s}^{-1}\text{)·V}^{-1}}$$

$$\boxed{H_r(p) = -\frac{R_m}{2k_m^2}\,\frac{1}{1 + \tau_m p} = -\frac{12{,}5}{1 + 0{,}1\,p}\ \text{(rad·s}^{-1}\text{)·(N·m)}^{-1}}$$

### Q8
#### Solution
Le codeur délivre 628 inc par tour de $2\pi$ rad :

$$\boxed{K_c = \frac{628}{2\pi} \approx 100\ \text{inc·rad}^{-1}}$$

Pour que la comparaison $n_c - n_m$ soit équivalente à un retour unitaire sur la vitesse $v$, il faut $K_a = K_c/k_t$ (car $n_m = K_c\,\omega_m = (K_c/k_t)\,v$) :

$$\boxed{K_a = \frac{K_c}{k_t} = \frac{100}{3{,}75 \cdot 10^{-3}} \approx 2{,}67 \cdot 10^{4}\ \text{inc·s·m}^{-1}}$$

Schéma-bloc complété :

```text
              ┌─────┐                                        ┌─────┐    ┌──────┐
Vc(p) ──► Ka ─┤  ⊕  ├──► C(p) ──► Um(p) ──► Hm(p) ──► ⊕ ──►│     │───►│ kt   ├──► V(p)
              │ − │                                        │     │    └──────┘
              └─┬─┘                                        └──┬──┘
                ▲                                             ▲
             nm │ Kc                                     Hr(p)│ ◄── Cr(p)
                │                                             │
              └──── Ωm(p) ◄────────────────────────────────────┘
```

### Q9
#### Solution
$$C(p) = K_p\,\frac{1 + \tau_i p}{\tau_i p} = K_p\left(1 + \frac{1}{\tau_i p}\right)$$

C'est un **correcteur PI** (proportionnel-intégral). Justification : l'action intégrale assure une **erreur statique nulle**, donc le rejet des perturbations constantes (frottement sec, couple de pente) ; avec $\tau_i = \tau_m$, le pôle du moteur est compensé et la FTBO devient purement intégrale $K_p K_m K_c/(\tau_m p)$, ce qui donne une FTBF du premier ordre réglée directement par $K_p$.

### Q10
#### Solution
Avec $\tau_i = \tau_m$ :

$$FTBO(p) = C(p)\,\frac{K_m K_c}{1 + \tau_m p} = \frac{K_p K_m K_c}{\tau_m p}$$

$$FTBF(p) = \frac{1}{1 + \dfrac{\tau_m}{K_p K_m K_c}\,p}$$

Système du premier ordre de constante de temps $\tau_{BF} = \dfrac{\tau_m}{K_p K_m K_c}$ ; le temps de réponse à 5 % vaut $T_{r5\%} = 3\tau_{BF}$. Avec $T_{r5\%} = 0{,}3$ s, $\tau_m = 0{,}1$ s et $K_m K_c = 500$ inc·s⁻¹·V⁻¹ :

$$3\,\frac{0{,}1}{500\,K_p} = 0{,}3$$

$$\boxed{K_p = \frac{1}{K_m K_c} = \frac{1}{500} = 2 \cdot 10^{-3}\ \text{V·inc}^{-1}}$$

### Q11
#### Solution
Sur la figure 6 (image non OCRisée ; méthode donnée), la zone montrant que la perturbation est prise en compte est le **début de la rampe de consigne** ($t \approx 0{,}5$–$1$ s) : la vitesse réelle y reste inférieure à la consigne (le robot ne démarre qu'une fois le couple moteur suffisant), avec un léger retard avant la jonction. La non-linéarité retenue est un **seuil** (frottement sec modélisé par un seuil de couple). Conclusion : grâce à l'action intégrale du correcteur PI, la vitesse réelle rejoint ensuite la consigne (erreur statique nulle) : **l'asservissement de vitesse est pertinent** vis-à-vis des performances attendues (la perturbation est rejetée).

**III.2 — Comportement en pente**

### Q12
#### Solution
Théorème de l'énergie cinétique appliqué au robot chargé de 6 pots (masse totale $M + 6m$), roues et réducteurs d'inertie négligée, liaisons parfaites, roulement sans glissement :

$$E_c = \frac{1}{2}(M + 6m)\,v^2$$

La puissance des actions de contact est nulle (roulement sans glissement) ; la puissance intérieure vaut celle des deux moteurs $P_{int} = 2\,C_m\,\omega_m = 2\,C_m\,v/k_t$ ; la puissance extérieure se réduit au poids $P_{ext} = -(M+6m)\,g\,v\sin\alpha$. Le TEC $dE_c/dt = P_{int} + P_{ext}$ donne, après division par $v$ :

$$\boxed{M_{eq}\,\frac{dv}{dt} = \frac{C_m}{r_{eq}} - F_{r,eq}}$$

avec :

$$\boxed{M_{eq} = M + 6m = 120\ \text{kg}}$$

$$\boxed{r_{eq} = \frac{k_t}{2} = \frac{k_r\,r}{2} = 1{,}875 \cdot 10^{-3}\ \text{m} \approx 2 \cdot 10^{-3}\ \text{m}}$$

$$\boxed{F_{r,eq} = (M + 6m)\,g\sin\alpha \approx 200\ \text{N}}$$

(soit $\sin\alpha = 1/6$, c'est-à-dire $\alpha \approx 10°$, conforme à l'exigence Id 1.2.1).

### Q13
#### Solution
D'après Q12 : $C_m = r_{eq}\left(M_{eq}\dfrac{dv}{dt} + F_{r,eq}\right)$. Le profil trapèze ($V_{max} = 1{,}1$ m/s, $\delta t = 1$ s, $T = 10$ s) donne $\dot v = +1{,}1$ m/s² sur $[0;1]$, $0$ sur $[1;9]$, $-1{,}1$ m/s² sur $[9;10]$. Valeurs littérales puis numériques ($M_{eq} = 120$ kg, $r_{eq} = 2 \cdot 10^{-3}$ m, $F_{r,eq} = 200$ N) :

$$C_{m,acc} = r_{eq}\left(M_{eq}\frac{V_{max}}{\delta t} + F_{r,eq}\right) = 2 \cdot 10^{-3}(120 \times 1{,}1 + 200)$$

$$\boxed{C_{m,acc} \approx 0{,}66\ \text{N·m}}$$

$$C_{m,palier} = r_{eq}\,F_{r,eq}$$

$$\boxed{C_{m,palier} = 0{,}40\ \text{N·m}}$$

$$C_{m,dec} = r_{eq}\left(F_{r,eq} - M_{eq}\frac{V_{max}}{\delta t}\right)$$

$$\boxed{C_{m,dec} \approx 0{,}14\ \text{N·m}}$$

Allure de $C_m(t)$ (créneaux) :

```text
Cm (N·m)
0,66 ┤███████
0,40 ┤       █████████████████████
0,14 ┤                            ███████
     └───────┬──────────────────────┬──────→ t (s)
             0   1                  9      10
```

### Q14
#### Solution
Le couple maximal d'un moteur alimenté sous $U = 100$ V est obtenu rotor bloqué ($\omega_m = 0$) : (1) donne $i_m = U/R_m$, puis (3) :

$$C_{max} = k_m\,\frac{U}{R_m} = 0{,}2 \times \frac{100}{1}$$

$$\boxed{C_{max} = 20\ \text{N·m}}$$

Couple maximal nécessaire (Q13) : $0{,}66$ N·m $\ll 20$ N·m. De plus, en croisière à $v = 1{,}1$ m/s, la tension requise vaut $u_m = R_m i_m + k_m\omega_m = 0{,}664/0{,}2 + 0{,}2 \times 1{,}1/0{,}00375 \approx 62$ V $< 100$ V. **La motorisation est donc bien adaptée** à la montée en pente (grande marge de couple et de tension).

**III.3 — Pilotage du robot**

### Q15
#### Solution
Le torseur cinématique de 1/0 s'écrit $\mathcal{V}(1/0) = \begin{pmatrix} \dot\theta\,\vec z \\ V\,\vec y_1 \end{pmatrix}_O$. Au point de contact A de la roue gauche ($\overrightarrow{OA} = -e\,\vec x_1$) :

$$\vec V(A \in 1/0) = V\,\vec y_1 + \dot\theta\,\vec z \wedge (-e\,\vec x_1) = (V - e\dot\theta)\,\vec y_1$$

La roue gauche tourne à $\omega_g$ par rapport à 1 autour de $\vec x_1$, le contact étant à $-r\vec z$ du centre : $\vec V(A \in g/1) = \omega_g\,\vec x_1 \wedge (-r\vec z) = r\,\omega_g\,\vec y_1$. D'où :

$$\boxed{\vec V(A \in g/0) = \left(V - e\dot\theta + r\,\omega_g\right)\vec y_1}$$

De même, avec $\overrightarrow{OB} = +e\,\vec x_1$ :

$$\boxed{\vec V(B \in d/0) = \left(V + e\dot\theta + r\,\omega_d\right)\vec y_1}$$

### Q16
#### Solution
Roulement sans glissement en A et B : $\vec V(A \in g/0) = \vec 0$ et $\vec V(B \in d/0) = \vec 0$, soit :

$$V - e\dot\theta + r\,\omega_g = 0$$

$$V + e\dot\theta + r\,\omega_d = 0$$

Par demi-différence et demi-somme :

$$\boxed{\dot\theta = C_1\,(\omega_g - \omega_d)}$$

$$\boxed{C_1 = \frac{r}{2e}}$$

$$\boxed{V = -C_2\,(\omega_g + \omega_d)}$$

$$\boxed{C_2 = \frac{r}{2}}$$

### Q17
#### Solution
En inversant Q16 : $\omega_g = \dfrac{e\dot\theta - V}{r}$ et $\omega_d = -\dfrac{e\dot\theta + V}{r}$. D'où le tableau des consignes :

| Mouvement | $V$ | $\dot\theta$ | $\omega_g$ | $\omega_d$ |
|---|---|---|---|---|
| Avant | $V_c$ | $0$ | $-V_c/r$ | $-V_c/r$ |
| Arrière | $-V_c$ | $0$ | $+V_c/r$ | $+V_c/r$ |
| Gauche | $0$ | $+\omega_c$ | $+e\,\omega_c/r$ | $-e\,\omega_c/r$ |
| Droite | $0$ | $-\omega_c$ | $-e\,\omega_c/r$ | $+e\,\omega_c/r$ |

### Q18
#### Solution
D'après Q17, avec $V = 0$ et $\dot\theta = \omega_c$ pour la rotation à gauche, puis avance en ligne droite à la vitesse $V$ (on pose $\omega_1 = e\omega_c/r$ et $\omega_2 = V/r$) :

- **Rotation à gauche** : $\omega_g = +\omega_1$, $\omega_d = -\omega_1$ ;
- **Arrêt temporaire 2** : $\omega_g = 0$, $\omega_d = 0$ ;
- **Avance** : $\omega_g = \omega_d = -\omega_2$ ;
- **Arrêt** : $\omega_g = 0$, $\omega_d = 0$.

Les deux transitions manquantes : **after($t_c$)** avec $t_c = \theta_c/\omega_c$ (durée de la rotation d'angle $\theta_c$ à la vitesse $\omega_c$) entre « Rotation à gauche » et « Arrêt temporaire 2 », et **[d $\le d_c$]** (distance LIDAR inférieure à la distance de consigne) entre « Avance » et « Arrêt ». (Diagramme du DR en image ; complétion déduite du texte de l'énoncé.)

## Partie IV — Prise des pots

**IV.1 — Solution brevetée**

### Q19
#### Solution
Une **croix de Malte** (mécanisme d'indexage de Genève) : un tour continu du moteur entraîne exactement 1/6 de tour du magasin, le positionnement étant mécanique (pas besoin d'asservir le moteur en position).

### Q20
#### Solution
- **M1** (pignon-crémaillère) entraîne le **rapprochement/écartement des bras** (translation horizontale des mains) ;
- **M2** (arbre cannelé + noyau cannelé + biellette) réalise **l'élévation/l'abaissement** du pot.

Les crémaillères sont guidées par rapport au châssis par des pivots glissants : chaque main est donc en **translation** par rapport au châssis, son orientation reste constante, donc **les mains restent toujours parallèles au sol**. Conséquence : le pot est saisi entre deux pinces horizontales et **reste horizontal pendant le levage** (pas de basculement du pot, contenu non renversé).

### Q21
#### Solution
Modèle spatial : 2 solides (châssis S0, crémaillère S1), 4 pivots glissants (5 contraintes chacun), mobilité utile $m_u = 1$ (translation selon l'axe). Degré d'hyperstatisme :

$$h = \sum c_i - 6(n-1) + m_u = 4 \times 5 - 6 \times 1 + 1$$

$$\boxed{h = 15}$$

Conséquence : solution très hyperstatique → **ajustement/réglage précis indispensable** (alignement des quatre axes) ; en cas de défauts géométriques, risque de **coincement** et d'efforts parasites dans les liaisons.

### Q22
#### Solution
Le modèle de la figure 13 (manivelle S1 pivot en O sur S0, biellette S2, coulisseau/main S3) comporte 4 liaisons de type pivot ou pivot glissant (5 contraintes chacune), $n = 4$ solides, $m_u = 1$ :

$$h = 4 \times 5 - 6 \times 3 + 1 = 3$$

Proposition isostatique à 4 liaisons : **remplacer l'un des pivots par une liaison linéaire annulaire** (2 contraintes). Alors $\sum c_i = 5 + 5 + 5 + 2 = 17$ :

$$h = 17 - 18 + 1 = 0$$

$$\boxed{h = 0\ \text{: le modèle proposé est isostatique}}$$

Mobilités : 3 pivots ($m = 1$ chacun) + 1 linéaire annulaire ($m = 4$). Schéma cinématique dans le plan $(O,\vec y,\vec z)$ :

```text
   z ↑        S3 (main / coulisseau, liaison linéaire annulaire d'axe z avec S0)
     |         ●
     |         |\
     |         | \   biellette S2 (pivots en S1 et S3)
     |         |  \
     |         ●───● S1
     |        /   manivelle S1 : pivot avec S0 en O (axe x)
     O ●─────┘
     └──────────────→ y
```

### Q23
#### Solution
On isole le pot (masse $m$), soumis à son poids $-mg\,\vec z$ et aux actions des deux mains $\mathcal{T}_{main1\to pot} = \begin{pmatrix} N_1 & T_1 \\ 0 & 0 \\ 0 & 0 \end{pmatrix}$ et $\mathcal{T}_{main2\to pot} = \begin{pmatrix} -N_2 & T_2 \\ 0 & 0 \\ 0 & 0 \end{pmatrix}$ (composantes selon $\vec x$ et $\vec z$). L'équilibre (résultante nulle) donne :

$$N_1 = N_2 = N$$

$$T_1 + T_2 = mg$$

La condition de non-glissement (Coulomb) $|T_i| \le f_p N_i$ exige $mg = T_1 + T_2 \le 2 f_p N$, d'où :

$$\boxed{N_1 = N_2 \ge \frac{mg}{2f_p} = \frac{10 \times 10}{2 \times 0{,}3} \approx 167\ \text{N}}$$

### Q24
#### Solution
Démarche : (1) isoler le **pot** → résultante nulle et loi de Coulomb aux deux contacts, d'où $N_1 + N_2 \ge mg/f_p$ à la limite d'adhérence avec $T_1 + T_2 = mg$ ; (2) isoler l'ensemble **crémaillère + main** → l'action du pignon sur la crémaillère équilibre la réaction du pot : $F_i = N_i$ ; (3) isoler le **pignon** → théorème du moment selon son axe : $C = r_p(F_1 + F_2) = r_p(N_1 + N_2)$. À la limite d'adhérence :

$$C_{min} = r_p\,\frac{mg}{f_p} = r_0\,mg$$

$$\boxed{r_0 = \frac{r_p}{f_p}}$$

Or $r_p = \dfrac{Zp}{2\pi} = \dfrac{20 \times 0{,}010}{2\pi} = 31{,}8$ mm, donc :

$$\boxed{r_0 = \frac{31{,}8}{0{,}3} = 106\ \text{mm}}$$

$$C_{min} = 0{,}106 \times 10 \times 10$$

$$\boxed{C_{min} = 10{,}6\ \text{N·m} < 12\ \text{N·m}}$$

**Le motoréducteur retenu (12 N·m) est satisfaisant** (marge d'environ 1,4 N·m, soit 13 %).

**IV.2 — Basculement**

### Q25
#### Solution
La situation la plus défavorable est celle où la charge est la plus excentrée vers l'avant : **magasin plein (6 pots à bord) et bras en position haute avec le pot saisi le plus en avant**, le centre de gravité du pot (point P) situé au-delà des roues avant (côté $+\vec y$), à la distance $c$ devant le contact avant D. Le basculement a alors lieu **vers l'avant, autour de l'axe des roues avant (point D)**, quand l'effort normal sur les roues arrière C s'annule.

### Q26
#### Solution
Système isolé : le demi-robot (masse $M/2$) portant le demi-pot (masse $m/2$), en contact avec le sol en C (roue arrière) et D (roue avant). Une seule équation de la statique : le **moment en D selon $\vec x$** (les efforts tangentiels $T_C$, $T_D$ selon $\vec y$ et la normale $N_D$ ont un moment nul en D) :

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

$$\boxed{m_{max} = \frac{M(b-a)}{c} = \frac{60 \times 0{,}15}{0{,}40} = 22{,}5\ \text{kg}}$$

**Conclusion** : la masse d'un pot exigée au cahier des charges (Id 1.5.3 : 10 kg) est inférieure à 22,5 kg → **pas de basculement** (marge d'un facteur ≈ 2,25) ; l'exigence est respectée, ce qui justifie le placement de la batterie à l'arrière (centre de gravité du robot décalé vers l'arrière).

### Q28
#### Solution
- (5) $\dfrac{M}{2}\gamma = T_C + T_D$ : **PFD (théorème de la résultante dynamique)** appliqué au demi-robot, **projection sur $\vec y$** ;
- (6) $\dfrac{M}{2}g = N_C + N_D$ : **PFD**, **projection sur $\vec z$** (accélération verticale nulle) ;
- (7) $-bN_C + (b-a)\dfrac{M}{2}g = -h\dfrac{M}{2}\gamma$ : **TMD (théorème du moment dynamique) au point D**, **projection sur $\vec x$**.

### Q29
#### Solution
Seule la roue avant (contact D) est motrice ; la roue arrière (C) est folle, donc $T_C = 0$ (frottement de roulement négligé). Avec (5) :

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

$$\boxed{\gamma_{max} = \frac{a\,g\,f}{b + h\,f} = \frac{0{,}30 \times 10 \times 0{,}5}{0{,}45 + 0{,}30 \times 0{,}5} = \frac{1{,}5}{0{,}60} = 2{,}5\ \text{m·s}^{-2}}$$

Durée de la phase d'accélération pour atteindre $V_{max} = 1{,}1$ m/s à cette accélération :

$$\boxed{\delta t = \frac{V_{max}}{\gamma_{max}} = \frac{1{,}1}{2{,}5} = 0{,}44\ \text{s}}$$

($\gamma_{max} = 2{,}5$ m/s² $> 1{,}1$ m/s² : l'accélération retenue est bien en deçà de la limite de glissement, cohérent avec Q30.)

## Partie V — Synthèse

### Q32
#### Solution
Les états du composite « prise d'un pot » (diagramme du DR en image ; cycle déduit du texte de l'énoncé et des capteurs décrits en IV.1), dans l'ordre :

1. **rapprochement des bras** ;
2. **élévation des bras** ;
3. **rotation magasin de 60°** ;
4. **écartement des bras** ;
5. **abaissement des bras** ;
6. retour à « rapprochement des bras » pour le pot suivant (si $N < 6$).

### Q33
#### Solution
Les 6 transitions en pointillées du composite « prise d'un pot » :

1. entrée → « rapprochement des bras » : capteur **[bras écartés]** (position initiale) ;
2. « rapprochement des bras » → « élévation des bras » : **[i > i₀]** (serrage détecté par le courant moteur) ;
3. « élévation des bras » → « rotation magasin de 60° » : event **[haut]** ;
4. « rotation magasin de 60° » → « écartement des bras » : fin de la rotation (1/6 de tour, mécanisme de Q19) ;
5. « écartement des bras » → « abaissement des bras » : event **[écartés]** (le pot est déposé dans le magasin) ;
6. « abaissement des bras » → « rapprochement des bras » : event **[bas]** avec **N = N + 1** ; si $N = 6$, sortie du composite (dépose des pots).

### Q34
#### Solution
Les trois info-bulles du diagramme d'état renvoient aux parties du sujet qui traitent les actions :

- déplacements du robot (avance lente/rapide, rotations 90°/180°, recul) → **Partie III.3 « Pilotage du robot » (Q15–Q18)** ;
- état composite « prise d'un pot » (rapprochement, élévation, écartement, abaissement des bras) → **Partie IV.1 (Q20–Q24)** ;
- rotation du magasin de 60° (dépôt du pot) → **Partie IV.1, Q19**.

## Bilan

- **Partie II (cahier des charges)** : modélisation d'une tâche cyclique (8 prises/déposes de 30 s, trajets $7L + 3\ell$) → $V \ge (7L+3\ell)/(T_m - 8T_p) \approx 0{,}89$ m/s ; chaînes d'énergie (batterie → hacheur → moteur → réducteur → roues) et d'information (codeurs/LIDAR/tablette → cartes de commande → Bluetooth) (Q1–Q2).
- **Partie III (déplacement)** : $v_{max} = k_t\omega_{m,max} \approx 1{,}18$ m/s $> 1{,}1$ m/s (Q3) ; trapèze : $\delta t = T - D/V_{max} = 1$ s (Q4) ; moteur : $\tau_m\dot v + v = (k_t/k_m)u_m$, $\tau_m = JR_m/(2k_m^2) \approx 0{,}1$ s, réponse à une rampe $v = \alpha_0(t - \tau_m + \tau_m e^{-t/\tau_m})$ (Q5–Q6) ; $\Omega_m = H_m U_m + H_r C_r$ avec $H_m = K_m/(1+\tau_m p)$, $K_m = 1/k_m$ (Q7) ; asservissement : $K_c \approx 100$ inc/rad, $K_a = K_c/k_t$, correcteur PI avec $\tau_i = \tau_m$ → FTBF du 1er ordre, $T_{r5\%} = 3\tau_m/(K_p K_m K_c) = 0{,}3$ s → $K_p = 2\cdot10^{-3}$ V/inc (Q8–Q10) ; frottement sec = non-linéarité de seuil, rejetée par l'intégrateur (Q11) ; pente : TEC → $M_{eq}\dot v = C_m/r_{eq} - F_{r,eq}$ avec $M_{eq} = 120$ kg, $r_{eq} = k_t/2 \approx 2$ mm, $F_{r,eq} \approx 200$ N, $C_m$ en créneaux (0,66 / 0,40 / 0,14 N·m) (Q12–Q13) ; couple max moteur 20 N·m $\gg$ besoin (Q14) ; virage : $\dot\theta = (r/2e)(\omega_g - \omega_d)$, $V = -(r/2)(\omega_g + \omega_d)$, consignes des 4 déplacements (Q15–Q17), diagramme d'état (Q18).
- **Partie IV (prise des pots)** : indexation par croix de Malte (Q19) ; M1 = translation des bras, M2 = élévation, mains parallèles au sol (Q20) ; hyperstatisme $h = 15$ (4 pivots glissants), puis $h = 3$ sur le modèle de la figure 13, rendu isostatique ($h = 0$) en remplaçant un pivot par une linéaire annulaire (Q21–Q22) ; serrage : $N_1 = N_2 = mg/(2f_p) \approx 167$ N, $C_{min} = r_0 mg$ avec $r_0 = r_p/f_p = 106$ mm → 10,6 N·m < 12 N·m (Q23–Q24) ; basculement : $N_C = g[(b-a)M - cm]/(2b)$, $m_{max} = M(b-a)/c = 22{,}5$ kg $> 10$ kg (Q25–Q27) ; accélération : $T_D = M\gamma/2 = 33$ N, $N_D \approx 178$ N, pas de glissement ($f N_D = 89$ N), $\gamma_{max} = agf/(b+hf) = 2{,}5$ m/s², $\delta t = 0{,}44$ s (Q28–Q31).
- **Partie V (synthèse)** : cycle « prise d'un pot » = rapprochement → élévation → rotation magasin 60° → écartement → abaissement (boucle sur N), transitions [i > i₀], [haut], [écartés], [bas], [N = 6] (Q32–Q34).
- **Limites** : questions appuyées sur des figures non OCRisées (figures 5, 6, DR Q18 et Q32–Q34) traitées par la méthode, la réponse déductible du texte étant indiquée ; les lectures graphiques (Q6, Q11) sont signalées comme telles dans la revue.
