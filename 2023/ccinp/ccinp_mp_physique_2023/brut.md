# CCINP MP — Physique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/67b2795190e7e025b177de3c62239a12ac88d2dc#diff-edcabd9d0eec02511dc608a07cded057825b1904fec7039d8bb46f2e951fa0b9) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2023 (épreuve spécifique MP, durée 4 h, calculatrices autorisées). Le sujet, librement inspiré de l'univers du manga *One Piece*, comporte **trois parties totalement indépendantes et 56 questions** :

- **Partie I — Gomu no jet pistol** (Q1 à Q23) : mécanique du point et propagation des ondes mécaniques. Potentiel de Morse et oscillateur harmonique (Q1–Q4), chaîne unidimensionnelle infinie d'oscillateurs couplés, relation de dispersion et vitesses (Q5–Q12), potentiel de Lennard-Jones du solide cristallin et aspects énergétiques (Q13–Q21), passage au continu et équation de d'Alembert (Q22–Q23) ;
- **Partie II — Kami no Sabaki** (Q24 à Q44) : électromagnétisme. Champ créé par un condensateur plan chargé (Q24–Q28), équations de Maxwell et champ magnétique induit (Q29–Q31), écrantage de Debye dans un plasma thermique (Q32–Q39), décharge d'un condensateur à travers un gaz devenu conducteur ohmique (Q40–Q44) ;
- **Partie III — Hie Hie no Mi** (Q45 à Q56) : thermodynamique. Machine frigorifique réversible entre une source froide de température variable (une masse d'eau de mer) et l'atmosphère (Q45–Q50), puis cinétique de croissance unidimensionnelle d'une couche de glace en régime quasi stationnaire (Q51–Q56).

**Figures et énoncé** : les graphes demandés (Q3, Q4, Q9, Q35, Q43) et le schéma de Q45 sont décrits en texte. Deux coquilles de l'énoncé sont signalées là où elles apparaissent (signe en Q19, facteur $\lambda_D^2$ en Q39).

## Partie I — Gomu no jet pistol : chaîne d'oscillateurs et onde mécanique

**I.1 — Oscillateur harmonique**

### Q1
#### Solution
La position d'équilibre annule la dérivée de $V$ :

$$V'(x) = 2V_0\left[1 - e^{-a(x-x_0)}\right]a\,e^{-a(x-x_0)}$$

$$V'(x) = 0 \iff e^{-a(x-x_0)} = 1$$

$$
\boxed{x_{\text{éq}} = x_0}
$$

C'est bien un minimum : $V(x_0) = 0$ et $V(x) \geq 0$ pour tout $x$, avec $V''(x_0) = 2V_0a^2 > 0$.

### Q2
#### Solution
On pose $x = x_0 + \varepsilon$ et on développe à l'ordre 2 en $\varepsilon$ :

$$e^{-a\varepsilon} \simeq 1 - a\varepsilon + \frac{a^2\varepsilon^2}{2}$$

$$1 - e^{-a\varepsilon} \simeq a\varepsilon\left(1 - \frac{a\varepsilon}{2}\right)$$

$$V(x_0+\varepsilon) \simeq V_0\,a^2\varepsilon^2 = \frac{1}{2}k\,\varepsilon^2$$

La force résultante vaut $F = -V'(x) \simeq -2V_0a^2\,\varepsilon = -k\varepsilon$ : elle est équivalente à celle d'un ressort de raideur

$$
\boxed{k = 2V_0a^2}
$$

### Q3
#### Solution
Appliquée à une particule de masse $m$ en $\varepsilon(t)$ :

$$m\ddot{\varepsilon} = -k\varepsilon$$

$$\ddot{\varepsilon} + \omega_0^2\varepsilon = 0$$

$$
\boxed{\omega_0 = \sqrt{\frac{k}{m}} = a\sqrt{\frac{2V_0}{m}}}
$$

Avec $\varepsilon(0) = \beta$ et $\dot\varepsilon(0) = 0$ :

$$
\boxed{\varepsilon(t) = \beta\cos(\omega_0 t)}
$$

Représentation : sinusoïde d'amplitude $\beta$, de période $T_0 = 2\pi/\omega_0$, partant de l'élongation maximale $\beta$ à $t=0$ avec une vitesse nulle (tangente horizontale à l'origine).

### Q4
#### Solution
L'énergie potentielle harmonique approchée est la parabole osculatrice au fond du puits de Morse :

$$V_{\text{harm}}(x) = \frac{1}{2}k(x-x_0)^2 = V_0a^2(x-x_0)^2$$

Allure des courbes (à tracer sur le même graphique, en fonction de $x$) : les deux courbes sont tangentes en $x = x_0$ (minimum commun, $V = 0$) et coïncident au voisinage de $x_0$. La parabole, symétrique, croît indéfiniment des deux côtés. La courbe de Morse est asymétrique : pour $x < x_0$ elle monte plus raide que la parabole (répulsion), et pour $x > x_0$ elle reste en dessous de la parabole et sature vers $V_0$ quand $x \to +\infty$ (dissociation de la molécule).

**I.2 — Chaîne unidimensionnelle infinie d'oscillateurs harmoniques**

### Q5
#### Solution
À $t = 0$ la chaîne est au repos à l'équilibre ; la masse d'indice $n$ est à la position $na$ (origine prise en $n=0$) :

$$
\boxed{x_n(0) = na}
$$

L'écart à la position d'équilibre est :

$$u_n(t) = x_n(t) - x_n(0)$$

$$
\boxed{u_n(t) = x_n(t) - na}
$$

### Q6
#### Solution
La masse $n$ est soumise aux deux ressorts qui la relient à ses voisines :

$$m\ddot{u}_n = k(u_{n+1}-u_n) + k(u_{n-1}-u_n)$$

$$\ddot{u}_n = \omega_0^2\left(u_{n+1} + u_{n-1} - 2u_n\right)$$

avec $\omega_0^2 = k/m$, soit :

$$
\boxed{\alpha = 2}
$$

### Q7
#### Solution
Oui : chaque masse oscille sinusoïdalement au cours du temps avec la même pulsation $\omega$ et une amplitude constante. **$U_0$ est l'amplitude de l'onde** (module de l'amplitude complexe) et **$\omega$ sa pulsation**.

### Q8
#### Solution
La condition $u_p(t) = u_n(t)$ s'écrit $e^{-iq(p-n)a} = 1$, soit $q(p-n)a = 2\pi j$ avec $j \in \mathbb{Z}$. La plus petite distance $(p-n)a$ entre deux masses au repos ayant le même déplacement correspond à $j = 1$ :

$$
\boxed{\lambda = \frac{2\pi}{q}}
$$

$q$ est finalement le **nombre d'onde** : $q = 2\pi/\lambda$.

### Q9
#### Solution
En injectant $u_n = U_0e^{i(\omega t - qna)}$ dans l'équation du mouvement de Q6 :

$$-\omega^2 = \omega_0^2\left(e^{iqa} + e^{-iqa} - 2\right)$$

$$\omega^2 = \omega_0^2\left(2 - 2\cos(qa)\right)$$

$$
\boxed{\omega^2 = 4\omega_0^2\sin^2\left(\frac{qa}{2}\right)}
$$

Graphe de $\omega(q)$ sur $[0, 2\pi/a]$ : comme $\omega > 0$ et $\sin(qa/2) \geq 0$ sur cet intervalle, $\omega = 2\omega_0\sin(qa/2)$. C'est une arche de sinusoïde : elle part de $(0,0)$ avec la pente $\omega_0a$, croît (concave) jusqu'au maximum $2\omega_0$ atteint en $q = \pi/a$ (tangente horizontale), puis décroît symétriquement jusqu'à $0$ en $q = 2\pi/a$.

### Q10
#### Solution
- **Vitesse de phase** $v_\varphi = \omega/q$ : vitesse de propagation des surfaces d'égale phase de l'onde.
- **Vitesse de groupe** $v_g = \mathrm{d}\omega/\mathrm{d}q$ : vitesse de propagation de l'enveloppe de l'onde, et donc de l'énergie.

Lecture sur le graphe de Q9 : $v_\varphi$ est la pente de la **droite joignant l'origine** au point $(q,\omega(q))$ ; $v_g$ est la pente de la **tangente** à la courbe en ce point.

### Q11
#### Solution
Oui, la chaîne est **dispersive**, car $v_\varphi = \dfrac{2\omega_0}{q}\sin\left(\dfrac{qa}{2}\right)$ dépend de $q$ (la vitesse de phase n'est pas constante).

Un réel $q > 0$ existe si et seulement si $\sin^2(qa/2) = \omega^2/(4\omega_0^2) \leq 1$, soit :

$$
\boxed{\omega \leq 2\omega_0}
$$

La chaîne se comporte donc comme un **filtre passe-bas** de pulsation de coupure $\omega_c = 2\omega_0$ : les ondes de pulsation supérieure à $2\omega_0$ ne s'y propagent pas.

### Q12
#### Solution
On a $v_g = \dfrac{\mathrm{d}\omega}{\mathrm{d}q} = \omega_0a\cos\left(\dfrac{qa}{2}\right)$ et $v_\varphi = \dfrac{\omega}{q}$.

Pour $q = \pi/a$ : $\omega = 2\omega_0$ (coupure),

$$
\boxed{v_\varphi = \frac{2\omega_0a}{\pi}}
$$

$$
\boxed{v_g = 0}
$$

C'est une **onde stationnaire** ($u_n = (-1)^nU_0e^{i\omega t}$ : deux masses voisines vibrent en opposition de phase) : l'énergie ne se propage plus.

Pour $q \ll \pi/a$ : $\sin(qa/2) \simeq qa/2$, donc $\omega \simeq \omega_0a\,q$ et

$$
\boxed{v_\varphi \simeq v_g \simeq \omega_0a}
$$

C'est une **onde progressive non dispersive** : les deux vitesses sont égales et indépendantes de $q$ (limite des grandes longueurs d'onde $\lambda \gg a$, celle du milieu continu de Q23).

**I.3 — Solide cristallin**

### Q13
#### Solution
- Le terme $\dfrac{A}{x^{12}}$ est la **répulsion à très courte portée** (exclusion de Pauli : recouvrement des nuages électroniques et des cœurs atomiques) ;
- le terme $-\dfrac{B}{x^6}$ est l'**attraction à longue portée** de van der Waals (interactions dipôle induit – dipôle induit, de type London).

### Q14
#### Solution
L'équilibre est en $a$ : $V'(a) = 0$, soit $-\dfrac{12A}{a^{13}} + \dfrac{6B}{a^7} = 0$, d'où $A = \dfrac{Ba^6}{2}$.

$$V(a) = \frac{A}{a^{12}} - \frac{B}{a^6} = \frac{B}{2a^6} - \frac{B}{a^6} = -\frac{B}{2a^6}$$

$$
\boxed{\Theta_0 = \frac{B}{2a^6}}
$$

$$V(x) = \frac{Ba^6}{2x^{12}} - \frac{B}{x^6} = \Theta_0\left[\left(\frac{a}{x}\right)^{12} - 2\left(\frac{a}{x}\right)^6\right]$$

### Q15
#### Solution
Identification par les signes et par les valeurs en $x/a = 1$ (où les trois fonctions valent respectivement $-1$, $1$ et $2$) :

- la courbe $\dfrac{V(x)}{\Theta_0}$ est la seule **négative** ; elle s'annule en $\left(\dfrac{a}{x}\right)^6 = 2$, soit $x/a = 2^{-1/6} \approx 0{,}89$, et vaut $-1$ en $x/a = 1$ (minimum du puits) ;
- les deux courbes positives $\left(\dfrac{a}{x}\right)^{12}$ et $2\left(\dfrac{a}{x}\right)^6$ se coupent au même point $x/a = 2^{-1/6} \approx 0{,}89$ (valeur commune 4) ; à gauche de ce point, $\left(\dfrac{a}{x}\right)^{12}$ domine (c'est la courbe la plus haute pour $x/a$ petit) ; à droite, c'est $2\left(\dfrac{a}{x}\right)^6$ qui domine (décroissance la plus lente, en $x^{-6}$).

À une ordonnée donnée entre 0 et 1, on rencontre donc de gauche à droite $\dfrac{V}{\Theta_0}$, puis $\left(\dfrac{a}{x}\right)^{12}$, puis $2\left(\dfrac{a}{x}\right)^6$ : c'est l'ordre des trois courbes fléchées sur la figure du sujet.

$$
\boxed{\text{Courbe 1} : \frac{V(x)}{\Theta_0} \qquad \text{Courbe 2} : \left(\frac{a}{x}\right)^{12} \qquad \text{Courbe 3} : 2\left(\frac{a}{x}\right)^6}
$$

### Q16
#### Solution
Par la formule de Taylor à l'ordre 2 au voisinage de $a$ (où $V'(a) = 0$) :

$$V(x) \simeq V(a) + \frac{1}{2}V''(a)(x-a)^2$$

$$V''(x) = \Theta_0\left[\frac{156\,a^{12}}{x^{14}} - \frac{84\,a^6}{x^8}\right]$$

$$V''(a) = \frac{72\,\Theta_0}{a^2}$$

$$
\boxed{k = V''(a) = \frac{72\,\Theta_0}{a^2}}
$$

Tant que l'amplitude des oscillations reste négligeable devant $a$, la liaison est donc modélisable par un ressort de raideur $k = 72\Theta_0/a^2$ (puits harmonique $V \simeq -\Theta_0 + \frac{1}{2}k(x-a)^2$).

### Q17
#### Solution
Avec $\Theta_0 = 0{,}10\ \text{eV} = 1{,}602\times10^{-20}\ \text{J}$, $a = 2{,}0\times10^{-10}\ \text{m}$ et $m = 1{,}0\times10^{-25}\ \text{kg}$ :

$$k = \frac{72\times1{,}602\times10^{-20}}{(2{,}0\times10^{-10})^2}$$

$$
\boxed{k \approx 28{,}8\ \text{N}\cdot\text{m}^{-1} \approx 29\ \text{N}\cdot\text{m}^{-1}}
$$

$$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{\frac{28{,}8}{1{,}0\times10^{-25}}}$$

$$
\boxed{\omega_0 \approx 1{,}7\times10^{13}\ \text{rad}\cdot\text{s}^{-1}}
$$

### Q18
#### Solution
En notation réelle, $u_n(t) = U_0\cos(\omega t - qna)$, donc $\dot{u}_n = -\omega U_0\sin(\omega t - qna)$ :

$$E_{c,n} = \frac{1}{2}m\dot{u}_n^2 = \frac{1}{2}m\omega^2U_0^2\sin^2(\omega t - qna)$$

La moyenne temporelle de $\sin^2$ vaut $1/2$, d'où :

$$
\boxed{\langle E_c\rangle = \frac{1}{4}m\omega^2U_0^2}
$$

Pour $N$ atomes identiques :

$$
\boxed{\langle E_c\rangle_N = \frac{N}{4}m\omega^2U_0^2}
$$

### Q19
#### Solution
L'énergie élastique du ressort reliant les atomes $n$ et $n+1$ vaut $\frac{1}{2}k(u_{n+1}-u_n)^2$ ; en la partageant également entre les deux atomes qu'il relie, l'énergie potentielle de l'atome $n$ (qui touche deux ressorts) s'écrit :

$$
\boxed{E_p = \frac{k}{4}\left[(u_{n+1}-u_n)^2 + (u_n-u_{n-1})^2\right]}
$$

Remarque : l'énoncé écrit un signe « − » entre les deux carrés. C'est une coquille : pour l'onde étudiée, les deux termes ont la même moyenne et leur différence serait nulle. Il faut lire un « + », les déplacements étant pris en notation réelle ; la moyenne temporelle se calcule en Q20.

### Q20
#### Solution
Avec la forme de l'onde :

$$u_{n+1}-u_n = 2U_0\sin\left(\frac{qa}{2}\right)\sin\left(\omega t - qna - \frac{qa}{2}\right)$$

donc $\langle(u_{n+1}-u_n)^2\rangle = 2U_0^2\sin^2\left(\dfrac{qa}{2}\right)$, et de même pour $u_n-u_{n-1}$. Ainsi :

$$\langle E_p\rangle = k\,U_0^2\sin^2\left(\frac{qa}{2}\right)$$

La relation de dispersion donne $\sin^2\left(\dfrac{qa}{2}\right) = \dfrac{\omega^2}{4\omega_0^2}$, et $k = m\omega_0^2$, donc :

$$
\boxed{\langle E_p\rangle = \frac{1}{4}m\omega^2U_0^2}
$$

L'énergie potentielle moyenne égale l'énergie cinétique moyenne (équipartition sur l'onde).

### Q21
#### Solution
Énergie moyenne par atome (modèle 1D) : $\langle E\rangle = \langle E_c\rangle + \langle E_p\rangle = \frac{1}{2}m\omega^2U_0^2$. À l'équilibre thermique, le théorème d'équipartition attribue $\frac{1}{2}k_BT$ à chaque terme quadratique (un cinétique, un potentiel), donc $\langle E\rangle = k_BT$ par atome et par direction :

$$
\boxed{U = Nk_BT}\;\text{(modèle 1D)}
$$

Le cristal étant tridimensionnel avec trois directions découplées :

$$
\boxed{U = 3Nk_BT}
$$

On retrouve la loi de Dulong et Petit ($C_V = 3R$ par mole).

**I.4 — Du discret au continu**

### Q22
#### Solution
De la relation de dispersion, $\sin\left(\dfrac{qa}{2}\right) = \dfrac{\omega}{2\omega_0}$, donc $q = \dfrac{2}{a}\arcsin\left(\dfrac{\omega}{2\omega_0}\right)$ et :

$$
\boxed{\lambda = \frac{2\pi}{q} = \frac{\pi a}{\arcsin\left(\dfrac{\omega}{2\omega_0}\right)}}
$$

Aux fréquences ultrasonores, $\omega \ll \omega_0$, donc $\lambda \simeq \dfrac{2\pi a\omega_0}{\omega} = \dfrac{a\omega_0}{f}$. Avec $\omega_0 \approx 1{,}7\times10^{13}\ \text{rad}\cdot\text{s}^{-1}$ (Q17) et $f = 500\ \text{kHz}$ :

$$\lambda \simeq \frac{2{,}0\times10^{-10}\times1{,}7\times10^{13}}{5{,}0\times10^5}$$

$$
\boxed{\lambda \approx 6{,}8\ \text{mm}}
$$

Commentaire : $\lambda/a \approx 3\times10^7 \gg 1$ — la longueur d'onde est gigantesque devant le paramètre de maille, l'approximation de milieu continu est pleinement justifiée.

### Q23
#### Solution
Le développement limité $u_{n+1} + u_{n-1} - 2u_n \simeq a^2\dfrac{\partial^2u}{\partial x^2}$ transforme l'équation discrète en équation de d'Alembert :

$$
\frac{\partial^2u}{\partial t^2} = \frac{ka^2}{m}\frac{\partial^2u}{\partial x^2}
$$

La célérité vaut $c = a\sqrt{k/m} = a\omega_0$ :

$$c = 2{,}0\times10^{-10}\times1{,}7\times10^{13}$$

$$
\boxed{c = a\omega_0 \approx 3{,}4\times10^3\ \text{m}\cdot\text{s}^{-1}}
$$

Célérité de l'ordre de 3,4 km/s, typique des ondes élastiques dans un solide.

## Partie II — Kami no Sabaki : électrodynamique classique

**II.1 — Champs électromagnétiques dans un condensateur**

### Q24
#### Solution
En négligeant les effets de bord, les deux armatures sont assimilables à des plans infinis chargés : par invariance par translation dans le plan $(Oxy)$ et par rotation autour de $(Oz)$, $\vec{E}$ ne dépend que de $z$ ; tout plan contenant $M$ et parallèle à $(Oz)$ est plan de symétrie des charges, donc $\vec{E}(M)$, contenu dans tous ces plans, n'a pas de composante horizontale. Donc :

$$\vec{E} = E(z)\,\vec{u}_z$$

Chaque plan infini crée de part et d'autre un champ de norme $\sigma_0/(2\varepsilon_0)$ (théorème de Gauss), qui s'éloigne du plan positif et pointe vers le plan négatif. Par superposition, le champ est nul à l'extérieur et les deux contributions s'ajoutent dans l'espace $0 < z < d$ :

$$
\boxed{\vec{E} = -\frac{\sigma_0}{\varepsilon_0}\,\vec{u}_z}
$$

champ uniforme de norme $\sigma_0/\varepsilon_0$, dirigé de l'armature positive (l'air, potentiel $U_0 > 0$) vers le sol (potentiel nul).

### Q25
#### Solution
$$U_0 = U(d) - U(0) = -\int_0^d E_z\,\mathrm{d}z$$

$$
\boxed{U_0 = \frac{\sigma_0 d}{\varepsilon_0}}
$$

### Q26
#### Solution
$E = \dfrac{U_0}{d} = \dfrac{1{,}0\times10^5}{5{,}0}$ :

$$
\boxed{E \approx 2{,}0\times10^4\ \text{V}\cdot\text{m}^{-1}}
$$

$$\sigma_0 = \frac{\varepsilon_0U_0}{d} = 8{,}85\times10^{-12}\times2{,}0\times10^4$$

$$
\boxed{\sigma_0 \approx 1{,}8\times10^{-7}\ \text{C}\cdot\text{m}^{-2}}
$$

### Q27
#### Solution
Le champ disruptif de l'air vaut $E_{\text{disruptif}} = 3{,}6\times10^6\ \text{V}\cdot\text{m}^{-1}$. Ici :

$$E \approx 2{,}0\times10^4\ \text{V}\cdot\text{m}^{-1} \ll 3{,}6\times10^6\ \text{V}\cdot\text{m}^{-1}$$

$$
\boxed{\text{Non : pas de risque de claquage (marge d'un facteur } \approx 180\text{)}}
$$

### Q28
#### Solution
En basse fréquence, la relation entre champ et potentiel reste celle du régime quasi statique :

$$\vec{E} = -\frac{U_0}{d}\cos(\omega t)\,\vec{u}_z$$

$$
\boxed{E_0 = -\frac{U_0}{d}}
$$

(amplitude $U_0/d$, dirigée suivant $-\vec{u}_z$).

### Q29
#### Solution
Équations de Maxwell dans l'air assimilé au vide (avec $\rho$ charge volumique et $\vec{j}$ densité de courant) :

$$
\operatorname{div}\vec{E} = \frac{\rho}{\varepsilon_0}
$$

$$
\operatorname{div}\vec{B} = 0
$$

$$
\vec{\operatorname{rot}}\vec{E} = -\frac{\partial\vec{B}}{\partial t}
$$

$$
\vec{\operatorname{rot}}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}
$$

### Q30
#### Solution
Le champ $\vec{E}$ varie au cours du temps : l'équation de Maxwell-Ampère donne $\vec{\operatorname{rot}}\vec{B} = \mu_0\varepsilon_0\,\partial\vec{E}/\partial t \neq \vec{0}$, donc un champ magnétique $\vec{B}$ existe (champ induit).

Les sources (ici $\partial\vec{E}/\partial t$, porté par $\vec{u}_z$) sont invariantes par rotation autour de $(Oz)$ : $\vec{B}$ ne dépend pas de $\theta$. Le plan contenant $M$ et l'axe $(Oz)$ est plan de symétrie des sources : $\vec{B}$, pseudo-vecteur, lui est perpendiculaire, donc porté par $\vec{e}_\theta$ :

$$
\boxed{\vec{B}(M,t) = B(r,z,t)\,\vec{e}_\theta}
$$

### Q31
#### Solution
Entre les armatures il n'y a pas de courant de conduction ($\vec{j} = \vec{0}$). En intégrant l'équation de Maxwell-Ampère sur une surface s'appuyant sur le contour orienté, et avec le théorème de Stokes (formulaire) :

$$\oint\vec{B}\cdot\mathrm{d}\vec{\ell} = \mu_0\varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} = \frac{1}{c^2}\frac{\mathrm{d}\Phi_E}{\mathrm{d}t}$$

$$
\boxed{c = \frac{1}{\sqrt{\mu_0\varepsilon_0}}}
$$

où $c$ est la célérité de la lumière dans le vide et $\Phi_E$ le flux de $\vec{E}$ à travers une surface s'appuyant sur le contour, orientée par lui. Pour un cercle de rayon $r$ centré sur l'axe, dans un plan $z = \text{cste}$ : $\Phi_E = E_z\,\pi r^2$. On en déduit $B(r,t) = \dfrac{\mu_0\varepsilon_0 r}{2}\dfrac{\mathrm{d}E_z}{\mathrm{d}t}$.

**II.2 — Écrantage dans un plasma thermique**

### Q32
#### Solution
L'énergie potentielle d'une charge $q$ placée en un point où le potentiel vaut $U$ est $E_p = qU$. Pour la charge $e$ de l'énoncé (ion $X^+$) :

$$
\boxed{E_p = e\,U(r)}
$$

Pour un électron ($q = -e$) : $E_p = -e\,U(r)$.

### Q33
#### Solution
À l'équilibre thermique, la statistique de Boltzmann donne pour les ions $X^+$ (charge $+e$) :

$$n_+ = n_e\exp\left(-\frac{eU}{k_BT}\right)$$

À « très haute température », c'est-à-dire tant que l'énergie thermique domine l'énergie potentielle électrostatique :

$$\frac{e|U|}{k_BT} \ll 1$$

on linéarise l'exponentielle :

$$
\boxed{n_+ \simeq n_e\left(1 - \frac{eU}{k_BT}\right)}
$$

### Q34
#### Solution
Pour les électrons (charge $-e$), le signe de l'exposant change :

$$n_- = n_e\exp\left(+\frac{eU}{k_BT}\right)$$

$$
\boxed{n_- \simeq n_e\left(1 + \frac{eU}{k_BT}\right)}
$$

### Q35
#### Solution
Graphe (à tracer) des deux fonctions de $U$ : deux droites passant par le point $(U=0,\,n_e)$ (neutralité locale en l'absence de potentiel) :

- $n_+(U) = n_e\left(1-\dfrac{eU}{k_BT}\right)$ : droite **décroissante**, pente $-n_ee/(k_BT)$ ;
- $n_-(U) = n_e\left(1+\dfrac{eU}{k_BT}\right)$ : droite **croissante**, pente $+n_ee/(k_BT)$.

Pour $U > 0$ (au voisinage de l'ion positif central) : $n_- > n_e > n_+$, les électrons s'accumulent autour de l'ion : c'est l'écrantage.

### Q36
#### Solution
Dans ce milieu, l'équation de Poisson s'écrit :

$$\Delta U = -\frac{\rho}{\varepsilon_0}$$

avec la charge volumique $\rho = e(n_+ - n_-) \simeq -\dfrac{2e^2n_e}{k_BT}\,U$. D'où :

$$\Delta U = \frac{2e^2n_e}{\varepsilon_0k_BT}\,U$$

En symétrie sphérique, $\Delta U = U'' + \dfrac{2}{r}U'$ :

$$
\boxed{\frac{\mathrm{d}^2U}{\mathrm{d}r^2} + \frac{2}{r}\frac{\mathrm{d}U}{\mathrm{d}r} - \frac{2e^2n_e}{\varepsilon_0k_BT}\,U = 0}
$$

### Q37
#### Solution
Avec $Z(r) = rU(r)$, on a $Z'' = rU'' + 2U' = r\,\Delta U$, donc :

$$
\boxed{\frac{\mathrm{d}^2Z}{\mathrm{d}r^2} - \frac{Z}{\lambda_D^2} = 0}
$$

$$
\boxed{\lambda_D = \sqrt{\frac{\varepsilon_0k_BT}{2n_ee^2}}}
$$

### Q38
#### Solution
L'équation $Z'' = Z/\lambda_D^2$ admet pour solution bornée en $+\infty$ : $Z = A\,e^{-r/\lambda_D}$. Au voisinage de $r = 0$, $U$ se comporte comme le potentiel coulombien de l'ion central, $U \sim \dfrac{e}{4\pi\varepsilon_0 r}$, donc $Z(0^+) = A = \dfrac{e}{4\pi\varepsilon_0}$ :

$$
\boxed{U(r) = \frac{e}{4\pi\varepsilon_0 r}\,e^{-r/\lambda_D} \;(r \neq 0)}
$$

$\lambda_D$ est la **longueur de Debye** : distance caractéristique d'écrantage de la charge de l'ion par le nuage de charges de signe opposé qui l'entoure. Pour $r \gg \lambda_D$, le potentiel est exponentiellement annulé : le plasma, globalement neutre, écrante la charge centrale.

### Q39
#### Solution
Pour $r \neq 0$, $\rho = -\varepsilon_0\Delta U = -\dfrac{\varepsilon_0}{\lambda_D^2}U$, soit :

$$\rho(r) = -\frac{\varepsilon_0}{\lambda_D^2}\,\frac{e}{4\pi\varepsilon_0 r}\,e^{-r/\lambda_D}$$

La charge du nuage (ions et électrons du plasma, hors ion central) contenue dans la sphère de centre $O$ et de rayon $r$ vaut :

$$Q(r) = 4\pi\int_0^r \rho(r')\,r'^2\,\mathrm{d}r' = -\frac{e}{\lambda_D^2}\int_0^r r'e^{-r'/\lambda_D}\,\mathrm{d}r'$$

Avec $\displaystyle\int_0^r x\,e^{-x/\lambda_D}\,\mathrm{d}x = \lambda_D^2\left[1 - e^{-r/\lambda_D}\left(1+\frac{r}{\lambda_D}\right)\right]$ (la formule de l'énoncé omet le facteur $\lambda_D^2$, nécessaire à l'homogénéité) :

$$
\boxed{Q(r) = -e\left[1 - e^{-r/\lambda_D}\left(1+\frac{r}{\lambda_D}\right)\right]}
$$

Vérifications : $Q(0) = 0$ et $Q(+\infty) = -e$. En comptant l'ion central, la charge totale intérieure à la sphère vaut $Q_{\text{tot}}(r) = e + Q(r) = e\left(1+\dfrac{r}{\lambda_D}\right)e^{-r/\lambda_D}$, ce que confirme le théorème de Gauss ($Q_{\text{tot}} = 4\pi\varepsilon_0r^2E(r)$ avec $E = -\mathrm{d}U/\mathrm{d}r$). Elle vaut $e$ près de l'ion et tend vers $0$ pour $r \gg \lambda_D$ : le nuage compense exactement la charge centrale (écrantage).

**II.3 — Décharge du condensateur de plasma**

### Q40
#### Solution
La loi d'Ohm locale $\vec{j} = \gamma\vec{E}$ donne :

$$[\gamma] = \frac{[j]}{[E]} = \frac{\text{A}\cdot\text{m}^{-2}}{\text{V}\cdot\text{m}^{-1}}$$

$$
\boxed{[\gamma] = \text{S}\cdot\text{m}^{-1} = \Omega^{-1}\cdot\text{m}^{-1}}
$$

soit, en unités de base, $\text{A}^2\cdot\text{s}^3\cdot\text{kg}^{-1}\cdot\text{m}^{-3}$.

### Q41
#### Solution
Entre les armatures, $\vec{E} = -\dfrac{\sigma_{\text{air}}(t)}{\varepsilon_0}\vec{u}_z$, donc :

$$\vec{j} = \gamma\vec{E}$$

$$
\boxed{\vec{j} = -\frac{\gamma\,\sigma_{\text{air}}(t)}{\varepsilon_0}\,\vec{u}_z}
$$

courant uniforme dirigé vers le sol (qui décharge l'armature d'air).

### Q42
#### Solution
Bilan de charge de la couche surfacique d'air : le courant de conduction en part vers le sol, donc $\dfrac{\mathrm{d}\sigma_{\text{air}}}{\mathrm{d}t} = j_z$ (avec $j_z < 0$) :

$$\frac{\mathrm{d}\sigma_{\text{air}}}{\mathrm{d}t} = -\frac{\gamma}{\varepsilon_0}\sigma_{\text{air}}$$

$$
\boxed{\frac{\mathrm{d}\sigma_{\text{air}}}{\mathrm{d}t} + \frac{\sigma_{\text{air}}}{\tau} = 0}
$$

$$
\boxed{\tau = \frac{\varepsilon_0}{\gamma}}
$$

### Q43
#### Solution
$$
\boxed{\sigma_{\text{air}}(t) = \sigma_0\,e^{-t/\tau}}
$$

Graphe (à tracer) : exponentielle décroissante, de $\sigma_0$ à $t=0$ vers $0$ à l'infini, de constante de temps $\tau$ (la tangente à l'origine coupe l'axe horizontal en $t = \tau$).

### Q44
#### Solution
Avec $\gamma = 1{,}0\times10^{20}\ \text{S}\cdot\text{m}^{-1}$ et $\sigma_0 = 1{,}0\times10^{8}\ \text{C}\cdot\text{m}^{-2}$ (valeurs de l'énoncé, sans réalité physique) :

$$\tau = \frac{\varepsilon_0}{\gamma} = \frac{8{,}85\times10^{-12}}{1{,}0\times10^{20}}$$

$$
\boxed{\tau \approx 8{,}9\times10^{-32}\ \text{s}}
$$

Densité de courant arrivant au sol à l'instant initial :

$$j(0) = \frac{\gamma\sigma_0}{\varepsilon_0} = \frac{\sigma_0}{\tau} = \frac{1{,}0\times10^{8}}{8{,}85\times10^{-32}}$$

$$
\boxed{j(0) \approx 1{,}1\times10^{39}\ \text{A}\cdot\text{m}^{-2}}
$$

## Partie III — Hie Hie no Mi : thermodynamique

**III.1 — Machine frigorifique avec une source de température variable**

### Q45
#### Solution
Schéma de principe (les flèches indiquent le sens réel des transferts à un instant quelconque) :

```text
  source froide                                      source chaude
  (mer, T')  ──── |δQf| ────►  (S)  ──── |δQc| ────►  (atmosphère, θc)
                                ▲
                                │ |δW|
                        extérieur (travail fourni à S)

  Convention récepteur : δQf > 0, δW > 0, δQc < 0.
```

### Q46
#### Solution
La machine est réversible et décrit un cycle : la variation d'entropie du fluide caloporteur est nulle sur un cycle. Le second principe appliqué à la machine s'écrit donc, sous forme infinitésimale :

$$
\frac{\delta Q_f}{T'} + \frac{\delta Q_c}{\theta_c} = 0
$$

$$
\boxed{\delta Q_c = -\frac{\theta_c}{T'}\,\delta Q_f}
$$

### Q47
#### Solution
Premier principe appliqué à la machine sur un cycle élémentaire ($\Delta U = 0$) :

$$\delta W + \delta Q_f + \delta Q_c = 0$$

$$\delta W = -\delta Q_f\left(1 - \frac{\theta_c}{T'}\right) = \delta Q_f\,\frac{\theta_c - T'}{T'}$$

Bilan thermique de la masse $m$ d'eau (source froide) : $mc_{\text{eau}}\,\mathrm{d}T' = -\delta Q_f$. Avec $P = \delta W/\mathrm{d}t$ constant :

$$P = -mc_{\text{eau}}\frac{\mathrm{d}T'}{\mathrm{d}t}\,\frac{\theta_c - T'}{T'}$$

$$\mathrm{d}t = -\frac{mc_{\text{eau}}}{P}\left(\frac{\theta_c}{T'} - 1\right)\mathrm{d}T'$$

Intégration de $T' = \theta_c$ à $T' = T_f$ :

$$
\boxed{\Delta t = \frac{mc_{\text{eau}}}{P}\left[\theta_c\ln\left(\frac{\theta_c}{T_f}\right) - (\theta_c - T_f)\right]}
$$

### Q48
#### Solution
$m = 1{,}0\times10^3\ \text{kg}$, $c_{\text{eau}} = 4{,}18\times10^3\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$, $\theta_c = 293\ \text{K}$, $T_f = 273{,}15\ \text{K}$, $\Delta t = 10\ \text{min} = 600\ \text{s}$ :

$$\theta_c\ln\frac{\theta_c}{T_f} - (\theta_c - T_f) = 293\ln\left(\frac{293}{273{,}15}\right) - 19{,}85 \approx 0{,}70\ \text{K}$$

$$P_{\min} = \frac{mc_{\text{eau}}\times0{,}70}{600}$$

$$
\boxed{P_{\min} \approx \frac{4{,}18\times10^6\times0{,}704}{600} \approx 4{,}9\times10^3\ \text{W} \approx 4{,}9\ \text{kW}}
$$

### Q49
#### Solution
Pendant la solidification, la source froide reste à $T' = T_f$ : le second principe donne $\delta Q_c = -\frac{\theta_c}{T_f}\delta Q_f$ et le premier $\delta W = \delta Q_f\frac{\theta_c - T_f}{T_f}$. La chaleur à extraire vaut $Q_f' = mL_{\text{fus}}$, donc le travail total est $W' = mL_{\text{fus}}\dfrac{\theta_c - T_f}{T_f}$, d'où :

$$
\boxed{\Delta t' = \frac{W'}{P_{\min}} = \frac{mL_{\text{fus}}(\theta_c - T_f)}{T_f\,P_{\min}}}
$$

$$\Delta t' = \frac{1{,}0\times10^3\times333{,}3\times10^3\times19{,}85}{273{,}15\times4{,}91\times10^3}$$

$$
\boxed{\Delta t' \approx 4{,}9\times10^3\ \text{s} \approx 82\ \text{min}}
$$

### Q50
#### Solution
Efficacité totale de la machine frigorifique (chaleur extraite de la source froide sur travail reçu), notée $\eta$ dans l'énoncé et $e$ ici :

$$
\boxed{e = \frac{mc_{\text{eau}}(\theta_c - T_f) + mL_{\text{fus}}}{P(\Delta t + \Delta t')}}
$$

$$e = \frac{4{,}18\times10^6\times19{,}85 + 3{,}333\times10^8}{4{,}91\times10^3\times(600 + 4{,}94\times10^3)}$$

$$
\boxed{e \approx 15}
$$

**III.2 — Cinétique de la formation de la glace**

### Q51
#### Solution
Premier principe appliqué au système infinitésimal de glace (tranche de base $S$ comprise entre $x$ et $x+\mathrm{d}x$), en régime stationnaire ($\mathrm{d}U/\mathrm{d}t = 0$) :

$$\operatorname{div}\vec{j}_Q = \sigma$$

où $\sigma$ est la puissance thermique créée par unité de volume : c'est la forme locale du bilan $j_Q(x)\,S - j_Q(x+\mathrm{d}x)\,S + \sigma\,S\,\mathrm{d}x = 0$ sur la tranche. En une dimension, à section constante :

$$
\boxed{\frac{\mathrm{d}j_Q}{\mathrm{d}x} = \sigma}
$$

### Q52
#### Solution
Dans cette modélisation, il n'y a aucune source volumique dans la glace ($\sigma = 0$) :

$$\frac{\mathrm{d}j_Q}{\mathrm{d}x} = 0$$

$$
\boxed{\vec{j}_Q \text{ est à flux conservatif : } j_Q = \text{constante} = -\frac{P'}{S}}
$$

(le flux sort en $x = 0$ vers la machine, qui extrait la puissance $P'$).

### Q53
#### Solution
Bilan au front de glace (en $x = D(t)$, à la température $T_f$) : la chaleur latente libérée par la solidification du débit massique $\rho_{\text{glace}}S v_0$ est évacuée par conduction vers la machine, donc en régime stationnaire :

$$P' = \rho_{\text{glace}}S L_{\text{fus}}\,v_0$$

$$
\boxed{v_0 = \frac{P'}{\rho_{\text{glace}}S L_{\text{fus}}} = \text{constante}}
$$

Application numérique : $v_0 = D/\delta t$ avec $D = 50\ \text{km} = 5{,}0\times10^4\ \text{m}$, $S = 10\ \text{cm}^2 = 1{,}0\times10^{-3}\ \text{m}^2$ et $\delta t = 10\ \text{min} = 600\ \text{s}$ :

$$v_0 = \frac{5{,}0\times10^4}{600}$$

$$
\boxed{v_0 \approx 83\ \text{m}\cdot\text{s}^{-1}}
$$

$$P' = \rho_{\text{glace}}S L_{\text{fus}} v_0 = 990\times1{,}0\times10^{-3}\times333{,}3\times10^3\times83{,}3$$

$$
\boxed{P' \approx 2{,}7\times10^7\ \text{W} \approx 27\ \text{MW}}
$$

### Q54
#### Solution
Dans $\delta Q = -h\left(T(x,t)-\theta_c\right)\mathrm{d}S\,\mathrm{d}t$ :

$$[h] = \frac{\text{J}}{\text{m}^2\cdot\text{s}\cdot\text{K}}$$

$$
\boxed{[h] = \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}
$$

### Q55
#### Solution
Premier principe sur la tranche $[x, x+\mathrm{d}x]$ de glace, en régime stationnaire, avec l'échange conducto-convectif avec l'air sur la face supérieure (de largeur $\sqrt{S}$) :

$$j_Q(x)S - j_Q(x+\mathrm{d}x)S - h\left(T(x)-\theta_c\right)\sqrt{S}\,\mathrm{d}x = 0$$

$$
\boxed{\frac{\mathrm{d}j_Q}{\mathrm{d}x} = -\frac{h}{\sqrt{S}}\left(T(x)-\theta_c\right)}
$$

En intégrant de $0$ à $D$, avec $j_Q(0) = -P'/S$ (puissance extraite par la machine) et $j_Q(D) = -\rho_{\text{glace}}L_{\text{fus}}v'$ (chaleur latente évacuée au front) :

$$\rho_{\text{glace}}L_{\text{fus}}v' = \frac{P'}{S} - \frac{h}{\sqrt{S}}\int_0^D\left(\theta_c - T(x)\right)\mathrm{d}x$$

$$
\boxed{v' = v_0 - v_a}
$$

avec, dans l'hypothèse d'une situation peu modifiée par rapport au cas sans loi de Newton ($T(x) \approx T_f$ dans toute la glace) :

$$
\boxed{v_a = \frac{h(\theta_c - T_f)D}{\rho_{\text{glace}}\sqrt{S}\,L_{\text{fus}}}}
$$

### Q56
#### Solution
Pour conserver la même vitesse de front $v_0$, la machine doit compenser le flux thermique venu de l'atmosphère, $P_a = h(\theta_c-T_f)\sqrt{S}D$, donc l'augmentation relative de puissance vaut :

$$\frac{\Delta P}{P'} = \frac{P_a}{P'} = \frac{v_a}{v_0}$$

$$v_a = \frac{42\times19{,}85\times5{,}0\times10^4}{990\times\sqrt{1{,}0\times10^{-3}}\times333{,}3\times10^3}$$

$$v_a \approx 4{,}0\ \text{m}\cdot\text{s}^{-1}$$

$$\frac{v_a}{v_0} = \frac{4{,}0}{83{,}3}$$

$$
\boxed{\frac{\Delta P}{P'} \approx 4{,}8\times10^{-2} \approx 5\ \%}
$$

## Bilan

- **Partie I (mécanique / ondes)** : puits de Morse → oscillateur harmonique ($k = 2V_0a^2$, puis $k = 72\Theta_0/a^2$ pour Lennard-Jones) ; chaîne couplée → relation de dispersion $\omega^2 = 4\omega_0^2\sin^2(qa/2)$, milieu dispersif, filtre passe-bas de coupure $2\omega_0$, vitesses $v_\varphi = \omega/q$ (pente de la sécante) et $v_g = \mathrm{d}\omega/\mathrm{d}q$ (pente de la tangente) ; énergie moyenne par atome $\frac{1}{4}m\omega^2U_0^2$ en cinétique comme en potentiel, d'où $U = 3Nk_BT$ ; passage au continu : $c = a\omega_0 \approx 3{,}4\ \text{km/s}$, $\lambda(500\ \text{kHz}) \approx 6{,}8\ \text{mm} \gg a$.
- **Partie II (électromagnétisme)** : condensateur plan → $\vec{E} = -\frac{\sigma_0}{\varepsilon_0}\vec{u}_z$, $U_0 = \sigma_0d/\varepsilon_0$ ($E \approx 2{,}0\times10^4\ \text{V/m} \ll$ champ disruptif) ; Maxwell-Ampère → $\vec{B} = B(r,z,t)\vec{e}_\theta$ avec $\oint\vec{B}\cdot\mathrm{d}\vec{\ell} = \frac{1}{c^2}\mathrm{d}\Phi_E/\mathrm{d}t$ ; plasma → écrantage de Debye, $U(r) = \frac{e}{4\pi\varepsilon_0r}e^{-r/\lambda_D}$, $\lambda_D = \sqrt{\varepsilon_0k_BT/(2n_ee^2)}$, $Q(\infty) = -e$ ; décharge ohmique → $\tau = \varepsilon_0/\gamma \approx 8{,}9\times10^{-32}\ \text{s}$, $j(0) \approx 1{,}1\times10^{39}\ \text{A/m}^2$.
- **Partie III (thermodynamique)** : machine réversible à source froide variable → $\Delta t = \frac{mc}{P}[\theta_c\ln(\theta_c/T_f) - (\theta_c-T_f)]$, $P_{\min} \approx 4{,}9\ \text{kW}$, congélation en $\Delta t' \approx 82\ \text{min}$, efficacité totale $e \approx 15$ ; croissance de la glace → $v_0 = P'/(\rho_{\text{glace}}SL_{\text{fus}}) \approx 83\ \text{m/s}$, $P' \approx 27\ \text{MW}$, perte atmosphérique $v_a \approx 4{,}0\ \text{m/s}$ soit une puissance accrue d'environ 5 %.
- **Remarques sur l'énoncé** : signe à corriger dans la formule de Q19, facteur $\lambda_D^2$ manquant dans l'intégrale donnée en Q39 ; les données de Q44 conduisent à des ordres de grandeur sans réalité physique.
