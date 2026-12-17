# X PC — Physique A 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d9e65f74489e4ff90ef737b33a2dc9b1af07fc5#diff-f7ba2775ab114affc648c913183276319822218ee40f1186c45a5306edd21bd6) |

## Présentation du sujet

Épreuve de Physique A (épreuve n° 3, code XE) du concours d'admission 2022 de l'École polytechnique — ESPCI, filière PC, le mardi 26 avril 2022, durée 4 h, **calculatrices non autorisées**. Le sujet, « Flotter sous un liquide en lévitation », retrace l'article d'Apffel, Novkoski, Eddi et Fort (ESPCI, Nature 2020) : une vibration verticale du récipient peut stabiliser une poche d'air sous une couche de liquide, et un flotteur peut alors flotter « la tête en bas » à l'interface inférieure.

**Découpage et notions mobilisées** — 40 questions en quatre parties :

- **Partie I (Q1–Q11)** — bulle d'air dans un bain en vibration verticale : hydrostatique en référentiel non galiléen (force d'inertie d'entraînement), gaz parfait isotherme, développement au premier ordre, moyennage sur une période, profondeur critique d'enfoncement d'une bulle ;
- **Partie II (Q12–Q15)** — liquide en lévitation sur une couche d'air comprimée, qui se comporte comme un ressort : pulsation propre de la couche liquide, oscillateur harmonique forcé amorti, amplitude complexe et résonance ;
- **Partie III (Q16–Q31)** — stabilité d'une interface liquide-air : ondes de gravité-capillarité à la surface supérieure (énergies cinétique, potentielle de pesanteur, de tension superficielle, relation de dispersion), effet d'une vibration rapide via l'énergie cinétique moyenne du mouvement rapide, stabilité de l'interface inférieure en lévitation ;
- **Partie IV (Q32–Q40)** — équilibre d'un flotteur cylindrique : poussée d'Archimède, énergie potentielle $\frac{1}{2}B\delta^2$, petites oscillations, effet de la vibration, équilibre stable sous le liquide en lévitation.

**Consignes** : réponses courtes attendues, sauf aux questions **10, 17, 23, 24, 25, 28** où l'énoncé demande explicitement une justification.

**Difficulté et gestion du temps** : 4 h pour 40 questions, soit environ 6 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions très rapides (Q1–Q3, Q6, Q12–Q13, Q19–Q22, Q32–Q33) rapportent des points sûrs ; les justifications longues (Q10, Q17, Q23–Q25, Q28) se préparent au brouillon en deux ou trois phrases. **Questions abordables à ne pas laisser passer** : Q1–Q3, Q6–Q9, Q12–Q14, Q16, Q19–Q22, Q26–Q27, Q30, Q32–Q34, Q37–Q40 (les dernières enchaînent des résultats déjà établis).

## Partie I — Comportement d'une bulle dans un bain en vibration

Cette partie établit le mécanisme de base : dans le référentiel du récipient en vibration, la force d'inertie d'entraînement modifie la pression hydrostatique, donc la poussée d'Archimède ; moyennée sur une période, celle-ci est réduite, ce qui peut faire s'enfoncer une bulle au-delà d'une profondeur critique.

**Rappel de cours** : dans un référentiel non galiléen en translation d'accélération $\vec a_e$, tout point de masse $m$ subit la force d'inertie d'entraînement $-m\vec a_e$ ; l'hydrostatique se généralise en $\vec{\nabla}P = \rho_l(\vec g - \vec a_e)$.

Gaz parfait isotherme (loi de Mariotte) : $PV = \text{cste}$. Pour $Z(t) = A\cos\omega t$ : $\ddot Z = -A\omega^2\cos\omega t$, $\langle\ddot Z\rangle = 0$ et $\langle\ddot Z^2\rangle = A^2\omega^4/2$ sur une période.

### Q1
> [!INDICATION]
> Rappeler la relation fondamentale de l'hydrostatique dans le référentiel galiléen (le récipient et le liquide sont immobiles).

> [!INDICATION]
> Projeter sur la verticale ascendante et intégrer entre la surface libre (pression $P_0$) et la profondeur $D$.

#### Solution
Avec $\vec g=-g\vec e_z$, la relation $\vec{\nabla}P=\rho_l\vec g$ donne $dP/dz=-\rho_l g$. On intègre de la surface ($z=0$, $P=P_0$) jusqu'à $z=-D$.

$$P_1 = P_0 + \rho_l g D$$

### Q2
> [!INDICATION]
> Factoriser $P_0$ dans le résultat de Q1. À quelle profondeur la surpression hydrostatique atteint-elle $P_0$ ?

> [!INDICATION]
> Ordre de grandeur : $P_0 \sim 10^5$ Pa, $\rho_l \sim 10^3\ \text{kg/m}^3$ (liquide voisin de l'eau), $g \sim 10\ \text{m/s}^2$.

#### Solution
On définit la longueur caractéristique :

$$H = \frac{P_0}{\rho_l g}$$

de sorte que :

$$P_1 = P_0\left(1 + \frac{D}{H}\right)$$

Ordre de grandeur : $H \approx 1{,}013\times10^5/(10^3\times9{,}81) \approx 10{,}3\ \text{m} \approx 10\ \text{m}$.

### Q3
> [!INDICATION]
> Comparer la poussée au poids du liquide qui occuperait le volume de la bulle. Quel est le sens de chacune de ces forces ?

#### Solution
La poussée est opposée au poids du liquide déplacé. Sa norme vaut

$$F_A = \rho_l V g$$

Elle est verticale ascendante, de vecteur $\vec F_A = \rho_l V g\,\vec e_z$.

### Q4
> [!INDICATION]
> Relier la force d'inertie d'entraînement à l'accélération du récipient.

> [!INDICATION]
> Dériver deux fois $Z(t) = A\cos\omega t$.

#### Solution
$$\vec F_i = -m\,\ddot Z(t)\,\vec e_z$$

et comme $\ddot Z(t) = -A\omega^2\cos\omega t$ :

$$\vec F_i = m A\omega^2\cos(\omega t)\,\vec e_z$$

> [!METHODE]
> Dans un référentiel non galiléen en translation, on « ajoute » la force d'inertie d'entraînement à toutes les forces réelles, puis on applique les théorèmes usuels.

### Q5
> [!INDICATION]
> Dans le référentiel du récipient, quelles sont les forces volumiques par unité de volume (pesanteur + inertie d'entraînement) ?

> [!INDICATION]
> L'hydrostatique se généralise avec la pesanteur effective : intégrer $dP/dz$. Exprimer le résultat avec $P_1$.

> [!INDICATION]
> Pour la poussée d'Archimède : reprendre Q3 en remplaçant $g$ par la pesanteur effective.

#### Solution
Par unité de volume, la résultante vaut $-\rho_l(g+\ddot Z(t))\vec e_z$, d'où $dP/dz = -\rho_l(g+\ddot Z)$ et, à la profondeur $D$ :

$$P(t) = P_1 + \rho_l D\,\ddot Z(t)$$

La poussée d'Archimède sur la bulle de volume $V(t)$ :

$$\vec F_A(t) = \rho_l V(t)\bigl(g+\ddot Z(t)\bigr)\vec e_z$$

### Q6
> [!INDICATION]
> La bulle est un gaz parfait isotherme : écrire la loi de Mariotte entre l'état $(P_1,V_1)$ et l'état $(P(t),V(t))$.

> [!INDICATION]
> Développer $1/(1+u)$ au premier ordre en $u = (P(t)-P_1)/P_1$, puis remplacer $P(t)-P_1$ par son expression (Q5).

#### Solution
$P(t)V(t) = P_1V_1$ donne :

$$V(t) = \frac{V_1}{1+\dfrac{P(t)-P_1}{P_1}}$$

Au premier ordre en $(P(t)-P_1)/P_1$ (hypothèse $|P(t)-P_1|\ll P_1$) :

$$V(t) \approx V_1\left(1-\frac{P(t)-P_1}{P_1}\right) = V_1\left(1-\frac{\rho_l D\,\ddot Z(t)}{P_1}\right)$$

### Q7
> [!INDICATION]
> Injecter le résultat de Q6 dans l'expression de Q5 et développer le produit.

> [!INDICATION]
> Moyenne sur une période : que valent $\langle\ddot Z\rangle$ et $\langle\ddot Z^2\rangle$ ?

> [!INDICATION]
> Identifier la correction au résultat statique : elle doit être proportionnelle à $\langle\ddot Z^2\rangle$.

#### Solution
On note désormais $F_A=\vec F_A\cdot\vec e_z$ la composante verticale algébrique de la poussée. On multiplie le volume linéarisé de Q6 par $\rho_l(g+\ddot Z)$ sans supposer $\ddot Z$ petit devant $g$.

$$F_A(t) \approx \rho_l V_1 g + \rho_l V_1\ddot Z(t)\left(1-\frac{\rho_l D g}{P_1}\right) - \frac{\rho_l^2 V_1 D}{P_1}\ddot Z(t)^2$$

En moyennant ($\langle\ddot Z\rangle = 0$) :

$$\langle F_A\rangle \approx \rho_l V_1 g - \frac{\rho_l^2 V_1 D}{P_1}\langle\ddot Z^2\rangle$$

avec $\langle\ddot Z^2\rangle = A^2\omega^4/2$. La correction est bien proportionnelle à $\langle\ddot Z^2\rangle$, et négative.

### Q8
> [!INDICATION]
> En négligeant le poids de l'air, quel changement de signe marque le seuil d'enfoncement ?

> [!INDICATION]
> Utiliser $P_1\approx P_0 = \rho_l g H$ et $\langle\ddot Z^2\rangle = A^2\omega^4/2$.

> [!INDICATION]
> Faire apparaître le paramètre sans dimension $\gamma = A\omega^2/g$.

#### Solution
Le poids de l'air étant négligeable, la bulle s'enfonce si $\langle F_A\rangle<0$. Au seuil, $\langle F_A\rangle=0$, d'où

$$D^* = \frac{P_1 g}{\rho_l\langle\ddot Z^2\rangle}$$

Avec $P_1\approx P_0 = \rho_l g H$ :

$$\gamma = \frac{A\omega^2}{g}$$

$$\boxed{D^* = \frac{2H}{\gamma^2}}$$

### Q9
> [!INDICATION]
> À la profondeur $D^*$, évaluer le maximum de $|P(t)-P_1|$ (Q5) et le diviser par $P_1 \approx P_0$.

> [!INDICATION]
> Simplifier avec $D^* = 2H/\gamma^2$ et $P_0 = \rho_l g H$ : quel rapport simple obtient-on ?

> [!INDICATION]
> Traduire $|P-P_1|\ll P_1$ en condition sur $\gamma$, puis interpréter : que faut-il sur $A\omega^2$ par rapport à $g$ ?

#### Solution
$$\max_t\frac{|P(t)-P_1|}{P_1} \approx \frac{\rho_l D^* A\omega^2}{P_0} = \frac{2}{\gamma}$$

L'approximation se traduit par :

$$\boxed{\gamma \gg 1}$$

Interprétation : l'amplitude d'accélération $A\omega^2$ doit être grande devant $g$ — la vibration doit être violente.

### Q10
> [!INDICATION]
> Lire sur l'axe vertical de la figure 1 la plage des profondeurs critiques mesurées.

> [!INDICATION]
> Comparer $D^*$ à $H \approx 10$ m pour l'approximation $P_1\approx P_0$.

> [!INDICATION]
> Éliminer $\gamma$ entre Q8 et Q9 pour estimer l'écart relatif maximal à partir de $D^*/H$.

#### Solution
La figure 1 donne des profondeurs critiques d'environ $14$ à $25\ \mathrm{mm}$ pour les points expérimentaux. Avec $H\simeq 10\ \mathrm{m}$, le plus grand écart relatif de pression statique vérifie donc

$$\frac{P_1-P_0}{P_0}=\frac{D^*}{H}\lesssim 2{,}5\times 10^{-3}.$$

D'après Q8 et Q9, la variation relative maximale au cours d'une période vaut

$$\max_t\frac{|P(t)-P_1|}{P_1}\simeq\frac{2}{\gamma}=\sqrt{\frac{2D^*}{H}}.$$

Elle est comprise entre environ $5\,\%$ et $7\,\%$.

**Conclusion : les deux approximations sont justifiées à la profondeur $D^*$.**

### Q11
> [!INDICATION]
> Comparer les coefficients de $1/A^2$ dans la loi $D^*=c/A^2$ de la figure 1 et dans le résultat de Q8.

> [!INDICATION]
> En déduire $\omega$, puis $f=\omega/(2\pi)$.

#### Solution
$c = 2Hg^2/\omega^4$, donc :

$$\omega^4 = \frac{2Hg^2}{c}$$

Avec $H\approx10{,}3$ m, $g = 9{,}81\ \text{m/s}^2$, $c = 5{,}5\times10^{-9}\ \text{m}^3$ : $\omega \approx 7{,}7\times10^2\ \text{rad/s}$, soit :

$$f = \frac{\omega}{2\pi} \approx 120\ \text{Hz}$$

**Ordre de grandeur : $f \sim 10^2$ Hz.**

## Partie II — Liquide en lévitation sur une couche d'air

Cette partie modélise la couche d'air comprimée sous le poids du liquide comme un ressort pneumatique, puis étudie la réponse forcée de la couche liquide lorsque le récipient vibre : c'est un oscillateur harmonique amorti, excité par la force d'inertie d'entraînement.

**Rappel de cours** — Pour l'oscillateur amorti forcé d'équation $\ddot z+(\omega_0/Q)\dot z+\omega_0^2 z=(F_0/m)\cos\omega t$, l'amplitude complexe est $\underline z=(F_0/m)/(\omega_0^2-\omega^2+i\omega_0\omega/Q)$. Si $Q\gg 1$, la résonance est proche de $\omega_0$ et la largeur du pic à $-3\ \mathrm{dB}$ vaut environ $\omega_0/Q$.

Pour un gaz parfait à masse et température fixées, $PV=\text{cste}$.

### Q12
> [!INDICATION]
> La couche d'air garde une masse constante à température constante : écrire $P\times(\text{volume}) = \text{cste}$ entre l'état d'équilibre et l'état où l'épaisseur vaut $h_a+z$.

> [!INDICATION]
> Linéariser en $z/h_a$ ($|z|\ll h_a$) pour obtenir la variation de pression $\delta P$.

> [!INDICATION]
> Comment relier la variation de pression à celle de la force sur le liquide ? Reconnaître une force de rappel et donner la raideur.

#### Solution
$P\,S(h_a+z) = P_a S h_a$ donne :

$$P(z) = P_a\frac{h_a}{h_a+z} \approx P_a\left(1-\frac{z}{h_a}\right)$$

La variation de pression est :

$$\delta P \simeq -\frac{P_a}{h_a}z$$

Au premier ordre, la force de rappel sur le liquide (surface $S$) vaut $S\,\delta P = -kz$ avec

$$\boxed{k = \frac{P_a S}{h_a}}$$

> [!METHODE]
> Pour de petites variations d'épaisseur, une couche de gaz parfait enfermée à température constante se comporte comme un ressort de raideur $P S/h$, où $P$ et $h$ sont les valeurs à l'équilibre.

### Q13
> [!INDICATION]
> Rappeler comment la pulsation propre d'un oscillateur dépend de sa masse et de la raideur du ressort.

> [!INDICATION]
> Quelle est la masse de la couche liquide ? Quelle est la raideur du ressort d'air (Q12) ?

#### Solution
Avec $m = \rho_l S h_l$ et $k = P_aS/h_a$ :

$$\omega_0 = \sqrt{\frac{k}{m}}$$

$$\boxed{\omega_0 = \sqrt{\frac{P_a}{\rho_l h_l h_a}}}$$

### Q14
> [!INDICATION]
> Écrire l'équation du mouvement de la couche liquide dans le référentiel du récipient : force de rappel, amortissement (temps $Q/\omega_0$), force d'inertie d'entraînement $-m\ddot Z$.

> [!INDICATION]
> Passer en notation complexe avec $z = \mathrm{Re}(\underline z e^{i\omega t})$ et résoudre pour l'amplitude complexe.

> [!INDICATION]
> Poser $x = \omega/\omega_0$. Comment passer du déplacement relatif au déplacement de la couche par rapport au laboratoire ?

#### Solution
$$\ddot z + \frac{\omega_0}{Q}\dot z + \omega_0^2 z = -\ddot Z = A\omega^2\cos\omega t$$

En complexe :

$$\underline z\left(\omega_0^2-\omega^2+i\frac{\omega_0\omega}{Q}\right) = A\omega^2$$

Avec $x=\omega/\omega_0$, on obtient pour le déplacement relatif au récipient

$$\underline z=A\,\frac{x^2}{1-x^2+i x/Q}.$$

Le déplacement du liquide dans le laboratoire est $Z+z$. L'amplitude complexe correspondant à la figure 3 est donc

$$\boxed{\underline{A_l}=A+\underline z=A\,\frac{1+i x/Q}{1-x^2+i x/Q}}.$$

> [!PIEGE]
> Le terme d'excitation est $-\ddot Z=+A\omega^2\cos\omega t$. On additionne les amplitudes complexes avant de prendre le module $A_l=|\underline{A_l}|$. À basse fréquence, le liquide suit le support alors que le déplacement relatif tend vers zéro.

### Q15
> [!INDICATION]
> Lire l'abscisse du pic de la courbe pointillée et vérifier que la phase y est proche de $-\pi/2$. Quelle est l'unité de l'axe horizontal ?

> [!INDICATION]
> Évaluer le module du gain de Q14 pour $x=1$ et le comparer à la hauteur du pic.

#### Solution
La courbe pointillée de la figure 3 présente un pic étroit vers $103\ \mathrm{Hz}$, avec un déphasage proche de $-\pi/2$. On peut donc assimiler la fréquence du pic à la fréquence propre $f_0$ à la précision de lecture près.

$$\boxed{\omega_0=2\pi f_0\simeq 6{,}5\times10^2\ \mathrm{rad\,s^{-1}}}$$

À $x=1$, Q14 donne $\underline{A_l}/A=1-iQ$. Le gain du modèle vaut alors $\sqrt{1+Q^2}\simeq 12$ sur la figure, d'où

$$\boxed{Q\simeq 12}$$

Les points expérimentaux atteignent un gain voisin de $13$ vers $104\ \mathrm{Hz}$. La valeur de $Q$ lue sur le modèle confirme que l'amortissement est faible.

## Partie III — Étude de la stabilité d'une interface liquide-air

Cette partie passe des bilans d'énergie à la stabilité d'une interface : on quantifie d'abord les ondes de gravité-capillarité à la surface supérieure d'un liquide au repos (Q16–Q22), puis l'effet d'une vibration rapide, qui ajoute à l'énergie mécanique l'énergie cinétique moyenne du mouvement rapide (Q23–Q27), enfin on applique le résultat à l'interface inférieure en lévitation, où la contribution de la pesanteur à la variation d’énergie change de signe (Q28–Q31).

**Rappel de cours** — L'énergie potentielle de pesanteur d'un élément de masse $dm$ à la cote $z$ vaut $gz\,dm$. Le coefficient de tension superficielle $\gamma_s$ mesure l'énergie nécessaire pour créer une unité d'aire d'interface.

Pour un fluide parfait, l'équation d'Euler s'écrit $\rho(\partial\vec v/\partial t + (\vec v\cdot\vec\nabla)\vec v) = -\vec\nabla P + \rho\vec g$ dans le laboratoire. Dans le référentiel du récipient en translation, on ajoute la force d'inertie par unité de volume. Sur une paroi fixe dans ce référentiel, la vitesse normale relative à la paroi est nulle.

**III A — Surface supérieure du liquide dans un récipient immobile.**

### Q16
> [!INDICATION]
> La pente de la surface en un point est $\partial z/\partial x$ ; à quelle condition sa valeur absolue maximale est-elle très inférieure à 1 ?

#### Solution
La surface est $z = \zeta(t)\cos kx$, de pente $-k\zeta\sin kx$, de valeur absolue maximale $k|\zeta|$. La surface est peu inclinée en tout point si, à chaque instant :

$$\boxed{k|\zeta(t)| \ll 1}$$

### Q17
> [!INDICATION]
> Vérifier l'incompressibilité ($\partial v_x/\partial x + \partial v_z/\partial z = 0$) et l'irrotationnalité ($\partial v_z/\partial x = \partial v_x/\partial z$) du champ (1).

> [!INDICATION]
> Écrire la vitesse verticale de la surface et comparer à $v_z$ en $z=0$ au premier ordre.

> [!INDICATION]
> Condition au fond : que vaut $e^{-kh_l}$ lorsque $h_l$ est grande devant les autres longueurs ?

#### Solution
Pour le champ (1) donné dans l'énoncé, $v_y=0$ et les deux autres composantes sont

$$v_x(x,z,t) = -\dot\zeta(t)\,e^{kz}\sin kx$$

$$v_z(x,z,t) = \dot\zeta(t)\,e^{kz}\cos kx$$

Incompressibilité : $\partial v_x/\partial x + \partial v_z/\partial z = -k\dot\zeta e^{kz}\cos kx + k\dot\zeta e^{kz}\cos kx = 0$.

Les composantes selon $x$ et $z$ du rotationnel sont nulles car $v_y=0$ et le champ est indépendant de $y$. Pour la dernière composante, on trouve

$$\begin{aligned}
(\vec\nabla\times\vec v)_y&=\frac{\partial v_x}{\partial z}-\frac{\partial v_z}{\partial x}\\
&=-k\dot\zeta e^{kz}\sin kx+k\dot\zeta e^{kz}\sin kx=0.
\end{aligned}$$

L'écoulement est donc irrotationnel.

Conditions aux limites :
- À la surface $z=\eta(x,t)=\zeta(t)\cos kx$, la condition cinématique est $v_z=\partial_t\eta+v_x\partial_x\eta$. Au premier ordre, le produit est négligeable et on évalue la vitesse en $z=0$. On trouve bien $v_z(x,0,t)=\dot\zeta\cos kx=\partial_t\eta$.
- Au fond $z=-h_l$, $v_z=\dot\zeta\,e^{-kh_l}\cos kx\simeq 0$ car $kh_l\gg 1$ dans l'approximation d'eau profonde.

### Q18
> [!INDICATION]
> Sur les parois verticales $x = 0$ et $x = L_x$, l'imperméabilité impose $v_x = 0$.

> [!INDICATION]
> Quelles valeurs de $k$ annulent $\sin kx$ en $x = L_x$ ?

#### Solution
Il faut $\sin(kL_x) = 0$ :

$$\boxed{k_n = \frac{n\pi}{L_x}}$$

avec $n\in\mathbb{N}^*$. Le mode uniforme $k=0$ est exclu pour une oscillation, car il ferait varier le volume du liquide.

Sur les parois $y=0$ et $y=L_y$, l'imperméabilité est automatique puisque $v_y=0$.

> [!METHODE]
> Pour les modes étudiés ici, indépendants de $y$, les parois imposent $k_n = n\pi/L_x$. On retrouvera cette quantification en Q30.

### Q19
> [!INDICATION]
> Calculer d'abord $v_x^2+v_z^2$ : dépend-il de $x$ ?

> [!INDICATION]
> Intégrer $e^{2kz}$ sur la profondeur (de $-h_l$ à 0, avec $kh_l\gg1$), puis multiplier par la surface $S$ et $\frac{1}{2}\rho_l\dot\zeta^2$.

#### Solution
$v_x^2+v_z^2 = \dot\zeta^2 e^{2kz}$. L'intégrande étant déjà quadratique en l'amplitude, on peut s'arrêter à $z=0$ et négliger ensuite $e^{-2kh_l}$ en eau profonde.

$$E_c(t) = \frac{1}{2}\rho_l\dot\zeta^2 S\int_{-h_l}^{0}e^{2kz}dz = \frac{1}{2}\rho_l\dot\zeta^2 S\cdot\frac{1-e^{-2kh_l}}{2k}$$

$$\boxed{E_c(t) = \frac{\rho_l S}{4k}\dot\zeta(t)^2}$$

### Q20
> [!INDICATION]
> Pour une colonne de base $dS$, intégrer l'énergie de pesanteur entre les cotes $0$ et $\eta(x,t)$, même si $\eta$ est négatif.

> [!INDICATION]
> Calculer $\langle\cos^2kx\rangle$ sur la surface $[0,L_x]\times[0,L_y]$.

#### Solution
Dans chaque colonne, $\int_0^\eta \rho_l g z\,dz=\rho_l g\eta^2/2$ est la variation d'énergie par unité d'aire horizontale. Avec $\eta=\zeta\cos kx$ et $\langle\cos^2kx\rangle=1/2$ pour les modes de Q18, on obtient

$$E_p(t) = \frac{1}{2}\rho_l g\,\zeta^2 S\cdot\frac{1}{2}$$

$$\boxed{E_p(t) = \frac{\rho_l g S}{4}\zeta(t)^2}$$

### Q21
> [!INDICATION]
> Quelle est la longueur d'un élément de profil de projections $dx$ et $d\eta$ ? Utiliser la faible pente pour développer la racine carrée.

> [!INDICATION]
> Calculer $\partial_x\eta$ pour $\eta=\zeta\cos kx$, puis $\langle\sin^2kx\rangle$. Relier l'énergie de surface à l'augmentation d'aire.

#### Solution
Sur une bande de largeur $dx$, le profil a pour longueur $\sqrt{1+(\partial_x\eta)^2}\,dx$. Au premier ordre non nul, l'excès relatif de longueur vaut $(\partial_x\eta)^2/2$. Comme $\partial_x\eta=-k\zeta\sin kx$ et $\langle\sin^2kx\rangle=1/2$, on obtient

$$\Delta A\simeq\frac{1}{2}\int_S(\partial_x\eta)^2\,dS=\frac{k^2\zeta^2 S}{4}.$$

La variation d'énergie est $E_s=\gamma_s\Delta A$, soit

$$\boxed{E_s(t) = \frac{\gamma_s k^2 S}{4}\zeta(t)^2}$$

### Q22
> [!INDICATION]
> Écrire $E = E_c+E_p+E_s$ sous la forme $\frac{1}{2}m_{\rm eff}\dot\zeta^2 + \frac{1}{2}k_{\rm eff}\zeta^2$ et identifier $m_{\rm eff}$ et $k_{\rm eff}$.

> [!INDICATION]
> En déduire la pulsation $\Omega = \sqrt{k_{\rm eff}/m_{\rm eff}}$ : c'est la relation de dispersion des ondes de surface.

#### Solution
$$E = \frac{\rho_l S}{4k}\dot\zeta^2 + \frac{S}{4}(\rho_l g + \gamma_s k^2)\zeta^2$$

En l'absence de dissipation, la conservation de $E$ donne, par dérivation, $m_{\rm eff}\ddot\zeta+k_{\rm eff}\zeta=0$ pour une oscillation. On reconnaît un mouvement sinusoïdal avec $m_{\rm eff}=\rho_l S/(2k)$ et $k_{\rm eff}=S(\rho_l g+\gamma_s k^2)/2$.

$$\Omega^2(k) = \frac{k_{\rm eff}}{m_{\rm eff}} = gk + \frac{\gamma_s}{\rho_l}k^3$$

$$\boxed{\Omega(k) = \sqrt{gk + \frac{\gamma_s}{\rho_l}k^3}}$$

**III B — Surface supérieure du liquide dans un récipient en vibration.**

### Q23
> [!INDICATION]
> Quelle condition sur $\gamma = A\omega^2/g$ a été établie en Q9 ?

> [!INDICATION]
> Dans le référentiel du récipient, comparer l'amplitude de la force d'inertie d'entraînement par unité de volume ($\rho_l A\omega^2$) au poids par unité de volume ($\rho_l g$).

#### Solution
D'après Q8 et Q10, le rapport $\gamma=A\omega^2/g$ est de l'ordre de $30$. L'amplitude $\rho_l A\omega^2$ de la force d'inertie par unité de volume est donc très supérieure au poids volumique $\rho_l g$. Cette comparaison d'amplitudes justifie de négliger la pesanteur pour le mouvement rapide, même si la force d'inertie s'annule deux fois par période.

### Q24
> [!INDICATION]
> Équation d'Euler dans le référentiel du récipient, sans terme convectif et sans pesanteur (Q23) : écrire les deux composantes.

> [!INDICATION]
> À la surface libre $z = h(x)$, la pression est constante : dériver $P(x,h(x)) = P_{\rm atm}$ le long de la surface.

> [!INDICATION]
> Projeter l'équation sur une tangente à la surface pour éliminer la pression. Quel terme est du second ordre en la déformation ?

#### Solution
Dans le référentiel du récipient, l'équation d'Euler sans terme convectif ni pesanteur (Q23) s'écrit

$$\rho_l\frac{\partial\vec v}{\partial t} = -\vec{\nabla}P - \rho_l\ddot Z(t)\,\vec e_z$$

La pression $P(x,h(x),t)$ est uniforme sur la surface libre puisque la tension superficielle est négligée. Sa dérivée le long du profil est $\partial_xP+h'\partial_zP=0$. En projetant l'équation sur la tangente $\vec e_x+h'\vec e_z$, on obtient donc

$$\partial_t v_x+h'\partial_t v_z=-\ddot Z\,h'.$$

Pour une surface plane, le liquide reste au repos dans le récipient. L'accélération relative $\partial_t v_z$ est donc du premier ordre en l'amplitude de la déformation. Le produit $h'\partial_t v_z$ est du second ordre. Il reste, au premier ordre, l'équation (2) du sujet.

$$\boxed{\frac{\partial v_x}{\partial t}=-\ddot Z(t)\,\frac{dh}{dx}}$$

### Q25
> [!INDICATION]
> Intégrer l'équation (2) par rapport au temps : que vaut $v_x$ à la surface ?

> [!INDICATION]
> Retrouver dans le champ de Q17 la même dépendance horizontale. Quelle quantité faut-il substituer à $\dot\zeta$ ?

> [!INDICATION]
> En déduire $v_z$ par incompressibilité, et vérifier (2) à la surface.

#### Solution
La composante rapide est de moyenne nulle. À pente fixée, l'intégration de (2) donne, à la surface ramenée à $z=0$ au premier ordre,

$$v_x(x,0,t)=-\dot Z\,h'(x)=\dot Z\,k\zeta\sin kx.$$

Le liquide est incompressible. L'écoulement initialement au repos reste irrotationnel car le second membre de l'équation d'Euler de Q24 est un gradient. On retrouve le mode de Q17 en remplaçant $\dot\zeta$ par $-\dot Z\,k\zeta$. Cette substitution conserve la divergence et le rotationnel nuls ainsi que la décroissance en profondeur. On obtient bien le champ (3).

$$v_x(x,z,t)=\dot Z(t)\,k\zeta\,e^{kz}\sin kx$$

$$v_z(x,z,t)=-\dot Z(t)\,k\zeta\,e^{kz}\cos kx$$

On peut aussi poser $v_x=u(z,t)\sin kx$ et $v_z=w(z,t)\cos kx$. L'incompressibilité et l'irrotationnalité donnent respectivement $\partial_z w=-ku$ et $\partial_z u=-kw$.

Ainsi $\partial_z^2 u=k^2 u$, et seule la solution proportionnelle à $e^{kz}$ décroît lorsque $z\to-\infty$.

### Q26
> [!INDICATION]
> Avec le champ (3), calculer $v_x^2+v_z^2$, puis l'énergie cinétique instantanée (intégrale sur le volume, $S = L_xL_y$).

> [!INDICATION]
> Moyenne sur une période : que vaut $\langle\dot Z^2\rangle$ ?

#### Solution
$v_x^2+v_z^2 = \dot Z^2 k^2\zeta^2 e^{2kz}$, donc :

$$E_v(t) = \frac{1}{2}\rho_l\dot Z^2 k^2\zeta^2 S\cdot\frac{1}{2k} = \frac{\rho_l S k}{4}\zeta^2\dot Z^2$$

Avec $\langle\dot Z^2\rangle = A^2\omega^2/2$ :

$$\boxed{E_v = \frac{\rho_l S k A^2\omega^2}{8}\,\zeta^2}$$

### Q27
> [!INDICATION]
> Comme en Q22, écrire l'énergie lente totale en ajoutant $E_v$ aux énergies de Q19–Q21.

> [!INDICATION]
> Nouvelle raideur effective, donc nouvelle pulsation : quel terme la vibration ajoute-t-elle à $\Omega^2$ ?

#### Solution
$$E = \frac{\rho_l S}{4k}\dot\zeta^2 + \frac{S}{4}\left(\rho_l g + \gamma_s k^2 + \frac{\rho_l k A^2\omega^2}{2}\right)\zeta^2$$

La raideur effective est augmentée de $\rho_l S k A^2\omega^2/4$, d'où :

$$\boxed{\Omega^2(k) = gk + \frac{\gamma_s}{\rho_l}k^3 + \frac{A^2\omega^2}{2}k^2}$$

> [!METHODE]
> L'énoncé admet que l'énergie cinétique moyenne du mouvement rapide s'ajoute à l'énergie du mouvement lent. Ici $E_v$ est proportionnelle à $k\zeta^2$ et la masse effective à $1/k$, d'où la correction en $k^2$ dans $\Omega^2$. On retrouvera cette méthode en Q38–Q40.

**III C — Surface inférieure du liquide dans un récipient en vibration.**

### Q28
> [!INDICATION]
> Quel référentiel suit la translation d'ensemble de la couche liquide ? Quelle accélération détermine la force d'inertie dans ce référentiel ?

> [!INDICATION]
> Que devient le carré de la vitesse si le liquide occupe l'autre côté de l'interface ?

> [!INDICATION]
> Le déphasage entre liquide et support intervient-il dans une moyenne sur une période entière ?

#### Solution
En III B, le liquide sans ondulation suit le récipient. En lévitation, on se place dans le référentiel en translation avec la couche liquide. La force d'inertie dépend alors de l'accélération de la couche dans le laboratoire. C'est dans ce dernier que la couche oscille avec l'amplitude $A_l$ (Q14).

La pression de l'air reste uniforme le long de l'interface. En passant de la face supérieure à la face inférieure, le champ de vitesse décroît dans le liquide de l'autre côté de l'interface. Cette symétrie conserve le carré de la vitesse et le déphasage disparaît dans la moyenne sur une période. Il suffit donc de **remplacer $A$ par $A_l$** dans Q26.

### Q29
> [!INDICATION]
> Comment changent les bornes de l'intégrale de Q20 lorsque le liquide est au-dessus de l'interface ?

> [!INDICATION]
> Appliquer Q27 avec $A\to A_l$.

#### Solution
L'inversion des bornes de l'intégrale de Q20 donne $E_p=-\rho_l g S\zeta^2/4$. Les énergies cinétique et de surface gardent leur signe. Avec Q28, la relation de dispersion devient

$$\boxed{\Omega^2(k) = \frac{\gamma_s}{\rho_l}k^3 + \frac{A_l^2\omega^2}{2}k^2 - gk}$$

Sans vibration, seuls les modes tels que $\gamma_s k^2<\rho_l g$ ont $\Omega^2<0$ et croissent exponentiellement si leur composante croissante est excitée.

### Q30
> [!INDICATION]
> Sans tension superficielle, pour quelles valeurs de $k$ a-t-on $\Omega^2(k) > 0$ ?

> [!INDICATION]
> Les modes autorisés sont quantifiés (Q18) : le plus petit est $k_1 = \pi/L_x$. À quelle condition sur $L_x$ tous les modes sont-ils stables ?

#### Solution
$\Omega^2(k) = k\left(\frac{A_l^2\omega^2}{2}k - g\right) > 0$ exige $k > 2g/(A_l^2\omega^2)$. Tous les modes $k_n = n\pi/L_x$ sont stables si le plus petit vérifie la condition, soit $\pi/L_x > 2g/(A_l^2\omega^2)$ :

$$\boxed{L^* = \frac{\pi A_l^2\omega^2}{2g}}$$

**L'interface inférieure est stable si $L_x < L^*$.**

### Q31
> [!INDICATION]
> À amplitude $A$ fixée, quel produit de deux grandeurs faut-il maximiser dans l'expression de $L^*$ de Q30 ?

> [!INDICATION]
> Utiliser les deux axes de la courbe de gain pour estimer où ce produit est maximal. Convertir la fréquence en pulsation.

#### Solution
D'après Q30, $L^*$ est proportionnelle à $(\omega A_l)^2$. À amplitude $A$ fixée, il faut donc maximiser le produit de la fréquence par le gain $A_l/A$. Dans la plage de la figure 3, ce produit est maximal au voisinage du pic étroit, vers $103$ à $104\ \mathrm{Hz}$. On choisit donc

$$\boxed{\omega\simeq\omega_0\simeq 6{,}5\times 10^2\ \mathrm{rad\,s^{-1}}}$$

Le maximum du gain et celui de $\omega A_l$ peuvent être décalés. La figure ne permet pas de les distinguer avec précision.

## Partie IV — Équilibre d'un corps flottant

Dernière partie : on applique tout ce qui précède au flotteur cylindrique. En référentiel immobile d'abord (équilibre, raideur, petites oscillations), puis sous vibration (mouvement rapide $z = \alpha Z$, énergie cinétique moyenne, pulsation modifiée), et enfin dans le liquide en lévitation, où le flotteur peut flotter sous l'interface inférieure.

**Rappel de cours** : poussée d'Archimède $\rho_l V_{\text{immergé}}g$ ; équilibre d'un flotteur : poussée = poids ; petites oscillations autour de l'équilibre : $m\ddot\delta = -B\delta$, $\omega = \sqrt{B/m}$. En référentiel non galiléen, remplacer $g$ par $g+\ddot Z$ dans la poussée. Énergie cinétique moyenne d'un mouvement rapide : $\langle\frac{1}{2}m\dot z^2\rangle$.

**IV A — Flotteur sur le liquide dans un récipient immobile.**

### Q32
> [!INDICATION]
> À l'équilibre, poussée d'Archimède = poids : le volume immergé est $sD_0$.

#### Solution
$\rho_l s D_0 g = \rho_f s h_0 g$, donc :

$$\boxed{D_0 = h_0\frac{\rho_f}{\rho_l}}$$

### Q33
> [!INDICATION]
> Pour un déplacement $\delta$ vers le haut, quel est le signe du travail du poids ? Utiliser Q32 pour éliminer la masse.

> [!INDICATION]
> Travail de la poussée d'Archimède : lorsque la profondeur du bas est $D$, la poussée vaut $\rho_l s D g$ ; intégrer quand $D$ passe de $D_0$ à $D_0-\delta$.

> [!INDICATION]
> $\Delta E_p = -W_{\rm total}$ : mettre sous la forme $\frac{1}{2}B\delta^2$ et identifier $B$.

#### Solution
Le travail du poids est $W_g=-mg\delta=-\rho_l s D_0 g\delta$ d'après Q32. Pour la poussée, le déplacement élémentaire vers le haut est $-dD$. On obtient

$$W_A = \int_{D_0}^{D_0-\delta}\rho_l s D g\,(-dD) = \rho_l s g D_0\delta - \frac{\rho_l s g}{2}\delta^2$$

Bilan : $W = -\frac{1}{2}\rho_l s g\delta^2$, donc :

$$\boxed{\Delta E_p = \frac{1}{2}B\delta^2}$$

avec :

$$B = \rho_l g s$$

> [!PIEGE]
> Ne pas oublier que la poussée d'Archimède varie pendant le déplacement (elle dépend de $D$) : son travail n'est pas simplement $\rho_l s D_0 g\delta$, d'où le terme en $\delta^2$ après compensation du terme linéaire.

### Q34
> [!INDICATION]
> Petites oscillations : $m\ddot\delta = -B\delta$ avec $m = \rho_f s h_0$.

> [!INDICATION]
> Réécrire la masse à l'aide de Q32 pour ne faire intervenir que $g$ et $D_0$ dans la pulsation.

#### Solution
$$\begin{aligned}
\omega_f^2 &= \frac{B}{m}\\
&= \frac{\rho_l g s}{\rho_l s D_0}\\
&= \frac{g}{D_0}.
\end{aligned}$$

$$\boxed{\omega_f = \sqrt{\frac{g}{D_0}}}$$

**IV B — Flotteur sur le liquide puis sous le liquide dans un récipient en vibration.**

### Q35
> [!INDICATION]
> Reprendre Q5 : le volume immergé du flotteur à l'instant $t$ est $V(t) = sD(t)$.

#### Solution
$$\vec F_A(t) = \rho_l s D(t)\bigl(g+\ddot Z(t)\bigr)\vec e_z$$

### Q36
> [!INDICATION]
> Bilan des forces sur le flotteur dans le référentiel du récipient : poids, force d'inertie d'entraînement, poussée d'Archimède (Q35).

> [!INDICATION]
> Relier $\ddot D$ à l'accélération $\ddot Y$ du flotteur ($D = \text{cste}-Y$) ; utiliser $m = \rho_l s D_0$ (Q32) pour simplifier.

#### Solution
$m\ddot Y = -m(g+\ddot Z) + \rho_l s D(g+\ddot Z)$ et $\ddot D = -\ddot Y$, donc :

$$\boxed{\ddot D = \frac{\bigl(g+\ddot Z(t)\bigr)(D_0-D)}{D_0}}$$

### Q37
> [!INDICATION]
> Écrire $D(t)=\bar D-z(t)$ comme dans le sujet. Négliger la pesanteur pour le mouvement rapide et figer l'immersion au second membre de Q36.

> [!INDICATION]
> Utiliser $\delta=D_0-\bar D$ (Q33). Quelles conditions sur la perturbation éliminent les deux constantes d'intégration ?

> [!INDICATION]
> Discuter les cas limites $\bar D = 0$ et $\bar D = D_0$ : que fait le flotteur dans chaque cas ?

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
> [!INDICATION]
> Dans le référentiel du récipient, comment relier la vitesse du flotteur à $\dot Z$ à l'aide de Q37 ?

> [!INDICATION]
> Moyenne sur une période : $\langle\dot Z^2\rangle = A^2\omega^2/2$ ; exprimer le résultat avec $\bar D$, $D_0$, $m$ ou $\rho_l s D_0$.

#### Solution
Comme $\dot D=-\dot z=-\alpha\dot Z$, le signe de $\alpha$ disparaît dans l'énergie cinétique.

$$\langle E_c\rangle = \frac{1}{2}m\alpha^2\frac{A^2\omega^2}{2}$$

$$\boxed{\langle E_c\rangle = \frac{m\alpha^2 A^2\omega^2}{4} = \frac{\rho_l s A^2\omega^2}{4D_0}(\bar D-D_0)^2}$$

### Q39
> [!INDICATION]
> Comme en Q27, ajouter $\langle E_c\rangle$ à l'énergie lente (qui contient déjà $\frac{1}{2}\rho_l g s(\bar D-D_0)^2$ de Q33).

> [!INDICATION]
> Identifier la nouvelle raideur effective $k_{\rm eff}$ et en déduire la pulsation à l'aide de la masse du flotteur.

#### Solution
$$E = \frac{1}{2}m\dot{\bar D}^2 + \frac{1}{2}\rho_l g s(\bar D-D_0)^2 + \frac{\rho_l s A^2\omega^2}{4D_0}(\bar D-D_0)^2$$

$k_{\rm eff} = \rho_l s g + \rho_l s A^2\omega^2/(2D_0)$, d'où :

$$\omega'^2 = \frac{k_{\rm eff}}{m} = \frac{g}{D_0} + \frac{A^2\omega^2}{2D_0^2}$$

$$\boxed{\omega'^2 = \omega_f^2 + \frac{A^2\omega^2}{2D_0^2} = \omega_f^2\left(1+\frac{A^2\omega^2}{2gD_0}\right)}$$

La vibration augmente la pulsation des petites oscillations (effet raidisseur).

### Q40
> [!INDICATION]
> Dans quel référentiel étudier le flotteur pour reprendre le raisonnement de Q37 et Q38 ? Utiliser Q28.

> [!INDICATION]
> Énergie potentielle statique d'un flotteur sous l'interface inférieure (immergé sur $x$) : quel signe a le terme en $(x-D_0)^2$ ? (configuration instable sans vibration)

> [!INDICATION]
> Ajouter l'énergie cinétique moyenne du mouvement rapide. À quelle condition sur $h_0$ la raideur totale est-elle positive ?

#### Solution
Dans le référentiel qui suit la couche liquide, on note $x$ la hauteur immergée du flotteur sous l'interface inférieure. Quand le flotteur monte, $x$ augmente. Sans vibration, la composante ascendante de la résultante vaut $\rho_l s g(x-D_0)$, d'où, à une constante près,

$$E_p=-\frac12\rho_l s g(x-D_0)^2.$$

L'équilibre en $x=D_0$ est donc instable en statique. Notons $Z_l$ le déplacement de la couche dans le laboratoire et $x$ l'immersion moyenne sur une période. Comme en Q37, la composante rapide de l'accélération du flotteur par rapport à la couche vaut $(x-D_0)\ddot Z_l/D_0$ au premier ordre. On retrouve donc l'énergie de Q38 avec l'amplitude $A_l$ de Q28.

$$E_v = \frac{\rho_l s A_l^2\omega^2}{4D_0}(x-D_0)^2$$

L'équilibre en $x = D_0$ est stable si la raideur totale est positive, ce qui impose

$$\frac{A_l^2\omega^2}{2D_0} > g$$

soit $D_0 < A_l^2\omega^2/(2g)$, c'est-à-dire, avec $D_0 = h_0\rho_f/\rho_l$ :

$$\boxed{h_0 < \frac{\rho_l}{\rho_f}\,\frac{A_l^2\omega^2}{2g}}$$

**Position d'équilibre** : le flotteur flotte sous l'interface inférieure, son sommet immergé sur la longueur $D_0 = h_0\rho_f/\rho_l$ — la même fraction immergée que dans la flottaison ordinaire, mais la tête en bas.

**Commentaire** — La photographie montre deux bateaux de quelques centimètres, l'un à la surface supérieure et l'autre sous le liquide, quille en haut et voile vers le bas. À l'équilibre, la poussée moyenne est dirigée vers le haut dans les deux cas et compense le poids. La vibration stabilise l'interface inférieure (Q30) et assure le rappel du flotteur inversé si sa hauteur est inférieure au seuil calculé.

## Bilan

**Méthodes à retenir**

- **Référentiel non galiléen** : ajouter la force d'inertie d'entraînement $-m\ddot Z\vec e_z$ ; l'hydrostatique et la poussée d'Archimède se lisent avec la pesanteur effective $g+\ddot Z$ (Q4–Q5, Q35–Q36).
- **Moyennage sur une période** d'un mouvement sinusoïdal : $\langle\ddot Z\rangle = 0$, $\langle\ddot Z^2\rangle = A^2\omega^4/2$, $\langle\dot Z^2\rangle = A^2\omega^2/2$ ; la poussée moyenne sur une bulle est réduite d'un terme $\propto\langle\ddot Z^2\rangle$, d'où $D^* = 2H/\gamma^2$ (Q6–Q9).
- **Ressort pneumatique** : couche d'air isotherme de raideur $P_aS/h_a$. Distinguer le déplacement relatif $z$ du déplacement $Z+z$ dans le laboratoire, d'amplitude complexe $\underline{A_l}=A(1+ix/Q)/(1-x^2+ix/Q)$ (Q12–Q15).
- **Ondes de surface par bilan d'énergie** : $E_c$, $E_p$, $E_s$ en $\zeta^2$ et $\dot\zeta^2$ → dispersion $\Omega^2 = gk+\gamma_s k^3/\rho_l$ (Q16–Q22).
- **Vibration rapide** : ajouter l'énergie cinétique moyenne du mouvement rapide → terme $\frac{1}{2}A^2\omega^2k^2$ dans $\Omega^2$ (Q23–Q27).
- Sans tension superficielle, l'interface inférieure est stable si $L_x < L^* = \pi A_l^2\omega^2/(2g)$. Dans la plage étudiée, $L^*$ est maximale près de $\omega_0$ (Q28–Q31).
- **Flotteur** : $D_0 = h_0\rho_f/\rho_l$, $B = \rho_l g s$, $\omega_f = \sqrt{g/D_0}$.
- Sous vibration, $z = \alpha Z$ avec $\alpha = (\bar D-D_0)/D_0$, $\omega'^2 = g/D_0 + A^2\omega^2/(2D_0^2)$.
- Équilibre stable sous le liquide en lévitation si $h_0 < (\rho_l/\rho_f)A_l^2\omega^2/(2g)$ (Q32–Q40).

**Prérequis à revoir** : hydrostatique et référentiels non galiléens, loi de Mariotte, oscillateur harmonique forcé amorti (amplitude complexe, résonance, facteur de qualité), équation d'Euler, énergies cinétique/potentielle/de surface d'une onde, quantification des modes dans un récipient, poussée d'Archimède et stabilité d'un flotteur.

**Questions classiques transposables à d'autres sujets** : Q7 (moyenne de $\ddot Z^2$), Q8–Q9 (profondeur critique, paramètre $\gamma$), Q14 (amplitude complexe d'un oscillateur forcé), Q19–Q22 (dispersion des ondes de surface par l'énergie), Q26–Q27 (énergie cinétique moyenne d'un mouvement rapide, effet Kapitza), Q30 (stabilité d'interface et longueur critique), Q37 (mouvement rapide $z=\alpha Z$), Q39–Q40 (pulsation modifiée, équilibre inversé).
