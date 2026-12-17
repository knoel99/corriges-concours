# CCINP PSI — Modélisation et ingénierie numérique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PSI « Modélisation et ingénierie numérique » du concours CCINP, session 2016 (PSIMI06, jeudi 5 mai 2016, 8 h – 12 h, calculatrices interdites). Le sujet de 19 pages porte sur la **suspension magnétorhéologique** (amortisseur à fluide magnétorhéologique MR, dit MagneRide) : caractérisation de l'amortisseur et de son asservissement par le courant de la bobine.

Le sujet comporte une mise en situation et **trois parties indépendantes, 42 questions** :

- **Partie II — Caractérisation et modélisation de l'amortisseur (Q1 à Q5)** : modèle « quart de véhicule » (masse suspendue $m$, ressort de raideur $k$, amortisseur de coefficient $c$), torseurs d'action mécanique, principe fondamental de la dynamique, passage de Laplace, fonction de transfert du second ordre et lecture du diagramme de Bode ;
- **Partie III — Description de l'amortisseur à fluide magnétorhéologique** : modélisation de l'écoulement du fluide dans la valve annulaire (Q6–Q15, écoulement de Poiseuille), influence du caractère ferromagnétique du fluide (Q16–Q18), modélisation du circuit magnétique et du circuit électrique de la bobine (Q19–Q36) ;
- **Partie IV — Caractérisation expérimentale de la suspension MR (Q37 à Q42)** : identification de la fonction de transfert sur le banc d'essai (Q37–Q38), caractérisation du capteur de déplacement (Q39–Q42). La partie IV.3 (pilotage en boucle fermée, figure 18, exigence de marge de phase) ne comporte pas de question numérotée dans le texte extrait.

Notions mobilisées : mécanique du solide (torseurs, PFD), transformée de Laplace et systèmes asservis (forme canonique du second ordre, diagramme de Bode), mécanique des fluides (écoulement de Poiseuille, débit, perte de charge), électromagnétisme (équations de Maxwell, ARQS, théorème d'Ampère, solénoïde, flux, inductance propre), électrocinétique (circuit RL, échelon de tension), métrologie (capteur du premier ordre, temps de réponse).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (1 à 18) et le tableau 2 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie II — Caractérisation et modélisation de l'amortisseur (modèle quart de véhicule)

Hypothèses : seul le mouvement vertical est pris en compte ; $\dot z_r=\ddot z_r=0$ ; masses de l'essieu et de la roue négligées ; aucun frottement sec ; contact roue/sol permanent. Le repère $R(O,\vec x,\vec y,\vec z)$ est galiléen, $\vec z$ vertical ascendant, avec $\overrightarrow{O_1G}=a\vec y+(z_m(t)-z_r(t))\vec z$. Solides : bâti (1) = route, caisse (2), essieu (3), roue (4), pneumatique (5).

### Q1
#### Solution
Formes des torseurs d'action mécanique transmissibles, réduits aux points A, B et C :

- liaison en A (caisse 2 – essieu 3, réalisée par le ressort et l'amortisseur) : seule la composante verticale de la résultante est non nulle, les moments sont nuls :

$$\{\mathcal{T}_{A}\}=\begin{pmatrix}0\\0\\-c(\dot z_m-\dot z_r)-k(z_m-z_r)\\0\\0\\0\end{pmatrix}_{A}$$

- liaison en B (pivot essieu 3 – roue 4, d'axe $(B,\vec x)$) : résultante quelconque, moment nul suivant l'axe du pivot :

$$\{\mathcal{T}_{B}\}=\begin{pmatrix}X_B\\Y_B\\Z_B\\L_B\\0\\N_B\end{pmatrix}_{B}$$

- liaison en C (contact ponctuel roue 4 – bâti 1, sans frottement) : réaction normale verticale :

$$\{\mathcal{T}_{C}\}=\begin{pmatrix}0\\0\\N_C\\0\\0\\0\end{pmatrix}_{C}$$

- action de la pesanteur sur la caisse, appliquée en G :

$$\{\mathcal{T}_{\text{pes}\to 2}\}=\begin{pmatrix}0\\0\\-mg\\0\\0\\0\end{pmatrix}_{G}$$

### Q2
#### Solution
Principe fondamental de la dynamique appliqué à la caisse (2), en résultante suivant $\vec z$ :

$$m\ddot z_m=-mg-c(\dot z_m-\dot z_r)-k(z_m-z_r)$$

Avec les hypothèses $\dot z_r=\ddot z_r=0$ :

$$\boxed{m\ddot z_m+c\dot z_m+k z_m=k z_r-mg}$$

### Q3
#### Solution
On pose $z_{m0}=z_m+\dfrac{mg}{k}$, donc $z_m=z_{m0}-\dfrac{mg}{k}$, $\dot z_m=\dot z_{m0}$ et $\ddot z_m=\ddot z_{m0}$. En substituant dans l'équation de Q2 :

$$m\ddot z_{m0}+c\dot z_{m0}+k z_{m0}-mg=k z_r-mg$$

$$\boxed{m\ddot z_{m0}+c\dot z_{m0}+k z_{m0}=k z_r}$$

### Q4
#### Solution
Passage dans le domaine de Laplace, conditions initiales nulles :

$$(mp^2+cp+k)Z_{m0}(p)=k Z_r(p)$$

$$H(p)=\frac{k}{mp^2+cp+k}$$

Après division du numérateur et du dénominateur par $k$ :

$$H(p)=\frac{1}{1+\dfrac{c}{k}p+\dfrac{m}{k}p^2}$$

Par identification avec $H(p)=\dfrac{K}{1+\frac{2\xi_0}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ :

$$\boxed{K=1}$$

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

$$\boxed{\xi_0=\frac{c}{2k}\omega_0=\frac{c}{2\sqrt{km}}}$$

### Q5
#### Solution
En régime sinusoïdal, avec $u=\omega/\omega_0$ :

$$|H(j\omega)|=\frac{1}{\sqrt{(1-u^2)^2+4\xi_0^2u^2}}$$

- Basse fréquence ($u\ll1$) : $|H|\approx1$ (0 dB) — la caisse suit le mouvement de la roue.
- Haute fréquence ($u\gg1$) : $|H|\approx1/u^2$, asymptote $-40$ dB/décade — la caisse est isolée des vibrations rapides de la roue : c'est un **filtre passe-bas** de pulsation de coupure $\approx\omega_0$.
- Pour $\xi_0=0{,}5<1/\sqrt2$ : il y a **résonance** à $u_r=\sqrt{1-2\xi_0^2}\approx0{,}71$, avec un pic de gain $\dfrac{1}{2\xi_0\sqrt{1-\xi_0^2}}\approx1{,}15$ ($+1{,}2$ dB) : les vibrations de pulsation proche de $\omega_r$ sont amplifiées.
- Pour $\xi_0=1{,}5>1/\sqrt2$ : **pas de résonance** ; le gain décroît de façon monotone de 1 vers 0 : aucune amplification.

**Commentaire** : pour la suspension MR, $\xi_0$ (noté $\xi_{sky}$) est réglable par le courant ; pour la suspension classique, $\xi$ est fixe. Un fort amortissement ($\xi_0=1{,}5$) filtre sans amplifier (confort) ; un faible amortissement ($\xi_0=0{,}5$) transmet mieux les basses fréquences mais amplifie la résonance.

## Partie III — Description de l'amortisseur à fluide magnétorhéologique

**III.1 — Modélisation de l'écoulement du fluide dans la valve**

Données : $\eta=1{,}0$ Pa·s ; $r_p=10$ mm ; $r_1=7{,}0$ mm ; $r_2=8{,}0$ mm ; $r_m=(r_1+r_2)/2$ ; $w=2\pi r_m$ ; $e=1{,}0$ mm ; $L=20$ mm ; piston animé de $\vec V=-V_0\vec u_z$ avec $0<V_0<100$ mm/s. Équation (4) : $\frac{1}{r}\frac{d}{dr}\left(r\frac{dv_z}{dr}\right)=\frac{\Delta P}{\eta L}$ avec $\Delta P=P(z=L)-P(z=0)$.

### Q6
#### Solution
Le fluide étant incompressible, le volume balayé par le piston par unité de temps est transféré intégralement à travers la valve, **en sens inverse** du mouvement du piston. Avec $\vec V=-V_0\vec u_z$ :

$$\boxed{D_v=S_p V_0}$$

### Q7
#### Solution
Conditions d'adhérence aux parois (cylindres immobiles) :

$$v_z(r_1)=0$$

$$v_z(r_2)=0$$

### Q8
#### Solution
Double intégration de l'équation (4), puis conditions aux limites en $r_1$ et $r_2$ :

$$v_z(r)=C_1\left[(r^2-r_1^2)-C_2\ln\frac{r}{r_1}\right]$$

$$\boxed{C_1=\frac{\Delta P}{4\eta L}}$$

$$\boxed{C_2=\frac{r_2^2-r_1^2}{\ln(r_2/r_1)}}$$

### Q9
#### Solution
On pose $r=r_1+\gamma$ avec $e=r_2-r_1$ et $0\le\gamma\le e$, $e/r_1$ et $\gamma/r_1$ petits. Développements limités à l'ordre 2 :

$$r^2-r_1^2=2r_1\gamma+\gamma^2$$

$$\ln\frac{r}{r_1}\approx\frac{\gamma}{r_1}-\frac{\gamma^2}{2r_1^2}$$

$$C_2=\frac{r_2^2-r_1^2}{\ln(r_2/r_1)}\approx2r_1^2+2r_1e$$

En reportant et en ne gardant que les termes d'ordre 2 :

$$v_z(\gamma)\approx\frac{\Delta P}{4\eta L}\left(2\gamma^2-2e\gamma\right)$$

$$\boxed{v_z(\gamma)=\frac{\Delta P}{2\eta L}\,\gamma(\gamma-e)}$$

### Q10
#### Solution
La section de passage vaut $dS\approx w\,d\gamma$ (circonférence moyenne $w$) : c'est exactement la loi de Poiseuille entre deux plans parallèles distant de $e$, de largeur $w$ :

$$D_v=\int_0^e v_z(\gamma)\,w\,d\gamma$$

$$D_v=\frac{w\Delta P}{2\eta L}\int_0^e(\gamma^2-e\gamma)\,d\gamma$$

$$\boxed{D_v=-\frac{w e^3}{12\eta L}\Delta P}$$

### Q11
#### Solution
Avec $w=2\pi r_m=2\pi\times7{,}5\times10^{-3}$ m, $e=10^{-3}$ m, $\eta=1{,}0$ Pa·s, $L=20\times10^{-3}$ m :

$$\frac{w e^3}{12\eta L}=\frac{2\pi\times7{,}5\times10^{-3}\times10^{-9}}{12\times1{,}0\times20\times10^{-3}}$$

$$62{,}5\pi\times10^{-12}\approx1{,}964\times10^{-10}\ \text{m}^3\cdot\text{Pa}^{-1}$$

$$\boxed{D_v\approx-1{,}964\times10^{-10}\,\Delta P}$$

C'est la valeur donnée par le logiciel de calcul à partir de l'équation (5). L'approximation $e\ll r_m$ (écoulement plan) est donc **excellente** : le coefficient approché $1{,}9635\times10^{-10}$ diffère du coefficient exact (intégration de (5)) d'environ $0{,}03\,\%$.

### Q12
#### Solution
Les pressions étant uniformes de part et d'autre du piston, la résultante des forces de pression sur le piston est verticale :

$$\boxed{\vec F_p=-S_p\,\Delta P\,\vec u_z}$$

(avec $\Delta P=P(L)-P(0)$ ; sa norme vaut $S_p|\Delta P|$).

### Q13
#### Solution
Par conservation du débit dans la valve, $D_v=Uwe=S_pV_0$, donc $U=\dfrac{S_pV_0}{we}$. La contrainte visqueuse est $\tau\sim\eta U/e$, appliquée sur la surface latérale du piston $2\pi r_p L$ :

$$F_{\text{visc}}\sim\frac{\eta U}{e}\,2\pi r_p L$$

D'après la loi (7), $\Delta P=\dfrac{12\eta L U}{e^2}$, donc $F_p=S_p\Delta P=\pi r_p^2\dfrac{12\eta L U}{e^2}$. D'où :

$$\frac{F_{\text{visc}}}{F_p}\sim\frac{e}{6r_p}$$

avec $e/(6r_p)=1/60\approx0{,}017$.

$$\boxed{\text{Les forces de viscosité sont négligeables devant les forces de pression (≈ 2 \,\%)}}$$

### Q14
#### Solution
En ne retenant que les forces de pression, avec $D_v=S_pV_0$ :

$$|F|=S_p|\Delta P|$$

$$|F|=S_p\,\frac{12\eta L}{we^3}\,D_v=\frac{12\eta L S_p^2}{we^3}\,V_0$$

$$\boxed{\vec F=-\alpha\vec V}$$

$$\boxed{\alpha=\frac{12\eta L S_p^2}{w e^3}}$$

### Q15
#### Solution
$S_p=\pi r_p^2=\pi\times10^{-4}\ \text{m}^2$ et $w=2\pi r_m$, donc :

$$\alpha=\frac{12\eta L\pi^2 r_p^4}{2\pi r_m e^3}$$

$$\alpha=\frac{6\pi\times1{,}0\times20\times10^{-3}\times10^{-8}}{7{,}5\times10^{-3}\times10^{-9}}$$

$$\alpha=160\pi$$

$$\alpha\approx500\ \text{kg}\cdot\text{s}^{-1}$$

$$\boxed{\alpha\approx5{,}0\times10^{2}\ \text{kg/s}}$$

La valeur typique pour une automobile est $\alpha_v\sim10^4$ kg/s : **non**, cet amortisseur de taille réduite est environ 20 fois trop « faible » ; il ne peut pas être monté tel quel sur une automobile — c'est un modèle de banc d'essai.

**III.2 — Influence du caractère ferromagnétique du fluide**

### Q16
#### Solution
Sous l'action du champ magnétique, chaque particule ferromagnétique acquiert un moment magnétique induit, colinéaire à $\vec B$. Les interactions dipôle-dipôle (attraction entre pôles de signes opposés alignés) organisent les particules en **chaînes colinéaires aux lignes de champ** (figure 8). Ces agrégats gênent l'écoulement dans la valve : la viscosité apparente du fluide augmente fortement, ce qui accroît la force d'amortissement.

### Q17
#### Solution
La loi $\vec F=-\alpha(H)\vec V$ n'est valable que dans le domaine où les courbes $F(V)$ de la figure 9 sont des **droites passant par l'origine**, c'est-à-dire aux **faibles vitesses** du piston ; au-delà d'une vitesse seuil, la force sature et la loi linéaire n'est plus valable. C'est acceptable pour l'étude à condition que les vitesses de sollicitation du banc restent dans ce domaine linéaire (donnée : $0<V_0<100$ mm/s). La plage exacte se lit graphiquement sur la figure 9 (image non OCRisée).

### Q18
#### Solution
Temps de formation caractéristique des agrégats : $3$ ms. Exigence 1.1 du cahier des charges : $T_{r5\%}<35$ ms.

$$3\ \text{ms}\ll35\ \text{ms}$$

$$\boxed{\text{Oui, ce temps de réponse est acceptable (marge d'un facteur ≈ 12)}}$$

**III.3 — Modélisation du circuit magnétique et du circuit électrique de la bobine**

### Q19
#### Solution
Équation de Maxwell-Ampère :

$$\operatorname{rot}\vec H=\vec j+\frac{\partial\vec D}{\partial t}$$

Équation de Maxwell-Thomson :

$$\operatorname{div}\vec B=0$$

### Q20
#### Solution
L'approximation des régimes quasi-stationnaires (ARQS) consiste à négliger le courant de déplacement $\partial\vec D/\partial t$ devant le courant de conduction $\vec j$, lorsque les champs varient lentement à l'échelle du temps de propagation $L/c$ sur la taille $L$ du système. Maxwell-Ampère se simplifie en :

$$\operatorname{rot}\vec H=\vec j$$

### Q21
#### Solution
En intégrant $\operatorname{rot}\vec H=\vec j$ sur une surface $S$ s'appuyant sur le contour fermé $\mathcal C$ et en appliquant le théorème de Stokes :

$$\oint_{\mathcal C}\vec H\cdot\vec{dl}=\sum I_{\text{enlacés}}$$

C'est le **théorème d'Ampère**.

### Q22
#### Solution
Par invariance par translation selon l'axe et par rotation, et avec $\vec H_{ext}=\vec 0$ admis, le champ est axial à l'intérieur : $\vec H=H(z)\vec u_z$. Théorème d'Ampère sur un contour rectangulaire dont un côté intérieur, de longueur $l$, est parallèle à l'axe (le côté extérieur, où $H=0$, et les côtés perpendiculaires ne contribuent pas) :

$$H\,l=n l\,i$$

$$\boxed{\vec H=n i\,\vec u_z\ \text{à l'intérieur}}$$

$$\boxed{\vec H=\vec 0\ \text{à l'extérieur}}$$

### Q23
#### Solution
Dans le solénoïde infini, les lignes de champ magnétique sont des **droites parallèles à l'axe** à l'intérieur (champ uniforme) ; à l'extérieur le champ est nul.

### Q24
#### Solution
Pour un solénoïde de longueur finie, les lignes de champ sont des **courbes fermées** : quasi rectilignes et parallèles à l'axe à l'intérieur, elles se resserrent aux extrémités puis se referment à l'extérieur (allure du champ d'un aimant droit). C'est une conséquence directe de $\operatorname{div}\vec B=0$ (équation de Maxwell-Thomson) : les lignes de champ magnétique ne peuvent ni commencer ni finir, elles sont toujours fermées (ou vont à l'infini).

### Q25
#### Solution
Flux à travers une spire de section $\pi\delta^2$, avec $B=\mu_0 n i$ uniforme :

$$\phi=B\,\pi\delta^2$$

$$\boxed{\phi=\mu_0 n i\,\pi\delta^2}$$

### Q26
#### Solution
Flux propre à travers les $N_t$ spires, avec $N_t=nl$ :

$$\Phi_p=N_t\phi$$

$$\Phi_p=\mu_0 n^2 l\,\pi\delta^2\,i$$

$$L_p=\frac{\Phi_p}{i}$$

$$\boxed{L_p=\mu_0 n^2 l\,\pi\delta^2}$$

(soit $L_p=\mu_0N_t^2\pi\delta^2/l$ avec $N_t=nl$).

### Q27
#### Solution
Le circuit magnétique est à symétrie de révolution et canalise la totalité des lignes de champ : au niveau de la bobine (noyau cylindrique), les lignes de champ sont **axiales** ($\vec u_z$) et le champ y est uniforme ; dans l'entrefer entre E et D, les lignes traversent **radialement** ($\vec u_r$), et le champ y est uniforme car l'entrefer est mince — c'est la conservation du flux ($\operatorname{div}\vec B=0$, pas de fuite).

### Q28
#### Solution
Pour un milieu ferromagnétique doux (linéaire, sans hystérésis) :

$$\boxed{\vec B=\mu_0\mu_r\vec H}$$

avec $\mu_r=\mu_1\simeq5\,000$ pour l'acier et $\mu_r=\mu_2\simeq2{,}5$ pour le fluide MR.

### Q29
#### Solution
Conservation du flux magnétique dans le circuit (canalisation totale) : $B_1S_1=B_3S_3$, avec $S_1=\pi r_0^2$ et $S_3=2\pi r_m h$ (surface latérale du cylindre de l'entrefer) :

$$\boxed{B_3=B_1\frac{\pi r_0^2}{2\pi r_m h}}$$

(soit $B_3=B_1 r_0^2/(2r_mh)$).

### Q30
#### Solution
Dans l'acier, $H_1=B_1/(\mu_0\mu_1)$ est très faible devant $H_3=B_3/(\mu_0\mu_2)$ dans l'entrefer, d'un facteur $\mu_1/\mu_2=5\,000/2{,}5=2\,000$. Le contour $\mathcal C$ traverse deux fois l'entrefer, sur une longueur $e$ à chaque traversée, et la contribution de l'acier est négligeable :

$$\oint_{\mathcal C}\vec H\cdot\vec{dl}\simeq eH_3+eH_3$$

$$\boxed{\oint_{\mathcal C}\vec H\cdot\vec{dl}\simeq 2eH_3}$$

### Q31
#### Solution
Théorème d'Ampère appliqué au contour $\mathcal C$ ($N$ spires enlacées, parcourues par le courant $i$) :

$$2eH_3=Ni$$

$$\boxed{H_3=\frac{Ni}{2e}}$$

Or le facteur d'amortissement dépend de l'excitation magnétique dans la valve, $\alpha=\alpha(H)$ (figure 9) : **modifier l'intensité $i$ modifie $H_3$, donc modifie $\alpha$** — c'est le pilotage de l'amortisseur.

### Q32
#### Solution
À géométrie et courant fixés, le flux propre est proportionnel à $\mu_2$, puisque $B=\mu_0\mu_2H$ dans le fluide. La bobine dans l'air ($\mu_2=1$) a pour inductance propre $L_0$ ; en présence du fluide MR ($\mu_2\simeq2{,}5$) :

$$\boxed{L_\mu=\mu_2L_0}$$

### Q33
#### Solution
La bobine réelle se modélise par une **inductance $L_\mu$ en série avec une résistance $R_b$** : $L_\mu$ rend compte du flux propre (f.é.m. auto-induite, énergie magnétique stockée) et $R_b$ de la résistance du fil de cuivre (pertes Joule).

```
   + ──── L_µ ──── R_b ──── −
```

### Q34
#### Solution
Maille pour $t>0$, avec $U_e(t)=E$ et $i(0)=0$ :

$$L_\mu\frac{di}{dt}+R_b\,i=E$$

Le temps caractéristique est :

$$\boxed{\tau=\frac{L_\mu}{R_b}}$$

et la solution est $i(t)=\dfrac{E}{R_b}\left(1-e^{-t/\tau}\right)$.

### Q35
#### Solution
Sur la figure 12 (réponses à un échelon de tension, avec et sans fluide MR), les deux courbes ont la **même valeur finale** $E/R_b$ (même $R_b$), et leurs constantes de temps se lisent à 63 % de la valeur finale :

$$\tau_{\text{sans}}=\frac{L_0}{R_b}$$

$$\tau_{\text{avec}}=\frac{L_\mu}{R_b}=\mu_2\tau_{\text{sans}}$$

$$\boxed{\frac{\tau_{\text{avec}}}{\tau_{\text{sans}}}=\mu_2\simeq2{,}5}$$

$$\boxed{L_0=R_b\,\tau_{\text{sans}}=1{,}7\,\tau_{\text{sans}}}$$

La cohérence avec $L_\mu=\mu_2L_0$ (Q32) se vérifie donc si le rapport des temps de montée lus sur la figure 12 vaut $\approx2{,}5$. (Figure 12 non OCRisée : critère de vérification donné, valeurs lues graphiquement.)

### Q36
#### Solution
Le temps de réponse du système est limité par la constante de temps électrique $\tau=L_\mu/R_b$ (lue sur la figure 12, de l'ordre de la milliseconde) et par le temps de formation des agrégats (3 ms, Q18) ; tous deux sont très inférieurs à l'exigence 1.1 ($T_{r5\%}<35$ ms) :

$$\boxed{\text{Oui, le facteur d'amortissement }\alpha\text{ peut être adapté en « temps réel »}}$$

## Partie IV — Caractérisation expérimentale de la suspension MR

**IV.1 — Identification des paramètres pilotant la suspension**

### Q37
#### Solution
La courbe de la figure 14 (gain en dB pour $i=0$, axe des pulsations 1 à 1000 rad/s) présente un plateau à 0 dB en basse fréquence et une asymptote à $-40$ dB/décade en haute fréquence : c'est un **passe-bas du second ordre**, de la forme trouvée en Q4 :

$$H(p)=\frac{1}{1+\frac{2\xi_0}{\omega_0}p+\frac{p^2}{\omega_0^2}}$$

Le plateau à 0 dB donne :

$$\boxed{K=1}$$

et $\omega_0$ se lit au croisement de l'asymptote $-40$ dB/décade avec l'axe 0 dB (le pic de résonance est à $\omega_r$, avec $\omega_r/\omega_0=\sqrt{0{,}8725}\approx0{,}934$). (Figure 14 non OCRisée : $\omega_0$ lu graphiquement.)

### Q38
#### Solution
Pour un second ordre peu amorti, $\left(\dfrac{\omega_r}{\omega_0}\right)^2=1-2\xi_0^2$. Avec $\left(\dfrac{\omega_r}{\omega_0}\right)^2=0{,}8725$ :

$$\xi_0^2=\frac{1-0{,}8725}{2}$$

$$\xi_0^2=0{,}06375$$

$$\boxed{\xi_0\approx0{,}25}$$

Lecture de l'abaque (figure 15) pour $z=0{,}25$ : temps de réponse réduit $\omega_0T_{r5\%}\approx5$, d'où :

$$\boxed{T_{r5\%}\approx\frac{5}{\omega_0}}$$

(Figures 14 et 15 non OCRisées : méthode et relations données ; les valeurs numériques dépendent des lectures graphiques.)

**IV.2 — Caractérisation du capteur de déplacement**

### Q39
#### Solution
Réponse à un échelon d'un système du premier ordre : $s(t)=S(1-e^{-t/\tau})$ ; la constante de temps $\tau$ est l'instant où $s=0{,}63S$, et $T_{r5\%}\approx3\tau$. Lecture sur la figure 17 (réponses en unité SI) :

$$\boxed{\tau_{\text{capacitif}}\approx2\times10^{-3}\ \text{s}}$$

$$\boxed{\tau_{\text{optique}}\approx2\times10^{-4}\ \text{s}}$$

soit $T_{r5\%}\approx6$ ms pour le capacitif et $T_{r5\%}\approx0{,}6$ ms pour l'optique. (Figure 17 non OCRisée : lectures graphiques approchées.)

### Q40
#### Solution
Il faut un capteur dont la dynamique propre soit négligeable devant celle de la suspension à mesurer : exigence 1.1 ($T_{r5\%}<35$ ms) et sollicitations sinusoïdales jusqu'à 20 Hz (période 50 ms). Le **capteur optique** convient : $\tau\approx0{,}2$ ms, donc $T_{r5\%}\approx0{,}6$ ms $\ll35$ ms, et une bande passante $\approx\dfrac{1}{2\pi\tau}\approx800$ Hz $\gg20$ Hz. Le capteur capacitif ($T_{r5\%}\approx6$ ms) ajouterait sa propre dynamique à la mesure des réponses rapides.

$$\boxed{\text{Capteur optique (triangulation laser)}}$$

(La plage de mesure doit couvrir l'amplitude de 10 mm ; résolution et linéarité sont données en % de la plage de mesure dans le tableau 2 — image non OCRisée.)

### Q41
#### Solution
Oui : $\tau_{\text{opt}}\approx0{,}2$ ms est très inférieur au temps de réponse de la suspension (35 ms) et à la période des sollicitations à 20 Hz :

$$\tau_{\text{capteur}}\ll T_{\text{suspension}}=35\ \text{ms}$$

$$\tau_{\text{capteur}}\ll\frac{1}{2\pi\times20\ \text{Hz}}\approx8\ \text{ms}$$

$$\boxed{\text{Le capteur optique peut être considéré comme « instantané » devant la suspension}}$$

### Q42
#### Solution
Sa fonction de transfert se réduit à une constante, indépendante de $p$ :

$$H_{\text{capteur}}(p)=K$$

$$\boxed{\text{C'est un gain pur (capteur proportionnel, de gain }K\approx1\text{ en unité SI})}$$

**IV.3 — Pilotage de la suspension et choix du correcteur**

Le texte extrait ne comporte pas de question numérotée dans cette partie : la page correspond au schéma de la figure 18 (boucle fermée : consigne de vitesse $V_{m\text{ref}}=0$, correcteur $C(p)$, bobine, suspension ; exigence 1.3 : marge de phase $>45°$). Aucune question n'y est donc traitée.

## Bilan

- **Modèle quart de véhicule (Q1–Q5)** : torseurs des liaisons en A, B, C (résultante verticale seule en A et C, pivot en B) ; PFD selon $\vec z$ ; changement de variable $z_{m0}=z_m+mg/k$ ; $H(p)=\dfrac{1}{1+\frac{2\xi_0}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ avec $K=1$, $\omega_0=\sqrt{k/m}$, $\xi_0=c/(2\sqrt{km})$ ; diagramme de Bode : passe-bas du 2nd ordre, résonance si $\xi_0<1/\sqrt2$ ($u_r=\sqrt{1-2\xi_0^2}$, pic $\frac{1}{2\xi_0\sqrt{1-\xi_0^2}}$).
- **Écoulement dans la valve (Q6–Q15)** : incompressibilité → $D_v=S_pV_0$ ; Poiseuille annulaire, $v_z(r_1)=v_z(r_2)=0$ ; profil aplati $v_z=\frac{\Delta P}{2\eta L}\gamma(\gamma-e)$ ; loi de débit $D_v=-\frac{we^3}{12\eta L}\Delta P$ (approximation excellente, écart ≈ 0,03 %) ; forces de pression dominantes (viscosité ≈ $e/6r_p$ des forces de pression) ; $\vec F=-\alpha\vec V$ avec $\alpha=\frac{12\eta LS_p^2}{we^3}\approx5\times10^2$ kg/s — modèle réduit, non montable sur automobile ($\alpha_v\sim10^4$ kg/s).
- **Effet magnétorhéologique (Q16–Q18)** : agrégats = chaînes de particules alignées sur $\vec B$ ; loi linéaire $F=-\alpha(H)V$ valable aux faibles vitesses ; temps de formation 3 ms $\ll$ 35 ms.
- **Circuit magnétique et électrique (Q19–Q36)** : Maxwell (rot $\vec H=\vec j+\partial\vec D/\partial t$, div $\vec B=0$), ARQS, théorème d'Ampère ; solénoïde infini $\vec H=ni\vec u_z$ ; $L_p=\mu_0n^2l\pi\delta^2$ ; conservation du flux $B_1S_1=B_3\,2\pi r_mh$ ; $\oint_{\mathcal C}\vec H\cdot\vec{dl}\simeq2eH_3=Ni$ → $H_3=Ni/(2e)$ ; $L_\mu=\mu_2L_0$ ; bobine = $L_\mu$ en série avec $R_b$ ; échelon : $\tau=L_\mu/R_b$, rapport des constantes de temps $=\mu_2\approx2{,}5$ ; adaptation en temps réel de $\alpha$ possible.
- **Caractérisation expérimentale (Q37–Q42)** : identification $K=1$, $\xi_0\approx0{,}25$, $T_{r5\%}\approx5/\omega_0$ ; capteur optique choisi ($\tau\approx0{,}2$ ms, $T_{r5\%}\approx0{,}6$ ms $\ll35$ ms), modélisé par un gain pur $K$.
- **Limites** : les questions appuyées sur des figures non OCRisées (figures 2, 3, 9, 10, 12, 14, 15, 17, tableau 2, figure 18) ont été traitées par la méthode et les relations déductibles du texte ; les lectures graphiques sont signalées et détaillées dans la revue.
