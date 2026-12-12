# X PC — Physique A 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique A (épreuve n° 3, code XE) du concours d'admission 2022 de l'École polytechnique — ESPCI, filière PC, le mardi 26 avril 2022, durée 4 h, **calculatrices non autorisées**. Le sujet, « Flotter sous un liquide en lévitation », retrace l'article d'Apfel, Novkoski, Eddi et Fort (ESPCI, Nature 2020) : une vibration verticale du récipient peut stabiliser une poche d'air sous une couche de liquide, et un flotteur peut alors flotter « la tête en bas » à l'interface inférieure.

**Découpage et notions mobilisées** — 40 questions en quatre parties :

- **Partie I (Q1–Q11)** — bulle d'air dans un bain en vibration verticale : hydrostatique en référentiel non galiléen (force d'inertie d'entraînement), gaz parfait isotherme, développement au premier ordre, moyennage sur une période, profondeur critique d'enfoncement d'une bulle ;
- **Partie II (Q12–Q15)** — liquide en lévitation sur une couche d'air comprimée, qui se comporte comme un ressort : pulsation propre de la couche liquide, oscillateur harmonique forcé amorti, amplitude complexe et résonance ;
- **Partie III (Q16–Q31)** — stabilité d'une interface liquide-air : ondes de gravité-capillarité à la surface supérieure (énergies cinétique, potentielle de pesanteur, de tension superficielle, relation de dispersion), effet d'une vibration rapide via l'énergie cinétique moyenne du mouvement rapide, stabilité de l'interface inférieure en lévitation (configuration de type Rayleigh–Taylor inversée) ;
- **Partie IV (Q32–Q40)** — équilibre d'un flotteur cylindrique : poussée d'Archimède, énergie potentielle $\frac{1}{2}B\varepsilon^2$, petites oscillations, effet de la vibration, équilibre stable sous le liquide en lévitation.

**Consignes** : réponses courtes attendues, sauf aux questions **10, 17, 23, 24, 25, 28** où l'énoncé demande explicitement une justification.

**Difficulté et gestion du temps** : 4 h pour 40 questions, soit environ 6 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions très rapides (Q1–Q3, Q6, Q12–Q13, Q19–Q22, Q32–Q33) rapportent des points sûrs ; les justifications longues (Q10, Q17, Q23–Q25, Q28) se préparent au brouillon en deux ou trois phrases. **Questions abordables à ne pas laisser passer** : Q1–Q3, Q6–Q9, Q12–Q14, Q16, Q19–Q22, Q26–Q27, Q30, Q32–Q34, Q37–Q40 (les dernières enchaînent des résultats déjà établis).

**Limite de la source** : extraction textuelle du sujet ; les figures 1, 2 et 3 sont des images non lisibles. Pour les questions qui s'y appuient (Q10, Q11, Q15, Q31), la méthode est donnée et la réponse déductible du texte de l'énoncé est indiquée.

## Partie I — Comportement d'une bulle dans un bain en vibration

Cette partie établit le mécanisme de base : dans le référentiel du récipient en vibration, la force d'inertie d'entraînement modifie la pression hydrostatique, donc la poussée d'Archimède ; moyennée sur une période, celle-ci est réduite, ce qui peut faire s'enfoncer une bulle au-delà d'une profondeur critique.

**Rappel de cours** : dans un référentiel non galiléen en translation d'accélération $\vec a_e$, tout point de masse $m$ subit la force d'inertie d'entraînement $-m\vec a_e$ ; l'hydrostatique se généralise en $\vec{\nabla}P = \rho_l(\vec g - \vec a_e)$. Gaz parfait isotherme (loi de Mariotte) : $PV = \text{cste}$. Pour $Z(t) = A\cos\omega t$ : $\ddot Z = -A\omega^2\cos\omega t$, $\langle\ddot Z\rangle = 0$ et $\langle\ddot Z^2\rangle = A^2\omega^4/2$ sur une période.

### Q1
> [!INDICATION]
> Rappeler la relation fondamentale de l'hydrostatique dans le référentiel galiléen (le récipient et le liquide sont immobiles).

> [!INDICATION]
> Projeter sur la verticale ascendante et intégrer entre la surface libre (pression $P_0$) et la profondeur $D$.

#### Solution
$\vec{\nabla}P = \rho_l\vec g$ avec $\vec g = -g\vec e_z$, donc $dP/dz = -\rho_l g$ ; entre la surface ($z=0$, $P=P_0$) et la profondeur $D$ ($z=-D$) :

$$P_1 = P_0 + \rho_l g D$$

### Q2
> [!INDICATION]
> Mettre $P_1$ sous la forme $P_0(1+D/H)$ : quelle expression de $H$ fait apparaître la comparaison entre $P_0$ et $\rho_l g D$ ?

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
> La poussée d'Archimède est la résultante des forces de pression du liquide sur la bulle : c'est le poids du volume de liquide déplacé.

#### Solution
En norme :

$$F_A = \rho_l V g$$

verticale ascendante : $\vec F_A = \rho_l V g\,\vec e_z$.

### Q4
> [!INDICATION]
> Définition de la force d'inertie d'entraînement dans un référentiel en translation : $-m\vec a_e$, avec $\vec a_e = \ddot Z(t)\vec e_z$.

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
$$F_A(t) \approx \rho_l V_1 g + \rho_l V_1\ddot Z(t)\left(1-\frac{\rho_l D g}{P_1}\right) - \frac{\rho_l^2 V_1 D}{P_1}\ddot Z(t)^2$$

En moyennant ($\langle\ddot Z\rangle = 0$) :

$$\langle F_A\rangle = \rho_l V_1 g - \frac{\rho_l^2 V_1 D}{P_1}\langle\ddot Z^2\rangle$$

avec $\langle\ddot Z^2\rangle = A^2\omega^4/2$. La correction est bien proportionnelle à $\langle\ddot Z^2\rangle$, et négative.

### Q8
> [!INDICATION]
> La bulle s'enfonce quand la poussée moyenne ne compense plus son poids (négligeable pour de l'air) : écrire $\langle F_A\rangle = 0$ et isoler $D^*$.

> [!INDICATION]
> Utiliser $P_1\approx P_0 = \rho_l g H$ et $\langle\ddot Z^2\rangle = A^2\omega^4/2$.

> [!INDICATION]
> Faire apparaître le paramètre sans dimension $\Gamma = A\omega^2/g$.

#### Solution
$\langle F_A\rangle = 0$ donne :

$$D^* = \frac{P_1 g}{\rho_l\langle\ddot Z^2\rangle}$$

Avec $P_1\approx P_0 = \rho_l g H$ :

$$\Gamma = \frac{A\omega^2}{g}$$

$$\boxed{D^* = \frac{2H}{\Gamma^2}}$$

### Q9
> [!INDICATION]
> À la profondeur $D^*$, évaluer le maximum de $|P(t)-P_1|$ (Q5) et le diviser par $P_1 \approx P_0$.

> [!INDICATION]
> Simplifier avec $D^* = 2H/\Gamma^2$ et $P_0 = \rho_l g H$ : quel rapport simple obtient-on ?

> [!INDICATION]
> Traduire $|P-P_1|\ll P_1$ en condition sur $\Gamma$, puis interpréter : que faut-il sur $A\omega^2$ par rapport à $g$ ?

#### Solution
$$\frac{|P(t)-P_1|}{P_1} \approx \frac{\rho_l D^* A\omega^2}{P_0} = \frac{2}{\Gamma}$$

L'approximation se traduit par :

$$\boxed{\Gamma \gg 1}$$

Interprétation : l'amplitude d'accélération $A\omega^2$ doit être grande devant $g$ — la vibration doit être violente.

### Q10
> [!INDICATION]
> Quelle est l'ordre de grandeur de $D^*$ d'après la légende de la figure 1 ($D^* = c/A^2$, $c = 5{,}5$ mm³) pour les amplitudes usuelles (mm–cm) ?

> [!INDICATION]
> Comparer $D^*$ à $H \approx 10$ m pour l'approximation $P_1\approx P_0$.

> [!INDICATION]
> Pour l'autre approximation, reprendre le résultat de Q9 ($2/\Gamma$) et estimer $\Gamma$ à l'aide de $c = 2Hg^2/\omega^4$ (Q11) : que vaut $\Gamma^2 = 2HA^2/c$ ?

#### Solution
Justification demandée. Pour $A$ de l'ordre du mm au cm, $D^* = c/A^2$ est de l'ordre du mm au cm.

- $P_1\approx P_0$ : $D^*/H \lesssim 10^{-3} \ll 1$ → **justifiée**.
- $|P(t)-P_1|\ll P_1$ : le rapport vaut $2/\Gamma$ ; or $\Gamma^2 = 2HA^2/c \gtrsim 3{,}6\times10^3$ pour $A\gtrsim1$ mm, donc $\Gamma\gg1$ et $2/\Gamma\ll1$ → **justifiée**.

**Conclusion : les deux approximations sont justifiées à la profondeur $D^*$.**

### Q11
> [!INDICATION]
> Identifier la constante $c$ de la courbe pointillée ($D^* = c/A^2$) à l'expression $2Hg^2/(A^2\omega^4)$ de Q8.

> [!INDICATION]
> En déduire $\omega$, puis $f = \omega/2\pi$.

#### Solution
$c = 2Hg^2/\omega^4$, donc :

$$\omega^4 = \frac{2Hg^2}{c}$$

Avec $H\approx10{,}3$ m, $g = 9{,}81\ \text{m/s}^2$, $c = 5{,}5\times10^{-9}\ \text{m}^3$ : $\omega \approx 7{,}7\times10^2\ \text{rad/s}$, soit :

$$f = \frac{\omega}{2\pi} \approx 120\ \text{Hz}$$

**Ordre de grandeur : $f \sim 10^2$ Hz.**

## Partie II — Liquide en lévitation sur une couche d'air

Cette partie modélise la couche d'air comprimée sous le poids du liquide comme un ressort pneumatique, puis étudie la réponse forcée de la couche liquide lorsque le récipient vibre : c'est un oscillateur harmonique amorti, excité par la force d'inertie d'entraînement.

**Rappel de cours** : oscillateur harmonique amorti forcé : $\ddot z + \frac{\omega_0}{Q}\dot z + \omega_0^2 z = F_0\cos\omega t/m$ ; amplitude complexe $\underline z = \frac{F_0/m}{\omega_0^2-\omega^2+i\omega_0\omega/Q}$ ; résonance en amplitude près de $\omega_0$, facteur de qualité $Q$ = hauteur du pic $\approx Q$, largeur $\Delta\omega = \omega_0/Q$. Gaz parfait isotherme : $PV = \text{cste}$ à masse et température fixées.

### Q12
> [!INDICATION]
> La couche d'air garde une masse constante à température constante : écrire $P\times(\text{volume}) = \text{cste}$ entre l'état d'équilibre et l'état où l'épaisseur vaut $h_a+z$.

> [!INDICATION]
> Linéariser en $z/h_a$ ($|z|\ll h_a$) pour obtenir la variation de pression $\Delta P$.

> [!INDICATION]
> La force sur le liquide vaut $\Delta P\times S$ : reconnaître une force de rappel de ressort et donner la raideur.

#### Solution
$P\,S(h_a+z) = P_a S h_a$ donne :

$$P(z) = P_a\frac{h_a}{h_a+z} \approx P_a\left(1-\frac{z}{h_a}\right)$$

La variation de pression est :

$$\Delta P = -\frac{P_a}{h_a}z$$

La force de rappel sur le liquide (surface $S$) vaut $\Delta P\times S = -kz$ avec :

$$\boxed{k = \frac{P_a S}{h_a}}$$

> [!METHODE]
> Une couche de gaz enfermée à température constante se comporte comme un ressort de raideur $P S/h$ : c'est le « ressort pneumatique ».

### Q13
> [!INDICATION]
> Pulsation propre d'un ressort de raideur $k$ supportant une masse $m$ : $\omega_0 = \sqrt{k/m}$.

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
> Poser $x = \omega/\omega_0$ et mettre le résultat sous forme réduite.

#### Solution
$$\ddot z + \frac{\omega_0}{Q}\dot z + \omega_0^2 z = -\ddot Z = A\omega^2\cos\omega t$$

En complexe :

$$\underline z\left(\omega_0^2-\omega^2+i\frac{\omega_0\omega}{Q}\right) = A\omega^2$$

Avec $x = \omega/\omega_0$ :

$$\boxed{\underline{A_l} = A\,\frac{x^2}{1-x^2+i\dfrac{x}{Q}}}$$

> [!PIEGE]
> Le terme d'excitation est $-\ddot Z = +A\omega^2\cos\omega t$ (et non $-A\omega^2$) : c'est l'opposé de l'accélération du support qui entraîne le liquide. Le module de $A_l$ vaut $A x^2/\sqrt{(1-x^2)^2+x^2/Q^2}$.

### Q15
> [!INDICATION]
> Sur la courbe d'amplitude de la figure 3, où se situe la résonance ? Quel déphasage (figure du bas) caractérise la résonance ?

> [!INDICATION]
> Comment obtient-on $Q$ : hauteur du pic, ou largeur du pic ($\Delta\omega = \omega_0/Q$) ?

#### Solution
- **Pulsation propre** $\omega_0$ : position du pic de $A_l/A$ sur la figure 3 (déphasage $-90°$ entre liquide et support à la résonance) ;
- **Facteur de qualité** $Q$ : hauteur du pic, $A_l/A \approx Q$ à la résonance, ou largeur du pic $\Delta\omega = \omega_0/Q$.

Les valeurs numériques sont des lectures graphiques sur la figure 3, image non lisible dans la source textuelle : méthode donnée, limite signalée dans la revue.

## Partie III — Étude de la stabilité d'une interface liquide-air

Cette partie passe des bilans d'énergie à la stabilité d'une interface : on quantifie d'abord les ondes de gravité-capillarité à la surface supérieure d'un liquide au repos (Q16–Q22), puis l'effet d'une vibration rapide, qui ajoute à l'énergie mécanique l'énergie cinétique moyenne du mouvement rapide (Q23–Q27), enfin on applique le résultat à l'interface inférieure en lévitation, où la pesanteur change de signe (Q28–Q31).

**Rappel de cours** : pour une surface $z = \eta(x,t)$ peu inclinée, $\Delta E_p = \frac{1}{2}\rho_l g\int\eta^2 dS$ et $\Delta E_s = \sigma\Delta A = \frac{\sigma}{2}\int(\partial\eta/\partial x)^2 dS$. Équation d'Euler : $\rho(\partial\vec v/\partial t + (\vec v\cdot\vec\nabla)\vec v) = -\vec\nabla P + \rho\vec g$ (+ force d'inertie dans un référentiel non galiléen). Relation de dispersion des ondes de gravité-capillarité en eau profonde : $\Omega^2 = gk + \sigma k^3/\rho_l$. Condition d'imperméabilité sur une paroi verticale : composante normale de la vitesse nulle.

**III A — Surface supérieure du liquide dans un récipient immobile.**

### Q16
> [!INDICATION]
> La pente de la surface en un point est $\partial z/\partial x$ ; à quelle condition sa valeur maximale est-elle très inférieure à 1 ?

#### Solution
La surface est $z = \xi(t)\cos kx$, de pente $-k\xi\sin kx$, de valeur maximale $k|\xi|$. La surface est peu inclinée en tout point si, à chaque instant :

$$\boxed{k|\xi(t)| \ll 1}$$

### Q17
> [!INDICATION]
> Vérifier l'incompressibilité ($\partial v_x/\partial x + \partial v_z/\partial z = 0$) et l'irrotationnalité ($\partial v_z/\partial x = \partial v_x/\partial z$) du champ (1).

> [!INDICATION]
> Condition à la surface : la composante verticale du fluide doit épouser le déplacement de la surface (linéarisé en $z=0$).

> [!INDICATION]
> Condition au fond : que vaut $e^{-kh_l}$ lorsque $h_l$ est grande devant les autres longueurs ?

#### Solution
Justification demandée. Avec les signes fixés par les conditions aux limites :

$$v_x(x,z,t) = -\dot\xi(t)\,e^{kz}\sin kx$$

$$v_z(x,z,t) = \dot\xi(t)\,e^{kz}\cos kx$$

Incompressibilité : $\partial v_x/\partial x + \partial v_z/\partial z = -k\dot\xi e^{kz}\cos kx + k\dot\xi e^{kz}\cos kx = 0$ (vérifié).

Irrotationnalité : $\partial v_z/\partial x - \partial v_x/\partial z = -k\dot\xi e^{kz}\sin kx + k\dot\xi e^{kz}\sin kx = 0$ (vérifié).

Conditions aux limites :
- surface $z\approx0$ : $v_z(x,0,t) = \dot\xi\cos kx = \partial(\xi\cos kx)/\partial t$ (vérifié) ;
- fond $z=-h_l$ : $v_z = \dot\xi e^{-kh_l}\cos kx \approx 0$ car $kh_l\gg1$ (vérifié).

### Q18
> [!INDICATION]
> Sur les parois verticales $x = 0$ et $x = L_x$, l'imperméabilité impose $v_x = 0$.

> [!INDICATION]
> Quelles valeurs de $k$ annulent $\sin kx$ en $x = L_x$ ?

#### Solution
Il faut $\sin(kL_x) = 0$ :

$$\boxed{k_n = \frac{n\pi}{L_x}}$$

avec $n\in\mathbb{N}^*$.

(les parois selon $y$ sont satisfaites identiquement, $v_y = 0$).

> [!METHODE]
> Dans un récipient parallélépipédique, les modes horizontaux sont quantifiés : $k_n = n\pi/L_x$ — on retrouvera cette quantification en Q30.

### Q19
> [!INDICATION]
> Calculer d'abord $v_x^2+v_z^2$ : dépend-il de $x$ ?

> [!INDICATION]
> Intégrer $e^{2kz}$ sur la profondeur (de $-h_l$ à 0, avec $kh_l\gg1$), puis multiplier par la surface $S$ et $\frac{1}{2}\rho_l\dot\xi^2$.

#### Solution
$v_x^2+v_z^2 = \dot\xi^2 e^{2kz}$ ; donc :

$$E_c(t) = \frac{1}{2}\rho_l\dot\xi^2 S\int_{-h_l}^{0}e^{2kz}dz = \frac{1}{2}\rho_l\dot\xi^2 S\cdot\frac{1-e^{-2kh_l}}{2k}$$

$$\boxed{E_c(t) = \frac{\rho_l S}{4k}\dot\xi(t)^2}$$

### Q20
> [!INDICATION]
> Pour une surface ondulée $\eta(x)$ de moyenne nulle, la variation d'énergie de pesanteur est $\frac{1}{2}\rho_l g\int\eta^2 dS$.

> [!INDICATION]
> Calculer $\langle\cos^2kx\rangle$ sur la surface $[0,L_x]\times[0,L_y]$.

#### Solution
Avec $\eta = \xi\cos kx$ et $\langle\cos^2kx\rangle = 1/2$ :

$$E_p(t) = \frac{1}{2}\rho_l g\,\xi^2 S\cdot\frac{1}{2}$$

$$\boxed{E_p(t) = \frac{\rho_l g S}{4}\xi(t)^2}$$

### Q21
> [!INDICATION]
> L'aire d'une surface $z = \eta(x)$ peu inclinée vaut $A \approx S + \frac{1}{2}\int(\partial\eta/\partial x)^2 dS$.

> [!INDICATION]
> Calculer $\partial\eta/\partial x$ pour $\eta = \xi\cos kx$, puis $\langle\sin^2kx\rangle$ ; l'énergie de surface vaut $\sigma\times$ augmentation d'aire.

#### Solution
$\partial\eta/\partial x = -k\xi\sin kx$ et $\langle\sin^2kx\rangle = 1/2$, donc :

$$\Delta A = \frac{1}{2}k^2\xi^2 S\cdot\frac{1}{2} = \frac{k^2\xi^2 S}{4}$$

$$\boxed{E_s(t) = \frac{\sigma k^2 S}{4}\xi(t)^2}$$

### Q22
> [!INDICATION]
> Écrire $E = E_c+E_p+E_s$ sous la forme $\frac{1}{2}m_{\rm eff}\dot\xi^2 + \frac{1}{2}k_{\rm eff}\xi^2$ et identifier $m_{\rm eff}$ et $k_{\rm eff}$.

> [!INDICATION]
> En déduire la pulsation $\Omega = \sqrt{k_{\rm eff}/m_{\rm eff}}$ : c'est la relation de dispersion des ondes de surface.

#### Solution
$$E = \frac{\rho_l S}{4k}\dot\xi^2 + \frac{S}{4}(\rho_l g + \sigma k^2)\xi^2$$

avec $m_{\rm eff} = \rho_l S/(2k)$ et $k_{\rm eff} = S(\rho_l g+\sigma k^2)/2$ :

$$\Omega^2(k) = \frac{k_{\rm eff}}{m_{\rm eff}} = gk + \frac{\sigma}{\rho_l}k^3$$

$$\boxed{\Omega(k) = \sqrt{gk + \frac{\sigma}{\rho_l}k^3}}$$

**III B — Surface supérieure du liquide dans un récipient en vibration.**

### Q23
> [!INDICATION]
> Quelle condition sur $\Gamma = A\omega^2/g$ a été établie en Q9 ?

> [!INDICATION]
> Dans le référentiel du récipient, comparer la force d'inertie d'entraînement par unité de volume ($\rho_l A\omega^2$) au poids par unité de volume ($\rho_l g$).

#### Solution
Justification demandée. $\Gamma\gg1$ signifie $A\omega^2 \gg g$ : la force d'inertie d'entraînement, de norme $\rho_l A\omega^2$ par unité de volume, domine largement le poids $\rho_l g$ par unité de volume. Il est légitime de négliger la pesanteur devant la force d'inertie.

### Q24
> [!INDICATION]
> Équation d'Euler dans le référentiel du récipient, sans terme convectif et sans pesanteur (Q23) : écrire les deux composantes.

> [!INDICATION]
> À la surface libre $z = h(x)$, la pression est constante : dériver $P(x,h(x)) = P_{\rm atm}$ le long de la surface.

> [!INDICATION]
> Éliminer la pression entre les deux composantes ; ne garder que le premier ordre en la pente (Q16).

#### Solution
Justification demandée. $\rho_l\partial\vec v/\partial t = -\vec\nabla P - \rho_l\ddot Z\vec e_z$, soit $\rho_l\partial v_x/\partial t = -\partial P/\partial x$ et $\rho_l\partial v_z/\partial t = -\partial P/\partial z - \rho_l\ddot Z$. Avec $P(x,h(x)) = \text{cste}$ : $\partial P/\partial x + (\partial P/\partial z)h' = 0$. En éliminant $P$ et au premier ordre en la pente (le terme $(\partial v_z/\partial t)h'$ est d'ordre deux en la pente) :

$$\frac{\partial v_x}{\partial t} = \ddot Z(t)\,\frac{dh}{dx}$$

(au signe près selon l'orientation de $Z$ et $h$, conforme à l'équation (2) de l'énoncé).

### Q25
> [!INDICATION]
> Intégrer l'équation (2) par rapport au temps : que vaut $v_x$ à la surface ?

> [!INDICATION]
> Le champ doit être incompressible, irrotationnel et s'annuler au fond : quelle dépendance en $z$ (en $e^{kz}$) convient ?

> [!INDICATION]
> En déduire $v_z$ par incompressibilité, et vérifier (2) à la surface.

#### Solution
Justification demandée. $v_x = \dot Z\,dh/dx$ à la surface, avec $dh/dx = -k\xi\sin kx$ ; la dépendance en $z$ qui satisfait incompressibilité + irrotationnalité + nullité au fond est $e^{kz}$ :

$$v_x(x,z,t) = -\dot Z(t)\,k\xi\,e^{kz}\sin kx$$

$$v_z(x,z,t) = \dot Z(t)\,k\xi\,e^{kz}\cos kx$$

Vérifications : $\partial v_x/\partial x + \partial v_z/\partial z = 0$ ; $\partial v_z/\partial x = \partial v_x/\partial z$ ; et $\partial v_x/\partial t|_{z=0} = \ddot Z\,dh/dx$ (vérifié).

### Q26
> [!INDICATION]
> Avec le champ (3), calculer $v_x^2+v_z^2$, puis l'énergie cinétique instantanée (intégrale sur le volume, $S = L_xL_y$).

> [!INDICATION]
> Moyenne sur une période : que vaut $\langle\dot Z^2\rangle$ ?

#### Solution
$v_x^2+v_z^2 = \dot Z^2 k^2\xi^2 e^{2kz}$, donc :

$$E_v(t) = \frac{1}{2}\rho_l\dot Z^2 k^2\xi^2 S\cdot\frac{1}{2k} = \frac{\rho_l S k}{4}\xi^2\dot Z^2$$

Avec $\langle\dot Z^2\rangle = A^2\omega^2/2$ :

$$\boxed{E_v = \frac{\rho_l S k A^2\omega^2}{8}\,\xi^2}$$

### Q27
> [!INDICATION]
> Comme en Q22, écrire l'énergie lente totale en ajoutant $E_v$ aux énergies de Q19–Q21.

> [!INDICATION]
> Nouvelle raideur effective, donc nouvelle pulsation : quel terme la vibration ajoute-t-elle à $\Omega^2$ ?

#### Solution
$$E = \frac{\rho_l S}{4k}\dot\xi^2 + \frac{S}{4}\left(\rho_l g + \sigma k^2 + \frac{\rho_l k A^2\omega^2}{2}\right)\xi^2$$

La raideur effective est augmentée de $\rho_l S k A^2\omega^2/4$, d'où :

$$\boxed{\Omega^2(k) = gk + \frac{\sigma}{\rho_l}k^3 + \frac{A^2\omega^2}{2}k^2}$$

> [!METHODE]
> Méthode de l'énergie cinétique moyenne (Kapitza) : une vibration rapide ajoute à l'énergie mécanique lente la valeur moyenne de l'énergie cinétique du mouvement rapide, $\langle E_c\rangle$ — ici un terme en $\xi^2$, donc un terme en $k^2$ dans $\Omega^2$. On la retrouvera en Q38–Q40 pour le flotteur.

**III C — Surface inférieure du liquide dans un récipient en vibration.**

### Q28
> [!INDICATION]
> Quel est le mouvement relatif liquide–récipient en lévitation ? (définition de $A_l$ en Q14)

> [!INDICATION]
> Dans le référentiel du liquide, quelles parois oscillent, et avec quelle amplitude ?

> [!INDICATION]
> Par invariance galiléenne de la dynamique rapide, que devient le résultat de Q26 ?

#### Solution
Justification demandée (sans calcul). Le mouvement rapide est piloté par l'accélération **relative** liquide–récipient (équation (2)). En lévitation, le liquide oscille par rapport au récipient avec l'amplitude complexe $A_l$ (Q14) : dans le référentiel du liquide, ce sont les parois qui oscillent avec l'amplitude $A_l$. Le résultat de Q26 s'applique donc en remplaçant $A$ par $A_l$.

### Q29
> [!INDICATION]
> Pour l'interface inférieure (liquide au-dessus, air en-dessous), quel est le signe du terme de pesanteur dans l'énergie potentielle ? (configuration instable de type Rayleigh–Taylor)

> [!INDICATION]
> Appliquer Q27 avec $A\to A_l$.

#### Solution
$E_p = -\rho_l g S\xi^2/4$ (signe $-$), d'où la relation de dispersion de l'interface inférieure :

$$\boxed{\Omega^2(k) = \frac{\sigma}{\rho_l}k^3 + \frac{A_l^2\omega^2}{2}k^2 - gk}$$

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
> $L^*$ dépend de $\omega$ à travers $A_l(\omega)$ (Q14) : où $A_l$ est-elle maximale ?

> [!INDICATION]
> Sur la figure 3, quelle pulsation correspond au pic de résonance ?

#### Solution
$A_l(\omega)$ est maximale à la résonance de la couche liquide, au pic de la figure 3 (où $A_l \approx QA$) : il faut choisir

$$\boxed{\omega = \omega_0}$$

ce qui maximise $A_l$ et donc $L^*$.

## Partie IV — Équilibre d'un corps flottant

Dernière partie : on applique tout ce qui précède au flotteur cylindrique. En référentiel immobile d'abord (équilibre, raideur, petites oscillations), puis sous vibration (mouvement rapide $z = \alpha Z$, énergie cinétique moyenne, pulsation modifiée), et enfin dans le liquide en lévitation, où le flotteur peut flotter sous l'interface inférieure.

**Rappel de cours** : poussée d'Archimède $\rho_l V_{\rm immergé}g$ ; équilibre d'un flotteur : poussée = poids ; petites oscillations autour de l'équilibre : $m\ddot\varepsilon = -B\varepsilon$, $\omega = \sqrt{B/m}$. En référentiel non galiléen, remplacer $g$ par $g+\ddot Z$ dans la poussée. Énergie cinétique moyenne d'un mouvement rapide : $\langle\frac{1}{2}m\dot z^2\rangle$.

**IV A — Flotteur sur le liquide dans un récipient immobile.**

### Q32
> [!INDICATION]
> À l'équilibre, poussée d'Archimède = poids : le volume immergé est $sD_0$.

#### Solution
$\rho_l s D_0 g = \rho_f s h_0 g$, donc :

$$\boxed{D_0 = h_0\frac{\rho_f}{\rho_l}}$$

### Q33
> [!INDICATION]
> Travail du poids pendant un déplacement $\varepsilon$ vers le haut : $-mg\varepsilon$, à réécrire avec Q32.

> [!INDICATION]
> Travail de la poussée d'Archimède : lorsque la profondeur du bas est $D$, la poussée vaut $\rho_l s D g$ ; intégrer quand $D$ passe de $D_0$ à $D_0-\varepsilon$.

> [!INDICATION]
> $\Delta E_p = -W_{\rm total}$ : mettre sous la forme $\frac{1}{2}B\varepsilon^2$ et identifier $B$.

#### Solution
$W_g = -\rho_l s D_0 g\varepsilon$. La poussée, fonction de la profondeur courante $D$, fournit :

$$W_A = \int_{D_0}^{D_0-\varepsilon}\rho_l s D g\,(-dD) = \rho_l s g D_0\varepsilon - \frac{\rho_l s g}{2}\varepsilon^2$$

Bilan : $W = -\frac{1}{2}\rho_l s g\varepsilon^2$, donc :

$$\boxed{\Delta E_p = \frac{1}{2}B\varepsilon^2}$$

avec :

$$B = \rho_l g s$$

> [!PIEGE]
> Ne pas oublier que la poussée d'Archimède varie pendant le déplacement (elle dépend de $D$) : son travail n'est pas simplement $\rho_l s D_0 g\varepsilon$, d'où le terme en $\varepsilon^2$ après compensation du terme linéaire.

### Q34
> [!INDICATION]
> Petites oscillations : $m\ddot\varepsilon = -B\varepsilon$ avec $m = \rho_f s h_0$.

> [!INDICATION]
> Réécrire $m$ avec Q32 ($m = \rho_l s D_0$) pour faire apparaître $g/D_0$.

#### Solution
$$\omega_f^2 = \frac{B}{m} = \frac{\rho_l g s}{\rho_l s D_0} = \frac{g}{D_0}$$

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
> Négliger $g$ devant $\ddot Z$ (Q23) et poser $D(t) = \bar D + z(t)$ avec $|z|\ll\bar D$ : simplifier l'équation.

> [!INDICATION]
> Intégrer deux fois : $z = \alpha Z$ — exprimer $\alpha$ avec $\bar D$ et $D_0$.

> [!INDICATION]
> Discuter les cas limites $\bar D = 0$ et $\bar D = D_0$ : que fait le flotteur dans chaque cas ?

#### Solution
$$\ddot z = \ddot Z\,\frac{D_0-\bar D}{D_0} - \ddot Z\frac{z}{D_0} \approx \ddot Z\,\frac{D_0-\bar D}{D_0}$$

D'où, par double intégration :

$$z(t) = \alpha Z(t)$$

$$\boxed{\alpha = \frac{D_0-\bar D}{D_0}}$$

Cas limites : $\bar D = 0$ → $\alpha = 1$ ($z = Z$ : le flotteur ne suit pas le récipient, il reste immobile dans le référentiel terrestre) ; $\bar D = D_0$ → $\alpha = 0$ ($z = 0$ : le flotteur suit le récipient, au repos dans son référentiel).

### Q38
> [!INDICATION]
> Énergie cinétique du flotteur dans le référentiel du récipient : $E_c = \frac{1}{2}m\dot D^2 = \frac{1}{2}m\alpha^2\dot Z^2$.

> [!INDICATION]
> Moyenne sur une période : $\langle\dot Z^2\rangle = A^2\omega^2/2$ ; exprimer le résultat avec $\bar D$, $D_0$, $m$ ou $\rho_l s D_0$.

#### Solution
$$\langle E_c\rangle = \frac{1}{2}m\alpha^2\frac{A^2\omega^2}{2}$$

$$\boxed{\langle E_c\rangle = \frac{m\alpha^2 A^2\omega^2}{4} = \frac{\rho_l s A^2\omega^2}{4D_0}(\bar D-D_0)^2}$$

### Q39
> [!INDICATION]
> Comme en Q27, ajouter $\langle E_c\rangle$ à l'énergie lente (qui contient déjà $\frac{1}{2}\rho_l g s(\bar D-D_0)^2$ de Q33).

> [!INDICATION]
> Nouvelle raideur effective $k_{\rm eff}$, puis pulsation $\omega'^2 = k_{\rm eff}/m$ : exprimer avec $\omega_f$ et $A^2\omega^2/(2D_0^2)$.

#### Solution
$$E = \frac{1}{2}m\dot{\bar D}^2 + \frac{1}{2}\rho_l g s(\bar D-D_0)^2 + \frac{\rho_l s A^2\omega^2}{4D_0}(\bar D-D_0)^2$$

$k_{\rm eff} = \rho_l s g + \rho_l s A^2\omega^2/(2D_0)$, d'où :

$$\omega'^2 = \frac{k_{\rm eff}}{m} = \frac{g}{D_0} + \frac{A^2\omega^2}{2D_0^2}$$

$$\boxed{\omega'^2 = \omega_f^2 + \frac{A^2\omega^2}{2D_0^2} = \omega_f^2\left(1+\frac{A^2\omega^2}{2gD_0}\right)}$$

La vibration augmente la pulsation des petites oscillations (effet raidisseur).

### Q40
> [!INDICATION]
> En lévitation, dans le référentiel du liquide, l'amplitude du mouvement relatif est $A_l$ et non $A$ (Q28).

> [!INDICATION]
> Énergie potentielle statique d'un flotteur sous l'interface inférieure (immergé sur $x$) : quel signe a le terme en $(x-D_0)^2$ ? (configuration instable sans vibration)

> [!INDICATION]
> Ajouter l'énergie cinétique moyenne (Q38 avec $A\to A_l$) : à quelle condition la raideur totale est-elle positive ?

> [!INDICATION]
> Traduire en condition sur $h_0$ (avec $D_0 = h_0\rho_f/\rho_l$) ; préciser la position d'équilibre et commenter la photographie de l'énoncé.

#### Solution
Statique : $E_p = -\frac{1}{2}\rho_l g s(x-D_0)^2$ (instable en $x=D_0$). Vibration : $E_v = \frac{\rho_l s A_l^2\omega^2}{4D_0}(x-D_0)^2$. Stabilité en $x = D_0$ si :

$$\frac{A_l^2\omega^2}{2D_0} > g$$

soit $D_0 < A_l^2\omega^2/(2g)$, c'est-à-dire, avec $D_0 = h_0\rho_f/\rho_l$ :

$$\boxed{h_0 < \frac{\rho_l}{\rho_f}\,\frac{A_l^2\omega^2}{2g}}$$

**Position d'équilibre** : le flotteur flotte sous l'interface inférieure, son sommet immergé sur la longueur $D_0 = h_0\rho_f/\rho_l$ — la même fraction immergée que dans la flottaison ordinaire, mais la tête en bas.

**Commentaire** : sur la photographie de l'énoncé, le bateau flotte quille en l'air sous la couche de liquide en lévitation : la vibration stabilise l'interface inférieure (Q30) et restaure pour le flotteur un équilibre de type poussée d'Archimède dirigé vers le bas — tout se passe comme si la gravité était inversée.

## Bilan

**Méthodes à retenir**

- **Référentiel non galiléen** : ajouter la force d'inertie d'entraînement $-m\ddot Z\vec e_z$ ; l'hydrostatique et la poussée d'Archimède se lisent avec la pesanteur effective $g+\ddot Z$ (Q4–Q5, Q35–Q36).
- **Moyennage sur une période** d'un mouvement sinusoïdal : $\langle\ddot Z\rangle = 0$, $\langle\ddot Z^2\rangle = A^2\omega^4/2$, $\langle\dot Z^2\rangle = A^2\omega^2/2$ ; la poussée moyenne sur une bulle est réduite d'un terme $\propto\langle\ddot Z^2\rangle$, d'où $D^* = 2H/\Gamma^2$ (Q6–Q9).
- **Ressort pneumatique** : couche d'air isotherme de raideur $P_aS/h_a$ ; oscillateur forcé amorti, amplitude complexe $\underline{A_l} = A x^2/(1-x^2+ix/Q)$ (Q12–Q14).
- **Ondes de surface par bilan d'énergie** : $E_c$, $E_p$, $E_s$ en $\xi^2$ et $\dot\xi^2$ → dispersion $\Omega^2 = gk+\sigma k^3/\rho_l$ (Q16–Q22). **Vibration rapide** : ajouter l'énergie cinétique moyenne du mouvement rapide → terme $\frac{1}{2}A^2\omega^2k^2$ dans $\Omega^2$ (Q23–Q27). Interface inférieure : signe $-$ sur la pesanteur, stabilité si $L_x < L^* = \pi A_l^2\omega^2/(2g)$, maximale à $\omega = \omega_0$ (Q28–Q31).
- **Flotteur** : $D_0 = h_0\rho_f/\rho_l$, $B = \rho_l g s$, $\omega_f = \sqrt{g/D_0}$ ; sous vibration $z = \alpha Z$ avec $\alpha = (D_0-\bar D)/D_0$, $\omega'^2 = g/D_0 + A^2\omega^2/(2D_0^2)$ ; équilibre stable sous le liquide en lévitation si $h_0 < (\rho_l/\rho_f)A_l^2\omega^2/(2g)$ (Q32–Q40).

**Pré-requis à revoir** : hydrostatique et référentiels non galiléens, loi de Mariotte, oscillateur harmonique forcé amorti (amplitude complexe, résonance, facteur de qualité), équation d'Euler, énergies cinétique/potentielle/de surface d'une onde, quantification des modes dans un récipient, poussée d'Archimède et stabilité d'un flotteur.

**Questions classiques transposables à d'autres sujets** : Q7 (moyenne de $\ddot Z^2$), Q8–Q9 (profondeur critique, paramètre $\Gamma$), Q14 (amplitude complexe d'un oscillateur forcé), Q19–Q22 (dispersion des ondes de surface par l'énergie), Q26–Q27 (énergie cinétique moyenne d'un mouvement rapide, effet Kapitza), Q30 (stabilité d'interface et longueur critique), Q37 (mouvement rapide $z=\alpha Z$), Q39–Q40 (pulsation modifiée, équilibre inversé).

**Limites** : les questions appuyées sur les figures 1 et 3 (Q10, Q11, Q15, Q31) ont été traitées par la méthode et les valeurs déductibles du texte de l'énoncé (constante $c = 5{,}5$ mm³ de la légende) ; les valeurs numériques de $\omega_0$ et $Q$ (Q15) ne sont pas lisibles dans la source textuelle — la revue détaille ces limites.
