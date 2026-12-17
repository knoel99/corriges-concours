# Mines-Ponts MP — Sciences industrielles 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2016 (durée 3 h, calculatrice autorisée). Le sujet porte sur le **micromanipulateur compact pour la chirurgie endoscopique MC²E** (laboratoire de robotique de l'université Paris Diderot), robot « troisième main » utilisé en cholécystectomie : quatre degrés de liberté — trois rotations dont les axes concourent au point d'incision O0, et une translation de la pince (4) le long de l'instrument.

Le sujet comporte **cinq parties et 22 questions** :

- **Partie 1 (Q1)** : justification de l'architecture à point de concours fixe des axes de rotation ;
- **Partie 2 (Q2–Q4)** : statique de la phase de maintien — démarche par isolements, théorème du moment statique, couple moteur $C_{m01}$ et tenue du moteur M1 ;
- **Partie 3 (Q5–Q7)** : asservissement en position d'un axe en rotation — schéma-blocs, gain de l'adaptateur $K_a$, sources de perturbation, résolution du codeur incrémental ;
- **Partie 4 (Q8–Q20)** : asservissement en effort de l'axe de translation — loi de mouvement de la transmission (courroie, pignons, galets), énergie cinétique et inertie équivalente $J$, théorème de l'énergie cinétique, compensation de pesanteur, boucle tachymétrique, correcteur PI, fonctions de transfert et réglage de $K_i$ ;
- **Partie 5 (Q21–Q22)** : essai sur mannequin avec respirateur artificiel (0,25 Hz) — lecture des courbes d'effort et de position, remise en cause d'une hypothèse.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas cinématiques, diagrammes SysML (exigences, définition de blocs), schémas-blocs du document réponse, abaques et courbes expérimentales sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie 1 — Présentation générale du système MC²E

### Q1
#### Solution
Les trois axes de rotation du MC²E concourent en un point fixe $O_0$, choisi **confondu avec le point d'incision** (le trocart). Les trois rotations ne font alors que **réorienter l'instrument autour du point d'entrée** dans l'abdomen du patient, sans jamais déplacer ce point :

- pas d'agrandissement de la plaie d'incision, pas d'effort de levier sur la paroi abdominale (le trocart travaille en pivot) ;
- les mouvements de l'extrémité de la pince sont obtenus par de petits débattements angulaires autour de $O_0$, ce qui limite l'encombrement au-dessus du patient et sécurise les tissus ;
- la liaison glissière restante, d'axe $\vec{z_3}$, ne sert qu'à régler la **profondeur d'insertion** de la pince le long de l'instrument.

C'est le principe dit de **centre de rotation déporté** (*remote center*) : le point de concours fixe est placé exactement au niveau du trocart, à la traversée de la paroi abdominale.

## Partie 2 — Validation des performances statiques des motorisations

### Q2
#### Solution
Démarche par isolements successifs, le théorème du moment statique (TMS) en $O_0$ projeté sur l'axe de chaque moteur éliminant la liaison pivot amont (qui ne transmet aucun moment suivant son propre axe) :

- isoler **{4}** et appliquer le **théorème de la résultante statique (TRS)** : les deux actions étant des glisseurs suivant $\vec{z_3} = \vec{z_4}$ de moment nul en $O_4$,

$$\boxed{F_{m34} = -R_{ext}}$$

- isoler **{3+4}** et appliquer le **TMS en $O_0$ suivant $\vec{z_3}$** : il donne $C_{m23}$ ;
- isoler **{2+3+4}** et appliquer le **TMS en $O_0$ suivant $\vec{z_2}$** : il donne $C_{m12}$ ;
- isoler **{1+2+3+4}** et appliquer le **TMS en $O_0$ suivant $\vec{z_1}$** : il donne $C_{m01}$.

À chaque étape, le couple moteur cherché est la seule inconnue ayant un moment suivant l'axe considéré (les poids et l'action extérieure $\mathcal{T}_{ext\to4}$ étant connus).

### Q3
#### Solution
En configuration simplifiée ($\theta_1 = 45^\circ$, $\theta_2 = \theta_3 = 0$), on isole $S = \{1+2+3+4\}$. Actions extérieures : le poids $-Mg\,\vec{z_0}$ appliqué en $G$ avec $\overrightarrow{O_0G} = l\,\vec{z_2}$, le couple moteur $C_{m01}\,\vec{z_1}$, et la liaison pivot (0)/(1) en $O_0$, de moment nul suivant $\vec{z_1}$ (l'action de l'organe sur la pince étant négligée). Le TMS en $O_0$ projeté sur $\vec{z_1}$ s'écrit :

$$C_{m01} + \vec{z_1}\cdot\left(\overrightarrow{O_0G}\wedge(-Mg\,\vec{z_0})\right) = 0$$

Les changements de base donnent :

$$\vec{z_1} = -\sin\alpha_1\,\vec{y_0} + \cos\alpha_1\,\vec{z_0}$$

$$\vec{z_2} = -\sin\alpha_2\,\vec{y_1} + \cos\alpha_2\,\vec{z_1}$$

$$\vec{y_1}\cdot\vec{x_0} = -\sin\theta_1$$

$$\vec{z_2}\cdot\vec{x_0} = \sin\alpha_2\sin\theta_1$$

$$(\vec{z_2}\wedge\vec{z_0})\cdot\vec{z_1} = \sin\alpha_1\sin\alpha_2\sin\theta_1$$

D'où :

$$\boxed{C_{m01} = M\,g\,l\,\sin\alpha_1\,\sin\alpha_2\,\sin\theta_1}$$

Application numérique ($l = 5$ cm, $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$, $\alpha_1 = 70^\circ$, $\alpha_2 = -70^\circ$, $\theta_1 = 45^\circ$) :

$$\sin 70^\circ \times (-\sin 70^\circ) \times \sin 45^\circ \approx -0{,}6245$$

$$\boxed{C_{m01} \approx -0{,}306\,M\ \mathrm{N\cdot m}\quad (M\ \text{en kg})}$$

Le couple est négatif : le moteur M1 doit s'opposer au moment de la pesanteur. La masse totale $M$ n'étant pas chiffrée dans le texte extrait (elle figure au diagramme de définition de blocs, annexe 2, image), l'application numérique reste en fonction de $M$ ; le coefficient vaut environ $0{,}31\ \mathrm{N\cdot m}$ par kilogramme.

### Q4
#### Solution
Raisonnement : la bonne tenue statique du moteur M1 exige que le couple de maintien calculé en Q3 couvre l'exigence 1.1.1 (couple de maintien minimal exigé, diagramme d'exigences annexe 1 figure 2) et reste inférieur au **couple maximal admissible** du moteur M1 et de son réducteur (donnée constructeur du diagramme partiel de définition de blocs, annexe 2 figure 2), avec la marge de sécurité usuelle :

$$C_{\text{exigence 1.1.1}} \le |C_{m01}|$$

$$|C_{m01}| \le C_{\max,M1}$$

Les valeurs de $C_{\max,M1}$ et de l'exigence 1.1.1 figurent sur des documents images non OCRisés : le critère est posé, la comparaison chiffrée n'est pas restituable (voir revue). Avec le résultat de Q3, la validation s'écrit $0{,}31\,M \le C_{\max,M1}$ (avec $M$ en kg et les couples en N·m).

## Partie 3 — Analyse partielle de la structure de régulation en position des axes en rotation

### Q5
#### Solution
Schéma-blocs de la chaîne fonctionnelle asservie en position de l'axe 1 :

```text
theta_1c --Ka--> U_1c --( - )--> eps --C(p)--> I_m --KT--> C_m --( - Cr )--> 1/(J_t p) --> omega_m --1/p--> theta_m --Kr--> theta_1
                          ^                                                                                          |
                          +----------------------------- U_m = Kc * theta_m <-------------------------------------+
```

L'asservissement est correctement défini lorsque consigne et mesure sont homogènes et que la boucle est unitaire en régime nominal : en régime permanent $\theta_1 = \theta_{1c}$, donc $\theta_m = \theta_1/K_r$ et $U_m = K_c\,\theta_m = (K_c/K_r)\,\theta_1$. Il faut donc $K_a\,\theta_{1c} = U_m$ lorsque $\theta_1 = \theta_{1c}$, soit :

$$\boxed{K_a = \frac{K_c}{K_r}}$$

### Q6
#### Solution
Deux sources de perturbations extérieures (couple $C_r$ appliqué sur l'arbre moteur) :

- le **couple de pesanteur** (actions de la pesanteur sur les solides mobiles, ramené sur l'arbre moteur) : **constant au cours du temps** en phase de maintien, la position angulaire étant fixe ;
- le **couple résultant de l'action de l'organe du patient sur la pince** ($\mathcal{T}_{ext\to4}$), transmis à travers la structure jusqu'à l'arbre moteur : **variable au cours du temps** pendant la dissection.

### Q7
#### Solution
Après traitement sur deux voies avec comptage des fronts montants et descendants, la résolution ramenée est de 2048 impulsions par tour, donc la précision de mesure sur l'angle moteur est :

$$\Delta\theta_m = \frac{2\pi}{2048}\ \mathrm{rad}$$

$$\Delta\theta_m \approx 3{,}07\times 10^{-3}\ \mathrm{rad}$$

$$\Delta\theta_m \approx 0{,}176^\circ$$

La précision sur la position de sortie $\theta_1$ s'en déduit par le rapport de réduction $K_r$ :

$$\Delta\theta_1 = K_r\,\Delta\theta_m$$

$$\Delta\theta_1 \approx 0{,}176^\circ \times K_r$$

Le rapport $K_r$ et la valeur de l'exigence 1.1.2 (précision de positionnement exigée, annexe 1 figure 2) figurent sur des documents images non OCRisés : le critère de validation est $\Delta\theta_1 \le$ exigence 1.1.2, la comparaison chiffrée n'est pas restituable (voir revue). La résolution de $0{,}176^\circ$ sur l'arbre moteur est en tout cas très fine, et la réduction $K_r < 1$ améliore encore la précision sur l'arbre de sortie.

## Partie 4 — Validation des performances de l'asservissement d'effort

**4.1 — Équation de mouvement.** La transmission d'effort sur la pince (4) est modélisée par un réducteur de rapport $r = \omega_i/\omega_m$, une courroie entre poulie motrice ($R_i$) et poulie réceptrice ($R_e$), deux pignons de même rayon primitif $R_e$, et six galets de rayon $R_g$ roulant sans glisser sur la pince aux points $I_1$ à $I_6$. On pose $k' = r\,R_iR_g/R_e$.

### Q8
#### Solution
Chaînage des vitesses (toutes relatives au bâti (0)) :

$$\omega_i = r\,\omega_m$$

$$R_i\,\omega_i = R_e\,\omega_e \quad\text{(courroie sans glissement)}$$

$$\omega_{pignon} = \omega_e \quad\text{(deux pignons de même rayon primitif)}$$

$$\omega_g = \omega_e \quad\text{(galets solidaires de l'arbre du second pignon)}$$

$$v = R_g\,\omega_g \quad\text{(roulement sans glissement galet/pince)}$$

D'où :

$$\boxed{v(t) = k'\,\omega_m(t)}$$

et, à conditions initiales nulles ($z(0) = \theta_m(0) = 0$), par intégration :

$$\boxed{z(t) = k'\,\theta_m(t)}$$

(au signe près selon le sens de rotation choisi pour $\omega_m$).

### Q9
#### Solution
L'ensemble en mouvement comprend : le rotor moteur, le réducteur, la poulie motrice, la poulie réceptrice, les deux pignons, les six galets et la pince (4) en translation. Avec $\omega_i = r\omega_m$, $\omega_e = \omega_g = (R_i/R_e)\,r\,\omega_m$ et $v = R_g\,\omega_e$ :

$$E_c = \frac{1}{2}I_m\omega_m^2 + \frac{1}{2}(I_r+I_i)\,\omega_i^2 + \frac{1}{2}(I_e+2I_p+6I_g)\,\omega_e^2 + \frac{1}{2}m_4\,v^2$$

En écrivant $E_c = \frac{1}{2}J\,\omega_m^2$, l'inertie équivalente ramenée sur l'arbre moteur vaut :

$$\boxed{J = I_m + r^2(I_r+I_i) + \left(r\frac{R_i}{R_e}\right)^2\left(I_e + 2I_p + 6I_g + m_4R_g^2\right)}$$

### Q10
#### Solution
Bilan des puissances sur l'ensemble en mouvement :

- puissance du **couple moteur** (action du stator sur le rotor, extérieure à l'ensemble) : $P_{mot} = C_m\,\omega_m$ ;
- puissance du **ressort** : $P_{res} = (-k\,z\,\vec{z_0})\cdot(v\,\vec{z_0}) = -k\,z\,v$ ;
- puissance de la **pesanteur** (seule la pince (4) se translate, les solides (1), (2), (3) étant fixes) : $P_{pes} = -m_4\,g\,v$ ;
- puissance des **efforts intérieurs** : nulle (liaisons parfaites ; contacts courroie-poulies, pignon-pignon et galets-pince sans glissement).

$$\boxed{P_{ext} = C_m\omega_m - k\,z\,v - m_4\,g\,v}$$

$$\boxed{P_{int} = 0}$$

### Q11
#### Solution
Théorème de l'énergie cinétique : $\frac{dE_c}{dt} = P_{ext} + P_{int}$, soit $J\omega_m\dot{\omega}_m = C_m\omega_m - kzv - m_4gv$. Avec $v = k'\omega_m$ et $z = k'\theta_m$, en divisant par $\omega_m \neq 0$ :

$$J\ddot{\theta}_m = C_m - k\,k'^2\,\theta_m - m_4\,g\,k'$$

Par identification avec $J\ddot{\theta}_m = C_m - C_e(t) - C_p(t)$ :

$$\boxed{C_e(t) = k\,k'^2\,\theta_m(t)}$$

$$K_{C\theta} = k\,k'^2$$

$$\boxed{C_p(t) = C_{p0}\ \text{(constante)}}$$

$$C_{p0} = m_4\,g\,k'$$

**4.2 — Modèle de connaissance de l'asservissement.** Après compensation de la pesanteur, l'équation du mouvement devient $J\ddot{\theta}_m = C_m - C_e$ avec $C_e(t) = K_{C\theta}\,\theta_m(t)$, et la régulation est représentée par un schéma-blocs à retour unitaire sur le couple mesuré $C_e$.

### Q12
#### Solution
La compensation de pesanteur est une **précommande (feedforward)** : le calculateur élabore en temps réel le couple $C_{comp}(p) = C_{p0}/p$ (échelon de pesanteur $C_{p0}$) et l'ajoute au couple moteur à l'entrée du bloc $1/(Jp^2)$ :

```text
        Ccomp(p) = Cp0/p
          |
          v
Cc --( - )--> Hcor --> C_m --(+)--> [1/(J p^2)] --> theta_m --KCtheta--> C_e
              ^                    ^                                   |
              |                    +---------- C_p = Cp0/p ----------+ (retranché)
              +---------------------------- C_e ----------------------+
```

L'équation devient $Jp^2\theta_m = C_m + C_{comp} - C_p - C_e$, et avec $C_{comp} = C_p$ :

$$\boxed{J\ddot{\theta}_m = C_m - C_e}$$

### Q13
#### Solution
La chaîne directe entre le couple moteur $C_m$ et le couple mesuré $C_e$ comporte trois blocs en cascade (avec le correcteur $H_{cor}(p) = 1$ en amont et le retour unitaire sur $C_e$) :

$$\boxed{H_1(p) = \frac{1}{Jp}}$$

$$\boxed{H_2(p) = \frac{1}{p}}$$

$$\boxed{H_3(p) = K_{C\theta}}$$

La fonction de transfert en boucle ouverte vaut $H_{BO}(p) = H_{cor}(p)\,H_1(p)\,H_2(p)\,H_3(p) = \dfrac{K_{C\theta}}{Jp^2}$.

### Q14
#### Solution
$$H_{BF}(p) = \frac{H_{BO}(p)}{1+H_{BO}(p)}$$

$$H_{BF}(p) = \frac{K_{C\theta}}{Jp^2 + K_{C\theta}}$$

soit, sous forme canonique du second ordre :

$$H_{BF}(p) = \frac{\omega_0^2}{p^2+\omega_0^2}$$

$$\omega_0^2 = \frac{K_{C\theta}}{J}$$

L'amortissement est nul ($\xi = 0$) : les pôles sont imaginaires purs $\pm j\omega_0$. **Comportement en réponse à un échelon** : oscillations entretenues $C_e(t) = C_{c0}(1-\cos\omega_0 t)$, sans jamais atteindre de régime permanent ; marge de phase nulle. **Conclusion** : ce comportement est inacceptable (instable en pratique), il faut amortir la boucle — d'où la boucle tachymétrique étudiée ensuite.

### Q15
#### Solution
La boucle tachymétrique retranche $B\,\Omega_m = B\,p\,\theta_m$ dans l'équation de mouvement, le couple de charge $C_e$ étant par ailleurs retranché :

$$Jp^2\theta_m = C_m - B\,p\,\theta_m - C_e$$

avec $C_e = K_{C\theta}\,\theta_m$, d'où $\theta_m\,(Jp^2 + Bp + K_{C\theta}) = C_m$, puis :

$$\boxed{G(p) = \frac{C_e(p)}{C_m(p)} = \frac{K_{C\theta}}{Jp^2 + Bp + K_{C\theta}}}$$

### Q16
#### Solution
Pour $H_{cor}(p) = 1$, la fonction de transfert en boucle ouverte vaut $H_{BO}(p) = G(p)$ :

$$H_{BO}(p) = \frac{K_{C\theta}}{Jp^2+Bp+K_{C\theta}}$$

$$H_{BO}(p) = \frac{1}{1 + \dfrac{B}{K_{C\theta}}p + \dfrac{J}{K_{C\theta}}p^2}$$

On veut $H_{BO}(p) = \dfrac{1}{(1+\tau p)^2} = \dfrac{1}{1+2\tau p+\tau^2 p^2}$. Par identification :

$$\tau^2 = \frac{J}{K_{C\theta}}$$

$$\frac{B}{K_{C\theta}} = 2\tau$$

D'où :

$$\boxed{B = 2\sqrt{J\,K_{C\theta}}}$$

$$\boxed{\tau = \sqrt{\frac{J}{K_{C\theta}}}}$$

### Q17
#### Solution
Le correcteur PI a pour fonction de transfert $H_{cor}(p) = K_i\left(1 + \dfrac{1}{T_i p}\right) = K_i\,\dfrac{T_i p + 1}{T_i p}$ : la FTBO $H_{BO} = H_{cor}\cdot G$ comporte un pôle à l'origine (classe 1). L'erreur statique en réponse à un échelon de consigne $C_c(p) = C_{c0}/p$ vaut :

$$\varepsilon_\infty = \lim_{p\to 0} p\,\frac{C_c(p)}{1+H_{BO}(p)}$$

$$\varepsilon_\infty = \frac{C_{c0}}{1+\lim_{p\to 0}H_{BO}(p)}$$

$$\varepsilon_\infty = 0$$

**Erreur statique nulle** : conforme au cahier des charges (exigences 1.2.1.x, précision statique en effort).

### Q18
#### Solution
Avec $H_{cor}(p) = K_i(1+1/(T_ip))$ et la plante $G(p) = 1/(1+\tau p)^2$ (réglage de Q16), le choix simple qui donne une fonction de transfert en boucle fermée du second ordre est de faire compenser le zéro du PI ($-1/T_i$) par un pôle de la plante :

$$\boxed{T_i = \tau}$$

$$\tau = \sqrt{\frac{J}{K_{C\theta}}}$$

On obtient alors $H_{BO}(p) = \dfrac{K_i}{\tau p(1+\tau p)}$ et $H_{BF}(p) = \dfrac{K_i/\tau}{p^2 + \frac{1}{\tau}p + \frac{K_i}{\tau}}$, du second ordre, de gain statique $K_{BF} = 1$, avec $\omega_{0,BF}^2 = K_i/\tau$ et $\dfrac{2\xi_{BF}}{\omega_{0,BF}} = \dfrac{1}{\tau}$.

### Q19
#### Solution
Méthode (document réponse : courbes de réponse fréquentielle en boucle ouverte pour $K_i = 1$, réponses en boucle fermée pour plusieurs $K_i$, abaques 1 et 2) : pour chaque valeur de $K_i$ proposée, relever sur les tracés les **marges de gain et de phase** (exigences 1.2.1.1–1.2.1.2), le **dépassement** (1.2.1.3), le **temps de réponse à 5 %** (1.2.1.4) et l'**erreur statique** (nulle, classe 1), puis choisir le $K_i$ le plus élevé satisfaisant simultanément toutes les exigences.

Relations analytiques utiles (avec $T_i = \tau$) : $\omega_{0,BF} = \sqrt{K_i/\tau}$, $\xi_{BF} = \dfrac{1}{2\sqrt{K_i\tau}}$, dépassement $D\% = 100\,e^{-\pi\xi_{BF}/\sqrt{1-\xi_{BF}^2}}$, $T_{r5\%} \approx \dfrac{3}{\xi_{BF}\omega_{0,BF}} = 6\tau$, et marge de phase $\varphi_m = 90^\circ - \arctan(\tau\omega_c)$ où $\tau\omega_c\sqrt{1+(\tau\omega_c)^2} = K_i$.

Les courbes et abaques du document réponse étant des images non OCRisées, la valeur numérique retenue pour $K_i$ ne peut être restituée ici (voir revue) ; le choix se fait graphiquement sur les tracés fournis.

### Q20
#### Solution
Le tableau du document réponse se remplit avec les valeurs lues sur les courbes de la Q19 (marges de stabilité, dépassement, $T_{r5\%}$, erreur statique en réponse à un échelon = 0) ; la conclusion porte sur la validation des critères de performance (exigences 1.2.1.1 à 1.2.1.4).

Allure de la réponse indicielle à un échelon $C_{c0}$ : départ de 0, montée du second ordre avec dépassement $D\%$, oscillations amorties autour de la valeur finale $C_{c0}$ (erreur statique nulle), temps de réponse à 5 % $T_{r5\%}$. Les valeurs caractéristiques à reporter sont $C_{c0}$, $D\%$, $T_{r5\%}$ et la pseudo-période éventuelle ; leurs valeurs numériques sont des lectures sur le document réponse (images non OCRisées, voir revue).

## Partie 5 — Étude des performances en régulation d'effort lors de l'opération

### Q21
#### Solution
Lors de l'essai, la consigne d'effort est $C_c \approx -0{,}5$ N et la vessie est gonflée/dégonflée par le respirateur artificiel à la fréquence $f_{resp} \approx 0{,}25$ Hz. Relevés sur les courbes enregistrées :

- la **valeur moyenne de l'effort mesuré** est $\approx -0{,}5$ N : la consigne est atteinte en moyenne ;
- l'**effort oscille à la fréquence du respirateur** : $f = 0{,}25$ Hz, soit une période $T = 4$ s, autour de la consigne (amplitude crête-crête à relever sur les courbes) ;
- la **position** $z(t)$ oscille également à $0{,}25$ Hz : à effort imposé, la pince avance et recule lorsque le volume de la vessie change (amplitude à relever sur les courbes).

Il n'y a pas de **position désirée** tracée parce que la boucle asservit l'**effort** : la consigne est un effort ($-0{,}5$ N), la position est une conséquence libre de l'interaction avec l'organe, elle n'est pas commandée.

L'exigence 1.2.1.5 (limitation de l'effort pendant l'opération) est respectée tant que l'effort reste proche de $-0{,}5$ N. Les amplitudes des oscillations sont des lectures sur les courbes du document réponse (images non OCRisées) : non restituables chiffrées ici (voir revue) ; la fréquence $0{,}25$ Hz et la moyenne $-0{,}5$ N, elles, sont données dans le texte.

### Q22
#### Solution
Les oscillations observées à la fréquence du respirateur (0,25 Hz) montrent que le système fonctionne en **régime périodique dynamique**, et non en régime quasi statique : c'est l'hypothèse **« une étude quasi statique est suffisante »** (posée en partie 2 et admise tout au long du sujet) qui est remise en cause dans cette étude. Secondairement, la modélisation de l'organe par un **ressort de raideur constante** $k$ est aussi simplificatrice : l'organe (vessie, vésicule) est déformable, sa raideur varie au cours du cycle respiratoire, ce qui contribue aux oscillations d'effort et de position.

## Bilan

- **Partie 1** : architecture à point de concours fixe placé au trocart (remote center) — les rotations réorientent l'instrument sans déplacer le point d'incision, la translation règle la profondeur.
- **Partie 2** : statique par isolements successifs {4}, {3+4}, {2+3+4}, {1+2+3+4} et TMS en $O_0$ projeté sur l'axe de chaque moteur ; $F_{m34} = -R_{ext}$ (TRS sur {4}) ; $C_{m01} = Mgl\sin\alpha_1\sin\alpha_2\sin\theta_1 \approx -0{,}306\,M$ N·m ; tenue du moteur : comparer à $C_{\max,M1}$ et à l'exigence 1.1.1 (données images).
- **Partie 3** : asservissement en position — $K_a = K_c/K_r$ ; perturbations : pesanteur (constante en maintien), action de l'organe (variable) ; codeur 2048 impulsions/tour → $\Delta\theta_m \approx 0{,}176^\circ$, $\Delta\theta_1 = K_r\Delta\theta_m$ à comparer à l'exigence 1.1.2.
- **Partie 4** : loi de mouvement $v = k'\omega_m$, $z = k'\theta_m$ avec $k' = rR_iR_g/R_e$ ; inertie équivalente $J = I_m + r^2(I_r+I_i) + (rR_i/R_e)^2(I_e+2I_p+6I_g+m_4R_g^2)$ ; TEC → $C_e = kk'^2\theta_m$ ($K_{C\theta} = kk'^2$), $C_p = m_4gk' = C_{p0}$ ; compensation par $C_{comp} = C_{p0}/p$ ; $H_{BO} = K_{C\theta}/(Jp^2)$ non amorti → boucle tachymétrique $G(p) = K_{C\theta}/(Jp^2+Bp+K_{C\theta})$ ; réglage $B = 2\sqrt{JK_{C\theta}}$, $\tau = \sqrt{J/K_{C\theta}}$ donnant $H_{BO} = 1/(1+\tau p)^2$ ; PI : erreur statique nulle, $T_i = \tau$, $H_{BF}$ du 2nd ordre ($\omega_{0,BF} = \sqrt{K_i/\tau}$, $\xi_{BF} = 1/(2\sqrt{K_i\tau})$), choix de $K_i$ sur les courbes du DR.
- **Partie 5** : essai à 0,25 Hz — effort moyen $-0{,}5$ N, oscillations à 4 s de période, pas de position de consigne (asservissement en effort) ; remise en cause de l'hypothèse quasi statique (et de la raideur constante de l'organe).
- **Limites** : questions appuyées sur des images non OCRisées (diagrammes SysML des annexes 1 et 2, schémas-blocs et courbes du document réponse, abaques, annexe 5) → méthodes et résultats déductibles du texte donnés, comparaisons chiffrées et lectures graphiques signalées dans la revue.
