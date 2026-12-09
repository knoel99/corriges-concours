# CCINP PSI — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2021 (épreuve mutualisée avec E3A-Polytèch, PSI7SI, **durée 4 h, calculatrices interdites**). Le sujet (15 pages + document réponse de 12 pages) étudie le **robot TROOPER** (INSTAR ROBOTICS), destiné à déplacer des pots en culture hors-sol : tâche de référence = 4 rangées de 6 pots d'une zone à une autre (zones séparées de $L = 10$ m, rangées espacées de $\ell = 50$ cm, prise/dépose d'une rangée $T_p = 30$ s).

**Découpage et notions mobilisées** — cinq parties, **34 questions** :

- **Partie II — Cahier des charges (Q1–Q2)** : modélisation temporelle d'une tâche logistique (somme de durées et de distances), chaînes d'énergie et d'information (SysML) ;
- **Partie III — Déplacement du robot (Q3–Q18)** : chaîne de transmission ($k_t = k_r r$), profil de vitesse en trapèze, modèle du moteur à courant continu (équations (1)–(4)), réponse indicielle à une rampe, fonction de transfert et schéma-bloc d'asservissement, correcteur PI, temps de réponse à 5 %, théorème de l'énergie cinétique en pente, torseurs cinématiques et roulement sans glissement en virage ;
- **Partie IV — Prise des pots (Q19–Q31)** : mécanisme d'indexage, degré d'hyperstatisme (modèle spatial), statique et frottement de Coulomb, torseurs d'action mécanique, basculement (moment de la statique), PFD/TMD et loi de Coulomb (glissement) ;
- **Partie V — Synthèse (Q32–Q34)** : lecture/complétion d'un diagramme d'état (grafcet-like).

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 min par question. Les questions de calcul direct rapportent vite : Q1, Q3, Q4, Q7, Q10, Q13, Q14, Q16–Q17, Q23, Q26–Q31. Ne pas bloquer sur les questions appuyées sur les figures du document réponse (Q6, Q11, Q18, Q32–Q34) : la méthode suffit. **Questions abordables à ne pas manquer** : Q1–Q4, Q9–Q10, Q15–Q17, Q21, Q23, Q26–Q27, Q29–Q31.

**Limite de la source** : extraction texte sans OCR ; les figures (5, 6, 8, 10–14, diagrammes d'état du DR) sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (voir la revue).

## Partie II — Cahier des charges

Cette partie pose le cahier des charges chiffré : déplacer 4 rangées de 6 pots entre deux zones distantes de $L = 10$ m, rangées espacées de $\ell = 0{,}5$ m, en un temps inférieur à celui d'un employé ($T_m = 320$ s), avec des prises/déposes de $T_p = 30$ s. **Rappel de cours** : une chaîne d'énergie se lit Alimenter → distribuer → convertir → transmettre → agir ; une chaîne d'information : acquérir → traiter → communiquer.

### Q1
> [!INDICATION]
> Compter d'abord les opérations de prise/dépose (combien de fois $T_p$ intervient-il sur les 4 rangées ?), puis les distances parcourues à vitesse $V$ : allers chargés, retours à vide, déplacements inter-rangées.

> [!INDICATION]
> La durée totale s'écrit $T = 8T_p + D/V$ avec $D$ la distance totale ; isoler $V$ dans $T \le T_m$. Ne pas oublier que le robot ne revient pas après la dernière rangée.

#### Solution
Pour chaque rangée : prise ($T_p$), trajet chargé zone 1 → zone 2 ($L$), dépose ($T_p$). Entre deux rangées : retour à vide ($L$) et décalage d'une rangée ($\ell$). Au total : 8 opérations de prise/dépose et une distance

$$D = 4L + 3L + 3\ell = 7L + 3\ell$$

La durée de la tâche est $T = 8T_p + D/V \le T_m$, d'où :

$$\boxed{V \ge \frac{7L + 3\ell}{T_m - 8T_p}}$$

Application numérique ($L = 10$ m, $\ell = 0{,}5$ m, $T_m = 320$ s, $T_p = 30$ s) :

$$V \ge \frac{71{,}5}{320 - 240} = \frac{71{,}5}{80} \approx 0{,}89\ \text{m·s}^{-1}$$

$$\boxed{V \approx 0{,}89\ \text{m·s}^{-1} \approx 3{,}2\ \text{km·h}^{-1}}$$

Cohérence : à $V_{max} = 1{,}1$ m/s, la tâche dure $240 + 71{,}5/1{,}1 \approx 305$ s $\le 320$ s.

> [!METHODE]
> Pour une tâche logistique cyclique : compter séparément les temps fixes (manutention) et les temps de déplacement (distance/vitesse), puis confronter à la durée imposée.

> [!PIEGE]
> Oublier les retours à vide (compter seulement 4 allers) ou compter un retour après la dernière rangée : la distance totale n'est pas $4L$ mais $7L + 3\ell$.

### Q2
> [!INDICATION]
> Reprendre la chaîne d'énergie du document réponse et y accrocher, dans l'ordre, les constituants décrits dans l'énoncé : batterie, hacheur, moteur, réducteur, roue.

> [!INDICATION]
> Chaîne d'information : capteurs = codeur incrémental (par axe moteur) + LIDAR + tablette ; traitement = cartes de commande et micro-ordinateur ; communication = Bluetooth.

#### Solution
Chaîne d'énergie : **Alimenter** = batterie 100 V (énergie électrique) → **Distribuer** = hacheur (énergie électrique modulée) → **Convertir** = moteur (énergie mécanique de rotation) → **Transmettre** = réducteur $k_r = 1/40$ → **Agir** = roues motrices (robot déplacé).

Chaîne d'information : **Acquérir** = codeurs incrémentaux (628 inc/tour par moteur), LIDAR, tablette (commande utilisateur) → **Traiter** = micro-ordinateur + cartes de commande → **Communiquer** = Bluetooth → ordres aux hacheurs, informations de fonctionnement vers l'utilisateur.

> [!METHODE]
> Une chaîne d'information ne « fait » rien : elle capte, traite, transmet des ordres ou des comptes rendus ; les capteurs (codeur, LIDAR, courants moteurs) sont toujours en amont du traitement.

## Partie III — Déplacement du robot

**III.1 — Nécessité d'un asservissement en vitesse.** Données : $r = 15$ cm, $k_r = 1/40$ (donc $k_t = k_r r = 3{,}75 \cdot 10^{-3}$ m), moteur : $J_m = 3{,}4 \cdot 10^{-3}$ kg·m², $k_m = 0{,}2$ N·m·A⁻¹, $R_m = 1$ Ω, 3 000 tr/min max. **Rappels de cours** : vitesse d'un réducteur/roue $v = k_t\omega_m$ ; profil en trapèze = accélération linéaire, palier, décélération linéaire, l'aire du trapèze est la distance parcourue ; équations d'un moteur à courant continu : $u_m = R_m i_m + k_m\omega_m$, $C_m = k_m i_m$, PFD sur le rotor.

### Q3
> [!INDICATION]
> La vitesse maximale du robot s'obtient à la vitesse maximale du moteur, à travers le réducteur et la roue : $v_{max} = k_t\,\omega_{m,max}$ avec $k_t = k_r r$. Convertir 3 000 tr/min en rad/s.

#### Solution
$$\omega_{m,max} = 3\,000 \times \frac{2\pi}{60} = 100\pi \approx 314\ \text{rad·s}^{-1}$$

$$v_{max} = k_t\,\omega_{m,max} = 3{,}75 \cdot 10^{-3} \times 314{,}16 \approx 1{,}18\ \text{m·s}^{-1}$$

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

Avec $V_{max} = 4$ km/h $= 1{,}111$ m/s, $D = 10$ m, $T = 10$ s :

$$\delta t = 10 - \frac{10}{1{,}111} = 10 - 9 = 1\ \text{s}$$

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
Sur la figure du document réponse (image non OCRisée ; méthode décrite) : on trace l'asymptote de la courbe « vitesse simulée » pendant la phase de rampe ; elle coupe l'axe des temps en $t = \tau_m$. Lecture :

$$\boxed{\tau_m \approx 0{,}1\ \text{s}}$$

cohérent avec la valeur $\tau_m = 0{,}1$ s utilisée ensuite (Q9–Q10).

> [!PIEGE]
> Ne pas confondre $\tau_m$ avec le temps de montée de la consigne ($\delta t$) : la constante de temps se lit sur la réponse, pas sur la consigne.

### Q7
> [!INDICATION]
> Passer en Laplace (conditions initiales nulles) sur (1), (2), (3) ; éliminer $I_m(p)$ et $C_m(p)$ pour exprimer $\Omega_m(p)$ en fonction de $U_m(p)$ et $C_r(p)$.

> [!INDICATION]
> Mettre chaque fonction de transfert sous forme canonique (gain / (1 + τp)) en faisant apparaître $\tau_m = JR_m/(2k_m^2)$.

#### Solution
(1) et (3) : $C_m = k_m(U_m - k_m\Omega_m)/R_m$ ; (2) : $2C_m - C_r = Jp\,\Omega_m$. D'où :

$$\left(Jp + \frac{2k_m^2}{R_m}\right)\Omega_m = \frac{2k_m}{R_m}U_m - C_r$$

$$\boxed{\Omega_m(p) = H_m(p)\,U_m(p) + H_r(p)\,C_r(p)}$$

$$\boxed{H_m(p) = \frac{1/k_m}{1 + \tau_m p} = \frac{5}{1 + 0{,}1\,p}\ \text{(rad·s}^{-1}\text{)·V}^{-1}}$$

$$\boxed{H_r(p) = -\frac{R_m/(2k_m^2)}{1 + \tau_m p} = -\frac{12{,}5}{1 + 0{,}1\,p}\ \text{(rad·s}^{-1}\text{)·(N·m)}^{-1}}$$

> [!METHODE]
> Un moteur à courant continu se comporte comme un passe-bas du premier ordre entre tension et vitesse (constante de temps électromécanique $\tau_m$), avec une entrée perturbatrice couple résistant (signe −).

### Q8
> [!INDICATION]
> Le codeur délivre 628 inc par tour : $K_c = 628/(2\pi)$. Compléter le schéma : $V_c \to K_a \to \oplus(-n_m) \to C(p) \to U_m \to H_m \to \Omega_m \to k_t \to V$, avec $C_r$ entrant par $H_r$ sur $\Omega_m$ et le retour $n_m = K_c\Omega_m$.

> [!INDICATION]
> Pour un asservissement « correct » (retour unitaire équivalent sur $v$) : $K_a = K_c/k_t$ car $n_m = K_c\omega_m = (K_c/k_t)v$.

#### Solution
$$\boxed{K_c = \frac{628}{2\pi} \approx 100\ \text{inc·rad}^{-1}}$$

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

> [!METHODE]
> Un asservissement se complète toujours dans le même ordre : chaîne directe (consigne → correcteur → actionneur → capteur de retour) puis perturbation ajoutée en amont du capteur.

### Q9
> [!INDICATION]
> Réécrire $C(p) = K_p(1 + \tau_i p)/(\tau_i p) = K_p + K_p/(\tau_i p)$ : reconnaître un terme proportionnel et un terme intégral.

> [!INDICATION]
> Justifier par deux propriétés : l'intégrateur annule l'erreur statique (rejet des perturbations constantes comme le frottement sec ou la pente), et $\tau_i = \tau_m$ compense le pôle du moteur.

#### Solution
$$C(p) = K_p\left(1 + \frac{1}{\tau_i p}\right)$$

C'est un **correcteur PI**. L'action intégrale garantit une **erreur statique nulle** (rejet des perturbations de type couple constant : frottement sec, pente) ; le choix $\tau_i = \tau_m$ **compense le pôle du moteur**, la FTBO devenant $K_p K_m K_c/(\tau_m p)$ (intégrateur pur) et la FTBF un premier ordre réglable directement.

> [!PIEGE]
> Ne pas confondre PI et PID : il n'y a pas de terme dérivé ici ; et l'intérêt du réglage $\tau_i = \tau_m$ est la compensation exacte du pôle moteur (pas une valeur « au hasard »).

### Q10
> [!INDICATION]
> Avec $\tau_i = \tau_m$, calculer $FTBO = C(p)\,K_mK_c/(1+\tau_m p)$ : que reste-t-il ? En déduire la FTBF (premier ordre) et sa constante de temps.

> [!INDICATION]
> Pour un premier ordre, $T_{r5\%} = 3\tau$. Exprimer $\tau$ en fonction de $K_p$, $\tau_m$, $K_mK_c$, puis résoudre $T_{r5\%} = 0{,}3$ s.

#### Solution
$$FTBO(p) = \frac{K_p K_m K_c}{\tau_m p}$$

$$FTBF(p) = \frac{1}{1 + \dfrac{\tau_m}{K_p K_m K_c}p}$$

Système du 1er ordre, $\tau_{BF} = \dfrac{\tau_m}{K_p K_m K_c}$, $T_{r5\%} = 3\tau_{BF} = 0{,}3$ s avec $\tau_m = 0{,}1$ s et $K_mK_c = 500$ :

$$3 \times \frac{0{,}1}{500\,K_p} = 0{,}3$$

$$\boxed{K_p = 2 \cdot 10^{-3}\ \text{V·inc}^{-1}}$$

> [!METHODE]
> Correcteur PI + pôle compensé = FTBO intégrateur pur → FTBF du 1er ordre : le réglage du temps de réponse se fait en une ligne ($T_{r5\%} = 3\tau_{BF}$).

### Q11
> [!INDICATION]
> Repérer sur la figure 6 la zone où la courbe « vitesse réelle » s'écarte de la consigne pendant la rampe (début de la mise en vitesse) : c'est la trace de la perturbation.

> [!INDICATION]
> Le frottement sec se modélise par un seuil (le robot ne bouge pas tant que le couple ne dépasse pas le seuil) ; conclure sur le rôle de l'action intégrale.

#### Solution
Zone à entourer : le **début de la rampe** ($t \approx 0{,}5$–$1$ s sur la figure 6, image non OCRisée), où $v(t) < v_c(t)$ tant que le frottement sec n'est pas vaincu. Non-linéarité retenue : **seuil**. Conclusion : une fois le seuil franchi, la vitesse réelle rejoint la consigne (erreur statique nulle grâce à l'intégrateur) : **l'asservissement est pertinent**, la perturbation est rejetée.

> [!PIEGE]
> Saturation et hystérésis ne correspondent pas au frottement sec : la saturation limite la tension/le couple, l'hystérésis crée un cycle ; ici c'est un simple seuil de démarrage.

**III.2 — Comportement en pente.** **Rappels de cours** : TEC : $dE_c/dt = P_{ext} + P_{int}$ ; roulement sans glissement → puissance des actions de contact nulle ; puissance d'un couple $C$ sur un arbre tournant à $\omega$ : $C\omega$. En pente d'angle $\alpha$, la puissance du poids est $-mgv\sin\alpha$.

### Q12
> [!INDICATION]
> Appliquer le TEC au robot chargé (masse $M + 6m$) ; négliger l'inertie des roues. Quelles sont $E_c$, $P_{int}$ (les deux moteurs) et $P_{ext}$ (poids seul) ?

> [!INDICATION]
> Identifier avec la forme demandée $M_{eq}\dot v = C_m/r_{eq} - F_{r,eq}$ : $r_{eq}$ vient du rapport entre les deux couples moteurs et la vitesse ($2C_m/k_t = C_m/r_{eq}$).

#### Solution
$E_c = \frac{1}{2}(M+6m)v^2$ ; $P_{int} = 2C_m\omega_m = 2C_m v/k_t$ ; $P_{ext} = -(M+6m)gv\sin\alpha$. Le TEC donne après division par $v$ :

$$\boxed{M_{eq}\dot v = \frac{C_m}{r_{eq}} - F_{r,eq}}$$

avec :

$$\boxed{M_{eq} = M + 6m = 120\ \text{kg}}$$

$$\boxed{r_{eq} = \frac{k_t}{2} = \frac{k_r r}{2} = 1{,}875 \cdot 10^{-3}\ \text{m} \approx 2 \cdot 10^{-3}\ \text{m}}$$

$$\boxed{F_{r,eq} = (M+6m)g\sin\alpha \approx 200\ \text{N}}$$

(soit $\sin\alpha = 1/6$, c'est-à-dire $\alpha \approx 10°$).

> [!METHODE]
> TEC avec moteur embarqué : le couple moteur est une puissance intérieure ($P_{int} = C\omega$), le poids une puissance extérieure ; diviser par $v$ pour faire apparaître l'équation du mouvement.

### Q13
> [!INDICATION]
> Inverser la relation de Q12 : $C_m = r_{eq}(M_{eq}\dot v + F_{r,eq})$. Découper le profil trapèze en trois phases et calculer $\dot v$ sur chacune.

> [!INDICATION]
> $V_{max} = 1{,}1$ m/s, $\delta t = 1$ s, $T = 10$ s → $\dot v = \pm V_{max}/\delta t = \pm 1{,}1$ m/s². Valeurs numériques avec $M_{eq} = 120$ kg, $r_{eq} = 2\cdot10^{-3}$ m, $F_{r,eq} = 200$ N.

#### Solution
$$C_{m,acc} = r_{eq}\left(M_{eq}\frac{V_{max}}{\delta t} + F_{r,eq}\right) = 2\cdot10^{-3}(132 + 200) \approx \boxed{0{,}66\ \text{N·m}}$$

$$C_{m,palier} = r_{eq}F_{r,eq} = \boxed{0{,}40\ \text{N·m}}$$

$$C_{m,dec} = r_{eq}\left(F_{r,eq} - M_{eq}\frac{V_{max}}{\delta t}\right) = 2\cdot10^{-3}(200 - 132) \approx \boxed{0{,}14\ \text{N·m}}$$

Allure en créneaux :

```text
Cm (N·m)
0,66 ┤███████
0,40 ┤       █████████████████████
0,14 ┤                            ███████
     └───────┬──────────────────────┬──────→ t (s)
             0   1                  9      10
```

> [!PIEGE]
> En décélération, le couple reste positif ici (le poids aide à freiner mais ne suffit pas : $F_{r,eq} = 200 > M_{eq}\dot v = 132$) ; ne pas conclure à un couple négatif.

### Q14
> [!INDICATION]
> Le couple maximal sous 100 V est obtenu à l'arrêt (démarrage) : $\omega_m = 0$, donc (1) donne $i_m = U/R_m$, puis (3) donne $C_m = k_m i_m$.

> [!INDICATION]
> Comparer au couple maximal nécessaire (Q13) et, pour être complet, vérifier la tension nécessaire en croisière ($u_m = R_m i_m + k_m\omega_m$ à $v = 1{,}1$ m/s).

#### Solution
$$C_{max} = k_m\frac{U}{R_m} = 0{,}2 \times 100 = \boxed{20\ \text{N·m}}$$

Besoin (Q13) : $0{,}66$ N·m $\ll 20$ N·m. En croisière à $1{,}1$ m/s : $\omega_m = v/k_t = 293$ rad/s, $i_m = C_m/k_m = 3{,}3$ A, $u_m = 3{,}3 + 0{,}2 \times 293 \approx 62$ V $< 100$ V. **La motorisation est adaptée** à la montée en pente.

> [!METHODE]
> Couple max d'un moteur à CC sous tension $U$ : $C_{max} = k_m U/R$ (rotor bloqué) ; c'est toujours très supérieur au couple utile en régime établi.

**III.3 — Pilotage du robot.** **Rappels de cours** : torseur cinématique, composition des vitesses $\vec V(A\in g/0) = \vec V(A\in 1/0) + \vec V(A\in g/1)$ ; roulement sans glissement au contact : $\vec V(A\in g/0) = \vec 0$ ; champ des vitesses d'un solide en rotation : $\vec V = \vec\omega \wedge \overrightarrow{OM}$.

### Q15
> [!INDICATION]
> Écrire $\vec V(A\in 1/0)$ avec le torseur de 1/0 ($V\vec y_1$ en O, rotation $\dot\theta\vec z$) et $\overrightarrow{OA} = -e\vec x_1$, puis ajouter $\vec V(A\in g/1) = \omega_g\vec x_1 \wedge (-r\vec z)$.

#### Solution
$$\vec V(A\in 1/0) = (V - e\dot\theta)\vec y_1$$

$$\vec V(A\in g/1) = r\omega_g\vec y_1$$

$$\boxed{\vec V(A\in g/0) = (V - e\dot\theta + r\omega_g)\vec y_1}$$

$$\boxed{\vec V(B\in d/0) = (V + e\dot\theta + r\omega_d)\vec y_1}$$

### Q16
> [!INDICATION]
> Le roulement sans glissement en A et B annule ces deux vitesses : écrire les deux équations scalaires, puis faire la demi-différence et la demi-somme.

#### Solution
$$V - e\dot\theta + r\omega_g = 0$$

$$V + e\dot\theta + r\omega_d = 0$$

$$\boxed{\dot\theta = C_1(\omega_g - \omega_d)}$$

$$\boxed{C_1 = \frac{r}{2e}}$$

$$\boxed{V = -C_2(\omega_g + \omega_d)}$$

$$\boxed{C_2 = \frac{r}{2}}$$

> [!METHODE]
> Robot à deux roues motrices indépendantes : translation = moyenne des vitesses de roues, rotation = différence ; c'est le modèle standard du « differential drive ».

### Q17
> [!INDICATION]
> Inverser les deux relations de Q16 : exprimer $\omega_g$ et $\omega_d$ en fonction de $V$ et $\dot\theta$, puis remplir les 4 cas du tableau.

#### Solution
$$\omega_g = \frac{e\dot\theta - V}{r}$$

$$\omega_d = -\frac{e\dot\theta + V}{r}$$

| Mouvement | $V$ | $\dot\theta$ | $\omega_g$ | $\omega_d$ |
|---|---|---|---|---|
| Avant | $V_c$ | $0$ | $-V_c/r$ | $-V_c/r$ |
| Arrière | $-V_c$ | $0$ | $+V_c/r$ | $+V_c/r$ |
| Gauche | $0$ | $+\omega_c$ | $+e\omega_c/r$ | $-e\omega_c/r$ |
| Droite | $0$ | $-\omega_c$ | $-e\omega_c/r$ | $+e\omega_c/r$ |

> [!PIEGE]
> Le signe − devant $V_c/r$ vient de la convention de Q16 ($V = -C_2(\omega_g+\omega_d)$) : une avance positive correspond à des vitesses de roues négatives. L'important est la cohérence avec Q16.

### Q18
> [!INDICATION]
> Réutiliser le tableau de Q17 : rotation sur place à gauche ($V=0$, $\dot\theta=\omega_c$) avec $\omega_1 = e\omega_c/r$ ; avance en ligne droite ($\dot\theta=0$, $V>0$) avec $\omega_2 = V/r$. Les arrêts : roues à 0.

> [!INDICATION]
> Les deux transitions manquantes : la rotation dure un temps $t_c = \theta_c/\omega_c$ (transition after($t_c$)), et l'arrêt final est commandé par le LIDAR (transition [d ≤ d_c]).

#### Solution
- Rotation à gauche : $\omega_g = +\omega_1$, $\omega_d = -\omega_1$ ;
- Arrêt temporaire 2 : $\omega_g = \omega_d = 0$ ;
- Avance : $\omega_g = \omega_d = -\omega_2$ ;
- Arrêt : $\omega_g = \omega_d = 0$ ;
- transitions : **after($t_c$)** avec $t_c = \theta_c/\omega_c$, et **[d $\le d_c$]**. (Diagramme du DR en image ; complétion déduite du texte.)

## Partie IV — Prise des pots

**IV.1 — Solution brevetée.** **Rappels de cours** : degré d'hyperstatisme (modèle spatial) : $h = \sum c_i - 6(n-1) + m_u$ ; contraintes usuelles : pivot et pivot glissant $c = 5$, sphérique/appui plan $c = 3$, linéaire annulaire/rectiligne $c = 2$, ponctuelle $c = 1$ ; loi de Coulomb : $|T| \le fN$ à la limite $|T| = fN$ ; PFS/RFS, théorème du moment.

### Q19
> [!INDICATION]
> On veut 1/6 de tour précis par pot, sans asservissement : penser « mécanisme d'indexage » (un tour moteur = une fraction de tour de sortie, positionnement mécanique).

#### Solution
Une **croix de Malte** (indexeur de Genève) : un tour continu du moteur produit exactement 1/6 de tour du magasin, avec un positionnement mécanique garanti.

### Q20
> [!INDICATION]
> Sur la figure 11 : quel moteur attaque la crémaillère (via le pignon) ? Quel moteur attaque l'arbre cannelé (qui fait tourner la biellette) ?

> [!INDICATION]
> Les 4 pivots glissants crémaillère/châssis imposent une translation : quelle conséquence sur l'orientation de la main, et donc sur le pot saisi ?

#### Solution
**M1** (pignon-crémaillère) = **rapprochement/écartement des bras** ; **M2** (arbre/noyau cannelé + biellette) = **élévation/abaissement**. Les pivots glissants imposent une translation des crémaillères (et des mains) par rapport au châssis : l'orientation des mains est constante, donc **les mains restent parallèles au sol**. Le pot est donc saisi et porté **horizontalement** (pas de basculement du pot pendant le levage).

> [!METHODE]
> Dans un schéma cinématique, repérer d'abord quel moteur attaque quel sous-ensemble (pignon-crémaillère = translation ; arbre cannelé/biellette = rotation transformée en translation verticale).

### Q21
> [!INDICATION]
> Compter : 2 solides (S0, S1), 4 pivots glissants (5 contraintes chacun), mobilité utile = 1 (translation selon l'axe). Appliquer $h = \sum c_i - 6(n-1) + m_u$.

> [!INDICATION]
> Conséquence d'un $h$ élevé : réglage précis indispensable, risque de coincement.

#### Solution
$$h = 4 \times 5 - 6 \times 1 + 1 = 15$$

$$\boxed{h = 15}$$

Solution très hyperstatique : **ajustement précis indispensable** (alignement des 4 axes), sinon risque de coincement et d'efforts parasites.

> [!PIEGE]
> Un pivot glissant compte 5 contraintes comme un pivot (il n'autorise qu'un mouvement : la translation selon son axe, la rotation étant aussi autorisée — ne pas compter 4).

### Q22
> [!INDICATION]
> Le modèle de la figure 13 (manivelle S1, biellette S2, coulisseau S3, châssis S0) a 4 liaisons de type pivot/pivot glissant et $n = 4$ : calculer $h$. Pour rendre isostatique sans changer le nombre de liaisons, remplacer une liaison par une autre de moins de contraintes (viser $\sum c_i = 6(n-1) - m_u = 17$).

> [!INDICATION]
> Une linéaire annulaire compte 2 contraintes : 5+5+5+2 = 17 convient. Préciser les mobilités de chaque liaison.

#### Solution
Modèle de la figure 13 : $n = 4$ solides, 4 liaisons pivot/pivot glissant ($c = 5$), $m_u = 1$ :

$$h = 20 - 18 + 1 = 3$$

Proposition : **remplacer un pivot par une liaison linéaire annulaire** ($c = 2$) :

$$h = (5+5+5+2) - 18 + 1 = 0$$

$$\boxed{h = 0\ \text{(isostatique)}}$$

Mobilités : 3 pivots ($m = 1$) + 1 linéaire annulaire ($m = 4$). Schéma dans $(O,\vec y,\vec z)$ :

```text
   z ↑        S3 (main / coulisseau, linéaire annulaire d'axe z avec S0)
     |         ●
     |         |\
     |         | \   biellette S2 (pivots en S1 et S3)
     |         |  \
     |         ●───● S1
     |        /   manivelle S1 : pivot avec S0 en O (axe x)
     O ●─────┘
     └──────────────→ y
```

> [!METHODE]
> Pour annuler un hyperstatisme $h$ sans changer le nombre de liaisons : remplacer des liaisons par des liaisons moins contraignantes, en diminuant $\sum c_i$ de exactement $h$ (ici 3, d'où le choix $c = 2$).

### Q23
> [!INDICATION]
> Isoler le pot : écrire la résultante nulle selon $\vec x$ et $\vec z$ (d'où $N_1 = N_2$ et $T_1 + T_2 = mg$), puis appliquer Coulomb aux deux contacts : $|T_i| \le f_p N_i$.

#### Solution
Équilibre du pot : $N_1 = N_2 = N$, $T_1 + T_2 = mg$. Non-glissement : $mg = T_1 + T_2 \le 2f_p N$, donc :

$$\boxed{N_1 = N_2 = \frac{mg}{2f_p} = \frac{100}{0{,}6} \approx 167\ \text{N}}$$

> [!METHODE]
> Pour saisir un objet par deux pinces : la somme des normales équilibre rien (elles s'opposent), ce sont les frottements qui tiennent le poids — d'où le rôle du coefficient $f_p$.

### Q24
> [!INDICATION]
> Démarche en trois isolements : pot (Q23) → {crémaillère + main} (équilibre horizontal : $F_i = N_i$) → pignon (moment selon son axe : $C = r_p(F_1 + F_2)$). À la limite d'adhérence, $N_1 + N_2 = mg/f_p$.

> [!INDICATION]
> $r_p = Zp/(2\pi)$ avec $p = 10$ mm et $Z = 20$ ; vérifier $r_0 = r_p/f_p = 106$ mm, puis $C = r_0 mg$ et comparer à 12 N·m.

#### Solution
$$C_{min} = r_p\,\frac{mg}{f_p} = r_0\,mg$$

$$\boxed{r_0 = \frac{r_p}{f_p}}$$

$$r_p = \frac{20 \times 0{,}010}{2\pi} = 31{,}8\ \text{mm}$$

$$\boxed{r_0 = \frac{31{,}8}{0{,}3} = 106\ \text{mm}}$$

$$C_{min} = 0{,}106 \times 100 = \boxed{10{,}6\ \text{N·m} < 12\ \text{N·m}}$$

**Le motoréducteur convient** (marge ≈ 13 %).

> [!PIEGE]
> Le pignon attaque les deux crémaillères (points $I_{c1}$, $I_{c2}$) : la force tangentielle totale est $F_1 + F_2 = N_1 + N_2 = mg/f_p$, pas $mg/(2f_p)$ — c'est ce qui donne $r_0 = r_p/f_p = 106$ mm.

**IV.2 — Basculement.** **Rappels de cours** : PFS (3 équations) ; TMD ; pour un solide en translation, le moment dynamique en un point P quelconque vaut $\overrightarrow{PG} \wedge m\vec a_G$ ; basculement quand la réaction normale d'un appui s'annule.

### Q25
> [!INDICATION]
> Le basculement vers l'avant (autour des roues avant) est d'autant plus facile que la charge est nombreuse et excentrée vers l'avant : penser au magasin plein et au pot tenu bras en avant/haut.

#### Solution
Situation la plus défavorable : **6 pots à bord (magasin plein) et bras en position haute avec le pot saisi le plus en avant** (P au-delà des roues avant, côté $+\vec y$) : basculement vers l'avant autour de l'axe des roues avant (D) quand $N_C$ s'annule.

### Q26
> [!INDICATION]
> Isoler le demi-robot + demi-pot (masse $M/2 + m/2$). Une seule équation : le moment de la statique en D selon $\vec x$ (les efforts en D ont un moment nul en D). Bras de levier : $b$ pour $N_C$, $(b-a)$ pour le poids du robot, $c$ pour le poids du pot.

#### Solution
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

$$\boxed{m_{max} = \frac{M(b-a)}{c} = \frac{60 \times 0{,}15}{0{,}40} = 22{,}5\ \text{kg}}$$

Un pot de 10 kg est bien en dessous de 22,5 kg : **pas de basculement**, l'exigence est respectée (marge ×2,25) — ce qui justifie le centrage de gravité arrière (batterie à l'arrière).

### Q28
> [!INDICATION]
> (5) et (6) sont des bilans de forces sur le demi-robot (PFD) selon $\vec y$ puis $\vec z$ ; (7) est un bilan de moments (TMD) au point D selon $\vec x$ (le moment dynamique vaut $-h(M/2)\gamma$ car $\vec a_G = \gamma\vec y$ et $\overrightarrow{DG}$ a une composante $h\vec z$).

#### Solution
- (5) : **PFD** sur le demi-robot, projection sur $\vec y$ ;
- (6) : **PFD**, projection sur $\vec z$ ;
- (7) : **TMD au point D**, projection sur $\vec x$.

### Q29
> [!INDICATION]
> Roue arrière folle = pas de couple moteur transmis → $T_C = 0$ ; conclure avec (5).

#### Solution
$$\boxed{T_D = \frac{M\gamma}{2}}$$

### Q30
> [!INDICATION]
> $T_D = M\gamma/2$ avec $\gamma = 1{,}1$ m/s². Pour $N_D$ : résoudre (6) et (7) (deux équations, $N_C$, $N_D$). Puis comparer $|T_D|$ à $fN_D$.

#### Solution
$$T_D = \frac{60 \times 1{,}1}{2} = \boxed{33\ \text{N}}$$

(6) : $N_C + N_D = 300$ ; (7) : $-0{,}45N_C + 45 = -0{,}30 \times 33 = -9{,}9$ → $N_C = 122$ N, donc :

$$\boxed{N_D \approx 178\ \text{N}}$$

Non-glissement : $|T_D| = 33 \le fN_D = 0{,}5 \times 178 = 89$ N → **la roue avant ne glisse pas**.

### Q31
> [!INDICATION]
> À la limite du glissement : $T_D = fN_D$. Avec $T_D = M\gamma/2$ et (6), exprimer $N_C$ en fonction de $\gamma$, injecter dans (7), résoudre en $\gamma$.

> [!INDICATION]
> La durée d'accélération vaut $\delta t = V_{max}/\gamma_{max}$.

#### Solution
$T_D = fN_D$ avec $T_D = M\gamma/2$ → $N_D = M\gamma/(2f)$, $N_C = Mg/2 - M\gamma/(2f)$. Dans (7), après division par $M/2$ :

$$-b\left(g - \frac{\gamma}{f}\right) + (b-a)g = -h\gamma$$

$$\gamma\left(h + \frac{b}{f}\right) = ag$$

$$\boxed{\gamma_{max} = \frac{agf}{b + hf} = \frac{0{,}30 \times 10 \times 0{,}5}{0{,}45 + 0{,}15} = 2{,}5\ \text{m·s}^{-2}}$$

$$\boxed{\delta t = \frac{V_{max}}{\gamma_{max}} = \frac{1{,}1}{2{,}5} = 0{,}44\ \text{s}}$$

> [!PIEGE]
> $\gamma_{max} = 2{,}5$ m/s² est supérieure à l'accélération retenue 1,1 m/s² : c'est cohérent avec l'absence de glissement trouvée en Q30 (on n'est pas à la limite).

## Partie V — Synthèse

Le diagramme d'état du document réponse (image) décrit le cycle complet : déplacement manuel initial, avance lente/rapide, rotations (90°, 180°), prise d'un pot (état composite), dépose des pots. **Rappel** : un état composite se décrit par ses sous-états et ses transitions (events capteurs : haut, bas, écartés, serré i > i₀ ; conditions sur la distance LIDAR d et le compteur N).

### Q32
> [!INDICATION]
> Reconstituer l'ordre logique des actions de prise d'un pot à partir de la description de IV.1 : on serre le pot, on le lève, on tourne le magasin, on ouvre, on redescend — et on boucle pour le pot suivant.

#### Solution
Cycle de l'état composite « prise d'un pot » : **rapprochement des bras → élévation des bras → rotation magasin de 60° → écartement des bras → abaissement des bras →** (boucle sur « rapprochement des bras » si $N < 6$).

### Q33
> [!INDICATION]
> Associer à chaque transition l'event qui la déclenche : serrage détecté par le courant (i > i₀), capteurs de position haut/bas/écartés, fin de rotation du magasin, et le compteur N (N = N+1 à chaque pot, sortie quand N = 6).

#### Solution
Les 6 transitions en pointillées : **[bras écartés]** (entrée) → rapprochement ; **[i > i₀]** → élévation ; **[haut]** → rotation magasin 60° ; fin de rotation → écartement ; **[écartés]** → abaissement ; **[bas]** + **N = N+1** → boucle si $N < 6$, sortie si $N = 6$.

### Q34
> [!INDICATION]
> Chaque info-bulle renvoie à la partie du sujet qui traite l'action de l'état : déplacements → pilotage (III.3) ; mouvements des bras → IV.1 ; rotation du magasin → Q19.

#### Solution
- déplacements (avance, rotations) → **Partie III.3 (Q15–Q18)** ;
- état « prise d'un pot » (bras) → **Partie IV.1 (Q20–Q24)** ;
- rotation magasin 60° → **Partie IV.1, Q19**.

## Bilan

**Méthodes à retenir** :

- **Modélisation temporelle** : compter temps fixes et distances, $T = 8T_p + (7L+3\ell)/V$ → $V \ge 0{,}89$ m/s (Q1) ; chaînes d'énergie/d'information (Q2).
- **Moteur à CC et asservissement** : $v = k_t\omega_m$ avec $k_t = k_r r$ ; $v_{max} = k_t\omega_{m,max} \approx 1{,}18$ m/s (Q3) ; trapèze $\delta t = T - D/V_{max}$ (Q4) ; $\tau_m\dot v + v = (k_t/k_m)u_m$, $\tau_m = JR_m/(2k_m^2)$, réponse à une rampe avec asymptote décalée de $\tau_m$ (Q5–Q6) ; $\Omega_m = H_mU_m + H_rC_r$, $H_m = (1/k_m)/(1+\tau_m p)$ (Q7) ; $K_c = 628/2\pi \approx 100$ inc/rad, $K_a = K_c/k_t$ (Q8) ; correcteur PI, $\tau_i = \tau_m$ → FTBF 1er ordre, $T_{r5\%} = 3\tau_m/(K_pK_mK_c)$, $K_p = 2\cdot10^{-3}$ V/inc (Q9–Q10) ; frottement sec = seuil, rejeté par l'intégrateur (Q11).
- **Énergétique et pente** : TEC → $M_{eq}\dot v = C_m/r_{eq} - F_{r,eq}$ ($M_{eq} = 120$ kg, $r_{eq} = k_t/2$, $F_{r,eq} = (M+6m)g\sin\alpha \approx 200$ N) ; $C_m$ en créneaux (Q12–Q13) ; $C_{max} = k_mU/R_m = 20$ N·m (Q14).
- **Cinématique du virage** : $\dot\theta = (r/2e)(\omega_g - \omega_d)$, $V = -(r/2)(\omega_g + \omega_d)$ ; consignes des 4 déplacements (Q15–Q17), transitions du diagramme d'état (Q18).
- **Prise des pots et liaisons** : croix de Malte (Q19) ; $h = \sum c_i - 6(n-1) + m_u$ : 15 (Q21), 3 → 0 par linéaire annulaire (Q22) ; serrage : $N = mg/(2f_p) \approx 167$ N, $C_{min} = r_0mg$, $r_0 = r_p/f_p = 106$ mm → 10,6 N·m < 12 N·m (Q23–Q24).
- **Statique, basculement, glissement** : moment en D → $N_C = g[(b-a)M - cm]/(2b)$, $m_{max} = M(b-a)/c = 22{,}5$ kg (Q26–Q27) ; PFD/TMD (Q28) ; $T_D = M\gamma/2 = 33$ N, $N_D \approx 178$ N, pas de glissement (Q29–Q30) ; $\gamma_{max} = agf/(b+hf) = 2{,}5$ m/s², $\delta t = 0{,}44$ s (Q31).
- **Diagramme d'état** : cycle prise d'un pot = rapprochement → élévation → rotation magasin 60° → écartement → abaissement, events [i>i₀], [haut], [écartés], [bas], compteur N (Q32–Q34).

**Pré-requis à revoir** : réducteurs et roulement sans glissement, équations du moteur à CC et fonctions de transfert du 1er ordre, correcteur PI et temps de réponse à 5 %, TEC, torseurs cinématiques et composition des vitesses, degré d'hyperstatisme (modèle spatial), loi de Coulomb, PFS/PFD/TMD, basculement (réaction nulle), diagrammes d'état.

**Questions classiques transposables** : Q1 (modélisation de tâche), Q4 (trapèze), Q5–Q6 (réponse à une rampe, constante de temps), Q10 (réglage d'un PI), Q12 (TEC en pente), Q16–Q17 (differential drive), Q21–Q22 (hyperstatisme), Q23–Q24 (serrage par frottement), Q26–Q27 (basculement), Q31 (limite de glissement).

**Limites** : les questions appuyées sur des figures non OCRisées (figures 5, 6, DR Q18, Q32–Q34) ont été traitées par la méthode, la réponse déductible du texte étant donnée ; les lectures graphiques (Q6, Q11) sont signalées comme telles — voir la revue pour le détail.

#### Compléments de cours — Mécanique et asservissement mobilisés dans ce sujet

**Chaîne de transmission.** Réducteur de rapport $k_r$ : $\omega_{roue} = k_r\omega_m$ ; roulement sans glissement roue/sol : $v = r\omega_{roue}$ ; d'où $v = k_t\omega_m$ avec $k_t = k_r r$. La puissance se conserve dans un réducteur parfait : $C_{roue}\omega_{roue} = C_m\omega_m$.

**Moteur à courant continu.** $u_m = R_m i_m + k_m\omega_m$, $C_m = k_m i_m$ (constante de couple = constante de f.c.é.m.). Modèle en vitesse : $\tau_m\dot\omega_m + \omega_m = u_m/k_m$ avec $\tau_m = JR_m/k_m^2$ (un seul moteur) ; ici deux moteurs couplés : $\tau_m = JR_m/(2k_m^2)$. Couple maximal sous tension $U$ : $C_{max} = k_mU/R_m$ (rotor bloqué).

**Asservissement.** Schéma-bloc, $FTBF = FTBO/(1+FTBO)$ ; correcteur PI $C(p) = K_p(1+\tau_i p)/(\tau_i p)$ : erreur statique nulle (intégrateur) ; avec $\tau_i = \tau_m$ (compensation du pôle), FTBO = $K/(\tau_m p)$ et FTBF du premier ordre de constante $\tau_m/K$, $T_{r5\%} = 3\tau$. Codeur : $K_c = N_{inc}/(2\pi)$ inc/rad.

**Théorèmes de la mécanique.** TEC : $dE_c/dt = P_{ext} + P_{int}$ (couple moteur embarqué = puissance intérieure). PFD : $m\vec a_G = \sum\vec F_{ext}$. TMD en P : $\sigma(P) = \sum \mathcal{M}_P(\vec F_{ext})$, avec pour un solide en translation $\sigma(P) = \overrightarrow{PG}\wedge m\vec a_G$. Roulement sans glissement : $\vec V(I\in solide/0) = \vec 0$. Basculement : la réaction normale de l'appui « arrière » s'annule. Glissement : $|T| \le fN$ (Coulomb).

**Degré d'hyperstatisme (spatial).** $h = \sum c_i - 6(n-1) + m_u$ ; pivot et pivot glissant : $c = 5$ ; linéaire annulaire : $c = 2$. Un mécanisme isostatique ($h = 0$) se règle sans contrainte parasite ; un $h > 0$ impose des ajustements précis (risque de coincement).

**Diagrammes d'état.** Un état composite se décrit par ses sous-états et les transitions qui les relient (event [capteur], garde [condition], actions / N = N+1) ; la sortie se fait sur condition du compteur (N = 6).
