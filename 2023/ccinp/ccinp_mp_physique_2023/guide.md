# CCINP MP — Physique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2023 (épreuve spécifique MP, durée 4 h, **calculatrices autorisées**). Le sujet, librement inspiré de l'univers du manga *One Piece*, comporte **trois parties totalement indépendantes et 56 questions** :

- **Partie I — Gomu no jet pistol** (Q1 à Q23) : mécanique du point et propagation des ondes mécaniques — potentiel de Morse et oscillateur harmonique (Q1–Q4), chaîne unidimensionnelle infinie d'oscillateurs couplés, relation de dispersion, vitesses de phase et de groupe (Q5–Q12), potentiel de Lennard-Jones du solide cristallin et énergie interne (Q13–Q21), passage au continu et équation de d'Alembert (Q22–Q23) ;
- **Partie II — Kami no Sabaki** (Q24 à Q44) : électromagnétisme — condensateur plan et champ électrique (Q24–Q28), équations de Maxwell et champ magnétique induit (Q29–Q31), écrantage de Debye dans un plasma thermique (Q32–Q39), décharge d'un condensateur à travers un gaz conducteur ohmique (Q40–Q44) ;
- **Partie III — Hie Hie no Mi** (Q45 à Q56) : thermodynamique — machine frigorifique réversible à source froide de température variable (Q45–Q50), cinétique de croissance d'une couche de glace en régime quasi stationnaire (Q51–Q56).

**Notions du programme mobilisées** : développement limité et oscillateur harmonique ; équations différentielles linéaires et ondes progressives périodiques, dispersion ; électrostatique (Gauss, condensateur), équations de Maxwell et loi d'Ohm locale ; statistique de Boltzmann et équation de Poisson ; premier et second principes, machines thermiques réversibles ; conduction thermique (loi de Fourier, loi de Newton) et changements d'état.

**Difficulté et gestion du temps** : 4 h pour 56 questions, soit environ 4 minutes par question en moyenne — les trois parties étant indépendantes, on peut les aborder dans n'importe quel ordre. Les questions de cours pures (Q7, Q10, Q13, Q29, Q32, Q40, Q45, Q54) rapportent vite ; les calculs numériques (Q17, Q22, Q26, Q44, Q48, Q49, Q53, Q56) aussi. **Questions abordables à ne pas laisser passer** : Q1–Q3 (dérivées simples), Q5–Q6 (PFD direct), Q11–Q12 (lecture de la courbe de dispersion), Q24–Q26 (Gauss + condensateur, formules connues), Q33–Q34 (Boltzmann linéarisé), Q42 (bilan de charge), Q46–Q47 (deux principes), Q51–Q53 (flux thermique).

**Limite de la source** : extraction texte sans lecture des figures ; pour les questions appuyées sur une figure illisible (Q3, Q4, Q9, Q15, Q35, Q43, Q45), la méthode et la réponse déductible du texte sont données, la limite est signalée, aucune valeur graphique n'est inventée.

## Partie I — Gomu no jet pistol : chaîne d'oscillateurs et onde mécanique

Cette partie enchaîne quatre modèles de complexité croissante : la molécule isolée (puits de Morse), la chaîne infinie d'oscillateurs couplés (ondes et dispersion), le solide cristallin (puits de Lennard-Jones et énergie thermique), puis le passage au continu (équation de d'Alembert). **Rappels de cours** : un puits de potentiel harmonique $V = \frac{1}{2}k(x-x_{\text{éq}})^2$ correspond à une force de rappel linéaire $F = -k(x-x_{\text{éq}})$ et à un oscillateur de pulsation $\omega_0 = \sqrt{k/m}$ ; pour une chaîne de masses $m$ reliées par des ressorts de raideur $k$ et de longueur à vide $a$, le PFD sur la masse $n$ fait intervenir $u_{n+1} - u_n$ et $u_{n-1} - u_n$ ; une onde progressive harmonique s'écrit en complexe $u_n(t) = U_0e^{i(\omega t - qna)}$.

**I.1 — Oscillateur harmonique**

### Q1
> [!INDICATION]
> La position d'équilibre est l'annulation de la dérivée de l'énergie potentielle.

> [!INDICATION]
> Factoriser $V'(x)$ pour faire apparaître le terme $1 - e^{-a(x-x_0)}$ ; vérifier que c'est bien un minimum.

#### Solution
$$V'(x) = 2V_0\left[1 - e^{-a(x-x_0)}\right]a\,e^{-a(x-x_0)}$$

$$V'(x) = 0 \iff e^{-a(x-x_0)} = 1$$

$$
\boxed{x_{\text{éq}} = x_0}
$$

C'est un minimum : $V(x_0) = 0$, $V \geq 0$, et $V''(x_0) = 2V_0a^2 > 0$.

> [!METHODE]
> Toujours commencer par $V'(x_{\text{éq}}) = 0$ et vérifier le signe de $V''$ : un puits de potentiel donne un oscillateur, un maximum une instabilité.

### Q2
> [!INDICATION]
> Poser $x = x_0 + \varepsilon$ et développer l'exponentielle $e^{-a\varepsilon}$ à l'ordre 2.

> [!INDICATION]
> Mettre le résultat sous la forme $\frac{1}{2}k\varepsilon^2$ et en déduire la force $F = -\mathrm{d}V/\mathrm{d}x$.

#### Solution
$$e^{-a\varepsilon} \simeq 1 - a\varepsilon + \frac{a^2\varepsilon^2}{2}$$

$$V(x_0+\varepsilon) \simeq V_0\left[a\varepsilon\left(1-\frac{a\varepsilon}{2}\right)\right]^2 \simeq V_0a^2\varepsilon^2 = \frac{1}{2}k\varepsilon^2$$

La force vaut $F = -V' \simeq -2V_0a^2\varepsilon = -k\varepsilon$ : c'est celle d'un ressort de raideur

$$
\boxed{k = 2V_0a^2}
$$

> [!PIEGE]
> Ne garder dans le développement que les termes jusqu'à l'ordre 2 en $\varepsilon$ : le terme en $\varepsilon^3$ (asymétrie du puits) est hors du modèle harmonique.

### Q3
> [!INDICATION]
> Appliquer le PFD à la particule de masse $m$ soumise à la force $-k\varepsilon$.

> [!INDICATION]
> Écrire la solution générale de l'oscillateur harmonique et appliquer les deux conditions initiales.

#### Solution
$$m\ddot{\varepsilon} = -k\varepsilon$$

$$\ddot{\varepsilon} + \omega_0^2\varepsilon = 0$$

$$
\boxed{\omega_0 = \sqrt{\frac{k}{m}} = a\sqrt{\frac{2V_0}{m}}}
$$

Avec $\varepsilon(0) = \beta$ et $\dot\varepsilon(0) = 0$ :

$$
\boxed{\varepsilon(t) = \beta\cos(\omega_0 t)}
$$

Graphe : sinusoïde d'amplitude $\beta$, période $T_0 = 2\pi/\omega_0$, tangente horizontale à l'origine (vitesse nulle), maximale en $t=0$.

### Q4
> [!INDICATION]
> Comparer la courbe de Morse et la parabole $V_{\text{harm}} = \frac{1}{2}k(x-x_0)^2$ : même minimum, même courbure à l'origine.

> [!INDICATION]
> Étudier les limites $x \to -\infty$ et $x \to +\infty$ de la courbe de Morse pour placer les deux courbes l'une par rapport à l'autre.

#### Solution
$$V_{\text{harm}}(x) = V_0a^2(x-x_0)^2$$

Les deux courbes sont tangentes en $x_0$ et coïncident au voisinage de $x_0$. Pour $x < x_0$, la courbe de Morse monte plus raide que la parabole ; pour $x > x_0$, elle reste en dessous et sature vers $V_0$ à l'infini (dissociation), tandis que la parabole croît sans limite. Schéma : parabole symétrique, courbe de Morse asymétrique « resserrée à gauche, aplatie à droite ».

**I.2 — Chaîne unidimensionnelle infinie d'oscillateurs harmoniques**

### Q5
> [!INDICATION]
> À $t=0$, chaque masse est à sa position d'équilibre, espacée de $a$ ; l'origine est prise en $n=0$.

#### Solution
$$
\boxed{x_n(0) = na}
$$

$$
\boxed{u_n(t) = x_n(t) - na}
$$

### Q6
> [!INDICATION]
> Écrire le PFD de la masse $n$ : deux ressorts, donc deux forces $k(u_{n\pm1} - u_n)$.

> [!INDICATION]
> Faire apparaître $\omega_0^2 = k/m$ et identifier $\alpha$.

#### Solution
$$m\ddot{u}_n = k(u_{n+1}-u_n) + k(u_{n-1}-u_n)$$

$$\ddot{u}_n = \omega_0^2\left(u_{n+1} + u_{n-1} - 2u_n\right)$$

$$
\boxed{\alpha = 2}
$$

### Q7
> [!INDICATION]
> Examiner la dépendance en temps de $u_n(t) = U_0e^{i(\omega t - qna)}$ : chaque masse oscille-t-elle sinusoïdalement ?

#### Solution
Oui, l'onde est **harmonique** : chaque masse oscille sinusoïdalement à la pulsation $\omega$ avec une amplitude constante. $U_0$ est l'**amplitude** de l'onde et $\omega$ sa **pulsation**.

### Q8
> [!INDICATION]
> Écrire $u_p(t) = u_n(t)$ avec la forme complexe ; il faut $e^{-iq(p-n)a} = 1$. Quelle est la plus petite valeur positive de $(p-n)a$ ?

#### Solution
$e^{-iq(p-n)a} = 1 \iff q(p-n)a = 2\pi m$, $m \in \mathbb{Z}$. La plus petite distance entre deux masses au repos de même déplacement ($m=1$) est :

$$
\boxed{\lambda = \frac{2\pi}{q}}
$$

$q$ est le **nombre d'onde** ($q = 2\pi/\lambda$).

### Q9
> [!INDICATION]
> Injecter la forme complexe de l'onde dans l'équation du mouvement de Q6 ; utiliser $e^{iqa} + e^{-iqa} = 2\cos(qa)$.

> [!INDICATION]
> Pour le graphe : quel est le signe de $\omega$ sur $[0, \pi/a]$ ? Quelle est la valeur en $\pi/a$ ? La courbe est-elle concave ?

#### Solution
$$-\omega^2 = \omega_0^2\left(e^{iqa} + e^{-iqa} - 2\right) = \omega_0^2(2\cos(qa) - 2)$$

$$
\boxed{\omega^2 = 4\omega_0^2\sin^2\left(\frac{qa}{2}\right)}
$$

Sur $[0, \pi/a]$ : $\omega(q) = 2\omega_0\sin(qa/2)$, courbe croissante et concave de $(0,0)$ à $(\pi/a, 2\omega_0)$.

> [!METHODE]
> Relation de dispersion d'une chaîne linéaire : toujours écrire $\omega^2 = \frac{4k}{m}\sin^2(qa/2)$ ; la pulsation maximale (coupure) vaut $2\omega_0$ en bord de zone de Brillouin.

### Q10
> [!INDICATION]
> Définitions du cours : $v_\varphi = \omega/q$ et $v_g = \mathrm{d}\omega/\mathrm{d}q$. Comment exprime-t-on graphiquement un rapport $\omega/q$ et une dérivée sur la courbe $\omega(q)$ ?

#### Solution
$v_\varphi = \omega/q$ : vitesse des surfaces d'égale phase. $v_g = \mathrm{d}\omega/\mathrm{d}q$ : vitesse de l'enveloppe et de l'énergie.

Sur le graphe de Q9 : $v_\varphi$ = pente de la **droite origine → point** $(q,\omega(q))$ ; $v_g$ = pente de la **tangente** à la courbe en ce point.

### Q11
> [!INDICATION]
> Le milieu est-il dispersif si $v_\varphi$ dépend de $q$ ? La relation de dispersion impose une condition sur $\omega$ pour que $\sin^2(qa/2) \leq 1$.

#### Solution
Oui, dispersif car $v_\varphi = \frac{2\omega_0}{q}\sin(qa/2)$ dépend de $q$.

$$
\boxed{\omega \leq 2\omega_0}
$$

La chaîne est un **filtre passe-bas** de pulsation de coupure $\omega_c = 2\omega_0$ : au-delà, pas d'onde propagative.

### Q12
> [!INDICATION]
> Calculer $v_g = \mathrm{d}\omega/\mathrm{d}q = \omega_0a\cos(qa/2)$ et $v_\varphi = \omega/q$ dans les deux cas.

> [!INDICATION]
> Pour $q = \pi/a$ : quelle est la pulsation ? Que vaut $\cos(\pi/2)$ ? Interpréter une vitesse de groupe nulle.

#### Solution
Pour $q = \pi/a$ ($\omega = 2\omega_0$) :

$$
\boxed{v_\varphi = \frac{2\omega_0a}{\pi}}
$$

$$
\boxed{v_g = 0}
$$

Onde **stationnaire** en limite de bande : l'énergie ne se propage plus.

Pour $q = \pi/(2a)$ ($\omega = \sqrt{2}\,\omega_0$) :

$$
\boxed{v_\varphi = \frac{2\sqrt{2}\,\omega_0a}{\pi} \approx 0{,}90\,\omega_0a}
$$

$$
\boxed{v_g = \frac{\sqrt{2}}{2}\omega_0a \approx 0{,}71\,\omega_0a}
$$

Onde **progressive** ($v_g > 0$, $v_g < v_\varphi$).

**I.3 — Solide cristallin**

### Q13
> [!INDICATION]
> Quelle interaction domine à très courte distance (recouvrement des nuages électroniques) ? À longue distance (interactions de van der Waals) ?

#### Solution
$\dfrac{A}{x^{12}}$ : répulsion de courte portée (exclusion de Pauli). $-\dfrac{B}{x^6}$ : attraction de van der Waals (London) à longue portée.

### Q14
> [!INDICATION]
> L'équilibre $a$ annule $V'$ : en déduire une relation entre $A$, $B$ et $a$. Exprimer ensuite $V(a)$.

#### Solution
$$V'(a) = 0 \iff -\frac{12A}{a^{13}} + \frac{6B}{a^7} = 0 \iff A = \frac{Ba^6}{2}$$

$$V(a) = -\frac{B}{2a^6} = -\Theta_0$$

$$
\boxed{\Theta_0 = \frac{B}{2a^6}}
$$

$$V(x) = \Theta_0\left[\left(\frac{a}{x}\right)^{12} - 2\left(\frac{a}{x}\right)^6\right]$$

### Q15
> [!INDICATION]
> Évaluer les trois courbes en $x/a = 1$ : quelles valeurs prennent $\left(\frac{a}{x}\right)^{12}$, $2\left(\frac{a}{x}\right)^6$ et $\frac{V}{\Theta_0}$ ?

> [!INDICATION]
> Où s'annule $\frac{V}{\Theta_0}$ ? Où les deux courbes positives se coupent-elles ? Laquelle domine à gauche, laquelle à droite ?

#### Solution
En $x/a = 1$ : $\left(\frac{a}{x}\right)^{12} = 1$, $2\left(\frac{a}{x}\right)^6 = 2$, $\frac{V}{\Theta_0} = -1$. La courbe de $\frac{V}{\Theta_0}$ est la seule négative ; elle s'annule en $x/a = 2^{-1/6} \approx 0{,}89$, point où les deux courbes positives se coupent (valeur 4). À gauche de ce point, $\left(\frac{a}{x}\right)^{12}$ domine ; à droite, c'est $2\left(\frac{a}{x}\right)^6$ (décroissance en $x^{-6}$ la plus lente). (Les labels « Courbe 1/2/3 » de la figure du sujet ne sont pas lisibles dans le texte extrait : on identifie par ces critères, sans inventer de correspondance numérique.)

### Q16
> [!INDICATION]
> Formule de Taylor à l'ordre 2 en $a$ : $V(x) \simeq V(a) + \frac{1}{2}V''(a)(x-a)^2$. Calculer $V''(a)$.

#### Solution
$$V''(x) = \Theta_0\left[\frac{156a^{12}}{x^{14}} - \frac{84a^6}{x^8}\right]$$

$$V''(a) = \frac{72\Theta_0}{a^2}$$

$$
\boxed{k = V''(a) = \frac{72\Theta_0}{a^2}}
$$

Tant que l'amplitude des oscillations reste négligeable devant $a$, la liaison est un ressort de raideur $k$.

> [!METHODE]
> Raideur d'un puits de potentiel : $k = V''(x_{\text{éq}})$ — toujours vrai au voisinage d'un minimum, quel que soit le potentiel.

### Q17
> [!INDICATION]
> Convertir $\Theta_0$ en joules (1 eV = $1{,}602\times10^{-19}$ J), puis appliquer les formules de Q16 et Q3.

#### Solution
$$k = \frac{72\times1{,}602\times10^{-20}}{(2{,}0\times10^{-10})^2}$$

$$
\boxed{k \approx 28{,}8\ \text{N}\cdot\text{m}^{-1}}
$$

$$\omega_0 = \sqrt{\frac{28{,}8}{1{,}0\times10^{-25}}}$$

$$
\boxed{\omega_0 \approx 1{,}7\times10^{13}\ \text{rad}\cdot\text{s}^{-1}}
$$

### Q18
> [!INDICATION]
> Passer en notation réelle $u_n = U_0\cos(\omega t - qna)$, dériver pour obtenir la vitesse, puis moyenner $\sin^2$ sur une période.

#### Solution
$$E_{c,n} = \frac{1}{2}m\dot{u}_n^2 = \frac{1}{2}m\omega^2U_0^2\sin^2(\omega t - qna)$$

$$\boxed{\langle E_c\rangle = \frac{1}{4}m\omega^2U_0^2}$$

Pour $N$ atomes :

$$\boxed{\langle E_c\rangle_N = \frac{N}{4}m\omega^2U_0^2}$$

### Q19
> [!INDICATION]
> L'énergie d'un ressort $\frac{1}{2}k(\Delta u)^2$ se partage entre les deux atomes qu'il relie : l'atome $n$ « possède » la moitié de chacun de ses deux ressorts.

#### Solution
$$
\boxed{E_p = \frac{k}{4}\left[(u_{n+1}-u_n)^2 + (u_n-u_{n-1})^2\right]}
$$

### Q20
> [!INDICATION]
> Exprimer $u_{n+1} - u_n$ avec la forme de l'onde (formule de transformation cos A − cos B), moyenner le carré, puis utiliser la relation de dispersion et $k = m\omega_0^2$.

#### Solution
$$u_{n+1}-u_n = -2U_0\sin\left(\frac{qa}{2}\right)\sin\left(\omega t - qna - \frac{qa}{2}\right)$$

$$\langle E_p\rangle = kU_0^2\sin^2\left(\frac{qa}{2}\right) = kU_0^2\frac{\omega^2}{4\omega_0^2}$$

$$
\boxed{\langle E_p\rangle = \frac{1}{4}m\omega^2U_0^2}
$$

Égale à l'énergie cinétique moyenne : équipartition sur l'onde.

> [!PIEGE]
> Ne pas oublier le partage moitié-moitié des ressorts en Q19 : écrire directement $\frac{1}{2}k(u_{n+1}-u_n)^2$ par atome compterait chaque ressort en double.

### Q21
> [!INDICATION]
> Somme cinétique + potentiel par atome, puis théorème d'équipartition : chaque terme quadratique vaut $\frac{1}{2}k_BT$ en moyenne. Ne pas oublier les trois directions découplées du cristal 3D.

#### Solution
Par atome en 1D : $\langle E\rangle = \frac{1}{2}m\omega^2U_0^2$, et à l'équilibre thermique $\langle E\rangle = k_BT$ (un terme cinétique + un terme potentiel, chacun $\frac{1}{2}k_BT$) :

$$
\boxed{U = Nk_BT}\;\text{(1D)}
$$

$$
\boxed{U = 3Nk_BT}\;\text{(cristal 3D)}
$$

(loi de Dulong et Petit, $C_V = 3R$ par mole).

**I.4 — Du discret au continu**

### Q22
> [!INDICATION]
> Inverser la relation de dispersion pour obtenir $q(\omega)$, puis $\lambda = 2\pi/q$. Quelle approximation vaut pour $\omega \ll \omega_0$ ?

> [!INDICATION]
> Application numérique avec $\omega_0$ de Q17 et $f = 500$ kHz ; comparer $\lambda$ à $a$.

#### Solution
$$q = \frac{2}{a}\arcsin\left(\frac{\omega}{2\omega_0}\right)$$

$$
\boxed{\lambda = \frac{\pi a}{\arcsin\left(\frac{\omega}{2\omega_0}\right)} \simeq \frac{2\pi a\omega_0}{\omega} = \frac{a\omega_0}{f}}
$$

$$\lambda \approx \frac{2{,}0\times10^{-10}\times1{,}7\times10^{13}}{5{,}0\times10^5}$$

$$
\boxed{\lambda \approx 6{,}8\ \text{mm}}
$$

Commentaire : $\lambda/a \approx 3\times10^7 \gg 1$, le milieu continu est légitime.

### Q23
> [!INDICATION]
> Développement limité de $u_{n+1} + u_{n-1} - 2u_n$ à l'ordre 2 en $a$ pour faire apparaître $\partial^2u/\partial x^2$.

> [!INDICATION]
> Identifier la célérité $c^2 = ka^2/m$ et calculer $c = a\omega_0$ numériquement.

#### Solution
$$u_{n+1} + u_{n-1} - 2u_n \simeq a^2\frac{\partial^2u}{\partial x^2}$$

$$
\frac{\partial^2u}{\partial t^2} = \frac{ka^2}{m}\frac{\partial^2u}{\partial x^2}
$$

$$
\boxed{c = a\omega_0 \approx 3{,}4\times10^3\ \text{m}\cdot\text{s}^{-1}}
$$

**Compléments de cours — Partie I (oscillateurs, ondes, solide cristallin).** Le puits de Morse $V = V_0[1-e^{-a(x-x_0)}]^2$ n'est harmonique qu'au fond du puits : $k = V''(x_0) = 2V_0a^2$, et il sature à $V_0$ (énergie de dissociation). Le potentiel de Lennard-Jones $V = \Theta_0[(a/x)^{12} - 2(a/x)^6]$ a son minimum $-\Theta_0$ en $x=a$ avec $k = 72\Theta_0/a^2$. Pour la chaîne d'oscillateurs, l'onde $u_n = U_0e^{i(\omega t - qna)}$ n'existe que si $\omega \le 2\omega_0$ ; la courbe $\omega(q)$ sur $[0,\pi/a]$ (première zone de Brillouin) donne $v_\varphi$ (pente de la sécante depuis l'origine) et $v_g$ (pente de la tangente) ; en $q=\pi/a$, $v_g = 0$ (onde stationnaire). Énergie d'une onde harmonique dans la chaîne : $\langle E_c\rangle = \langle E_p\rangle = \frac{1}{4}m\omega^2U_0^2$ par atome. Au continu, $c = a\omega_0$ et $\lambda = c/f$. À l'équilibre thermique, l'équipartition donne $k_BT$ par atome et par dimension (Dulong-Petit : $U = 3Nk_BT$).

## Partie II — Kami no Sabaki : électrodynamique classique

Cette partie traite d'abord un condensateur plan « géant » (champ électrique uniforme, puis régime variable et champ magnétique induit par Maxwell-Ampère), puis la physique d'un plasma (écrantage de Debye par statistique de Boltzmann), enfin la décharge d'un condensateur rempli d'un gaz devenu conducteur ohmique. **Rappels de cours** : théorème de Gauss pour un plan chargé infini ($E = \sigma/\varepsilon_0$) ; condensateur plan ($U = \sigma d/\varepsilon_0$) ; équations de Maxwell ; théorème d'Ampère-Maxwell $\oint\vec{B}\cdot\mathrm{d}\vec{\ell} = \mu_0 i_{\text{enlacé}} + \frac{1}{c^2}\frac{\mathrm{d}\Phi_E}{\mathrm{d}t}$ ; répartition de Boltzmann $n = n_0e^{-E_p/k_BT}$ ; équation de Poisson $\Delta U = -\rho/\varepsilon_0$ ; loi d'Ohm locale $\vec{j} = \gamma\vec{E}$.

**II.1 — Champs électromagnétiques dans un condensateur**

### Q24
> [!INDICATION]
> Négliger les effets de bord = armatures infinies : quelles invariances (translation, rotation) et quelles symétries (plans contenant Oz) en déduire pour la direction de $\vec{E}$ ?

> [!INDICATION]
> Appliquer le théorème de Gauss à un cylindre qui traverse la couche chargée : quel champ entre les armatures ?

#### Solution
Invariances et symétries imposent $\vec{E} = E(z)\vec{u}_z$. Gauss donne, entre les armatures :

$$
\boxed{\vec{E} = -\frac{\sigma_0}{\varepsilon_0}\vec{u}_z \;(0<z<d)}
$$

champ uniforme dirigé de l'armature positive vers le sol.

> [!PIEGE]
> Le signe : le potentiel décroît de $U_0$ (air) à 0 (sol), donc $\vec{E} = -\mathrm{grad}\,U$ est dirigé suivant $-\vec{u}_z$.

### Q25
> [!INDICATION]
> $U_0 = -\int_0^d E_z\,\mathrm{d}z$ avec $E_z$ constante.

#### Solution
$$
\boxed{U_0 = \frac{\sigma_0 d}{\varepsilon_0}}
$$

### Q26
> [!INDICATION]
> $E = U_0/d$ et $\sigma_0 = \varepsilon_0U_0/d$ ; application numérique avec $d = 5{,}0$ m et $U_0 = 1{,}0\times10^5$ V.

#### Solution
$$
\boxed{E \approx 2{,}0\times10^4\ \text{V}\cdot\text{m}^{-1}}
$$

$$
\boxed{\sigma_0 \approx 1{,}8\times10^{-7}\ \text{C}\cdot\text{m}^{-2}}
$$

### Q27
> [!INDICATION]
> Comparer $E$ calculé au champ disruptif de l'air $3{,}6\times10^6\ \text{V}\cdot\text{m}^{-1}$.

#### Solution
$$E \approx 2{,}0\times10^4 \ll 3{,}6\times10^6\ \text{V}\cdot\text{m}^{-1}$$

$$
\boxed{\text{Non, pas de claquage (marge } \approx 180\text{)}}
$$

### Q28
> [!INDICATION]
> En basse fréquence (régime quasi statique), la relation champ-potentiel du statique reste valable à chaque instant : $\vec{E} = -\frac{U_0\cos(\omega t)}{d}\vec{u}_z$.

#### Solution
$$
\boxed{E_0 = -\frac{U_0}{d}}
$$

### Q29
> [!INDICATION]
> Citer les quatre équations de Maxwell dans le vide (avec $\rho$ et $\vec{j}$).

#### Solution
$$
\vec{\operatorname{div}}\vec{E} = \frac{\rho}{\varepsilon_0}
$$

$$
\vec{\operatorname{div}}\vec{B} = 0
$$

$$
\vec{\operatorname{rot}}\vec{E} = -\frac{\partial\vec{B}}{\partial t}
$$

$$
\vec{\operatorname{rot}}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}
$$

### Q30
> [!INDICATION]
> $\vec{E}$ variant dans le temps, quelle équation de Maxwell prouve l'existence de $\vec{B}$ ? Quelles symétries du problème (rotation autour de Oz, réflexion par un plan contenant Oz) donnent la direction de $\vec{B}$ ?

#### Solution
Maxwell-Ampère : $\vec{\operatorname{rot}}\vec{B} = \mu_0\varepsilon_0\,\partial\vec{E}/\partial t \neq \vec{0}$, donc $\vec{B}$ existe. Les symétries (invariance par rotation autour de $(Oz)$, réflexion par les plans contenant $(Oz)$) imposent :

$$
\boxed{\vec{B}(M,t) = B(r,z,t)\,\vec{e}_\theta}
$$

> [!METHODE]
> Argument de symétrie standard : pour un champ axial (vecteur axial comme $\vec{B}$) invariant par rotation autour d'un axe, seules les composantes orthoradiales peuvent subsister après réflexion par les plans contenant l'axe.

### Q31
> [!INDICATION]
> Appliquer Ampère-Maxwell à un cercle de rayon $r$ centré sur l'axe : pas de courant de conduction entre les armatures, seulement le terme de déplacement $\varepsilon_0\mathrm{d}\Phi_E/\mathrm{d}t$. Quelle est la surface s'appuyant sur le contour ?

#### Solution
$$\oint\vec{B}\cdot\mathrm{d}\vec{\ell} = \mu_0\varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} = \frac{1}{c^2}\frac{\mathrm{d}\Phi_E}{\mathrm{d}t}$$

$$
\boxed{c = \frac{1}{\sqrt{\mu_0\varepsilon_0}}}
$$

avec $\Phi_E = E_z\pi r^2$ (disque de rayon $r$). On en tire $B = \frac{\mu_0\varepsilon_0 r}{2}\frac{\mathrm{d}E_z}{\mathrm{d}t}$.

**II.2 — Écrantage dans un plasma thermique**

### Q32
> [!INDICATION]
> Énergie potentielle d'une charge $q$ en un point de potentiel $U$ : $E_p = qU$. Préciser le cas de l'électron.

#### Solution
$$
\boxed{E_p = q\,U(r)}
$$

Pour un électron ($q = -e$) : $E_p = -e\,U(r)$.

### Q33
> [!INDICATION]
> Répartition de Boltzmann pour les ions de charge $+e$ : $n_+ = n_e\,e^{-eU/k_BT}$. Que signifie « très haute température » ? Linéariser.

#### Solution
$$
\frac{e|U|}{k_BT} \ll 1
$$

$$
\boxed{n_+ \simeq n_e\left(1 - \frac{eU}{k_BT}\right)}
$$

La « haute température » signifie $k_BT \gg e|U|$ : l'agitation thermique domine l'énergie électrostatique.

### Q34
> [!INDICATION]
> Même répartition pour les électrons, de charge $-e$ : le signe de l'exposant change.

#### Solution
$$
\boxed{n_- \simeq n_e\left(1 + \frac{eU}{k_BT}\right)}
$$

### Q35
> [!INDICATION]
> Tracer les deux droites $n_\pm(U)$ : quelles pentes, quel point commun en $U=0$ ? Que vaut $n_- - n_+$ pour $U>0$ ?

#### Solution
Deux droites passant par $(0, n_e)$ : $n_+$ décroissante (pente $-n_ee/k_BT$), $n_-$ croissante (pente $+n_ee/k_BT$). Pour $U>0$, $n_- > n_e > n_+$ : accumulation d'électrons autour de l'ion positif (écrantage).

### Q36
> [!INDICATION]
> Poisson : $\Delta U = -\rho/\varepsilon_0$ avec $\rho = e(n_+ - n_-)$ ; substituer Q33–Q34. En symétrie sphérique, $\Delta U = U'' + 2U'/r$.

#### Solution
$$\rho = e(n_+ - n_-) \simeq -\frac{2e^2n_e}{k_BT}U$$

$$
\boxed{\frac{\mathrm{d}^2U}{\mathrm{d}r^2} + \frac{2}{r}\frac{\mathrm{d}U}{\mathrm{d}r} - \frac{2e^2n_e}{\varepsilon_0k_BT}U = 0}
$$

### Q37
> [!INDICATION]
> Poser $Z = rU$ : exprimer $Z''$ en fonction de $rU'' + 2U' = r\Delta U$. Quelle équation simple obtient-on ? Identifier $\lambda_D$.

#### Solution
$$Z'' = r\Delta U = \frac{Z}{\lambda_D^2}$$

$$
\boxed{\frac{\mathrm{d}^2Z}{\mathrm{d}r^2} - \frac{Z}{\lambda_D^2} = 0}
$$

$$
\boxed{\lambda_D = \sqrt{\frac{\varepsilon_0k_BT}{2n_ee^2}}}
$$

### Q38
> [!INDICATION]
> Solution générale de $Z'' = Z/\lambda_D^2$ bornée en $+\infty$. Quelle condition aux limites en $r \to 0$ (potentiel coulombien de l'ion central) fixe la constante ?

#### Solution
$$
\boxed{U(r) = \frac{e}{4\pi\varepsilon_0 r}e^{-r/\lambda_D}}
$$

$\lambda_D$ = **longueur de Debye**, distance d'écrantage de la charge par le plasma neutre ; pour $r \gg \lambda_D$, $U \approx 0$.

> [!METHODE]
> Le changement de variable $Z = rU$ est le truc standard pour ramener l'équation de Poisson radiale à une équation linéaire à coefficients constants.

### Q39
> [!INDICATION]
> Pour $r \neq 0$, utiliser $\rho = -\varepsilon_0\Delta U = -\frac{\varepsilon_0}{\lambda_D^2}U$, puis intégrer $Q(r) = 4\pi\int_0^r \rho r'^2\mathrm{d}r'$ avec l'intégrale donnée. Quelles limites en $r=0$ et $r\to\infty$ ?

#### Solution
$$Q(r) = -\frac{e}{\lambda_D^2}\int_0^r r'e^{-r'/\lambda_D}\mathrm{d}r'$$

$$
\boxed{Q(r) = -e\left[1 - e^{-r/\lambda_D}\left(1+\frac{r}{\lambda_D}\right)\right]}
$$

$Q(0) = 0$ et $Q(+\infty) = -e$ : écrantage parfait (le nuage écrant vaut exactement $-e$).

**II.3 — Décharge du condensateur de plasma**

### Q40
> [!INDICATION]
> $j = \gamma E$ : écrire les unités SI de $\gamma$ à partir de celles de $j$ (A/m²) et de $E$ (V/m).

#### Solution
$$
\boxed{[\gamma] = \text{S}\cdot\text{m}^{-1} = \Omega^{-1}\cdot\text{m}^{-1}}
$$

### Q41
> [!INDICATION]
> Loi d'Ohm locale avec le champ du condensateur, $\sigma_{\text{air}}$ étant maintenant fonction du temps.

#### Solution
$$
\boxed{\vec{j} = -\frac{\gamma\,\sigma_{\text{air}}(t)}{\varepsilon_0}\vec{u}_z}
$$

### Q42
> [!INDICATION]
> Bilan de charge de la couche surfacique d'air : le courant qui en part fait diminuer $\sigma_{\text{air}}$. Retrouver une équation du type $\mathrm{d}\sigma/\mathrm{d}t + \sigma/\tau = 0$.

#### Solution
$$\frac{\mathrm{d}\sigma_{\text{air}}}{\mathrm{d}t} = -\frac{\gamma}{\varepsilon_0}\sigma_{\text{air}}$$

$$
\boxed{\frac{\mathrm{d}\sigma_{\text{air}}}{\mathrm{d}t} + \frac{\sigma_{\text{air}}}{\tau} = 0}
$$

$$
\boxed{\tau = \frac{\varepsilon_0}{\gamma}}
$$

### Q43
> [!INDICATION]
> Solution de l'équation de relaxation : exponentielle décroissante. Où est la constante de temps sur le graphe ?

#### Solution
$$
\boxed{\sigma_{\text{air}}(t) = \sigma_0e^{-t/\tau}}$$

graphe : exponentielle de $\sigma_0$ vers 0, tangente à l'origine coupant l'axe en $t = \tau$.

### Q44
> [!INDICATION]
> $\tau = \varepsilon_0/\gamma$ et $j(0) = \gamma\sigma_0/\varepsilon_0 = \sigma_0/\tau$ ; application numérique.

#### Solution
$$
\boxed{\tau \approx 8{,}9\times10^{-32}\ \text{s}}
$$

$$
\boxed{j(0) \approx 1{,}1\times10^{23}\ \text{A}\cdot\text{m}^{-2}}
$$

**Compléments de cours — Partie II (électromagnétisme et plasma).** Condensateur plan (effets de bord négligés) : $\vec{E} = \frac{\sigma}{\varepsilon_0}$ entre les armatures, $U = \frac{\sigma d}{\varepsilon_0}$, $\vec{E} = -\frac{U}{d}\vec{u}_z$. En régime variable lent (approximation quasi statique), Ampère-Maxwell sur un cercle de rayon $r$ donne $B\,2\pi r = \frac{1}{c^2}\frac{\mathrm{d}}{\mathrm{d}t}(E\pi r^2)$, d'où $B = \frac{r}{2c^2}\frac{\mathrm{d}E}{\mathrm{d}t}$ : c'est le champ magnétique de l'onde électromagnétique plane associée. Dans un plasma à l'équilibre, Boltzmann linéarisé ($e|U| \ll k_BT$) + Poisson donnent le potentiel écranté de Yukawa $U = \frac{e}{4\pi\varepsilon_0r}e^{-r/\lambda_D}$ avec $\lambda_D = \sqrt{\varepsilon_0k_BT/(2n_ee^2)}$ ; la charge du nuage écrant vaut $-e$ au total. Décharge d'un condensateur à travers un conducteur ohmique de conductivité $\gamma$ : $\tau = \varepsilon_0/\gamma$ (temps de relaxation des charges, très bref pour un bon conducteur).

## Partie III — Hie Hie no Mi : thermodynamique

Cette partie applique les deux principes à une machine frigorifique réversible dont la source froide (une masse d'eau de mer) refroidit de $\theta_c$ à $T_f$ puis gèle, puis modélise la croissance quasi stationnaire d'un pont de glace. **Rappels de cours** : premier principe d'un cycle élémentaire de machine thermique : $\delta W + \delta Q_f + \delta Q_c = 0$ (convention récepteur) ; second principe d'une machine réversible : $\frac{\delta Q_f}{T_f} + \frac{\delta Q_c}{T_c} = 0$ ; efficacité frigorifique $e = Q_f/W$ ; premier principe local en conduction : $\vec{\operatorname{div}}\vec{j}_Q = \sigma$ en stationnaire, loi de Fourier $\vec{j}_Q = -\lambda\vec{\mathrm{grad}}T$, loi de Newton $\delta Q = -h(T-T_{\text{ext}})\mathrm{d}S\,\mathrm{d}t$ ; changements d'état à $T_f$, 1 bar, enthalpie de fusion $L_{\text{fus}}$. Données du document : $M = 18{,}0\ \text{g/mol}$, $T_f = 273{,}15$ K, $L_{\text{fus}} = 333{,}3\ \text{kJ/kg}$, $\rho_{\text{glace}} = 990\ \text{kg/m}^3$, $\rho_{\text{eau}} = 1000\ \text{kg/m}^3$, $c_{\text{glace}} = 2{,}05\ \text{kJ/kg/K}$, $c_{\text{eau}} = 4{,}18\ \text{kJ/kg/K}$.

**III.1 — Machine frigorifique avec une source de température variable**

### Q45
> [!INDICATION]
> Schéma-bloc classique d'une machine frigorifique : source froide (mer à $T'$), source chaude (atmosphère à $\theta_c$), machine (S) au centre ; flèches des transferts réels : $Q_f$ reçu par S de la mer, $Q_c$ cédé par S à l'atmosphère, $W$ travail reçu par S.

#### Solution
```text
   source froide (mer, T')            source chaude (atmosphère, θc = 293 K)
         │                                    │
         │ δQf > 0  (reçu par S)             │ δQc < 0  (cédé par S)
         ▼                                    ▼
         └────────────►  (S)  ◄───────────────┘
                        ▲
                        │ δW > 0  (travail reçu par S)
```

### Q46
> [!INDICATION]
> Machine réversible parcourant un cycle : écrire le second principe infinitésimal avec les températures des deux sources.

#### Solution
$$\frac{\delta Q_f}{T'} + \frac{\delta Q_c}{\theta_c} = 0$$

$$
\boxed{\delta Q_c = -\frac{\theta_c}{T'}\delta Q_f}
$$

### Q47
> [!INDICATION]
> Premier principe sur le cycle élémentaire de S : $\delta W = -\delta Q_f - \delta Q_c$. Bilan thermique de l'eau : $mc_{\text{eau}}\mathrm{d}T' = -\delta Q_f$. Éliminer $\delta Q_f$, intégrer de $\theta_c$ à $T_f$ à $P$ constant.

#### Solution
$$P = -mc_{\text{eau}}\frac{\mathrm{d}T'}{\mathrm{d}t}\frac{\theta_c-T'}{T'}$$

$$
\boxed{\Delta t = \frac{mc_{\text{eau}}}{P}\left[\theta_c\ln\left(\frac{\theta_c}{T_f}\right) - (\theta_c-T_f)\right]}
$$

> [!PIEGE]
> La source froide a une température variable : on ne peut pas écrire $W = Q_f(\theta_c-T_f)/T_f$ directement ; il faut intégrer sur le refroidissement (d'où le logarithme).

### Q48
> [!INDICATION]
> $P_{\min} = W/\Delta t$ avec $\Delta t = 600$ s ; évaluer le crochet $[\theta_c\ln(\theta_c/T_f) - (\theta_c-T_f)]$ en kelvins.

#### Solution
$$\theta_c\ln\frac{\theta_c}{T_f} - (\theta_c-T_f) \approx 0{,}68\ \text{K}$$

$$
\boxed{P_{\min} \approx 4{,}7\times10^3\ \text{W} \approx 4{,}7\ \text{kW}}
$$

### Q49
> [!INDICATION]
> Pendant la congélation, $T' = T_f$ constante : $W' = mL_{\text{fus}}\frac{\theta_c-T_f}{T_f}$ (Carnot à température de source froide constante). Diviser par $P_{\min}$.

#### Solution
$$
\boxed{\Delta t' = \frac{mL_{\text{fus}}(\theta_c-T_f)}{T_fP_{\min}}}
$$

$$
\boxed{\Delta t' \approx 5{,}1\times10^3\ \text{s} \approx 85\ \text{min}}
$$

### Q50
> [!INDICATION]
> Efficacité frigorifique totale : chaleur totale extraite de la mer (refroidissement + fusion) sur travail total reçu $P(\Delta t + \Delta t')$.

#### Solution
$$
\boxed{e = \frac{mc_{\text{eau}}(\theta_c-T_f) + mL_{\text{fus}}}{P(\Delta t+\Delta t')}}
$$

$$
\boxed{e \approx 15}
$$

**III.2 — Cinétique de la formation de la glace**

### Q51
> [!INDICATION]
> Premier principe sur la tranche $[x, x+\mathrm{d}x]$ en régime stationnaire : écrire le bilan des puissances thermiques (conduction entrante/sortante + source volumique $\sigma$). Forme locale en 1D.

#### Solution
$$\vec{\operatorname{div}}\vec{j}_Q = \sigma$$

$$
\boxed{\frac{\mathrm{d}j_Q}{\mathrm{d}x} = \sigma}
$$

### Q52
> [!INDICATION]
> Y a-t-il une source volumique dans la glace ? Que devient alors $\mathrm{d}j_Q/\mathrm{d}x$ ? Quelle est la valeur du flux, sachant que la machine extrait $P'$ en $x=0$ ?

#### Solution
$\sigma = 0$ dans la glace :

$$\frac{\mathrm{d}j_Q}{\mathrm{d}x} = 0$$

$$
\boxed{j_Q = \text{constante} = -\frac{P'}{S}}
$$

Le flux est conservatif.

### Q53
> [!INDICATION]
> Bilan au front de glace : la chaleur latente du débit massique qui gèle ($\rho_{\text{glace}}S v_0$) est évacuée vers la machine, donc égale à $P'$. En déduire $v_0$, puis $P'$ avec $v_0 = D/\delta t$.

#### Solution
$$P' = \rho_{\text{glace}}SL_{\text{fus}}v_0$$

$$
\boxed{v_0 = \frac{P'}{\rho_{\text{glace}}SL_{\text{fus}}} = \text{constante}}
$$

$$v_0 = \frac{5{,}0\times10^4}{600}$$

$$
\boxed{v_0 \approx 83\ \text{m}\cdot\text{s}^{-1}}
$$

$$P' = 990\times10^{-3}\times333{,}3\times10^3\times83{,}3$$

$$
\boxed{P' \approx 2{,}7\times10^7\ \text{W} \approx 27\ \text{MW}}
$$

### Q54
> [!INDICATION]
> Isoler $h$ dans $\delta Q = -h(T-\theta_c)\mathrm{d}S\,\mathrm{d}t$ et donner son unité SI.

#### Solution
$$
\boxed{[h] = \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}
$$

### Q55
> [!INDICATION]
> Premier principe sur la tranche, avec en plus l'échange avec l'air sur la face supérieure (largeur $\sqrt{S}$) : écrire $\mathrm{d}j_Q/\mathrm{d}x$ en fonction de $T(x)$. Intégrer de 0 à D avec $j_Q(0) = -P'/S$ et $j_Q(D) = -\rho L v'$.

> [!INDICATION]
> Dans l'approximation « situation peu modifiée », $T(x) \approx T_f$ : exprimer $v_a$.

#### Solution
$$\frac{\mathrm{d}j_Q}{\mathrm{d}x} = -\frac{h}{\sqrt{S}}(T(x)-\theta_c)$$

$$\rho_{\text{glace}}L_{\text{fus}}v' = \frac{P'}{S} - \frac{h}{\sqrt{S}}\int_0^D(\theta_c-T(x))\mathrm{d}x$$

$$
\boxed{v' = v_0 - v_a}
$$

$$
\boxed{v_a = \frac{h(\theta_c-T_f)D}{\rho_{\text{glace}}\sqrt{S}L_{\text{fus}}}}
$$

### Q56
> [!INDICATION]
> L'augmentation relative de puissance vaut $Q_a/P' = v_a/v_0$ ; calculer $v_a$ numériquement ($h = 42$ USI, $\theta_c - T_f = 19{,}85$ K) puis diviser par $v_0 = 83\ \text{m/s}$.

#### Solution
$$v_a = \frac{42\times19{,}85\times5{,}0\times10^4}{990\times\sqrt{10^{-3}}\times333{,}3\times10^3} \approx 4{,}0\ \text{m}\cdot\text{s}^{-1}$$

$$
\boxed{\frac{\Delta P}{P'} = \frac{v_a}{v_0} \approx 4{,}8\times10^{-2} \approx 5\ \%}
$$

**Compléments de cours — Partie III (thermodynamique).** Machine thermique réversible en convention récepteur : $\delta W + \delta Q_f + \delta Q_c = 0$ et $\frac{\delta Q_f}{T_f} + \frac{\delta Q_c}{T_c} = 0$, d'où $\delta W = \delta Q_f\frac{T_c - T_f}{T_f}$ et l'efficacité de Carnot frigorifique $e = \frac{T_f}{T_c-T_f}$. Si la source froide varie, intégrer : refroidissement de $\theta_c$ à $T_f$ d'une masse $m$ d'eau à $P$ constant, $\Delta t = \frac{mc}{P}[\theta_c\ln(\theta_c/T_f) - (\theta_c-T_f)]$ ; congélation à $T_f$ : $W' = mL\frac{\theta_c-T_f}{T_f}$. Croissance quasi stationnaire d'une couche de glace : bilan du front $\rho S L v = P_{\text{extraite}}$ ; avec pertes convectives en surface (loi de Newton, $h$ en $\text{W m}^{-2}\text{K}^{-1}$), $v' = v_0 - v_a$ avec $v_a = \frac{h(\theta_c-T_f)D}{\rho\sqrt{S}L}$ dans l'approximation $T \approx T_f$. Premier principe local en conduction stationnaire : $\vec{\operatorname{div}}\vec{j}_Q = \sigma$ (source volumique), et loi de Fourier $\vec{j}_Q = -\lambda\vec{\mathrm{grad}}T$.

## Bilan

**Méthodes à retenir** :

- Puits de potentiel quelconque : équilibre en $V' = 0$, raideur $k = V''(x_{\text{éq}})$ (Morse : $k = 2V_0a^2$ ; Lennard-Jones : $k = 72\Theta_0/a^2$), oscillateur de pulsation $\omega_0 = \sqrt{k/m}$ (Q1–Q3, Q14–Q17).
- Chaîne d'oscillateurs couplés : PFD sur la masse $n$, forme complexe $U_0e^{i(\omega t - qna)}$, relation de dispersion $\omega^2 = 4\omega_0^2\sin^2(qa/2)$ ; milieu dispersif, passe-bas de coupure $2\omega_0$ ; $v_\varphi = \omega/q$ (pente de la sécante), $v_g = \mathrm{d}\omega/\mathrm{d}q$ (pente de la tangente) ; $v_g = 0$ en $q = \pi/a$ (onde stationnaire) (Q5–Q12).
- Énergie d'une onde dans la chaîne : $\langle E_c\rangle = \langle E_p\rangle = \frac{1}{4}m\omega^2U_0^2$ par atome (ressorts partagés moitié-moitié) ; équipartition → $U = 3Nk_BT$ (Q18–Q21). Passage au continu : $c = a\omega_0$, $\lambda = c/f$ (Q22–Q23).
- Électrostatique du condensateur plan : Gauss → $\vec{E} = -\frac{\sigma_0}{\varepsilon_0}\vec{u}_z$, $U_0 = \frac{\sigma_0d}{\varepsilon_0}$ ; comparaison au champ disruptif (Q24–Q27). Régime variable lent : Ampère-Maxwell → $\vec{B} = B(r,z,t)\vec{e}_\theta$, $\oint\vec{B}\cdot\mathrm{d}\vec{\ell} = \frac{1}{c^2}\frac{\mathrm{d}\Phi_E}{\mathrm{d}t}$ (Q28–Q31).
- Plasma : Boltzmann linéarisé ($e|U| \ll k_BT$) + Poisson → $Z = rU$ vérifie $Z'' = Z/\lambda_D^2$ → potentiel de Debye-Yukawa, $\lambda_D = \sqrt{\varepsilon_0k_BT/(2n_ee^2)}$, $Q(\infty) = -e$ (Q32–Q39). Décharge ohmique : $\tau = \varepsilon_0/\gamma$, $\sigma(t) = \sigma_0e^{-t/\tau}$ (Q40–Q44).
- Thermodynamique : machine réversible, source froide variable → intégrer le second principe ; $P_{\min} \approx 4{,}7$ kW, $e \approx 15$ (Q45–Q50). Croissance de glace : flux conservatif sans pertes, $v_0 = P'/(\rho S L) \approx 83$ m/s ; avec loi de Newton, $v' = v_0 - v_a$, surpuissance $\approx 5\%$ (Q51–Q56).

**Pré-requis à revoir** : développements limités et puits de potentiel ; équations différentielles linéaires et ondes progressives harmoniques, dispersion et vitesses ; théorème de Gauss et condensateur plan ; équations de Maxwell et Ampère-Maxwell ; statistique de Boltzmann et Poisson (changement $Z = rU$) ; loi d'Ohm locale et temps de relaxation ; premier/second principes des machines thermiques, entropie ; conduction thermique (Fourier, Newton) et changements d'état.

**Questions classiques transposables à d'autres sujets** : Q2/Q16 (raideur d'un puits par Taylor), Q9–Q12 (dispersion d'une chaîne, lecture graphique), Q20 (équipartition sur une onde), Q24–Q25 (Gauss + condensateur), Q31 (Ampère-Maxwell et onde électromagnétique), Q37–Q38 (écrantage de Debye), Q42 (équation de relaxation), Q47 (machine frigorifique à source variable), Q53/Q55 (bilan de front avec/sans pertes de surface).

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : $k_{\text{Morse}} = 2V_0a^2$, $k_{\text{LJ}} \approx 28{,}8\ \text{N/m}$, $\omega_0 \approx 1{,}7\times10^{13}\ \text{rad/s}$ ; coupure $2\omega_0$, $v_\varphi(\pi/a) = 2\omega_0a/\pi$, $v_g(\pi/a) = 0$, $v_g(\pi/2a) = \frac{\sqrt2}{2}\omega_0a$ ; $c \approx 3{,}4\ \text{km/s}$, $\lambda(500\ \text{kHz}) \approx 6{,}8\ \text{mm}$ ; $E \approx 2{,}0\times10^4\ \text{V/m}$, $\sigma_0 \approx 1{,}8\times10^{-7}\ \text{C/m}^2$ (claquage exclu, marge $\approx 180$) ; $\lambda_D = \sqrt{\varepsilon_0k_BT/(2n_ee^2)}$, $Q(\infty) = -e$ ; $\tau = \varepsilon_0/\gamma \approx 8{,}9\times10^{-32}\ \text{s}$, $j(0) \approx 1{,}1\times10^{23}\ \text{A/m}^2$ ; $P_{\min} \approx 4{,}7\ \text{kW}$, $\Delta t' \approx 85\ \text{min}$, $e \approx 15$ ; $v_0 \approx 83\ \text{m/s}$, $P' \approx 27\ \text{MW}$, $v_a \approx 4{,}0\ \text{m/s}$, surpuissance $\approx 5\ \%$.

**Limites** : les questions appuyées sur des figures non lisibles dans l'extraction (Q3, Q4, Q9, Q15, Q35, Q43, Q45) ont été traitées par la méthode et la réponse déductible du texte ; les formules déformées par l'extraction (Q6, Q19, Q22, Q37, Q39, Q44) ont été reconstituées — voir la revue pour le détail.
