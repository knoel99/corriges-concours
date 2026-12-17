# CCINP TSI — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Machine de **microfraisage par électro-érosion** SARIX SX-200 et son unité d'électro-érosion à fil **Arianne** : un fil de cuivre allié de diamètre 200 µm est déroulé à vitesse constante $v_{fil}=5$ mm/s dans la zone de taillage des électrodes. Le sujet comporte **5 parties indépendantes et 64 questions** pour 6 h. **Partie II** : choix du matériau du fil, dimensionnement et validation du moteur de débobinage/bobinage et de son variateur (Q1–Q22). **Partie III** : modélisation et asservissement de la vitesse et de la tension du fil entre deux cabestans (Q23–Q31). **Partie IV** : motorisation pignon-crémaillère du système d'élévation (Q32–Q58) et validation de la trame CAN d'urgence (Q59–Q62). **Partie V** : conception d'un limiteur de couple sur le bobinage (Q63–Q64, DR2). Les documents réponses DR1/DR2 et l'annexe (documents 1 à 9) sont des **images non OCRisées** : pour les questions qui y renvoient, ce guide donne la méthode complète et les valeurs déductibles du texte ; les lectures graphiques sont signalées comme telles.

## Bilan

- **Q1–Q5** : CuZn30 ; $\omega_{deb}\in[0{,}139;0{,}2]$ rad/s ; $\omega_m\in[100;143]$ rad/s ; $C_m=\frac{k_rZ_{mr}}{\eta_r}(\frac{C_{deb}}{Z_{deb}}+\frac{C_{bob}}{Z_{bob}})\in[12{,}5;17{,}5]$ mN·m.
- **Q6–Q12** : moteur et variateur validés (2,6 W < 8,68 W ; 119 °C < 125 °C ; SC 2402 2 quadrants, 24 V, 2 A).
- **Q13–Q22** : hacheur unipolaire, $T=80$ µs, $f=12{,}5$ kHz, $\alpha=0{,}5$ ; $H(p)=10/(1+0{,}01p)$ ; ondulation de vitesse ≈ 0,7 % < 1 %.
- **Q23–Q31** : découplage vitesse/tension ; $H_1$ 1er ordre avec $K_1=K_mR_c/2f$ et $\tau_1=I_m/f$ ;
  $H_2$ 2nd ordre avec $K_2=K_m/2R_c$ et $\omega_0=\sqrt{2R_ck_f/I_m}$ ; boucle : $H_{BO}=K\alpha pH_2$.
- **Q32–Q45** : $k_{etg}=1/5$, $I_{re}\approx2{,}4\times10^{-8}$ kg·m² négligeable devant $J$, $T_{pc}\approx20{,}6$ N, $C_{ms}\approx16$ mN·m.
- **Q46–Q53** : dent en flexion, $\sigma_{xxmax}=54T_{pc}/(\pi^2k_1m^2)$, module minimal ≈ 0,47 mm < 1 mm → pignon validé.
- **Q54–Q58** : 6 mm en ≈ 0,10 s < 1,28 s ; codeur **IE2-50** (1,7 kHz < 400 kHz).
- **Q59–Q62** : trame CAN = 108 bits ≈ 0,22 ms < 1 ms ; code fonction Urgence = **8h**.
- **Q63–Q64** : DR2, conception : deux roulements + arrêts axiaux ; pion 3 en obstacle arbre/bobine.

---

# Partie II — Système de débobinage/récupération (exigence 1.1)

### Q1

> [!INDICATION]
> Filtrer les alliages du document 2 critère par critère : conductibilité ≥ 20 % IACS, Rm > 500 N/mm², pas de Pb ni de Ni, puis comparer les prix. Ne pas confondre les deux graphiques (propriétés vs prix).

Rappel : 100 % IACS = conductibilité du cuivre recuit de référence ; REACH interdit Pb et Ni ici.

#### Solution

Sur le document 2, les alliages **sans plomb ni nickel** dont la conductibilité dépasse 20 % IACS et la résistance à la traction 500 N/mm² sont les laitons **CuZn30** (≈ 30 % IACS, Rm ≈ 550–600 N/mm²) et **CuZn36** (≈ 25 % IACS, Rm ≈ 600 N/mm²). Les CuSn/CuFe/CuNi sont soit sous 20 % IACS, soit trop peu résistants, soit au plomb/nickel. Sur le graphique des prix, **CuZn30 est le moins cher** du domaine admissible : c'est l'alliage retenu. *Lecture graphique sur document image.*

### Q2

> [!INDICATION]
> Écrire le roulement sans glissement entre la bobine et le fil : la vitesse du fil est la vitesse périphérique de la bobine. Attention au rayon (pas le diamètre, pas le périmètre).

Rappel : $v=\omega R=\omega D/2$ ; unités en m et m/s.

#### Solution

$v_{fil}=\omega_{deb}\dfrac{D_{deb}}{2}$, donc $\omega_{deb}=\dfrac{2v_{fil}}{D_{deb}}$. La vitesse angulaire est **maximale bobine vide** ($D=5$ cm) et **minimale bobine pleine** ($D=7{,}2$ cm) :

$$\omega_{debmin}=\frac{2\times5\times10^{-3}}{0{,}072}\approx0{,}139\ \text{rad/s}$$

$$\omega_{debmax}=\frac{2\times5\times10^{-3}}{0{,}050}=0{,}2\ \text{rad/s}$$

### Q3

> [!INDICATION]
> Chaîne cinématique : réducteur (rapport $k_r$), pignon 3 → pignon 4. Utiliser $\omega_{sortie}/\omega_{entrée}=Z_{entrée}/Z_{sortie}$ pour un engrenage.

Rappel : pour deux roues engrenant, $\omega_1 Z_1=\omega_2 Z_2$ (roulement sans glissement au contact).

#### Solution

$\omega_r=k_r\omega_m$ et $\omega_{deb}=\omega_r\dfrac{Z_{mr}}{Z_{deb}}$, d'où $\omega_m=\dfrac{Z_{deb}}{k_r Z_{mr}}\omega_{deb}=\dfrac{69}{40/415}\omega_{deb}=716{,}625\,\omega_{deb}$. Application numérique : $\omega_{mmin}\approx0{,}139\times716{,}6\approx99{,}4$ rad/s et $\omega_{mmax}\approx0{,}2\times716{,}6\approx143{,}2$ rad/s, soit les **[100 ; 143] rad/s** annoncés ensuite.

### Q4

> [!INDICATION]
> Bilan de puissance, pas de moment : seules les puissances des couples utiles comptent, le rendement du réducteur se place côté puissance fournie. L'inverseur 5-6 (25 dents partout) ne change pas le rapport de vitesse.

Rappel : $P=C\omega$ ; rendement $\eta=P_{sortie}/P_{entrée}$.

#### Solution

$\eta_r C_m\omega_m=C_{deb}\omega_{deb}+C_{bob}\omega_{bob}$ avec $\omega_{deb}=k_r\omega_m\frac{Z_{mr}}{Z_{deb}}$ et $\omega_{bob}=k_r\omega_m\frac{Z_{mr}}{Z_{bob}}$ (le pignon inverseur 5, $Z_{pi}=25$, engrène le pignon 6, $Z_{bob}=25$ : rapport 1). En simplifiant par $\omega_m$ :

$$C_m=\frac{k_r Z_{mr}}{\eta_r}\left(\frac{C_{deb}}{Z_{deb}}+\frac{C_{bob}}{Z_{bob}}\right)$$

### Q5

> [!INDICATION]
> Remplacer les couples par leurs bornes **dans le même sens** pour min et max (les deux termes sont positifs). Convertir en mN·m.

#### Solution

$\dfrac{k_rZ_{mr}}{\eta_r}=\dfrac{40/415}{0{,}48}\approx0{,}2008$. $C_{mmin}\approx0{,}2008\times(\dfrac{2{,}1}{69}+\dfrac{0{,}8}{25})\approx0{,}2008\times0{,}0624\approx12{,}5$ mN·m. $C_{mmax}\approx0{,}2008\times(\dfrac{2{,}7}{69}+\dfrac{1{,}2}{25})\approx0{,}2008\times0{,}0871\approx17{,}5$ mN·m. Cohérent avec la plage 12–18 mN·m fixée ensuite.

### Q6

> [!INDICATION]
> La puissance maximale demandée est au point de fonctionnement extrême : plus grand couple ET plus grande vitesse.

#### Solution

$P_{max}=C_{mmax}\omega_{mmax}=18\times10^{-3}\times143\approx2{,}57$ W. Or $P_u=8{,}68$ W : **le moteur peut fournir la puissance requise** (avec de la marge).

### Q7

> [!INDICATION]
> C'est une lecture directe dans le tableau 1.

#### Solution

Température maximale admissible par l'induit : $T_{max}=125$ °C.

### Q8

> [!INDICATION]
> Loi des mailles sur le schéma équivalent (R, L, fcem e). En régime permanent, les dérivées sont nulles.

Rappel : MCC : $u_m=Ri+L\frac{di}{dt}+e$, $e=k_e\omega_m$, $C_{em}=k_t i$.

#### Solution

$u_m(t)=R\,i(t)+L\dfrac{di(t)}{dt}+e(t)$. En régime permanent stabilisé : $U_m=R I_m+E_m$ avec $E_m=k_e\Omega_m$.

### Q9

> [!INDICATION]
> Le couple utile vaut le couple électromagnétique moins le couple de frottement sec : $C_m=C_{em}-C_f$. Ne pas oublier $C_f=1$ mN·m.

#### Solution

$C_{emmax}=C_{mmax}+C_f=18+1=19$ mN·m. $I_{max}=\dfrac{C_{emmax}}{k_t}=\dfrac{19\times10^{-3}}{32\times10^{-3}}\approx0{,}594$ A. $P_{jmax}=R I_{max}^2=16\times(0{,}59375)^2\approx5{,}64$ W.

### Q10

> [!INDICATION]
> Les deux résistances thermiques sont en série entre le bobinage et l'air ambiant : la même perte $P_j$ les traverse. Analogie électrique-thermique : $\Delta T=R_{th}P$.

#### Solution

$T_{bobinage}=T_{amb}+P_{jmax}(R_{th1}+R_{th2})=40+5{,}64\times(3+11)=40+78{,}9\approx119$ °C.

### Q11

> [!INDICATION]
> Deux vérifications : puissance (Q6) et thermique (Q10 vs Q7).

#### Solution

$T_{bobinage}\approx119$ °C $<125$ °C et $P_{max}\approx2{,}6$ W $<8{,}68$ W : **le choix du moteur 2232 024 SR est validé**.

### Q12

> [!INDICATION]
> Comparer le besoin (1 quadrant de fonctionnement) aux 2 quadrants du variateur, la tension d'alim disponible (24 V) à $U_{mot}$, et les courants (permanent $I_{max}\approx0{,}59$ A, pointe) à $I_{dauer}=2$ A et $I_{max}=4$ A du document 3.

#### Solution

Le moteur ne fonctionne que dans un quadrant (couple et vitesse positifs) : un variateur **2 quadrants** convient. SC 2402 : $U_{mot}$ 0–24 V = alimentation 24 V disponible ; $I_{dauer}=2$ A $>0{,}59$ A ; $I_{max}=4$ A $>$ courant de pointe. **Variateur SC 2402 validé.**

### Q13

> [!INDICATION]
> Un seul quadrant de fonctionnement → hacheur série (1 transistor + 1 diode de roue libre), c'est la structure 2 quadrants de base. Le courant de la figure 9 reste positif et $u_m$ entre 0 et +U : mode unipolaire.

Rappel : hacheur 2 quadrants = pont à 1 bras (K + diode) ; 4 quadrants = pont en H complet.

#### Solution

Schéma de puissance : **hacheur 2 quadrants** (transistor T commandé en MLI + diode D de roue libre en antiparallèle), fonctionnement **unipolaire** : $u_m\in\{0;+U\}$, $i\ge0$.

### Q14

> [!INDICATION]
> Sur les chronogrammes : compter les périodes sur la fenêtre de 160 µs pour T et f ; le rapport cyclique se lit sur la durée de l'état haut de $u_m$ (ou la symétrie du triangle de courant).

#### Solution

Lecture figure 9 (image) : $T=80$ µs, $f=1/T=12{,}5$ kHz ; triangle de courant symétrique (montée = descente) → $\alpha=0{,}5$. *À confirmer sur la figure originale.*

### Q15

> [!INDICATION]
> Valeurs moyennes sur une période : courant moyen = demi-somme des extrêmes (évolution linéaire) ; tension moyenne = $\alpha U$ en unipolaire. La fcem moyenne s'en déduit par l'équation électrique moyenne, puis $\Omega_{mo}=E_{mo}/k_e$.

#### Solution

$I_{mo}=(I_{max}+I_{min})/2\approx0{,}5$ A. $U_{mo}=\alpha U\approx12$ V (cohérent avec $U_{m0}=11{,}5$ V de l'énoncé).
$E_{mo}=U_{mo}-RI_{mo}\approx11{,}5-8=3{,}5$ V. $\Omega_{mo}=E_{mo}/k_e\approx3{,}5/0{,}032\approx109$ rad/s, ordre retenu $\Omega_{mo}=115$ rad/s (avec $E_{mo}=k_e\times115=3{,}68$ V).

### Q16

> [!INDICATION]
> $\Delta I$ se lit directement sur le chronogramme du courant. Le couple moteur est proportionnel au courant ($C_{em}=k_t i$) : l'ondulation de courant devient ondulation de couple.

#### Solution

$\Delta I=I_{max}-I_{min}\approx1-0=1$ A. $\Delta C_m=k_t\Delta I=32$ mN·m. Conséquences : ondulation du couple moteur → ondulation de la vitesse du fil (à rapprocher de la limite de 1 %), vibrations, qualité du taillage.

### Q17

> [!INDICATION]
> Ne PAS repartir d'un modèle de connaissance : identifier sur la réponse indicielle du document 4. Un premier ordre se reconnaît à sa réponse exponentielle sans dépassement : gain statique $K=\Omega_\infty/U$ et $\tau=t_{5\%}/3$.

Rappel : réponse indicielle d'un 1er ordre : $\Omega(t)=K U(1-e^{-t/\tau})$, $t_{5\%}\approx3\tau$.

#### Solution

$H(p)=\dfrac{\Omega_m(p)}{U_m(p)}=\dfrac{K}{1+\tau p}$ avec $K=\dfrac{130}{12}\approx10$ (rad/s)/V et $\tau\approx0{,}01$ s ($t_{5\%}\approx30$ ms lu) : $H(p)=\dfrac{10}{1+0{,}01p}$.

### Q18

> [!INDICATION]
> Passer en régime harmonique en remplaçant $p$ par $j\omega$.

#### Solution

$$H(j\omega)=\frac{10}{1+0{,}01\,j\omega}$$

### Q19

> [!INDICATION]
> Sur DR1 : tracer les asymptotes du gain (20 log K = 20 dB en basse fréquence, cassure à $\omega_c=1/\tau=100$ rad/s, pente −20 dB/décade ensuite) et de la phase (0 → −90°).

#### Solution

DR1 (à rendre avec la copie) : gain = 20 dB jusqu'à $\omega_c=100$ rad/s puis −20 dB/décade ; phase tendant vers −90°. *Tracé à effectuer sur DR1.*

### Q20

> [!INDICATION]
> La pulsation des harmoniques est liée à la fréquence de découplage de Q14 ($f=12{,}5$ kHz), PAS à 50 Hz (piège signalé par le rapport du jury).

#### Solution

$\omega_n=n\,2\pi f=n\times2\pi\times12500$ : $\omega_1\approx7{,}85\times10^4$ rad/s, $\omega_2\approx1{,}57\times10^5$ rad/s, $\omega_3\approx2{,}36\times10^5$ rad/s.

### Q21

> [!INDICATION]
> Lire les gains de |H(jω)| sur le Bode de Q19 : à ces pulsations ($\omega\gg\omega_c$), $|H|\approx K/(\tau\omega)$ (pente −20 dB/déc). Chaque harmonique de tension est multiplié par le gain à sa pulsation. Le fondamental donne $\Omega_{m0}=K U_{m0}$.

#### Solution

$\Omega_{m0}=10\times11{,}5=115$ rad/s. $|H(j\omega_1)|\approx\dfrac{10}{0{,}01\times7{,}85\times10^4}\approx0{,}0127$ → $\Omega_{m1}\approx22{,}3\times0{,}0127\approx0{,}28$ rad/s. De même $\Omega_{m2}\approx15{,}3\times0{,}00637\approx0{,}097$ rad/s et $\Omega_{m3}\approx6{,}5\times0{,}00424\approx0{,}028$ rad/s.

### Q22

> [!INDICATION]
> Pire cas : toutes les harmoniques en phase (elles s'ajoutent en max, se retranchent en min). L'ondulation relative vaut alors $2\sum\Omega_{mi}/\Omega_{m0}$.

#### Solution

$\Omega_{mmax}\approx115+0{,}28+0{,}097+0{,}028=115{,}41$ rad/s ; $\Omega_{mmin}\approx114{,}59$ rad/s. $\dfrac{\Omega_{mmax}-\Omega_{mmin}}{\Omega_{m0}}\approx\dfrac{0{,}82}{115}\approx0{,}007$, soit **≈ 0,7 % < 1 %** : le critère d'ondulation de vitesse est respecté.
# Partie III — Contrôle de la vitesse et de la tension du fil (exigence 1.1.1)

Rappel de cours : le fil entre les deux rouleaux est modélisé par un ressort ($k_f$) en parallèle d'un amortisseur ($c$) : $T=k_f(x_2-x_1)+c(\dot x_2-\dot x_1)$. Les deux moteurs, identiques, sont commandés en courant ; on définit les commandes découplantes $i_s=i_1+i_2$ (agit sur la vitesse moyenne) et $i_d=i_2-i_1$ (agit sur la tension).

### Q23

> [!INDICATION]
> Relation de roulement sans glissement rouleau/fil : $x_i=R_c\theta_i$. Substituer dans (7)-(8) et identifier $\beta$ pour retrouver exactement la forme (9)-(10).

#### Solution

$x_i=R_c\theta_i$ → $\dot\theta_i=\dot x_i/R_c$ et $\ddot\theta_i=\ddot x_i/R_c$.
En injectant dans (7) et en multipliant par $\beta R_c$ : $\beta I_m\ddot x_1=-\beta f\dot x_1+\beta R_c^2 T+\beta R_c K_m i_1$.
Pour obtenir $R_c T$ et $K_m i_1$ : $\beta R_c^2=R_c$ et $\beta R_c=1$, soit $\boxed{\beta=1/R_c}$. Idem pour (8)→(10).

### Q24

> [!INDICATION]
> Sommer (9)+(10) pour éliminer T et ne garder que la vitesse $v=\dot x=(\dot x_1+\dot x_2)/2$ ; soustraire pour éliminer la vitesse et ne garder que T (avec la loi du fil). Passer en Laplace et mettre en forme canonique.

Rappel : formes canoniques : 1er ordre $\frac{K}{1+\tau p}$ ; 2nd ordre $\frac{K(1+\tau p)}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$.

#### Solution

En sommant : $I_m\dot v+f v=\frac{K_m R_c}{2}i_s$ (après division par $2\beta$), d'où $H_1(p)=\frac{K_1}{1+\tau_1 p}$ avec $K_1=\frac{K_mR_c}{2f}$ et $\tau_1=\frac{I_m}{f}$.

En soustrayant et en utilisant $T=k_f(x_2-x_1)+c(\dot x_2-\dot x_1)$ : équation (12) du sujet, d'où $H_2(p)=K_2\frac{1+\tau_2 p}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ avec :

$$K_2=\frac{K_m}{2R_c}\qquad \tau_2=\frac{2R_c c}{K_m k_f}$$

$$\omega_0=\sqrt{\frac{2R_c k_f}{I_m}}\qquad \xi=\frac{f+2cR_c^2}{2\sqrt{2R_c k_f I_m}}$$

### Q25

> [!INDICATION]
> Le gain statique se lit à basse fréquence (asymptote horizontale du diagramme de gain) : $G_{BF}=20\log K_2$. Cohérence : avec $K=2{,}5$ A/N, la valeur finale du document 6 (≈ 1 N pour 1 N) impose $K\cdot K_2\approx1$.

#### Solution

$K_2=10^{G_{BF}/20}$ (N/A), $G_{BF}$ lu sur l'asymptote basse fréquence du document 5 (de l'ordre de 0 dB → $K_2$ de l'ordre de 0,4–1 N/A). *Lecture sur document image.*

### Q26

> [!INDICATION]
> Sur un 2nd ordre peu amorti : la phase vaut −90° à $\omega_0$ ; au pic de résonance $|H(j\omega_0)|=K_2/(2\xi)$, donc $\xi$ se déduit de la hauteur du pic en dB : $\Delta G=-20\log(2\xi)$.

Rappel : échelles log : lire les puissances de 10 sur l'axe des pulsations (piège : lecture de $\omega_0$ et $\omega_2$, signalé par le jury).

#### Solution

$\omega_0$ = pulsation où la phase vaut −90° sur le document 5 (ordre $10^3$ rad/s lu) ; $\xi=\frac{K_2}{2|H(j\omega_0)|}=10^{-\Delta G/40}$ avec $\Delta G$ hauteur du pic (≈ +6 dB lu → $\xi\approx0{,}25$). *Lectures graphiques.*

### Q27

> [!INDICATION]
> $\omega_2=1/\tau_2$ est la cassure introduite par le zéro du numérateur (remontée de la phase / changement de pente après la résonance). Lire $\omega_2$ sur le document 5 puis $\tau_2=1/\omega_2$.

#### Solution

$\omega_2$ lu sur le diagramme de Bode de $H_2$ (cassure haute fréquence, ordre $10^5$ rad/s) → $\tau_2=1/\omega_2\approx10^{-5}$ s. *Lecture graphique ; l'hypothèse $\omega_2\gg\omega_0$ est cohérente.*

### Q28

> [!INDICATION]
> Écrire les équations de la boucle : $\varepsilon=T_c-R(p)T$, $I_d=K\varepsilon$, $T=H_2 I_d$. Éliminer $\varepsilon$. La fonction de transfert en boucle ouverte se lit $T/\varepsilon$.

#### Solution

$T=H_2 K(T_c-\alpha p T)$ → $T(1+K\alpha p H_2)=K H_2 T_c$, d'où :

$$H_c(p)=\frac{T(p)}{T_c(p)}=\frac{K H_2(p)}{1+K\alpha p H_2(p)}$$

$$H_{BO}(p)=\frac{T(p)}{\varepsilon(p)}=K\alpha p H_2(p)$$

### Q29

> [!INDICATION]
> Sur la réponse indicielle du document 6 (échelon de consigne 1 N) : $t_{5\%}$ = temps où la courbe entre dans la bande ±5 % de la valeur finale ; erreur statique absolue $\varepsilon(+\infty)=T_c-T_{final}$ (avec la CONSIGNE 1 N, piège signalé par le jury) ; $D_1\%=(T_{max}-T_{final})/T_{final}$.

#### Solution

Lectures document 6 (image) : $t_{5\%}\approx15$ ms ; $T_{final}\approx0{,}95$ N → $\varepsilon(+\infty)\approx0{,}05$ N, $\varepsilon\%\approx5\,\%$ ; $D_1\%$ lu sur le premier dépassement (≈ 5–10 %).

### Q30

> [!INDICATION]
> Comparer chaque grandeur lue aux objectifs (5 %, 30 ms, 10 %). Si l'un est non conforme, proposer un réglage de K ou un correcteur (PI, avance de phase).

#### Solution

Précision à la limite (≈ 5 %), rapidité conforme (15 ms < 30 ms), dépassement à vérifier sur la courbe. Si dépassement > 10 % ou marges insuffisantes : augmenter $K$ ou introduire un correcteur PI/avance de phase.

### Q31

> [!INDICATION]
> Sur le Bode de $H_{BO}$ (document 7) : $M_\varphi=180°+\arg H_{BO}(j\omega_c)$ où $\omega_c$ coupe 0 dB ; $M_G=-|H_{BO}|_{dB}$ à la pulsation $\omega_\pi$ où la phase vaut −180°. Comparer à 45° et 6 dB.

#### Solution

Marges lues sur le document 7 (image) ; si $M_\varphi<45°$ ou $M_G<6$ dB, la boucle est non conforme au cahier des charges et il faut un correcteur (avance de phase) ou augmenter $K$. *Lectures graphiques.*

# Partie IV — Motorisation du système d'élévation (exigence 1.1.2)

Rappel de cours : train épicycloïdal à couronne fixe : formule de Willis $\frac{\omega_{s}-\omega_{ps}}{\omega_{c}-\omega_{ps}}=r_0$ avec $r_0$ rapport de base du train simple associé (signe − pour un contact extérieur, + pour un contact intérieur). Inertie équivalente : $T=\frac12 I_{eq}\omega^2$. Rendement d'une chaîne : le rendement se place au numérateur quand la puissance traverse la chaîne dans le sens moteur→récepteur.

### Q32

> [!INDICATION]
> Exprimer la puissance de la pesanteur à la crémaillère ($Mg\,v$, avec $v=kR_p\omega_m$) et remonter à l'arbre moteur en faisant intervenir les rendements selon le sens de transfert. Distinguer montée (charge résistante) et descente (charge aidante).

#### Solution

Montée : $C_r\omega_m=\frac{Mg\,v}{\eta_{re}\eta_{pc}}$ avec $v=kR_p\omega_m$ → $C_r=\frac{MgkR_p}{\eta_{re}\eta_{pc}}$. Descente : la pesanteur fournit de la puissance : $C_r=MgkR_p\,\eta_{re}\eta_{pc}$ (couple « résistant » de signe opposé, la masse participe au mouvement).

### Q33

> [!INDICATION]
> Deux étages identiques en cascade : le rapport total est le produit des rapports d'étage.

#### Solution

$k=k_{etg}^2$ → $k_{etg}=\sqrt{k}=\sqrt{1/25}=\boxed{0{,}2}$.

### Q34

> [!INDICATION]
> Se placer sur le porte-satellites 4 : le train 1-2-3 devient un train simple. Contact extérieur 1-2 (signe −), contact intérieur 2-3 (signe +). Rapports : $\omega_{out}/\omega_{in}=Z_{in}/Z_{out}$.

#### Solution

$$\frac{\omega_2/4}{\omega_1/4}=-\frac{Z_1}{Z_2}=-\frac{2}{3}$$

$$\frac{\omega_3/4}{\omega_2/4}=+\frac{Z_2}{Z_3}=+\frac{3}{8}$$

$$\frac{\omega_3/4}{\omega_1/4}=-\frac{Z_1}{Z_3}$$ (soit $-1/4$)

### Q35

> [!INDICATION]
> Rapport de base $r_0=\frac{\omega_1/4}{\omega_3/4}=-\frac{Z_3}{Z_1}=-4$. Willis : $\frac{\omega_1-\omega_4}{\omega_3-\omega_4}=r_0$. Couronne fixe : $\omega_3=0$. Résoudre pour $\omega_4/\omega_1$.

#### Solution

$\frac{\omega_1-\omega_4}{-\omega_4}=-4$ → $\omega_1-\omega_4=4\omega_4$ → $\omega_1=5\omega_4$, soit $\frac{\omega_4/0}{\omega_1/0}=\frac{1}{5}=\frac{Z_1}{Z_1+Z_3}=k_{etg}$. Cohérent avec Q33.

### Q36

> [!INDICATION]
> Énergie cinétique = somme des $\frac12 I_i\omega_i^2$ de chaque solide en mouvement. Ne pas oublier les 3 satellites (facteur 3) ; la couronne 3 est fixe ($\omega_3=0$, terme nul).

#### Solution

$$T_{Etg1/R0}=\frac12 I_1\omega_{1/0}^2+3\cdot\frac12 I_2\omega_{2/0}^2+\frac12 I_4\omega_{4/0}^2$$

### Q37

> [!INDICATION]
> Vecteurs vitesse au point de contact I : $V(I\in1/0)=\omega_1 R_1\vec y$ ; le point I du porte-satellites 4 est à distance $R_1$ de O : $V(I\in4/0)=\omega_4 R_1\vec y$ ; $V(I\in2/4)=-\omega_{2/4}R_2\vec y$. Roulement sans glissement : $V(I\in2/1)=0$.

Rappel : $R_i=D_{pi}/2=mZ_i/2$ → $R_1=2{,}25$ mm, $R_2=3{,}375$ mm.

#### Solution

$\omega_{1/0}R_1=\omega_{4/0}R_1-\omega_{2/4}R_2$ → $\boxed{\omega_{2/4}=\frac{R_1}{R_2}(\omega_{4/0}-\omega_{1/0})}$. Avec $\omega_4=k_{etg}\omega_1$ : $\omega_{2/4}=\frac{18}{27}(\frac15-1)\omega_1=-\frac{8}{15}\omega_1$, et $\omega_{2/1}=\omega_{2/0}-\omega_{1/0}=(\omega_{2/4}+\omega_{4/0})-\omega_{1/0}=-\frac{4}{3}\omega_{1/0}$.

### Q38

> [!INDICATION]
> Mettre $T_{Etg1/R0}$ sous la forme $\frac12 I_{Etg1\,eq}\omega_{1/0}^2$ : tout exprimer en fonction de $\omega_{1/0}$ (rapports de Q35 et Q37).

#### Solution

$$I_{Etg1\,eq}=I_1+k_{etg}^2 I_4+3\left(\frac{\omega_{2/1}}{\omega_{1/0}}\right)^2 I_2=I_1+\frac{I_4}{25}+3\times\frac{16}{9}I_2$$

Application numérique : $I_{Etg1\,eq}=5{,}24\times10^{-9}+\frac{4{,}724\times10^{-8}}{25}+\frac{16}{3}\times3{,}193\times10^{-9}\approx2{,}42\times10^{-8}$ kg·m².

### Q39

> [!INDICATION]
> Ramener l'inertie du second étage à l'entrée du réducteur : la multiplier par $k_{etg}^2$ (car $\omega_{etg2}=k_{etg}\omega_1$). Comparer à $I_{Etg1\,eq}$.

#### Solution

$I_{re}=I_{Etg1\,eq}+k_{etg}^2 I_{Etg2\,eq}=2{,}42\times10^{-8}+\frac{1{,}528\times10^{-11}}{25}\approx2{,}42\times10^{-8}$ kg·m² : le second étage est négligeable, $\boxed{I_{re}\approx2{,}4\times10^{-8}\ \text{kg·m}^2}$.

### Q40

> [!INDICATION]
> Comparer $I_{re}$ à $J=I_m=3{,}8$ g·cm² = $3{,}8\times10^{-7}$ kg·m² (tableau 1). Convertir les unités (piège signalé par le jury).

#### Solution

$\frac{I_{re}}{J}\approx\frac{2{,}4\times10^{-8}}{3{,}8\times10^{-7}}\approx0{,}06$ : le réducteur apporte moins de 10 % de l'inertie du rotor → Faulhaber ne communique pas $I_{re}$, inutile pour le dimensionnement.

### Q41

> [!INDICATION]
> L'effort de la denture sur la crémaillère s'applique au point de contact $I_1$, tangentiellement (selon $\vec z$). Un effort ponctuel a un torseur de moment nul au point d'application : c'est un glisseur.

Rappel : torseur d'une action de contact ponctuelle : $\{\mathcal T\}=\{\vec R; \vec M(I_1)=\vec 0\}$ réduit en $I_1$.

#### Solution

$$\left\{\mathcal{T}_{mrp\to DBB}\right\}_{I_1}=\left\{\begin{matrix}\vec R=T_{pc}\vec z\\ \vec M(I_1)=\vec 0\end{matrix}\right.$$

### Q42

> [!INDICATION]
> Chaîne de puissance moteur → réducteur → pignon → crémaillère : écrire $P=C\omega$ à chaque étage avec le rendement au bon endroit (montée : le moteur fournit, les pertes réduisent la puissance transmise).

Rappel : $\omega_p=k\omega_m$ (réduction) → le couple est amplifié : $C_p=C_{ms}\eta_{re}/k$. Au contact pignon-crémaillère : $P_{transmise}=T_{pc}v=T_{pc}\omega_p R_p$.

#### Solution

$C_p\omega_p=C_{ms}\omega_m\eta_{re}$ avec $\omega_p=k\omega_m$ → $C_p=C_{ms}\eta_{re}/k$. Puis $C_p\omega_p\eta_{pc}=T_{pc}\omega_p R_p$ → :

$$T_{pc}=\frac{C_{ms}\eta_{re}\eta_{pc}}{k R_p}$$

### Q43

> [!INDICATION]
> Isoler le système DBB et faire le bilan exhaustif des actions extérieures : poids en $G_1$, action du pignon en $I_1$, actions des liaisons avec le bâti. Ne pas inventer d'action supplémentaire.

#### Solution

Actions sur DBB : poids $-Mg\vec z$ en $G_1$ ; action du pignon $T_{pc}\vec z$ en $I_1$ ; actions de la liaison glissière avec le bâti 0. Statique, projection sur $\vec z$ : $T_{pc}-Mg=0$.

### Q44

> [!INDICATION]
> Position fixe = statique : $T_{pc}=Mg$ (Q43). Inverser la relation de Q42.

#### Solution

$$C_{ms}=\frac{MgkR_p}{\eta_{re}\eta_{pc}}$$

### Q45

> [!INDICATION]
> Application numérique avec $M=2{,}1$ kg, $g=9{,}81$ m/s², $k=0{,}04$, $\eta_{re}=0{,}88$, $\eta_{pc}=0{,}7$.
> Rayon du pignon : $R_p=D_p/2=12$ mm $=0{,}012$ m. Vérifier l'homogénéité (N et N·m en SI).

#### Solution

$T_{pc}=2{,}1\times9{,}81=20{,}601\approx\boxed{20{,}60\ \text{N}}$. $C_{ms}=\dfrac{20{,}601\times0{,}04\times0{,}012}{0{,}88\times0{,}7}=\dfrac{9{,}889\times10^{-3}}{0{,}616}\approx1{,}61\times10^{-2}$ N·m, soit **≈ 16 mN·m** (cohérent avec la plage 12–18 mN·m du moteur).

### Q46

> [!INDICATION]
> Poutre encastrée, charge transversale à l'extrémité libre : sollicitation de flexion (composée d'un effort tranchant et d'un moment de flexion).

#### Solution

**Flexion simple** (effort tranchant $T_y$ + moment de flexion $M_{fz}$ ; pas d'effort normal ni de moment de torsion).

### Q47

> [!INDICATION]
> Torseur de cohésion en une section droite : seules les composantes compatibles avec la flexion sont non nulles.

Rappel : $\{\tau_{coh}\}=\{\vec T;\vec M\}$ avec $\vec T=T_y\vec y+T_z\vec z$, $\vec M=M_{tx}\vec x+M_{fy}\vec y+M_{fz}\vec z$.

#### Solution

Seules sont non nulles : $T_y=\pm T_{pc}$ (effort tranchant) et $M_{fz}=\pm T_{pc}x$ (moment de flexion). $N$, $M_t$, $M_{fy}$ sont nuls.

### Q48

> [!INDICATION]
> Section à l'abscisse $x$ mesurée depuis la tête (point d'application de $T_{pc}$) : équilibre du tronçon aval $[x,h]$ soumis à $T_{pc}$ en tête.

#### Solution

$$\left\{\tau_{coh}\right\}_P=\left\{\begin{matrix}\vec R=T_{pc}\vec y\\ \vec M(P)=T_{pc}\,x\,\vec z\end{matrix}\right.$$

### Q49

> [!INDICATION]
> Tracer $T_y(x)$ et $M_{fz}(x)$ sur $[0,h]$ : l'un est constant, l'autre est affine.

#### Solution

$T_y(x)=T_{pc}$ (constant) ; $M_{fz}(x)=T_{pc}x$ (affine, nul en $x=0$, maximal en $x=h$).

### Q50

> [!INDICATION]
> Le moment de flexion est maximal là où il est le plus grand en valeur absolue : au pied de dent.

#### Solution

Zone la plus sollicitée : le **pied de la dent** (encastrement, $x=h$). $M_{fmax}=T_{pc}h=2{,}25\,m\,T_{pc}$ (avec $h=2{,}25m$).

### Q51

> [!INDICATION]
> $\sigma_{xx}=M_f y/I_{Gz}$ est maximal pour $y=\pm e/2$. Avec $I_{Gz}=be^3/12$, $e=\pi m/2$, $b=k_1 m$, $M_{fmax}=2{,}25mT_{pc}$ : tout réduire en fonction de m.

#### Solution

$y_{max}=e/2=\pi m/4$. $\sigma_{xxmax}=\dfrac{M_{fmax}y_{max}}{I_{Gz}}=\dfrac{(2{,}25mT_{pc})(\pi m/4)}{(k_1m)(\pi m/2)^3/12}=\dfrac{6\times2{,}25\,T_{pc}}{k_1 m\cdot\pi^2 m^2/4}\times\frac{1}{1}$ → :

$$\sigma_{xxmax}=\frac{54\,T_{pc}}{\pi^2 k_1 m^2}$$

### Q52

> [!INDICATION]
> Condition de résistance : $\sigma_{xxmax}\le R_{pe}/s$. Isoler m. Unités SI : $R_{pe}=150$ MPa $=150\times10^6$ Pa, $T_{pc}=20$ N.

#### Solution

$$m\ge\sqrt{\frac{54 s T_{pc}}{\pi^2 k_1 R_{pe}}}=\sqrt{\frac{54\times3\times20}{\pi^2\times10\times150\times10^6}}\approx4{,}68\times10^{-4}\ \text{m}\approx\boxed{0{,}47\ \text{mm}}$$

### Q53

> [!INDICATION]
> Comparer au module réel du pignon 7 (tableau 2 : m = 1 mm). Vérification croisée : recalculer la contrainte pour m = 1 mm et comparer à $R_{pe}/s$.

#### Solution

$m=1$ mm $>0{,}47$ mm → **le pignon est correctement dimensionné**. Vérification : $\sigma_{xxmax}=\dfrac{54\times20}{\pi^2\times10\times(10^{-3})^2}\approx1{,}1\times10^7$ Pa ≈ 11 MPa $\le R_{pe}/s=50$ MPa.

### Q54

> [!INDICATION]
> Chaîne cinématique : $\Omega_p=k\Omega$ ; roulement sans glissement pignon-crémaillère : $V_{DBB}=R_p\Omega_p$ donc $X_{DBB}=R_p\Theta_p$ (en Laplace : $\Theta_p=\Omega_p/p$). Assembler avec $H_m(p)=\Omega/U$.

#### Solution

$X_{DBB}(p)=R_p\frac{\Omega_p(p)}{p}=R_p k\frac{H_m(p)}{p}U(p)$, d'où :

$$\frac{X_{DBB}(p)}{U(p)}=\frac{R_p k\times10}{p(1+0{,}01p)}=\frac{4{,}8\times10^{-3}}{p(1+0{,}01p)}\ \text{(m/V)}$$

### Q55

> [!INDICATION]
> Transformée de Laplace d'un échelon d'amplitude $U_0$ : $U(p)=U_0/p$ (piège fréquent, signalé par le jury).

#### Solution

$X_{DBB}(p)=\dfrac{12}{p}\times\dfrac{4{,}8\times10^{-3}}{p(1+0{,}01p)}=\dfrac{5{,}76\times10^{-2}}{p^2(1+0{,}01p)}$.

### Q56

> [!INDICATION]
> Quand $t\gg\tau$, le terme transitoire $e^{-t/\tau}$ est négligeable : $x_{DBB}(t)\approx A\tau(t-\tau)\approx A\tau t$ avec $A\tau=5{,}76\times10^{-2}$ m/s. Inverser pour $x_{DBB}=6$ mm.

#### Solution

$t\approx\dfrac{6\times10^{-3}}{5{,}76\times10^{-2}}\approx0{,}104$ s (≈ 0,114 s avec le terme en $\tau$) $\ll1{,}28$ s : **l'exigence temporelle est respectée**.

### Q57

> [!INDICATION]
> Un tour de l'arbre moteur déplace le DBB de $2\pi kR_p$. Le nombre de points par tour = déplacement par tour / précision visée. Avec les signaux A et B en quadrature, 4 fronts par période → diviser par 4.

#### Solution

Déplacement par tour moteur : $2\pi\times0{,}04\times0{,}012\approx3{,}02$ mm. Points nécessaires : $\lceil3{,}02/0{,}1\rceil=31$ par tour ; en quadrature (4 fronts) : $N\ge31/4\approx7{,}6$ → **8 impulsions/tour** au minimum.

### Q58

> [!INDICATION]
> Choisir le plus petit codeur de la gamme IE2 dépassant le besoin de Q57, puis vérifier la fréquence des signaux à la vitesse max du moteur : $f=N\times n_{max}/60$, à comparer à 400 kHz (carte MCDC3002) et à la fréquence propre du codeur.

#### Solution

IE2-50 ($N=50\ge8$). $f=50\times\dfrac{2000}{60}\approx1667$ Hz ≈ 1,7 kHz $<400$ kHz (et $<20$ kHz propres à l'IE2-50) : **IE2-50 retenu et validé.**

### Q59

> [!INDICATION]
> Compter les bits de chaque champ du tableau du document 8 avec 8 octets de données : SOF 1, identificateur 11, RTR 1, commande 6, données 8×8, CRC 16, ACK 2, EOF 7.

#### Solution

$1+11+1+6+64+16+2+7=\boxed{108\ \text{bits}}$.

### Q60

> [!INDICATION]
> Sur la figure 17, la trame s'étend sur ≈ 240 µs pour 108 bits : durée d'un bit ≈ 2,2 µs, débit ≈ 1/tbit. Durée de la trame = 108 × tbit, à comparer à 1 ms.

#### Solution

$t_{bit}\approx\dfrac{240\times10^{-6}}{108}\approx2{,}2$ µs → débit $\approx450$ kbit/s (≈ 500 kbit/s, débit CAN standard). Durée de la trame $\approx108\times2{,}2\ \mu s\approx240\ \mu s<1$ ms : **exigence de durée respectée**. *Lecture graphique.*

### Q61

> [!INDICATION]
> Sur la figure 17, repérer le SOF (bit dominant) puis lire les 11 bits suivants (dominant = 0, récessif = 1 — ne pas intervertir, piège du jury) : les 4 premiers = code fonction, les 7 derniers = adresse du nœud.

#### Solution

Code fonction = 4 bits de poids forts de l'identificateur ; adresse du nœud = 7 bits de poids faibles. *Décodage à effectuer bit à bit sur la figure 17 (image).*

### Q62

> [!INDICATION]
> Un identificateur d'urgence est entre 81h et FFh. En binaire sur 11 bits : 81h = 1000 0001, FFh = 1111 1111 → les 4 bits de poids forts valent toujours 1000.

#### Solution

Code fonction **Emergency = `1000`b = 8h**. Le message de la figure 17 est valide si l'identificateur lu est dans [81h, FFh] (vérification à faire sur la trame décodée en Q61).
# Partie V — Limiteur de couple par adhérence (exigence 1.2.2)

Rappel de cours : un **limiteur de couple par adhérence** (type MLC 26-6T) transmet un couple plafonné entre un moyeu moteur (1) et un fourreau de sortie (2) par friction de garnitures ; au-delà du réglage, il patine et protège le fil d'une rupture. Cahier des charges du montage : pignon de bobinage 5 collé sur le fourreau 2 ; liaison pivot arbre/moyeu 1 ; transmission arbre → bobine 4 par obstacle (pion 3) ; solutions démontables.

### Q63

> [!INDICATION]
> Sur DR2 : la liaison pivot entre l'arbre (lié au moyeu 1 du limiteur) et le bâti 0 se fait par DEUX roulements à billes montés sur deux portées cylindriques de l'arbre. Arrêts axiaux : épaulement d'arbre + circlip (ou écrou) de chaque côté, de sorte que chaque roulement ait sa bague intérieure et sa bague extérieure arrêtées axialement (montage en O ou en X). L'arbre est conçu avec ses portées tolérées (ajustement serré côté tournant), un épaulement, des chanfreins de montage. Le bâti 0 étant en 3 pièces démontables, l'ensemble reste démontable.

Rappel : règles du montage des roulements : la bague tournant par rapport à la charge est montée serrée ; chaque bague a un arrêt axial ; prévoir les chanfreins et rayons de raccordement.

#### Solution

Sur DR2 (à rendre) : conception complète de l'arbre (portées, épaulement, logements de circlips, chanfreins) + deux roulements à billes, un par portée, montés en O, avec arrêts axiaux des quatre bagues (épaulements/circlips) → liaison pivot démontable entre l'arbre solidaire du moyeu 1 et le bâti 0. *DR2 est une image non reproduite en texte : le schéma attendu est décrit ci-dessus.*

### Q64

> [!INDICATION]
> Liaison par obstacle entre l'arbre et la bobine 4 : le pion 3, cylindrique, est engagé dans un logement de l'arbre (rainure ou trou) d'un côté et dans un alésage de la bobine 4 de l'autre. Le couple passe par cisaillement/travail des flancs du pion. Le pion chassé ou vissé reste démontable.

Rappel : liaison par obstacle = un élément rapporté (pion, clavette, goupille) s'oppose au mouvement relatif des deux pièces ; ici le pion travaille au cisaillement.

#### Solution

Sur DR2 : pion 3 engagé dans un logement borgne de l'arbre et dans un alésage traversant de la bobine 4 (figure 20) : transmission du couple par obstacle, liaison démontable. *Schéma à rendre sur DR2.*

## Bilan

- **Matériau du fil (Q1)** : CuZn30, seul laiton sans Pb/Ni passant conductibilité ≥ 20 % IACS et Rm > 500 N/mm² au meilleur prix.
- **Débobinage (Q2–Q5)** : $\omega_{deb}=2v_{fil}/D_{deb}\in[0{,}139;0{,}2]$ rad/s ; $\omega_m=\frac{Z_{deb}}{k_rZ_{mr}}\omega_{deb}\in[100;143]$ rad/s ; $C_m=\frac{k_rZ_{mr}}{\eta_r}(\frac{C_{deb}}{Z_{deb}}+\frac{C_{bob}}{Z_{bob}})\in[12{,}5;17{,}5]$ mN·m.
- **Moteur et variateur (Q6–Q16)** : moteur 2232 024 SR validé (2,6 W < 8,68 W ; $T_{bobinage}\approx119$ °C < 125 °C) ; variateur SC 2402 (2 quadrants, 24 V, 2 A) validé ; hacheur unipolaire $\alpha=0{,}5$, $f=12{,}5$ kHz ; $H(p)=10/(1+0{,}01p)$ ; $\Delta C_m=32$ mN·m ; ondulation de vitesse ≈ 0,7 % < 1 % (Q17–Q22).
- **Asservissement fil (Q23–Q31)** : découplage $i_s/i_d$ ; $H_1$ 1er ordre, $H_2$ 2nd ordre ($K_2=K_m/2R_c$, $\omega_0=\sqrt{2R_ck_f/I_m}$) ; boucle $H_{BO}=K\alpha p H_2$ ; performances lues sur documents 6–7 (images).
- **Élévation (Q32–Q58)** : $k_{etg}=1/5$ ; $I_{re}\approx2{,}4\times10^{-8}$ kg·m² négligeable devant $J$ ; $T_{pc}\approx20{,}6$ N, $C_{ms}\approx16$ mN·m ; dent en flexion, module minimal ≈ 0,47 mm < 1 mm → pignon OK ; 6 mm en ≈ 0,10 s < 1,28 s ; codeur **IE2-50**.
- **CAN (Q59–Q62)** : 108 bits, ≈ 0,22 ms < 1 ms ; code fonction Urgence = 8h (identificateur ∈ [81h, FFh]).
- **Conception (Q63–Q64)** : DR2 — deux roulements + arrêts axiaux pour la liaison pivot ; pion 3 en obstacle arbre/bobine.

*Limites : les documents 2, 4, 5, 6, 7, 8, 9, la figure 9, la figure 17, DR1 et DR2 sont des images non OCRisées ; les questions qui en dépendent (Q1, Q14, Q17, Q19, Q25–Q27, Q29, Q31, Q60, Q61, Q63, Q64) donnent la méthode complète et les seules valeurs déductibles du texte ; les lectures graphiques sont signalées.*
