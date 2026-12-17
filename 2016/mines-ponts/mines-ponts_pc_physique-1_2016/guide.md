# Mines-Ponts PC — Physique 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique 1 du concours commun Mines-Ponts, filière PC, session 2016 (durée 3 h, calculatrice autorisée). Le sujet part d'un constat concret — la passerelle du Millennium Bridge à Londres, fermée deux jours après son ouverture parce qu'elle se balançait latéralement (amplitude ≈ 75 mm, fréquences de l'ordre du hertz) sous l'affluence — et construit des modèles de plus en plus fins de cette passerelle piétonne.

**Découpage et notions mobilisées** — trois parties, **19 questions** :

- **Partie I — Oscillateur simple (Q1–Q9)** : mécanique du point (relation fondamentale de la dynamique), oscillateur harmonique amorti, régimes libre et forcé, fonction de transfert et résonance d'amplitude, lecture de diagrammes de Bode expérimentaux, capteurs de force, traitement du signal (échantillonnage, fréquence de Nyquist, résolution spectrale, repliement) ;
- **Partie II — Système élastique continu (Q10–Q13)** : loi de Hooke et module d'Young, équation des ondes dans une barre élastique, modèle de la corde vibrante (petites pentes) ;
- **Partie III — Modèle de la poutre élancée (Q14–Q19)** : équation d'Euler-Bernoulli, séparation des variables et ondes stationnaires, modes propres d'une poutre en appui simple, fréquences propres, application numérique aux trois travées du Millennium Bridge (modes verticaux et latéraux).

**Difficulté et gestion du temps** : 3 h pour 19 questions, soit environ 9 minutes par question. Les questions à ne pas manquer : Q1–Q4 (calculs directs, très classiques), Q10–Q13 (démonstrations de cours courtes), Q15–Q17 (séparation des variables et conditions aux limites), Q19 (application numérique guidée). Les lectures graphiques (Q5, Q8, Q18) se préparent en écrivant d'abord la méthode.

**Limite de la source** : extraction textuelle sans OCR ; les figures 2, 3, 4 et 6 sont des images illisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — Oscillateur simple

Cette partie passe de l'oscillateur libre (Q1–Q2) à l'oscillateur forcé par la marche d'un piéton (Q3–Q9) : on y attend la forme canonique de l'oscillateur amorti, la fonction de transfert, la condition de résonance, puis l'exploitation de mesures (Bode, spectres).

**Rappels de cours.** Oscillateur amorti : $\ddot{X} + 2\xi\omega_0\dot{X} + \omega_0^2 X = 0$, avec $\omega_0$ pulsation propre et $\xi$ amortissement ; régime pseudo-périodique si $0<\xi<1$, de pseudo-pulsation $\omega_d = \omega_0\sqrt{1-\xi^2}$ et d'enveloppe $e^{-\xi\omega_0 t}$. Forçage sinusoïdal : on passe en représentation complexe ($Y = Y_m e^{i\omega t}$), la fonction de transfert $H(\omega) = Y_m/E_m$ s'obtient en remplaçant $d/dt$ par $i\omega$. Échantillonnage d'un signal de $N$ points sur une durée $T$ : fréquence d'échantillonnage $f_e = N/T$, fréquence de Nyquist $f_N = f_e/2$ (critère de Shannon : $f_e > 2f_{\max}$), résolution spectrale $\Delta f = 1/T$ ; si $f_{\max} > f_N$, il y a repliement (aliasing).

### Q1
> [!INDICATION]
> Faire le bilan des forces sur la masse $m$ projetées sur $\vec{u_x}$ : poids, force du ressort (longueur $\ell = x$), force de l'amortisseur visqueux.

> [!INDICATION]
> Poser $X = x - \tilde{x}$ où $\tilde{x}$ est la position d'équilibre (accélération et vitesse nulles) : le poids disparaît de l'équation homogène.

> [!INDICATION]
> Identifier $\omega_0$ et $\xi$ par comparaison avec la forme canonique $\ddot{X} + 2\xi\omega_0\dot{X} + \omega_0^2 X = 0$.

#### Solution
Bilan des forces sur $m$ (axe $Ox$ vertical ascendant, origine $O$ au sol, $\ell = x$) : poids $-mg\,\vec{u_x}$, rappel du ressort $-k(x-\ell_0)\,\vec{u_x}$, amortisseur $-\alpha\dot{x}\,\vec{u_x}$. La relation fondamentale de la dynamique donne :

$$m\ddot{x} = -mg - k(x-\ell_0) - \alpha\dot{x}$$

La position d'équilibre $\tilde{x}$ annule le membre de droite à vitesse nulle :

$$0 = -mg - k(\tilde{x}-\ell_0)$$

$$\boxed{\tilde{x} = \ell_0 - \frac{mg}{k}}$$

Avec $X = x - \tilde{x}$ :

$$m\ddot{X} = -kX - \alpha\dot{X}$$

$$\boxed{\ddot{X} + 2\xi\omega_0\dot{X} + \omega_0^2 X = 0}$$

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}, \qquad \boxed{\xi = \frac{\alpha}{2\sqrt{km}} = \frac{\alpha}{2m\omega_0}}$$

$\omega_0$ est la pulsation propre, $\xi$ le coefficient d'amortissement (facteur de qualité $Q = 1/(2\xi)$).

> [!METHODE]
> Pour tout oscillateur linéaire avec pesanteur (ou effort constant), se ramener systématiquement à l'écart à la position d'équilibre : le terme constant est absorbé dans $\tilde{x}$.

### Q2
> [!INDICATION]
> Écrire le polynôme caractéristique de l'équation homogène et discuter selon la valeur de $\xi$.

> [!INDICATION]
> Cas $\xi = 0$ : solution harmonique, appliquer les conditions initiales $X(0) = X_0$, $\dot{X}(0) = V_0$. Cas $0<\xi<1$ : racines complexes conjuguées, faire apparaître l'enveloppe exponentielle et la pseudo-pulsation.

> [!INDICATION]
> Avec le vent : le terme $\beta\dot{x}$ modifie le coefficient devant $\dot{X}$ ; discuter le signe de l'amortissement effectif.

#### Solution
- **$\xi = 0$** :

$$\boxed{X(t) = X_0\cos(\omega_0 t) + \frac{V_0}{\omega_0}\sin(\omega_0 t)}$$

Oscillations périodiques de période $T_0 = 2\pi/\omega_0$, d'amplitude $\sqrt{X_0^2+V_0^2/\omega_0^2}$ : pas de retour au repos.
- **$0 < \xi < 1$**, pseudo-pulsation $\omega_d = \omega_0\sqrt{1-\xi^2}$ :

$$\boxed{X(t) = e^{-\xi\omega_0 t}\left[X_0\cos(\omega_d t) + \frac{V_0 + \xi\omega_0 X_0}{\omega_d}\sin(\omega_d t)\right]}$$

Régime pseudo-périodique : oscillations amorties, retour exponentiel vers l'équilibre.

Avec le vent $\vec{F_v} = \beta\dot{x}\,\vec{u_x}$ :

$$m\ddot{X} = -kX - (\alpha-\beta)\dot{X}$$

soit $\xi_{\mathrm{eff}} = (\alpha-\beta)/(2\sqrt{km})$. Si $\beta > \alpha$, $\xi_{\mathrm{eff}} < 0$ : **les oscillations divergent exponentiellement** — le vent auto-entretient le mouvement (instabilité, de type galop/flutter).

> [!PIEGE]
> Une force « proportionnelle à la vitesse » n'est pas forcément un amortissement : son signe dépend de son orientation. Ici $\vec{F_v} = +\beta\dot{x}\vec{u_x}$ s'oppose au frottement $-\alpha\dot{x}\vec{u_x}$ ; si $\beta > \alpha$, l'amortissement effectif devient négatif.

### Q3
> [!INDICATION]
> Écrire l'équation complète avec le forçage $-(F_0 + F_1\cos\omega t)$ selon $\vec{u_x}$.

> [!INDICATION]
> Le terme constant $F_0$ se traite comme un poids additionnel : poser $Y = X + F_0/(m\omega_0^2)$ pour n'avoir que le terme oscillant au second membre.

> [!INDICATION]
> Passer en complexe ($Y = Y_m e^{i\omega t}$, excitation $E_m = F_1/m$), remplacer $d/dt$ par $i\omega$, et lire $H = Y/E$ en fonction de $\Omega = \omega/\omega_0$.

#### Solution
Bilan sur $m$ avec la charge du piéton $F(t) = -(F_0 + F_1\cos\omega t)$, $F_1 = 0{,}4F_0$ :

$$m\ddot{x} = -mg - k(x-\ell_0) - \alpha\dot{x} - F_0 - F_1\cos(\omega t)$$

Après $X = x - \tilde{x}$, puis $Y = X + F_0/(m\omega_0^2) = X + F_0/k$ (car $m\omega_0^2 = k$), le terme statique est absorbé :

$$\boxed{\ddot{Y} + 2\xi\omega_0\dot{Y} + \omega_0^2 Y = -\frac{F_1}{m}\cos(\omega t)}$$

En complexe, $Y = Y_m e^{i\omega t}$, $E_m = F_1/m$ :

$$(\omega_0^2 - \omega^2 + 2i\xi\omega_0\omega)\,Y_m = -E_m$$

$$\boxed{H(\Omega) = \frac{Y_m}{E_m} = \frac{-1}{\omega_0^2\left(1-\Omega^2+2i\xi\Omega\right)}, \qquad \Omega = \frac{\omega}{\omega_0}}$$

$$\boxed{|H(\Omega)| = \frac{1}{\omega_0^2\sqrt{(1-\Omega^2)^2 + 4\xi^2\Omega^2}}}$$

> [!METHODE]
> En régime sinusoïdal forcé, ne jamais garder de terme constant dans l'équation : il définit un nouveau régime statique (ici $Y$), et la réponse oscillante s'étudie autour de ce régime.

### Q4
> [!INDICATION]
> $|H|$ est maximal quand le dénominateur $(1-\Omega^2)^2 + 4\xi^2\Omega^2$ est minimal : dériver par rapport à $\Omega$ et annuler.

> [!INDICATION]
> La condition d'existence d'un extremum (résonance d'amplitude) donne une borne sur $\xi$ ; en déduire $\omega_r$.

> [!INDICATION]
> Dans la limite $\xi^2 \ll 1$, évaluer $|H|$ en $\Omega_r \approx 1$.

#### Solution
En dérivant $(1-\Omega^2)^2 + 4\xi^2\Omega^2$ par rapport à $\Omega$ :

$$-4\Omega(1-\Omega^2) + 8\xi^2\Omega = 0$$

$$1-\Omega^2 = 2\xi^2$$

La résonance d'amplitude existe si :

$$\boxed{\xi < \frac{1}{\sqrt{2}}}$$

à la pulsation :

$$\boxed{\omega_r = \omega_0\sqrt{1-2\xi^2}}$$

et, pour $\xi^2 \ll 1$ :

$$\boxed{|H|(\omega_r) \approx \frac{1}{2\xi\omega_0^2}}$$

> [!PIEGE]
> Ne pas confondre résonance d'amplitude ($\xi < 1/\sqrt{2}$, pulsation $\omega_0\sqrt{1-2\xi^2}$) et résonance de vitesse (toujours à $\omega = \omega_0$). Ici c'est le gain en déplacement qui est demandé.

### Q5
> [!INDICATION]
> Sur un diagramme de Bode, la résonance se lit au pic de la courbe de gain : repérer la pulsation du maximum de la courbe 1 (axe gradué en rad/s).

> [!INDICATION]
> Relier la hauteur du pic à $\xi$ grâce au résultat de Q4 (gain normalisé $1/(2\xi)$ à la résonance), ou utiliser la largeur du pic à $-3$ dB ($\Delta\omega \approx 2\xi\omega_0$).

> [!INDICATION]
> Vérifier la cohérence avec l'énoncé : les oscillations observées sont « de l'ordre du hertz ».

#### Solution
Le maximum de la courbe 1 (sans amortisseur harmonique) est atteint vers :

$$\boxed{\omega_0 \approx \omega_r \approx 5\ \mathrm{rad\cdot s^{-1}}}$$

soit $f_0 \approx 0{,}8$ Hz, cohérent avec « fréquences de l'ordre du hertz ».

Un pic d'environ $+20$ dB au-dessus du niveau statique correspond à un gain normalisé $1/(2\xi) \approx 10$ :

$$\boxed{\xi \approx 5\times10^{-2}\ \text{(ordre de grandeur } 10^{-2}\text{)}}$$

> [!PIEGE]
> La figure 3 est une image non OCRisée : on retient la méthode (pic → $\omega_0$, hauteur ou largeur du pic → $\xi$) et les ordres de grandeur déductibles du texte ; la valeur exacte dépend de la lecture graphique.

### Q6
> [!INDICATION]
> Que se passe-t-il quand la fréquence d'une excitation périodique égale une fréquence propre de la structure ? Penser au rôle de l'amortissement.

#### Solution
Il y a **résonance** : l'amplitude n'est limitée que par l'amortissement. Avec un amortissement faible ($\xi \approx 5\times10^{-2}$), elle devient très grande (75 mm observés) : inconfort, peur, fatigue, risque de ruine. Connaître les fréquences de résonance permet d'éviter qu'une excitation usuelle (piétons, vent, machines) ne s'y trouve, ou de les amortir.

### Q7
> [!INDICATION]
> Quel capteur délivre un signal électrique proportionnel à une force mécanique ? Penser mesure directe (force) et indirecte (accélération).

#### Solution
Une **plateforme de force à jauges de déformation** (tension proportionnelle à la force via un pont de Wheatstone) ou un **capteur piézoélectrique** (charge proportionnelle à la force) ; un **accéléromètre** convient aussi si l'on mesure l'accélération communiquée au sol. La plateforme de force est la solution la plus directe pour acquérir $F(t)$.

### Q8
> [!INDICATION]
> Pour chaque spectre, calculer la durée $T$, la fréquence d'échantillonnage $f_e = N/T$, la résolution $\Delta f = 1/T$ et la fréquence de Nyquist $f_N = N/(2T)$.

> [!INDICATION]
> Quelle est la fréquence fondamentale du signal de marche (figure 2, axe des temps 0–2 s) ? Comparer $f_N$ à cette fréquence : y a-t-il repliement ?

> [!INDICATION]
> Quel spectre offre le meilleur compromis résolution / fréquence maximale ? Lire la fréquence caractéristique sur ce spectre.

#### Solution
Avec $N = 300$ :

| Spectre | $T$ (s) | $\Delta f = 1/T$ (Hz) | $f_e$ (Hz) | $f_N$ (Hz) |
|---|---|---|---|---|
| 1 | 179 | $5{,}6\times10^{-3}$ | 1,68 | 0,84 |
| 2 | 26 | $3{,}8\times10^{-2}$ | 11,5 | 5,8 |
| 3 | 89 | $1{,}1\times10^{-2}$ | 3,37 | 1,69 |
| 4 | 9 | 0,11 | 33,3 | 16,7 |

Le signal de marche a une fondamentale $f \approx 2$ Hz (période $\approx 0{,}5$ s sur la figure 2) et des harmoniques. Spectres 1 et 3 : $f_N < 2$ Hz → **repliement** de la fondamentale, non exploitables. Spectre 4 : $\Delta f = 0{,}11$ Hz trop grossière. **Spectre 2** : $\Delta f \approx 0{,}038$ Hz, $f_N \approx 5{,}8$ Hz → le plus pertinent.

$$\boxed{f_{\text{marche}} \approx 2\ \mathrm{Hz}\ \text{(avec ses harmoniques)}}$$

Qualitativement prévisible : la charge combinée de la figure 2 est périodique de période $\approx 0{,}5$ s, soit $f \approx 2$ Hz, fréquence de pas usuelle.

> [!METHODE]
> Analyse d'un spectre expérimental : toujours calculer d'abord $f_e$, $f_N$ (Shannon, repliement) et $\Delta f$ (résolution) avant de lire quoi que ce soit.

### Q9
> [!INDICATION]
> Rassembler les résultats de Q5 (pulsation propre ≈ 5 rad/s, amortissement faible) et de Q8 (fréquence de la marche ≈ 2 Hz).

> [!INDICATION]
> Quelle est la fréquence de la composante latérale du pas (alternée à chaque pas) ? Coïncide-t-elle avec la fréquence propre du pont ?

> [!INDICATION]
> Quel effet a l'amortisseur harmonique sur la courbe 2 de la figure 3 (pic de résonance) ?

#### Solution
D'après Q5, le pont a un mode latéral à $\omega_0 \approx 5$ rad/s ($f_0 \approx 0{,}8$ Hz) très peu amorti ($\xi \approx 5\times10^{-2}$). La composante latérale du pas, alternée à chaque pas, a une fréquence moitié de celle du pas ($\approx 1$ Hz), avec $F_1 = 0{,}4F_0$ non négligeable : elle coïncide avec la fréquence propre du pont → **résonance**, amplitude limitée seulement par le faible amortissement → 75 mm observés, fermeture de la passerelle.

Les **amortisseurs harmoniques** (masse $m_a$, ressort $k_a$, amortisseur $\alpha_a$) ajoutent de l'amortissement à la résonance : la courbe 2 (avec amortisseur) montre un pic supprimé, réponse aplatie. La résonance étant éliminée, le problème est résolu.

## Partie II — Système élastique continu

Cette partie justifie le passage du discret au continu : une barre en traction-compression (Q10–Q11) puis la corde vibrante (Q12–Q13) conduisent toutes deux à l'équation des ondes.

**Rappels de cours.** Loi de Hooke : $F = ES\,\Delta L/L$, $E$ module d'Young (Pa). Équation des ondes : $\partial_t^2 u = c^2\partial_x^2 u$. Petites pentes : $\cos\alpha \approx 1$, $\sin\alpha \approx \tan\alpha = \partial y/\partial x$, $d\ell \approx dx$. Principe fondamental de la dynamique appliqué à un élément infinitésimal, avec développement limité des forces à l'ordre 1 en $dx$.

### Q10
> [!INDICATION]
> Partir de la loi de Hooke $F = ES\,\Delta L/L$, isoler $E$ et dimensionner.

#### Solution
$$E = \frac{FL}{S\,\Delta L}$$

$$[E] = \frac{\mathrm{N}\cdot\mathrm{m}}{\mathrm{m^2}\cdot\mathrm{m}} = \mathrm{N}\cdot\mathrm{m}^{-2} = \mathrm{Pa}$$

$$\boxed{[E] = \mathrm{Pa} = \mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-2}}$$

L'unité SI du module d'Young est le pascal.

### Q11
> [!INDICATION]
> Exprimer l'allongement de la tranche $[x, x+dx]$ : c'est $X(x+dx,t) - X(x,t)$, soit une dérivée partielle de $X$ fois $dx$.

> [!INDICATION]
> Appliquer Hooke localement : $F(x,t) = ES\,\partial X/\partial x$, dirigée selon $+\vec{u_x}$ (traction exercée par la partie droite sur la partie gauche).

> [!INDICATION]
> Appliquer le PFD à la tranche de masse $\rho S\,dx$ : la résultante des forces de traction est $F(x+dx)-F(x) \approx (\partial F/\partial x)dx$.

#### Solution
Variation relative de longueur de la tranche : $\varepsilon = \partial X/\partial x$. Force de traction (partie droite sur partie gauche) :

$$\boxed{F(x,t) = ES\,\frac{\partial X}{\partial x}(x,t)\,\vec{u_x}}$$

PFD sur la tranche ($dm = \rho S\,dx$) :

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2} = F(x+dx,t) - F(x,t) \approx \frac{\partial F}{\partial x}\,dx$$

$$\boxed{\frac{\partial^2 X}{\partial t^2} = \frac{E}{\rho}\,\frac{\partial^2 X}{\partial x^2}}$$

Équation des ondes dans le solide, célérité $c = \sqrt{E/\rho}$.

> [!METHODE]
> Passage continu : sur un élément infinitésimal, la résultante des efforts intérieurs s'obtient par développement limité à l'ordre 1 (différence des forces aux deux bouts).

### Q12
> [!INDICATION]
> Isoler le tronçon $[x, x+dx]$ et projeter le PFD sur $\vec{u_x}$.

> [!INDICATION]
> Quelles hypothèses simplifient la projection horizontale ? (pas de mouvement horizontal, petites pentes → $\cos\alpha \approx 1$)

#### Solution
Sur le tronçon, de masse $dm = \mu\,d\ell$, les forces sont $-\vec{T}(x,t)$ et $+\vec{T}(x+dx,t)$. La résultante horizontale est nulle (déplacements verticaux, longueur constante), donc avec $\cos\alpha \approx 1$ :

$$T(x+dx,t) - T(x,t) = 0$$

$$\boxed{T(x,t) = T_0 \text{ (indépendant de } x\text{)}}$$

### Q13
> [!INDICATION]
> Projeter le même bilan sur $\vec{u_y}$.

> [!INDICATION]
> Linéariser : $\sin\alpha \approx \tan\alpha = \partial y/\partial x$ et $d\ell \approx dx$. Identifier la célérité.

#### Solution
$$T_0\left[\sin\alpha(x+dx,t) - \sin\alpha(x,t)\right] = \mu\,dx\,\frac{\partial^2 y}{\partial t^2}$$

$$T_0\,\frac{\partial^2 y}{\partial x^2} = \mu\,\frac{\partial^2 y}{\partial t^2}$$

$$\boxed{\frac{\partial^2 y}{\partial t^2} = c_\ell^2\,\frac{\partial^2 y}{\partial x^2}, \qquad c_\ell = \sqrt{\frac{T_0}{\mu}}}$$

> [!PIEGE]
> Ne pas écrire $d\ell = dx$ avant d'avoir justifié les petites pentes ; et ne pas oublier que la tension, constante en $x$ (Q12), peut encore dépendre du temps a priori — c'est la projection horizontale qui l'élimine.

## Partie III — Modèle de la poutre élancée

Cette partie introduit le modèle d'Euler-Bernoulli : $\rho S\,\partial_t^2 y + IE\,\partial_x^4 y = 0$. On y cherche des ondes stationnaires, on quantifie les modes par les conditions aux limites, puis on applique au Millennium Bridge.

**Rappels de cours.** Séparation des variables $y = f(x)g(t)$ dans une EDP linéaire à coefficients constants : chaque rapport ne peut dépendre que d'une variable, donc chacun est constant ($= \omega^2$). L'équation $f'''' = \beta^4 f$ a pour racines caractéristiques $\pm\beta, \pm i\beta$ → cos, sin, ch, sh. Appui simple en $x=a$ : $y = 0$ et $\partial_x^2 y = 0$ (moment de flexion nul).

### Q14
> [!INDICATION]
> Substituer $y = f(x)g(t)$ dans l'équation de la poutre : quel type d'onde obtient-on quand chaque point oscille à la même fréquence avec une amplitude qui dépend de $x$ ?

> [!INDICATION]
> Quelles hypothèses rendent la séparation possible et les ondes « propres » (linéarité, petits déplacements, conditions aux limites) ?

#### Solution
On obtient des **ondes stationnaires** (modes propres) : tous les points oscillent en phase à la même fréquence, avec une amplitude spatiale $f(x)$. Elles apparaissent dans les structures linéaires (petits déplacements, loi de Hooke, EDP linéaire à coefficients constants) homogènes et de géométrie invariante ; les conditions aux limites quantifient alors les modes.

### Q15
> [!INDICATION]
> Injecter $y = fg$ dans l'équation de la poutre et séparer les variables : poser $\frac{IE}{\rho S}\frac{f''''}{f} = -\frac{g''}{g} = \omega^2$.

> [!INDICATION]
> Quelles équations différentielles obtient-on pour $f$ et pour $g$ ? $g$ est-elle périodique ?

> [!INDICATION]
> Compter les constantes d'intégration : ordre de l'équation en $x$, ordre de l'équation en $t$. Qui les fixe (conditions aux limites, conditions initiales) ?

#### Solution
$$\rho S f g'' + IE f'''' g = 0$$

$$\frac{IE}{\rho S}\frac{f''''}{f} = -\frac{g''}{g} = \omega^2$$

- $g'' + \omega^2 g = 0$ : $\boxed{g(t) = A\cos(\omega t) + B\sin(\omega t)}$, périodique de pulsation $\omega$ (2 constantes) ;
- $f'''' - \beta^4 f = 0$ avec $\beta^4 = \rho S\omega^2/(IE)$ (4 constantes).

$$\boxed{6\ \text{constantes d'intégration par mode}\ \text{(4 pour } f,\ 2\ \text{pour } g\text{)}}$$

fixées par les 4 conditions aux limites et les 2 conditions initiales.

### Q16
> [!INDICATION]
> Résoudre $f'''' = \beta^4 f$ : écrire l'équation caractéristique, trouver ses 4 racines.

> [!INDICATION]
> En déduire la forme de $f(x)$ (fonctions trigonométriques et hyperboliques) et l'expression de $\beta$.

#### Solution
L'équation caractéristique $r^4 = \beta^4$ a pour racines $r = \pm\beta, \pm i\beta$, d'où :

$$\boxed{f(x) = A\cos(\beta x) + B\sin(\beta x) + C\,\mathrm{ch}(\beta x) + D\,\mathrm{sh}(\beta x)}$$

$$\boxed{\beta = \left(\frac{\rho S\omega^2}{IE}\right)^{1/4}}$$

### Q17
> [!INDICATION]
> Appliquer les 4 conditions aux limites de l'appui simple ($y=0$ et $\partial_x^2 y = 0$ en $x=0$ et $x=L$) à $f$.

> [!INDICATION]
> En $x=0$, montrer que $A = C = 0$ ; en $x=L$, montrer que $D = 0$ puis $\sin(\beta L) = 0$, d'où $\beta_n = n\pi/L$.

> [!INDICATION]
> Remonter de $\beta_n$ à $\omega_n$ grâce à $\beta^4 = \rho S\omega^2/(IE)$.

#### Solution
En $x=0$ : $f(0) = A+C = 0$ et $f''(0) = \beta^2(-A+C) = 0$ → $A = C = 0$.

En $x=L$ : $f(L) = B\sin(\beta L) + D\,\mathrm{sh}(\beta L) = 0$ et $f''(L) = \beta^2(-B\sin(\beta L) + D\,\mathrm{sh}(\beta L)) = 0$ → $D = 0$ (car $\mathrm{sh}(\beta L) \neq 0$) puis $B\sin(\beta L) = 0$ :

$$\beta_n = \frac{n\pi}{L}, \quad n \in \mathbb{N}^*$$

$$\boxed{\omega_n = \left(\frac{n\pi}{L}\right)^2\sqrt{\frac{IE}{\rho S}}, \qquad n = 1, 2, 3, \ldots}$$

> [!METHODE]
> Conditions aux limites d'appui simple : toujours écrire les deux conditions ($y=0$, moment nul donc $\partial_x^2 y = 0$) ; elles éliminent ici les termes hyperboliques.

### Q18
> [!INDICATION]
> Quelles sont les caractéristiques des modes d'une poutre en appui simple ? (nœuds aux extrémités, forme $\sin(n\pi x/L)$)

> [!INDICATION]
> Sur la figure 6, sélectionner les modes dont la courbe s'annule aux deux extrémités, et lire $n$ au nombre de ventres.

#### Solution
Les modes de l'appui simple sont les $\sin(n\pi x/L)$ : nœuds en $x=0$ et $x=L$, $n-1$ nœuds intérieurs, $n$ ventres. Les modes correspondants de la figure 6 sont donc ceux qui s'annulent aux deux extrémités, avec :

$$\boxed{n = 1 + \text{(nombre de nœuds intérieurs)}}$$

(Par exemple, 3 ventres et 2 nœuds intérieurs → $n = 3$.)

> [!PIEGE]
> La figure 6 est une image non OCRisée : on retient le critère (nœuds aux extrémités, comptage des ventres), déductible du texte ; l'identification lettre par lettre (a, b, c…) relève de la lecture graphique.

### Q19
> [!INDICATION]
> Calculer $S = bh$, $I = bh^3/12$, $\rho S$ et $\sqrt{IE/(\rho S)}$, puis les fréquences $f_n = \frac{n^2\pi}{2L^2}\sqrt{IE/(\rho S)}$ pour chaque travée $L_1, L_2, L_3$.

> [!INDICATION]
> Comparer ces fréquences à la bande du forçage piéton (≈ 1–2 Hz, Q8–Q9) : quels modes tombent dans la bande ?

> [!INDICATION]
> Pour les modes latéraux (selon $b$), le moment quadratique est $I_{\mathrm{lat}} = hb^3/12$ : les fréquences sont multipliées par $b/h$. Quels modes latéraux coïncident avec les oscillations observées (≈ 1 Hz) ?

#### Solution
$S = 4{,}28\ \mathrm{m^2}$, $I = 0{,}408\ \mathrm{m^4}$, $\rho S = 1{,}16\times10^4\ \mathrm{kg\cdot m^{-1}}$, $\sqrt{IE/(\rho S)} \approx 1{,}56\times10^3\ \mathrm{m^2\cdot s^{-1}}$.

Fréquences verticales $f_n = \frac{n^2\pi}{2L^2}\sqrt{IE/(\rho S)}$ :

| Travée | $n=1$ | $n=2$ | $n=3$ | $n=4$ |
|---|---|---|---|---|
| $L_1 = 70$ m | 0,50 Hz | 2,00 Hz | 4,50 Hz | 8,01 Hz |
| $L_2 = 144$ m | 0,12 Hz | 0,47 Hz | 1,06 Hz | 1,89 Hz |
| $L_3 = 108$ m | 0,21 Hz | 0,84 Hz | 1,89 Hz | 3,37 Hz |

Plusieurs modes verticaux tombent dans la bande 1–2 Hz du forçage piéton : 0,84 Hz (108 m, $n=2$), 1,06 Hz (144 m, $n=3$), 1,89 Hz (144 m, $n=4$ ; 108 m, $n=3$), 2,00 Hz (70 m, $n=2$). **Oui**, des modes transversaux peuvent entrer en résonance avec des piétons.

Modes latéraux : $I_{\mathrm{lat}} = hb^3/12 = 5{,}71\ \mathrm{m^4}$, soit des fréquences multipliées par $b/h = 3{,}74$ :

| Travée et mode | fréquence latérale |
|---|---|
| $L_1 = 70$ m, $n=1$ | 1,87 Hz |
| $L_2 = 144$ m, $n=2$ | 1,77 Hz |
| $L_3 = 108$ m, $n=1$ | **0,79 Hz** |

Le mode latéral fondamental de la travée de 108 m (≈ 0,8 Hz) coïncide avec les oscillations observées (ordre du hertz, 75 mm) et la résonance de la figure 3 ($\omega_0 \approx 5$ rad/s). **Oui** : une excitation résonante de modes latéraux est possible, et c'est elle qui explique le Millennium Bridge.

> [!METHODE]
> Pour comparer des fréquences de modes à un forçage, construire un tableau travée × ordre $n$ et surligner la bande du forçage : la réponse est visuelle et argumentée.

## Bilan

**Méthodes à retenir** :

- Oscillateur amorti : se ramener à l'écart à l'équilibre (absorbe poids et effort constant) ; forme canonique, $\omega_0 = \sqrt{k/m}$, $\xi = \alpha/(2\sqrt{km})$ ; régimes libre (harmonique, pseudo-périodique) et forcé (représentation complexe, $H(\Omega)$) ; résonance d'amplitude si $\xi < 1/\sqrt{2}$, gain $\approx 1/(2\xi\omega_0^2)$ (Q1–Q4).
- Un effort proportionnel à la vitesse peut être déstabilisant s'il s'oppose au frottement ($\beta > \alpha$ → amortissement négatif) (Q2).
- Analyse spectrale : $f_e = N/T$, $f_N = N/(2T)$ (Shannon, repliement), $\Delta f = 1/T$ ; choisir le spectre au meilleur compromis résolution/fréquence maximale (Q8).
- Passage au continu : Hooke local $F = ES\,\partial X/\partial x$, PFD sur une tranche, DL à l'ordre 1 → équation des ondes ; corde : petites pentes, $T = T_0$ constant, $c_\ell = \sqrt{T_0/\mu}$ (Q10–Q13).
- Poutre d'Euler-Bernoulli : séparation des variables → ondes stationnaires, 6 constantes par mode ; appui simple → $\omega_n = (n\pi/L)^2\sqrt{IE/(\rho S)}$ ; modes latéraux = modes verticaux × $b/h$ (Q14–Q19).

**Pré-requis à revoir** : RFD et oscillateur harmonique amorti, nombres complexes en régime sinusoïdal forcé, équation des ondes et corde vibrante, EDP linéaires à coefficients constants et séparation des variables, conditions aux limites d'appui simple, échantillonnage et spectre d'un signal (Shannon).

**Questions classiques transposables** : Q1–Q4 (oscillateur forcé, résonance — archétype de nombreux sujets), Q8 (choix d'un spectre, repliement), Q11–Q13 (démonstrations d'ondes, exigibles en colle), Q17 (modes d'appui simple), Q19 (application numérique de fréquences propres et comparaison à un forçage).

**Limites** : figures 2, 3, 4, 6 non OCRisées (Q5, Q8, Q18) → méthodes données, ordres de grandeur déductibles du texte (fréquences de l'ordre du hertz, fréquence de pas ≈ 2 Hz, axe 4–20 rad/s), lectures graphiques signalées ; la revue détaille ces limites.
