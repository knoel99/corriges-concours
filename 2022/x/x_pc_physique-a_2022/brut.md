# X PC — Physique A 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d9e65f74489e4ff90ef737b33a2dc9b1af07fc5#diff-36733584ee022623eaf97674fdaf4fc7cd143e6bb848b664735f0ad2b833a3ff) |

## Présentation du sujet

Épreuve de Physique A (épreuve n° 3, code XE) du concours d'admission 2022 de l'École polytechnique — ESPCI, filière PC, le mardi 26 avril 2022, durée 4 h, calculatrices non autorisées. Le sujet, intitulé « Flotter sous un liquide en lévitation », retrace le cheminement de l'article d'Apffel, Novkoski, Eddi et Fort (ESPCI, Nature 2020) : une vibration verticale du récipient peut stabiliser une poche d'air sous une couche de liquide, et un flotteur peut alors flotter « la tête en bas » à l'interface inférieure du liquide.

Le sujet comporte **40 questions en quatre parties** :

- **Partie I (Q1–Q11)** — comportement d'une bulle d'air dans un bain liquide en vibration verticale : hydrostatique en référentiel non galiléen, force d'inertie d'entraînement, gaz parfait isotherme, développement au premier ordre et moyennage sur une période, profondeur critique d'enfoncement d'une bulle ;
- **Partie II (Q12–Q15)** — liquide en lévitation sur une couche d'air comprimée, qui se comporte comme un ressort : pulsation propre de la couche liquide et oscillateur harmonique forcé amorti (amplitude complexe) ;
- **Partie III (Q16–Q31)** — stabilité d'une interface liquide-air : ondes de gravité-capillarité à la surface supérieure (énergies cinétique, potentielle de pesanteur, de tension superficielle), effet d'une vibration rapide par l'énergie cinétique moyenne du mouvement rapide, puis stabilité de l'interface inférieure en lévitation ;
- **Partie IV (Q32–Q40)** — équilibre d'un flotteur cylindrique : poussée d'Archimède, petites oscillations verticales, effet de la vibration du récipient, et équilibre stable sous le liquide en lévitation.

L'énoncé demande des réponses courtes, sauf aux questions **10, 17, 23, 24, 25, 28** où une justification est explicitement requise.

## Partie I — Comportement d'une bulle dans un bain en vibration

### Q1
#### Solution
En référentiel galiléen, la relation fondamentale de l'hydrostatique s'écrit $\vec{\nabla}P = \rho_l\vec g$ avec $\vec g = -g\vec e_z$ ($z$ vertical ascendant). En intégrant entre la surface (pression $P_0$) et la profondeur $D$ :

$$P_1 = P_0 + \rho_l g D$$

### Q2
#### Solution
On fait apparaître la longueur caractéristique $H$ définie par :

$$H = \frac{P_0}{\rho_l g}$$

de sorte que :

$$P_1 = P_0\left(1 + \frac{D}{H}\right)$$

Ordre de grandeur : avec $P_0 \approx 1{,}013\times10^5$ Pa, $\rho_l \approx 10^3\ \text{kg/m}^3$ (liquide de masse volumique proche de celle de l'eau) et $g \approx 9{,}81\ \text{m/s}^2$ :

$$H \approx 10{,}3\ \text{m} \approx 10\ \text{m}$$

### Q3
#### Solution
La poussée d'Archimède, résultante des forces de pression exercées par le liquide sur la bulle, est opposée au poids du liquide déplacé. Sa norme vaut

$$F_A = \rho_l V g$$

Elle est verticale ascendante : $\vec F_A = \rho_l V g\,\vec e_z$.

### Q4
#### Solution
Dans le référentiel non galiléen du récipient, animé du mouvement de translation verticale $Z(t) = A\cos\omega t$, tout point matériel de masse $m$ subit la force d'inertie d'entraînement :

$$\vec F_i = -m\,\ddot Z(t)\,\vec e_z$$

Comme $\ddot Z(t) = -A\omega^2\cos\omega t$ :

$$\vec F_i = m A\omega^2\cos(\omega t)\,\vec e_z$$

### Q5
#### Solution
Dans le référentiel du récipient, la résultante des forces volumiques (pesanteur + inertie d'entraînement) vaut, par unité de volume, $-\rho_l\bigl(g+\ddot Z(t)\bigr)\vec e_z$. La loi de l'hydrostatique s'applique alors avec la pesanteur effective $g+\ddot Z(t)$, d'où, à la profondeur $D$ :

$$P(t) = P_1 + \rho_l D\,\ddot Z(t)$$

La poussée d'Archimède sur la bulle de volume $V(t)$ s'en déduit en remplaçant $g$ par $g+\ddot Z(t)$ dans Q3 :

$$\vec F_A(t) = \rho_l V(t)\bigl(g+\ddot Z(t)\bigr)\vec e_z$$

### Q6
#### Solution
La bulle étant assimilée à un gaz parfait isotherme, la loi de Mariotte donne $P(t)V(t) = P_1V_1$, donc :

$$V(t) = \frac{V_1}{1+\dfrac{P(t)-P_1}{P_1}}$$

Au premier ordre en $(P(t)-P_1)/P_1$, hypothèse $|P(t)-P_1|\ll P_1$ :

$$V(t) \approx V_1\left(1-\frac{P(t)-P_1}{P_1}\right) = V_1\left(1-\frac{\rho_l D\,\ddot Z(t)}{P_1}\right)$$

### Q7
#### Solution
On note désormais $F_A=\vec F_A\cdot\vec e_z$ la composante verticale algébrique de la poussée. On multiplie le volume linéarisé de Q6 par $\rho_l(g+\ddot Z)$ sans supposer $\ddot Z$ petit devant $g$.

$$F_A(t) \approx \rho_l V_1 g + \rho_l V_1\ddot Z(t)\left(1-\frac{\rho_l D g}{P_1}\right) - \frac{\rho_l^2 V_1 D}{P_1}\ddot Z(t)^2$$

En moyennant sur une période $2\pi/\omega$, $\langle\ddot Z\rangle = 0$ et il reste :

$$\langle F_A\rangle \approx \rho_l V_1 g - \frac{\rho_l^2 V_1 D}{P_1}\langle\ddot Z^2\rangle$$

La correction au résultat statique de Q3 est bien **proportionnelle à $\langle\ddot Z^2\rangle$** (et négative : la vibration réduit la poussée moyenne). Avec $Z(t) = A\cos\omega t$ :

$$\langle\ddot Z^2\rangle = \frac{A^2\omega^4}{2}$$

### Q8
#### Solution
Le poids de l'air étant négligeable, la bulle s'enfonce si $\langle F_A\rangle<0$. Au seuil, $\langle F_A\rangle=0$, d'où

$$D^* = \frac{P_1 g}{\rho_l\langle\ddot Z^2\rangle}$$

Avec $P_1\approx P_0 = \rho_l g H$ et $\langle\ddot Z^2\rangle = A^2\omega^4/2$, en introduisant le paramètre sans dimension :

$$\gamma = \frac{A\omega^2}{g}$$

on obtient :

$$\boxed{D^* = \frac{2H}{\gamma^2}}$$

### Q9
#### Solution
À la profondeur $D^*$, l'écart relatif de pression vaut au maximum (Q5) :

$$\max_t\frac{|P(t)-P_1|}{P_1} \approx \frac{\rho_l D^* A\omega^2}{P_0} = \frac{2}{\gamma}$$

car $D^* = 2H/\gamma^2$ et $P_0 = \rho_l g H$. L'approximation $|P(t)-P_1|\ll P_1$ se traduit donc par :

$$\boxed{\gamma \gg 1}$$

**Interprétation physique** : l'amplitude d'accélération de la vibration, $A\omega^2$, doit être grande devant $g$ — la vibration du récipient doit être « violente », avec une accélération très supérieure à la pesanteur.

### Q10
#### Solution
La figure 1 donne des profondeurs critiques d'environ $14$ à $25\ \mathrm{mm}$ pour les points expérimentaux. Avec $H\simeq 10\ \mathrm{m}$, le plus grand écart relatif de pression statique vérifie donc

$$\frac{P_1-P_0}{P_0}=\frac{D^*}{H}\lesssim 2{,}5\times 10^{-3}.$$

D'après Q8 et Q9, la variation relative maximale au cours d'une période vaut

$$\max_t\frac{|P(t)-P_1|}{P_1}\simeq\frac{2}{\gamma}=\sqrt{\frac{2D^*}{H}}.$$

Elle est comprise entre environ $5\,\%$ et $7\,\%$.

**Les deux approximations sont justifiées à la profondeur critique $D^*$.**

### Q11
#### Solution
La courbe pointillée de la figure 1, $D^* = c/A^2$ avec $c = 5{,}5$ mm³, s'identifie à l'expression de Q8, $D^* = 2Hg^2/(A^2\omega^4)$, d'où :

$$\omega^4 = \frac{2Hg^2}{c}$$

Avec $H \approx 10{,}3$ m, $g = 9{,}81\ \text{m/s}^2$ et $c = 5{,}5\times10^{-9}\ \text{m}^3$ :

$$\omega \approx 7{,}7\times10^2\ \text{rad/s}$$

$$f = \frac{\omega}{2\pi} \approx 120\ \text{Hz}$$

**Ordre de grandeur de la fréquence des oscillations : $f \sim 10^2$ Hz.**

## Partie II — Liquide en lévitation sur une couche d'air

### Q12
#### Solution
La couche d'air est un gaz parfait isotherme de masse constante : $P\times S(h_a+z) = P_a S h_a$, donc :

$$P(z) = P_a\frac{h_a}{h_a+z} \approx P_a\left(1-\frac{z}{h_a}\right)$$

La variation de pression lorsque l'épaisseur vaut $h_a+z$ ($|z|\ll h_a$) est :

$$\delta P \simeq -\frac{P_a}{h_a}z$$

Au premier ordre, la force de rappel sur le liquide vaut $S\,\delta P$. La couche d'air se comporte comme un ressort de raideur

$$\boxed{k = \frac{P_a S}{h_a}}$$

avec la force de rappel $F = -kz$.

### Q13
#### Solution
Pour un ressort de raideur $k$ supportant une masse $m$, la pulsation propre est $\omega_0 = \sqrt{k/m}$. Ici la masse de la couche liquide est $m = \rho_l S h_l$ et la raideur est $k = P_aS/h_a$ (Q12), d'où :

$$\boxed{\omega_0 = \sqrt{\frac{P_a}{\rho_l h_l h_a}}}$$

### Q14
#### Solution
Dans le référentiel du récipient, le liquide de masse $m$ est soumis à la force de rappel $-kz$, à l'amortissement (temps d'amortissement $Q/\omega_0$, soit un terme $-m(\omega_0/Q)\dot z$) et à la force d'inertie d'entraînement $-m\ddot Z(t)$ :

$$\ddot z + \frac{\omega_0}{Q}\dot z + \omega_0^2 z = A\omega^2\cos\omega t$$

En notation complexe ($z = \mathrm{Re}(\underline z\,e^{i\omega t})$, excitation $\mathrm{Re}(A\omega^2 e^{i\omega t})$) :

$$\underline z\left(\omega_0^2-\omega^2+i\frac{\omega_0\omega}{Q}\right) = A\omega^2$$

Avec $x=\omega/\omega_0$, on obtient pour le déplacement relatif au récipient

$$\underline z=A\,\frac{x^2}{1-x^2+i x/Q}.$$

Le déplacement du liquide dans le laboratoire est $Z+z$. L'amplitude complexe correspondant à la figure 3 est donc

$$\boxed{\underline{A_l}=A+\underline z=A\,\frac{1+i x/Q}{1-x^2+i x/Q}}.$$

### Q15
#### Solution
La courbe pointillée de la figure 3 présente un pic étroit vers $103\ \mathrm{Hz}$, avec un déphasage proche de $-\pi/2$. On peut donc assimiler la fréquence du pic à la fréquence propre $f_0$ à la précision de lecture près.

$$\boxed{\omega_0=2\pi f_0\simeq 6{,}5\times10^2\ \mathrm{rad\,s^{-1}}}$$

À $x=1$, Q14 donne $\underline{A_l}/A=1-iQ$. Le gain du modèle vaut alors $\sqrt{1+Q^2}\simeq 12$ sur la figure, d'où

$$\boxed{Q\simeq 12}$$

## Partie III — Étude de la stabilité d'une interface liquide-air

**III A — Surface supérieure du liquide dans un récipient immobile.**

### Q16
#### Solution
La surface est $z = \zeta(t)\cos kx$ ; sa pente vaut $\partial z/\partial x = -k\zeta\sin kx$, de valeur absolue maximale $k|\zeta|$. La surface est peu inclinée en tout point si cette pente reste très inférieure à 1 à chaque instant :

$$\boxed{k|\zeta(t)| \ll 1}$$

### Q17
#### Solution
Pour le champ (1) donné dans l'énoncé, $v_y=0$ et les deux autres composantes sont

$$v_x(x,z,t) = -\dot\zeta(t)\,e^{kz}\sin kx$$

$$v_z(x,z,t) = \dot\zeta(t)\,e^{kz}\cos kx$$

**Incompressibilité** : $\partial v_x/\partial x + \partial v_z/\partial z = -k\dot\zeta e^{kz}\cos kx + k\dot\zeta e^{kz}\cos kx = 0$.

Les composantes selon $x$ et $z$ du rotationnel sont nulles car $v_y=0$ et le champ est indépendant de $y$. Pour la dernière composante, on trouve

$$\begin{aligned}
(\vec\nabla\times\vec v)_y&=\frac{\partial v_x}{\partial z}-\frac{\partial v_z}{\partial x}\\
&=-k\dot\zeta e^{kz}\sin kx+k\dot\zeta e^{kz}\sin kx=0.
\end{aligned}$$

L'écoulement est donc irrotationnel.

**Conditions aux limites** :
- À la surface $z=\eta(x,t)=\zeta(t)\cos kx$, la condition cinématique est $v_z=\partial_t\eta+v_x\partial_x\eta$. Au premier ordre, le produit est négligeable et on évalue la vitesse en $z=0$. On trouve bien $v_z(x,0,t)=\dot\zeta\cos kx=\partial_t\eta$.
- Au fond $z=-h_l$, $v_z=\dot\zeta\,e^{-kh_l}\cos kx\simeq 0$ car $kh_l\gg 1$ dans l'approximation d'eau profonde.

### Q18
#### Solution
Sur les parois verticales $x=0$ et $x=L_x$, la condition d'imperméabilité impose $v_x = 0$. Comme $v_x \propto \sin kx$ et que la condition est déjà satisfaite en $x=0$, il faut $\sin(kL_x) = 0$ :

$$\boxed{k_n = \frac{n\pi}{L_x}}$$

avec $n\in\mathbb{N}^*$. Le mode uniforme $k=0$ est exclu pour une oscillation, car il ferait varier le volume du liquide.

Sur les parois $y=0$ et $y=L_y$, l'imperméabilité est automatique puisque $v_y=0$.

### Q19
#### Solution
On a $v_x^2+v_z^2 = \dot\zeta^2 e^{2kz}$ (indépendant de $x$). À l'ordre quadratique, on peut intégrer jusqu'au plan de repos $z=0$.

$$E_c(t) = \frac{1}{2}\rho_l\dot\zeta^2 S\int_{-h_l}^{0}e^{2kz}\,dz \approx \frac{\rho_l S}{4k}\dot\zeta^2$$

car $\int_{-h_l}^0 e^{2kz}dz = (1-e^{-2kh_l})/(2k) \approx 1/(2k)$ pour $kh_l\gg1$. Donc :

$$\boxed{E_c(t) = \frac{\rho_l S}{4k}\dot\zeta(t)^2}$$

### Q20
#### Solution
Avec $\eta(x,t)=\zeta(t)\cos kx$, la variation d'énergie dans chaque colonne s'obtient par intégration entre l'ancienne surface et la nouvelle.

$$E_p(t)=\int_S\left(\int_0^\eta \rho_l g z\,dz\right)dS=\frac{\rho_l g}{2}\int_S\eta^2\,dS.$$

Pour les modes de Q18, $\langle\cos^2 kx\rangle=1/2$ sur la surface, d'où

$$\boxed{E_p(t) = \frac{\rho_l g S}{4}\zeta(t)^2}$$

### Q21
#### Solution
Pour une faible pente, l'augmentation d'aire vaut

$$\Delta A=\int_S\left(\sqrt{1+(\partial_x\eta)^2}-1\right)dS\simeq\frac12\int_S(\partial_x\eta)^2\,dS.$$

Or $\partial_x\eta=-k\zeta\sin kx$ et $\langle\sin^2kx\rangle=1/2$. Le coefficient de tension superficielle $\gamma_s$ est l'énergie par unité d'aire créée, donc $E_s=\gamma_s\Delta A$.

$$\boxed{E_s(t) = \frac{\gamma_s k^2 S}{4}\zeta(t)^2}$$

### Q22
#### Solution
En l'absence de dissipation, l'énergie mécanique $E=E_c+E_p+E_s$ se conserve.

$$E = \frac{\rho_l S}{4k}\dot\zeta^2 + \frac{S}{4}\left(\rho_l g + \gamma_s k^2\right)\zeta^2$$

C'est un oscillateur harmonique de masse effective $m_{\rm eff} = \rho_l S/(2k)$ et de raideur effective $k_{\rm eff} = S(\rho_l g+\gamma_s k^2)/2$ ; $\zeta(t)$ varie donc sinusoïdalement avec la pulsation :

$$\Omega^2(k) = \frac{k_{\rm eff}}{m_{\rm eff}} = gk + \frac{\gamma_s}{\rho_l}k^3$$

$$\boxed{\Omega(k) = \sqrt{gk + \frac{\gamma_s}{\rho_l}k^3}}$$

C'est la relation de dispersion des ondes de gravité-capillarité en profondeur grande.

**III B — Surface supérieure du liquide dans un récipient en vibration.**

### Q23
#### Solution
D'après Q8 et Q10, le rapport $\gamma=A\omega^2/g$ est de l'ordre de $30$. L'amplitude $\rho_l A\omega^2$ de la force d'inertie par unité de volume est donc très supérieure au poids volumique $\rho_l g$. Cette comparaison d'amplitudes justifie de négliger la pesanteur pour le mouvement rapide, même si la force d'inertie s'annule deux fois par période.

### Q24
#### Solution
Dans le référentiel du récipient, l'équation d'Euler sans terme convectif ni pesanteur (Q23) s'écrit

$$\rho_l\frac{\partial\vec v}{\partial t} = -\vec{\nabla}P - \rho_l\ddot Z(t)\,\vec e_z$$

La pression $P(x,h(x),t)$ est uniforme sur la surface libre puisque la tension superficielle est négligée. Sa dérivée le long du profil est $\partial_xP+h'\partial_zP=0$. En projetant l'équation sur la tangente $\vec e_x+h'\vec e_z$, on obtient donc

$$\partial_t v_x+h'\partial_t v_z=-\ddot Z\,h'.$$

Pour une surface plane, le liquide reste au repos dans le récipient. L'accélération relative $\partial_t v_z$ est donc du premier ordre en l'amplitude de la déformation. Le produit $h'\partial_t v_z$ est du second ordre. Il reste, au premier ordre, l'équation (2) du sujet.

$$\boxed{\frac{\partial v_x}{\partial t}=-\ddot Z(t)\,\frac{dh}{dx}}$$

### Q25
#### Solution
La composante rapide est de moyenne nulle. À pente fixée, l'intégration de (2) donne, à la surface ramenée à $z=0$ au premier ordre,

$$v_x(x,0,t)=-\dot Z\,h'(x)=\dot Z\,k\zeta\sin kx.$$

Le liquide est incompressible. L'écoulement initialement au repos reste irrotationnel car le second membre de l'équation d'Euler de Q24 est un gradient. On retrouve le mode de Q17 en remplaçant $\dot\zeta$ par $-\dot Z\,k\zeta$. Cette substitution conserve la divergence et le rotationnel nuls ainsi que la décroissance en profondeur. On obtient bien le champ (3).

$$v_x(x,z,t)=\dot Z(t)\,k\zeta\,e^{kz}\sin kx$$

$$v_z(x,z,t)=-\dot Z(t)\,k\zeta\,e^{kz}\cos kx$$

### Q26
#### Solution
On a $v_x^2+v_z^2 = \dot Z^2 k^2\zeta^2 e^{2kz}$, donc l'énergie cinétique instantanée vaut :

$$E_v(t) = \frac{1}{2}\rho_l\dot Z^2 k^2\zeta^2 S\int_{-\infty}^{0}e^{2kz}dz = \frac{\rho_l S k}{4}\zeta^2\dot Z(t)^2$$

En moyennant sur une période, avec $\langle\dot Z^2\rangle = A^2\omega^2/2$ :

$$\boxed{E_v = \frac{\rho_l S k A^2\omega^2}{8}\,\zeta^2}$$

### Q27
#### Solution
Le seul effet du mouvement rapide sur le mouvement lent est l'ajout de $E_v$ à l'énergie mécanique. L'énergie lente s'écrit :

$$E = \frac{\rho_l S}{4k}\dot\zeta^2 + \frac{S}{4}\left(\rho_l g + \gamma_s k^2 + \frac{\rho_l k A^2\omega^2}{2}\right)\zeta^2$$

La raideur effective est augmentée de $\rho_l S k A^2\omega^2/4$, et la relation de dispersion de Q22 devient :

$$\boxed{\Omega^2(k) = gk + \frac{\gamma_s}{\rho_l}k^3 + \frac{A^2\omega^2}{2}k^2}$$

Le mouvement de vibration ajoute à $\Omega^2$ le terme $\frac{1}{2}A^2\omega^2 k^2$.

**III C — Surface inférieure du liquide dans un récipient en vibration.**

### Q28
#### Solution
En III B, le liquide sans ondulation suit le récipient. En lévitation, on se place dans le référentiel en translation avec la couche liquide. La force d'inertie dépend alors de l'accélération de la couche dans le laboratoire. C'est dans ce dernier que la couche oscille avec l'amplitude $A_l$ (Q14).

La pression de l'air reste uniforme le long de l'interface. En passant de la face supérieure à la face inférieure, le champ de vitesse décroît dans le liquide de l'autre côté de l'interface. Cette symétrie conserve le carré de la vitesse et le déphasage disparaît dans la moyenne sur une période. Il suffit donc de **remplacer $A$ par $A_l$** dans Q26.

### Q29
#### Solution
Au voisinage de l'interface inférieure, le liquide occupe la région au-dessus de la surface. Les tranches ajoutées en Q20 sont maintenant retranchées, d'où $E_p=-\rho_l g S\zeta^2/4$. La tension superficielle reste stabilisante. Avec le terme de vibration de Q28, on obtient

$$\boxed{\Omega^2(k) = \frac{\gamma_s}{\rho_l}k^3 + \frac{A_l^2\omega^2}{2}k^2 - gk}$$

### Q30
#### Solution
En négligeant la tension superficielle : $\Omega^2(k) = k\left(\frac{A_l^2\omega^2}{2}k - g\right)$. Les modes autorisés dans le récipient sont $k_n = n\pi/L_x$ (Q18). L'interface est stable si $\Omega^2 > 0$ pour tous les modes, ce qui équivaut à la condition sur le plus petit mode $k_1 = \pi/L_x$ :

$$\frac{A_l^2\omega^2}{2}\cdot\frac{\pi}{L_x} > g$$

soit :

$$\boxed{L^* = \frac{\pi A_l^2\omega^2}{2g}}$$

**L'interface liquide-air inférieure est stable si $L_x < L^*$.**

### Q31
#### Solution
D'après Q30, $L^*$ est proportionnelle à $(\omega A_l)^2$. À amplitude $A$ fixée, il faut donc maximiser le produit de la fréquence par le gain $A_l/A$. Dans la plage de la figure 3, ce produit est maximal au voisinage du pic étroit, vers $103$ à $104\ \mathrm{Hz}$. On choisit donc

$$\boxed{\omega\simeq\omega_0\simeq 6{,}5\times 10^2\ \mathrm{rad\,s^{-1}}}$$

## Partie IV — Équilibre d'un corps flottant

**IV A — Flotteur sur le liquide dans un récipient immobile.**

### Q32
#### Solution
À l'équilibre, la poussée d'Archimède compense le poids du flotteur : $\rho_l s D_0 g = \rho_f s h_0 g$, donc :

$$\boxed{D_0 = h_0\frac{\rho_f}{\rho_l}}$$

### Q33
#### Solution
On écarte le flotteur de $\delta$ vers le haut : le bas du flotteur passe de la profondeur $D_0$ à $D = D_0-\delta$ (avec $\delta < D_0$ pour rester partiellement immergé).

Le travail du poids vaut $W_g = -mg\delta = -\rho_f s h_0 g\delta = -\rho_l s D_0 g\delta$ (avec Q32).

Lorsque la profondeur du bas est $D$, la poussée d'Archimède vaut $\rho_l s D g$ ; son travail pendant le déplacement (qui fait passer $D$ de $D_0$ à $D_0-\delta$) est :

$$W_A = \int_{D_0}^{D_0-\delta}\rho_l s D g\,(-dD) = \rho_l s g D_0\delta - \frac{\rho_l s g}{2}\delta^2$$

Le travail total des forces conservatives vaut $W = W_g+W_A = -\frac{1}{2}\rho_l s g\,\delta^2$, d'où la variation d'énergie potentielle $\Delta E_p = -W$ :

$$\boxed{\Delta E_p = \frac{1}{2}B\delta^2}$$

avec :

$$B = \rho_l g s$$

### Q34
#### Solution
Aux petites oscillations autour de $D_0$, la résultante des forces est $-B\delta$ ; avec $m = \rho_f s h_0 = \rho_l s D_0$ (Q32), le principe fondamental donne $m\ddot\delta = -B\delta$, soit :

$$\begin{aligned}
\omega_f^2 &= \frac{B}{m}\\
&= \frac{\rho_l g s}{\rho_l s D_0}\\
&= \frac{g}{D_0}.
\end{aligned}$$

$$\boxed{\omega_f = \sqrt{\frac{g}{D_0}}}$$

**IV B — Flotteur sur le liquide puis sous le liquide dans un récipient en vibration.**

### Q35
#### Solution
D'après Q5, avec le volume immergé $V(t) = sD(t)$, la poussée d'Archimède instantanée exercée sur le flotteur est :

$$\vec F_A(t) = \rho_l s D(t)\bigl(g+\ddot Z(t)\bigr)\vec e_z$$

### Q36
#### Solution
Dans le référentiel du récipient, le flotteur de masse $m = \rho_f s h_0 = \rho_l s D_0$ subit son poids $-mg$, la force d'inertie d'entraînement $-m\ddot Z$ et la poussée d'Archimède (Q35). Avec $Y$ la cote ascendante du bas du flotteur, la profondeur vaut $D = \text{cste} - Y$, donc $\ddot D = -\ddot Y$. Le principe fondamental selon la verticale ascendante donne :

$$m\ddot Y = -m(g+\ddot Z) + \rho_l s D(g+\ddot Z)$$

d'où, en utilisant $m = \rho_l s D_0$ :

$$\boxed{\ddot D = \frac{\bigl(g+\ddot Z(t)\bigr)(D_0-D)}{D_0}}$$

### Q37
#### Solution
On note $\bar D$ la profondeur moyenne et $\delta=D_0-\bar D$ le déplacement moyen vers le haut (Q33). Puisque $D(t)=\bar D-z(t)$, Q36 donne, à $\bar D$ fixée sur une période,

$$\ddot z=-(g+\ddot Z)\frac{\delta+z}{D_0}.$$

On néglige la pesanteur pour le mouvement rapide (Q23) et on remplace l'immersion par sa moyenne au second membre. Ainsi $\ddot z\simeq-(\delta/D_0)\ddot Z$. La périodicité et la moyenne nulle de $z$ fixent les deux constantes d'intégration.

$$z(t)=\alpha Z(t)$$

$$\boxed{\alpha=-\frac{\delta}{D_0}=\frac{\bar D-D_0}{D_0}}$$

Pour $\delta\ne 0$, on vérifie a posteriori que $\max_t|z|/|\delta|=A/D_0$. Le terme en $z$ négligé devant $\delta$ est donc petit si $A\ll D_0$.

- Si $\bar D=0$, on obtient formellement $\alpha=-1$. Le déplacement rapide $Z+z$ dans le laboratoire s'annule. Cette limite sort du domaine $|z|\ll\bar D$.
- Si $\bar D=D_0$, on a $\alpha=0$ et $z=0$ est solution de l'équation complète. Le flotteur suit le récipient.

### Q38
#### Solution
Dans le référentiel du récipient, l'énergie cinétique du flotteur vaut $E_c(t) = \frac{1}{2}m\dot D^2 = \frac{1}{2}m\dot z^2 = \frac{1}{2}m\alpha^2\dot Z^2$. Moyennée sur une période, avec $\langle\dot Z^2\rangle = A^2\omega^2/2$, $m = \rho_l s D_0$ et $\alpha = (\bar D-D_0)/D_0$ :

$$\boxed{\langle E_c\rangle = \frac{m\alpha^2 A^2\omega^2}{4} = \frac{\rho_l s A^2\omega^2}{4D_0}(\bar D-D_0)^2}$$

### Q39
#### Solution
Comme en Q27, le seul effet du mouvement rapide sur le mouvement lent est l'ajout de $\langle E_c\rangle$ à l'énergie mécanique. L'énergie lente du flotteur s'écrit :

$$E = \frac{1}{2}m\dot{\bar D}^2 + \frac{1}{2}\rho_l g s(\bar D-D_0)^2 + \frac{\rho_l s A^2\omega^2}{4D_0}(\bar D-D_0)^2$$

La raideur effective vaut $k_{\rm eff} = \rho_l s g + \rho_l s A^2\omega^2/(2D_0)$, d'où la pulsation modifiée des petites oscillations :

$$\omega'^2 = \frac{k_{\rm eff}}{m} = \frac{g}{D_0} + \frac{A^2\omega^2}{2D_0^2}$$

$$\boxed{\omega'^2 = \omega_f^2 + \frac{A^2\omega^2}{2D_0^2} = \omega_f^2\left(1+\frac{A^2\omega^2}{2gD_0}\right)}$$

La vibration augmente la pulsation des petites oscillations du flotteur (effet raidisseur).

### Q40
#### Solution
Dans le référentiel qui suit la couche liquide, on note $x$ la hauteur immergée du flotteur sous l'interface inférieure. Quand le flotteur monte, $x$ augmente. Sans vibration, la composante ascendante de la résultante vaut $\rho_l s g(x-D_0)$, d'où, à une constante près,

$$E_p=-\frac12\rho_l s g(x-D_0)^2.$$

L'équilibre en $x=D_0$ est donc instable en statique. Notons $Z_l$ le déplacement de la couche dans le laboratoire et $x$ l'immersion moyenne sur une période. Comme en Q37, la composante rapide de l'accélération du flotteur par rapport à la couche vaut $(x-D_0)\ddot Z_l/D_0$ au premier ordre. On retrouve donc l'énergie de Q38 avec l'amplitude $A_l$ de Q28.

$$E_v = \frac{\rho_l s A_l^2\omega^2}{4D_0}(x-D_0)^2$$

L'équilibre en $x = D_0$ est stable si la raideur totale est positive, ce qui impose

$$\frac{A_l^2\omega^2}{2D_0} > g$$

soit $D_0 < A_l^2\omega^2/(2g)$. Avec $D_0 = h_0\rho_f/\rho_l$ (Q32), la condition sur la hauteur du flotteur est :

$$\boxed{h_0 < \frac{\rho_l}{\rho_f}\,\frac{A_l^2\omega^2}{2g}}$$

**Position d'équilibre** : le flotteur flotte sous l'interface inférieure, son sommet immergé dans le liquide sur la longueur $D_0 = h_0\rho_f/\rho_l$ — la même fraction immergée $\rho_f/\rho_l$ que dans la flottaison ordinaire, mais la tête en bas.

**Commentaire** — La photographie montre deux bateaux de quelques centimètres, l'un à la surface supérieure et l'autre sous le liquide, quille en haut et voile vers le bas. À l'équilibre, la poussée moyenne est dirigée vers le haut dans les deux cas et compense le poids. La vibration stabilise l'interface inférieure (Q30) et assure le rappel du flotteur inversé si sa hauteur est inférieure au seuil calculé.

## Bilan

- **Hydrostatique en référentiel non galiléen** : on ajoute la force d'inertie d'entraînement $-m\ddot Z\vec e_z$ ; la pression devient $P(t) = P_1+\rho_l D\ddot Z(t)$ et la poussée d'Archimède $\rho_l V(t)(g+\ddot Z(t))$ (Q4–Q5).
- Gaz parfait isotherme, développement au premier ordre, puis moyennage sur une période ($\langle\ddot Z\rangle=0$, $\langle\ddot Z^2\rangle = A^2\omega^4/2$) : la poussée moyenne est réduite, et la profondeur critique d'enfoncement d'une bulle vaut $D^* = 2H/\gamma^2$ avec $\gamma = A\omega^2/g \gg 1$ et $H = P_0/(\rho_l g) \approx 10$ m (Q6–Q9).
- La fréquence de vibration se déduit de la loi $D^* = c/A^2$ : $f \sim 10^2$ Hz (Q10–Q11).
- **Couche d'air comme ressort** : raideur $k = P_aS/h_a$, pulsation propre $\omega_0 = \sqrt{P_a/(\rho_l h_l h_a)}$. Le liquide se déplace de $Z+z$ dans le laboratoire, avec $\underline{A_l}=A(1+ix/Q)/(1-x^2+ix/Q)$. La figure 3 donne $\omega_0\simeq 650\ \mathrm{rad\,s^{-1}}$ et $Q\simeq 12$ (Q12–Q15).
- **Ondes de surface** : énergies $E_c = \rho_l S\dot\zeta^2/(4k)$, $E_p = \rho_l g S\zeta^2/4$, $E_s = \gamma_s k^2S\zeta^2/4$ ; dispersion $\Omega^2 = gk+\gamma_s k^3/\rho_l$ (Q16–Q22).
- Une vibration rapide ajoute à $\Omega^2$ le terme $\frac{1}{2}A^2\omega^2k^2$, issu de l'énergie cinétique moyenne du mouvement rapide (Q23–Q27). Pour l'interface inférieure, le terme de pesanteur change de signe et, sans tension superficielle, la stabilité exige $L_x < L^* = \pi A_l^2\omega^2/(2g)$. Dans la plage étudiée, $L^*$ est maximale près de $\omega_0$ (Q28–Q31).
- **Flotteur** : $D_0 = h_0\rho_f/\rho_l$, $B = \rho_l g s$, $\omega_f = \sqrt{g/D_0}$ (Q32–Q34).
- Sous vibration, $z = \alpha Z$ avec $\alpha = (\bar D-D_0)/D_0$, énergie cinétique moyenne $\rho_l s A^2\omega^2(\bar D-D_0)^2/(4D_0)$, pulsation modifiée $\omega'^2 = g/D_0 + A^2\omega^2/(2D_0^2)$ (Q35–Q39).
- Équilibre stable **sous** le liquide en lévitation si $h_0 < (\rho_l/\rho_f)A_l^2\omega^2/(2g)$, à l'immersion $D_0 = h_0\rho_f/\rho_l$ (Q40).
