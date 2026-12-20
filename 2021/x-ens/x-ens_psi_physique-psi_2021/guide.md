# X-ENS PSI — Physique PSI 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/850758e2d20c4b8571a7cbf876ac43efc77a38f7#diff-038255a2984ba75c65cd78bc5662f3cb9e136a99b2c00063155bb5e62cf70d06) |

## Présentation du sujet

**Le thème.** Un modulateur acousto-optique fait interagir un faisceau laser et une onde acoustique dans un cristal. Le sujet, « Autour de la modulation acousto-optique » (X-ENS PSI 2021, composition XCR, 4 h, calculatrice interdite), suit la chaîne complète d'un analyseur de vibrations : on fabrique l'onde acoustique avec un transducteur piézoélectrique, on la fait interagir avec la lumière, puis on traite le signal optique pour retrouver les fréquences des modes de vibration du cristal.

**Découpage.** 47 questions, dont la question 16 en quatre items (16.a à 16.d), en trois parties largement indépendantes :

- **Partie I — Génération d'ondes acoustiques (Q1 à Q13).** I.A exploite une courbe de résonance expérimentale ; I.B établit l'équation de d'Alembert acoustique et exploite des oscillogrammes de temps de vol ; I.C étudie une chaîne d'atomes : relation de dispersion, quantification par des conditions aux limites périodiques, première zone de Brillouin, limite continue et notion de phonon.
- **Partie II — Transducteur piézoélectrique (Q14 à Q29).** II.A part de l'électrostatique (Maxwell-Gauss, déplacement électrique, condensateur plan) pour aboutir aux équations électrique (11) et mécanique (13) du matériau, puis à une fonction de transfert résonante ; II.B étudie le circuit équivalent (résonance et antirésonance d'impédance) ; II.C montre que les deux modèles coïncident.
- **Partie III — Analyseur spectral (Q30 à Q47).** III.A décrit l'interaction lumière–son en termes de photons et de phonons ; III.B compare deux mesures, la conjugaison des angles (optique géométrique) et la détection hétérodyne (superposition d'ondes sur une photodiode) ; III.C traite le signal par changement de fréquence, filtrage et analyse spectrale.

**Notions du programme mobilisées.**

- Ondes sonores dans les fluides : approximation acoustique, linéarisation, équation de d'Alembert, célérité.
- Propagation dans un milieu dispersif : relation de dispersion, vitesses de phase et de groupe.
- Électrostatique : Maxwell-Gauss, théorème de Gauss, symétries et invariances, condensateur plan. Le vecteur déplacement électrique et la polarisation, hors programme de PSI, sont introduits par l'énoncé.
- Oscillateur amorti en régime sinusoïdal forcé : résonance, facteur de qualité ; impédances complexes et filtres.
- Dualité onde-corpuscule : énergie et quantité de mouvement du photon.
- Optique : lentilles minces, superposition d'ondes, détecteur quadratique et temps de réponse.
- Électronique : multiplieur, filtrage, échantillonnage et analyse spectrale.

**Difficulté et longueur.** Le sujet est long (50 items en 4 h, moins de 5 minutes chacun) mais très progressif, et ses calculs sont courts. La difficulté tient à la rigueur des justifications (Q16, Q18, Q19), aux discussions (Q5, Q23, Q26, Q38) et aux applications numériques sans calculatrice, que le formulaire facilite.

**Questions abordables à ne pas laisser passer.** Q2, Q3, Q4, Q6 à Q9, Q13, Q14, Q15, Q16.c, Q16.d, Q20 à Q22, Q24, Q30, Q31, Q34, Q35, Q37, Q39 à Q42, Q45 à Q47.

**Gestion du temps.** Environ 70 minutes pour la partie I, 90 pour la partie II, 70 pour la partie III et 10 de relecture. Les parties étant indépendantes, ne pas rester bloqué : la partie III, très guidée, rapporte vite.

**Sources des valeurs.** Les lectures des figures 2, 3 et 15 ont été faites sur le PDF du sujet ; leur précision est indiquée dans les solutions. Aucun rapport de jury de cette épreuve n'est disponible dans le corpus : les encadrés « Jury » énoncent des exigences générales de rédaction.

## I — Génération d'ondes acoustiques

Cette partie pose les bases : caractériser un émetteur résonant (I.A), décrire la propagation du son dans un fluide (I.B), puis dans un solide modélisé par une chaîne d'atomes (I.C), où apparaissent la dispersion et la notion de phonon qui servira en partie III.

**Rappels de cours.**

- Filtre passe-bande d'ordre 2 : $\underline H = H_{\max}/[1 + \mathrm iQ(\omega/\omega_0 - \omega_0/\omega)]$. Sa bande passante à $-3$ dB vaut $\omega_0/Q$ ; aux deux bornes, le gain vaut $H_{\max}/\sqrt2$.
- Approximation acoustique : les perturbations sont d'ordre 1 et l'on linéarise les équations de la mécanique des fluides. La célérité du son vaut $1/\sqrt{\rho_0\chi_S}$.
- Relation de dispersion : on reporte une onde plane complexe dans l'équation de propagation. Vitesse de phase $\omega/k$, vitesse de groupe $\mathrm d\omega/\mathrm dk$.

## I.A — Étude fréquentielle de l'émetteur ultrasonore

On caractérise l'émetteur comme un filtre, à partir de la seule courbe expérimentale de la figure 2.

### Q1

> [!INDICATION]
> Regarder le comportement de la réponse aux deux bords de la plage et la forme du maximum : quel type de filtre ne laisse passer qu'une bande étroite de fréquences ?

> [!INDICATION]
> Le niveau à $-3$ dB est le maximum divisé par $\sqrt2$ ; le formulaire donne justement $35/1{,}4$. Lire les deux fréquences où la courbe coupe ce niveau, puis former le rapport de la fréquence propre à la bande passante.

#### Solution

Le rapport $U_{s,m}/U_0$ est presque nul aux deux bords de la plage étudiée et passe entre les deux par un maximum marqué : la courbe est celle d'un **filtre passe-bande très sélectif**, de type résonant (passe-bande du deuxième ordre de facteur de qualité élevé).

Lecture de la figure 2 :

- le maximum vaut environ 0,35 ; il est atteint à la fréquence propre $f_p \approx 39{,}8\ \mathrm{kHz}$ ;
- le niveau à $-3$ dB est $0{,}35/\sqrt2$, soit environ 0,25 ;
- la courbe coupe ce niveau en $f_1 \approx 39{,}05\ \mathrm{kHz}$ (flanc montant) et en $f_2 \approx 40{,}6\ \mathrm{kHz}$ (flanc descendant).

$$\boxed{f_p \approx 39{,}8\ \mathrm{kHz}}$$

$$\Delta f = f_2 - f_1$$

$$\boxed{\Delta f \approx 1{,}5\ \mathrm{kHz}}$$

$$Q = \frac{f_p}{\Delta f}$$

$$\boxed{Q \approx 26}$$

Chaque fréquence de coupure étant lue à $\pm 0{,}1$ kHz près, $\Delta f$ est connue à environ $\pm 0{,}2$ kHz : $Q$ est compris entre 23 et 30, de l'ordre de 25. La résonance est aiguë.

> [!METHODE]
> Lecture d'une résonance : la fréquence propre au maximum, les fréquences de coupure au niveau $G_{\max}/\sqrt2$, puis $Q = f_p/\Delta f$. Une lecture graphique s'accompagne toujours d'une estimation de son incertitude.

> [!PIEGE]
> Prendre la mi-hauteur ($G_{\max}/2$) au lieu de $G_{\max}/\sqrt2$, ou prendre pour $\Delta f$ la demi-largeur du pic : le facteur de qualité serait faux d'un facteur voisin de 2.

### Q2

> [!INDICATION]
> Rappeler l'intervalle des fréquences audibles et le situer par rapport à la bande passante lue en Q1.

#### Solution

L'oreille humaine perçoit les sons de fréquence comprise entre **20 Hz et 20 kHz** environ. La bande passante de l'émetteur, centrée sur $f_p \approx 40$ kHz, est tout entière au-dessus de 20 kHz : l'onde émise est inaudible, c'est un **ultrason**. L'appellation d'émetteur ultrasonore est justifiée.

## I.B — Étude de la propagation des ondes acoustiques

On établit l'équation de propagation du son dans l'air, puis on la confronte à une mesure de temps de vol.

### Q3

> [!INDICATION]
> Remplacer $P$, $\rho$ et $\vec v$ par leur valeur d'équilibre plus la perturbation, puis classer les termes par ordre : un produit de deux perturbations est d'ordre 2.

> [!INDICATION]
> Pour (6), relier la petite variation $\mu$ de la masse volumique à la petite variation $p$ de la pression, à entropie constante.

#### Solution

Les perturbations $p$, $\mu$ et $\vec v$ sont des infiniment petits d'ordre 1 ; on ne garde que les termes d'ordre 1. Les grandeurs d'équilibre $P_0$ et $\rho_0$ sont uniformes et stationnaires.

**Équation d'Euler (4).** Comme $\overrightarrow{\mathrm{grad}}\,P_0 = \vec 0$, elle s'écrit :

$$(\rho_0+\mu)\left[\frac{\partial \vec v}{\partial t} + (\vec v\cdot\overrightarrow{\mathrm{grad}})\vec v\right] = -\overrightarrow{\mathrm{grad}}\,p$$

Les termes $\mu\,\partial\vec v/\partial t$ et $(\rho_0+\mu)(\vec v\cdot\overrightarrow{\mathrm{grad}})\vec v$ sont d'ordre 2. Il reste :

$$\boxed{\rho_0\,\frac{\partial \vec v}{\partial t} = -\overrightarrow{\mathrm{grad}}\,p}$$

**Conservation de la masse (5).** Elle s'écrit $\mathrm{div}\big((\rho_0+\mu)\vec v\big) + \partial\mu/\partial t = 0$. Le terme $\mathrm{div}(\mu\vec v)$ est d'ordre 2 et $\rho_0$ est uniforme :

$$\boxed{\rho_0\,\mathrm{div}\,\vec v + \frac{\partial \mu}{\partial t} = 0}$$

**Compressibilité (6).** L'évolution de chaque particule de fluide est isentropique (fluide sans viscosité, échanges thermiques négligeables à l'échelle de l'onde). Au premier ordre, la variation de masse volumique vaut $\mu = (\partial\rho/\partial P)_S\,p$, et (6) donne $(\partial\rho/\partial P)_S = \rho\chi_S$, avec $\rho \approx \rho_0$ :

$$\boxed{\mu = \rho_0\,\chi_S\,p}$$

> [!METHODE]
> Linéariser : écrire chaque champ comme valeur d'équilibre plus perturbation, utiliser l'équation de l'équilibre (ici $\overrightarrow{\mathrm{grad}}\,P_0 = \vec 0$), puis ne garder que les termes d'ordre 1. Les coefficients deviennent les valeurs d'équilibre, uniformes.

> [!PIEGE]
> Conserver le terme convectif $(\vec v\cdot\overrightarrow{\mathrm{grad}})\vec v$, ou laisser $\rho$ au lieu de $\rho_0$ devant $\partial\vec v/\partial t$ : ce sont des termes d'ordre 2.

### Q4

> [!INDICATION]
> Éliminer $\vec v$ : prendre la divergence de l'équation d'Euler linéarisée.

> [!INDICATION]
> Exprimer $\mathrm{div}\,\vec v$ à l'aide des deux autres relations, en fonction de $\partial p/\partial t$.

#### Solution

On prend la divergence de l'équation d'Euler linéarisée. Les dérivations par rapport au temps et à l'espace commutent, et $\mathrm{div}(\overrightarrow{\mathrm{grad}}\,p) = \Delta p$ :

$$\rho_0\,\frac{\partial}{\partial t}\left(\mathrm{div}\,\vec v\right) = -\Delta p$$

Les deux autres relations linéarisées donnent $\mathrm{div}\,\vec v$ :

$$\begin{aligned}
\mathrm{div}\,\vec v &= -\frac{1}{\rho_0}\,\frac{\partial \mu}{\partial t}\\
&= -\chi_S\,\frac{\partial p}{\partial t}
\end{aligned}$$

En reportant :

$$-\rho_0\chi_S\,\frac{\partial^2 p}{\partial t^2} = -\Delta p$$

$$\boxed{\Delta p - \frac{1}{c_a^2}\,\frac{\partial^2 p}{\partial t^2} = 0}$$

$$\boxed{c_a = \frac{1}{\sqrt{\rho_0\,\chi_S}}}$$

Application numérique : $\rho_0\chi_S = 8{,}4\times10^{-6}$ en unités SI et $8{,}4^{-0{,}5} \approx 0{,}345$, donc $c_a \approx 345\ \mathrm{m\cdot s^{-1}}$.

> [!PIEGE]
> Vérifier l'homogénéité : $\rho_0\chi_S$ est l'inverse du carré d'une vitesse. Le formulaire donne aussi les puissances de 5,8, valeur de $\chi_S/\rho_0$ à un facteur $10^{-6}$ près : elles ne donnent pas une vitesse. La grandeur $\sqrt{\rho_0/\chi_S}$, qui vaut environ 415 en unités SI, est l'impédance acoustique $\rho_0c_a$ de l'air : écrire « 415 m/s » serait une erreur d'homogénéité.

### Q5

> [!INDICATION]
> Le retard entre les deux récepteurs est la durée de propagation sur la distance $d_{\mathrm{rec}}$. Quels points des deux signaux faut-il comparer ?

> [!INDICATION]
> Repérer le début de chaque train, ou deux points homologues des enveloppes, et compter les grandes divisions qui les séparent.

> [!INDICATION]
> Pour commenter, chiffrer l'écart à la valeur de Q4 et le comparer à l'incertitude de lecture ; penser aussi au modèle isotherme de la propagation.

#### Solution

Les deux récepteurs reçoivent le même train d'onde ; le plus éloigné le reçoit avec un retard $\Delta t$, durée de propagation sur la distance supplémentaire $d_{\mathrm{rec}}$. Le train de la trace jaune (inférieure) commence le premier : c'est le récepteur le plus proche. Le train de la trace verte (supérieure) commence environ 2,5 grandes divisions plus tard :

$$\begin{aligned}
\Delta t &\approx 2{,}5\times 200\ \mu\mathrm s\\
&\approx 0{,}50\ \mathrm{ms}
\end{aligned}$$

$$\begin{aligned}
c_{\mathrm{mes}} &= \frac{d_{\mathrm{rec}}}{\Delta t}\\
&\approx \frac{0{,}17}{5{,}0\times10^{-4}}\\
&\approx 3{,}4\times10^{2}\ \mathrm{m\cdot s^{-1}}
\end{aligned}$$

**Comparaison.** La valeur théorique de Q4 est $c_a \approx 345\ \mathrm{m\cdot s^{-1}}$. L'écart relatif, de l'ordre de 1,5 %, est inférieur à l'incertitude de lecture : le début de chaque train est repéré à $\pm 0{,}1$ division près, soit environ $\pm 0{,}03$ ms sur $\Delta t$ et $\pm 6$ % sur $c_{\mathrm{mes}}$. Mesure et modèle sont en accord.

**Commentaires.**

- La mesure confirme le caractère isentropique de la propagation. Un modèle isotherme donnerait, pour un gaz parfait où $\chi_T = \gamma\chi_S$ avec $\gamma = 1{,}4$, la célérité $c_a/\sqrt{\gamma}$, soit environ 290 m/s, incompatible avec la mesure.
- Le retard vaut une vingtaine de périodes acoustiques ($1/f_p \approx 25\ \mu$s) : une comparaison de phases serait ambiguë, d'où l'emploi de trains d'onde.
- Le début de chaque train est progressif : émetteur et récepteurs, très sélectifs, ont un temps de réponse de l'ordre de $Q/(\pi f_p)$, soit 0,2 ms. Il faut comparer des points homologues des deux enveloppes.

> [!PIEGE]
> Comparer les phases des deux sinusoïdes : le retard vaut une vingtaine de périodes, et une mesure de phase ne le donne qu'à une période près. Autre erreur : attribuer les traces au hasard, alors que le train qui commence le premier est celui du récepteur le plus proche.

> [!JURY]
> Exigence générale de rédaction pour une mesure : valeur avec unité et nombre de chiffres significatifs cohérent avec la lecture, puis comparaison chiffrée à la théorie (écart relatif rapporté à une incertitude), plutôt qu'un simple « c'est proche ».

## I.C — Propagation d'ondes acoustiques dans un cristal

Le modèle de la chaîne d'atomes montre que la nature discrète du milieu rend la propagation dispersive ; la limite continue redonne l'équation de d'Alembert.

**Rappel.** Pour une équation linéaire à coefficients constants, on cherche des solutions en $e^{\mathrm i(qna-\omega t)}$ : chaque dérivée temporelle donne un facteur $-\mathrm i\omega$ et chaque décalage d'un site un facteur $e^{\pm\mathrm iqa}$.

### Q6

> [!INDICATION]
> Isoler l'atome $n$ et faire le bilan des forces exercées par ses deux ressorts.

> [!INDICATION]
> L'allongement d'un ressort est sa longueur moins sa longueur à vide $a$. Vérifier le sens de chaque force sur un cas simple : l'atome $n+1$ seul déplacé vers la droite doit tirer l'atome $n$ vers la droite.

#### Solution

Système : l'atome $n$, de masse $m$, dans le référentiel galiléen du laboratoire. Le poids est négligé et le mouvement a lieu selon $(Ox)$, avec $\ddot x_n = \ddot u_n$.

- Ressort de droite : sa longueur vaut $a + u_{n+1} - u_n$ pour une longueur à vide $a$ ; son allongement $u_{n+1} - u_n$ donne sur l'atome la force $K(u_{n+1}-u_n)\,\vec e_x$.
- Ressort de gauche : son allongement est $u_n - u_{n-1}$ ; il exerce sur l'atome la force $-K(u_n-u_{n-1})\,\vec e_x$.

Le principe fondamental de la dynamique, projeté sur $\vec e_x$, donne :

$$\boxed{m\,\frac{\mathrm d^2 u_n}{\mathrm dt^2} = K\left(u_{n+1} + u_{n-1} - 2u_n\right)}$$

> [!PIEGE]
> Les erreurs de signe sont fréquentes. Contrôle rapide : si tous les atomes sont déplacés de la même quantité, aucun ressort n'est déformé et la force doit être nulle ; c'est bien le cas avec $u_{n+1} + u_{n-1} - 2u_n$.

### Q7

> [!INDICATION]
> Remplacer $u_{n\pm1}$ par $u(x \pm a, t)$ et développer en série de Taylor autour de $x = na$.

> [!INDICATION]
> Jusqu'à quel ordre en $a$ faut-il aller pour obtenir un premier terme non nul dans $u_{n+1} + u_{n-1} - 2u_n$ ?

#### Solution

Dans l'approximation des milieux continus, $u_{n\pm1}(t) = u(na \pm a, t)$. Comme $a \ll \lambda_c$, on développe à l'ordre 2 en $a$ :

$$u(x\pm a,t) = u(x,t) \pm a\,\frac{\partial u}{\partial x}(x,t) + \frac{a^2}{2}\,\frac{\partial^2 u}{\partial x^2}(x,t) + o(a^2)$$

Les termes d'ordre 1 se compensent dans la somme. Le terme suivant non nul, d'ordre $a^4$, est plus petit d'un facteur de l'ordre de $(a/\lambda_c)^2$ :

$$u_{n+1} + u_{n-1} - 2u_n \approx a^2\,\frac{\partial^2 u}{\partial x^2}$$

L'équation de Q6 devient :

$$m\,\frac{\partial^2 u}{\partial t^2} = K a^2\,\frac{\partial^2 u}{\partial x^2}$$

C'est une équation de d'Alembert :

$$\boxed{\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_s^2}\,\frac{\partial^2 u}{\partial t^2} = 0}$$

$$\boxed{c_s = a\sqrt{\frac{K}{m}}}$$

> [!METHODE]
> Passage du discret au continu : $u_{n+1} + u_{n-1} - 2u_n$ est la version discrète de $a^2\,\partial^2 u/\partial x^2$ (différences finies centrées). Le même calcul sert pour une ligne électrique LC discrète ou une corde plombée.

### Q8

> [!INDICATION]
> Reporter (8) dans l'équation de Q6 : que deviennent $u_{n+1}$ et $u_{n-1}$ en fonction de $u_n$ ?

> [!INDICATION]
> Utiliser $e^{\mathrm ix} + e^{-\mathrm ix} = 2\cos x$, puis $1 - \cos x = 2\sin^2(x/2)$.

#### Solution

On reporte la forme (8) dans l'équation de Q6. On a $\ddot u_n = -\omega^2 u_n$ et $u_{n\pm1} = u_n\,e^{\pm\mathrm iqa}$ ; on simplifie par $u_n \neq 0$ :

$$\begin{aligned}
-m\omega^2 &= K\left(e^{\mathrm iqa} + e^{-\mathrm iqa} - 2\right)\\
&= -2K\left(1 - \cos(qa)\right)\\
&= -4K\sin^2\left(\frac{qa}{2}\right)
\end{aligned}$$

Comme $\omega \geq 0$ :

$$\boxed{\omega(q) = 2\sqrt{\frac{K}{m}}\,\left|\sin\left(\frac{qa}{2}\right)\right|}$$

$$\boxed{A = 2\sqrt{\frac{K}{m}}}$$

Vérification : pour $|qa| \ll 1$, $\omega \approx a\sqrt{K/m}\,|q|$, ce qui redonne la célérité $c_s$ de Q7.

> [!PIEGE]
> Oublier la valeur absolue : $\omega$ est positif par hypothèse, alors que $\sin(qa/2)$ change de signe avec $q$.

### Q9

> [!INDICATION]
> Écrire la condition $u_{N+1} = u_1$ avec la forme (8) : elle impose qu'une exponentielle complexe vaille 1.

#### Solution

La condition $u_{N+1}(t) = u_1(t)$, valable à chaque instant, s'écrit avec la forme (8) :

$$u_0\,e^{\mathrm i(q(N+1)a - \omega t)} = u_0\,e^{\mathrm i(qa - \omega t)}$$

$$e^{\mathrm iqNa} = 1$$

Il existe donc un entier relatif $p$ tel que $qNa = 2\pi p$ :

$$q = p\,q_0$$

$$\boxed{q_0 = \frac{2\pi}{Na}}$$

La chaîne refermée sur elle-même compte $N$ ressorts de longueur à vide $a$ : sa longueur est $L = Na$, et $q_0 = 2\pi/L$.

### Q10

> [!INDICATION]
> Comparer les déplacements des atomes pour $q$ et pour $q'$ : que vaut $e^{2\mathrm i\pi hn}$ ?

> [!INDICATION]
> Le déplacement n'a de sens qu'aux positions des atomes : deux ondes qui donnent les mêmes $u_n$ sont-elles physiquement différentes ?

#### Solution

Soit $q' = q + 2\pi h/a$ avec $h \in \mathbb Z$. Pour tout atome $n$ :

$$\begin{aligned}
u'_n(t) &= u_0\,e^{\mathrm i(qna - \omega t)}\,e^{2\mathrm i\pi hn}\\
&= u_n(t)
\end{aligned}$$

car $hn$ est entier. Les deux ondes imposent exactement le même déplacement à chaque atome ; or le déplacement n'a de sens physique qu'aux nœuds du réseau, puisqu'il n'y a pas de matière entre les atomes. Elles décrivent donc le même mode, avec la même pulsation :

$$\left|\sin\left(\frac{q'a}{2}\right)\right| = \left|\sin\left(\frac{qa}{2} + h\pi\right)\right|$$

$$\left|\sin\left(\frac{qa}{2} + h\pi\right)\right| = \left|\sin\left(\frac{qa}{2}\right)\right|$$

Le nombre d'onde n'est défini qu'à un multiple de $2\pi/a$ près : il suffit d'en garder un représentant par classe, donc de se restreindre à un intervalle de longueur $2\pi/a$. On prend l'intervalle centré $[-\pi/a\,;\,\pi/a[$, semi-ouvert car $-\pi/a$ et $\pi/a$, qui diffèrent de $2\pi/a$, décrivent le même mode.

Cet intervalle contient $N$ valeurs de $q = pq_0$, puisque $(2\pi/a)/q_0 = N$ : la chaîne possède $N$ modes distincts, autant que de degrés de liberté.

> [!METHODE]
> Sur un réseau de pas $a$, le nombre d'onde n'est défini qu'à $2\pi/a$ près : on travaille dans la première zone de Brillouin, qui contient exactement un mode par degré de liberté. C'est l'analogue spatial du repliement de spectre d'un signal échantillonné.

### Q11

> [!INDICATION]
> Étudier la parité, la valeur en 0, la valeur et la tangente en $\pm\pi/a$, et la pente à l'origine.

#### Solution

Sur $[-\pi/a\,;\,\pi/a[$, la fonction $\omega(q) = A\,|\sin(qa/2)|$ est paire, nulle en $q = 0$ et croissante avec $|q|$.

Elle atteint $A$ au bord de la zone avec une tangente horizontale, car $\mathrm d\omega/\mathrm dq = (Aa/2)\cos(qa/2)$ s'annule en $qa = \pi$.

Près de l'origine, $\omega \approx (Aa/2)\,|q|$ : la courbe présente un point anguleux en V, de pentes $\pm Aa/2$, puis s'infléchit (concavité tournée vers le bas).

| $q$ | $-\pi/a$ | $-\pi/(2a)$ | $0$ | $\pi/(2a)$ | $\to \pi/a$ |
|---|---|---|---|---|---|
| $\omega$ | $A$ | $A/\sqrt2 \approx 0{,}71\,A$ | $0$ | $A/\sqrt2$ | $\to A$ |

Allure (étoiles : $\omega(q)$ ; points : droites $\omega = c_s|q|$ de la question 12) :

```text
  ω
  A │* * * *     ·                                       ·     * * * *
    │        * *   ·                                   ·   * *
    │            * * ·                               · * *
    │                * ·                           · *
    │                  * *                       * *
    │                      *                   *
    │                        *               *
    │                          *           *
    │                            *       *
    │                              *   *
  0 └────────────────────────────────*────────────────────────────────→ q
   -π/a                              0                              π/a
```

> [!PIEGE]
> Tracer une sinusoïde qui change de signe : la pulsation est positive, et la courbe a un point anguleux à l'origine, pas une tangente horizontale.

### Q12

> [!INDICATION]
> Écrire le développement limité de $\sin x$ et chiffrer l'erreur relative commise en ne gardant que le premier terme.

> [!INDICATION]
> Traduire le critère en longueur d'onde et le confronter à $a \ll \lambda_c$ ; identifier la pente de la droite obtenue à l'aide de Q7.

#### Solution

**Critère.** On peut remplacer $\sin(qa/2)$ par $qa/2$ tant que l'erreur relative commise, voisine de $(qa/2)^2/6$, reste petite. Pour une erreur inférieure à 1 % :

$$\frac{1}{6}\left(\frac{qa}{2}\right)^2 \leq 10^{-2}$$

$$|q|\,a \lesssim 0{,}5$$

soit, en termes de longueur d'onde $\lambda = 2\pi/|q|$ :

$$\lambda \gtrsim 4\pi a$$

c'est-à-dire une longueur d'onde supérieure à environ 13 pas du réseau.

**Comparaison.** L'approximation des milieux continus de Q7 suppose $a \ll \lambda_c$, où $\lambda_c$ est l'échelle de variation de $u_n$ avec $n$, c'est-à-dire la longueur d'onde $2\pi/|q|$ pour une onde plane. C'est le même critère, $|q|a \ll 2\pi$, ici chiffré : le domaine où la relation de dispersion est linéaire est celui où la chaîne se comporte comme un milieu continu.

**Relation linéaire.** Dans ce domaine :

$$\begin{aligned}
\omega &\approx \frac{Aa}{2}\,|q|\\
&= a\sqrt{\frac{K}{m}}\,|q|
\end{aligned}$$

$$\boxed{\omega = c_s\,|q|}$$

Le facteur de proportionnalité est la **célérité $c_s$ des ondes de compression** obtenue à Q7. Vitesse de phase et vitesse de groupe valent toutes deux $c_s$ : la propagation n'est pas dispersive. Sur le graphique de Q11, ce sont les deux demi-droites tangentes à la courbe à l'origine (points « · »), dont la courbe s'écarte quand $|q|$ approche $\pi/a$.

> [!METHODE]
> Un « critère quantitatif » se construit en se fixant une tolérance (ici 1 %) sur l'erreur commise ; la conclusion est un ordre de grandeur, ici une longueur d'onde d'au moins une dizaine de pas du réseau.

### Q13

> [!INDICATION]
> Quelle onde bien connue a une relation de dispersion $\omega = ck$ ? Quelle particule lui est associée ?

#### Solution

Les ondes électromagnétiques dans le vide ont la relation de dispersion linéaire $\omega = ck$. La particule associée est le **photon**. Le phonon est le quantum de vibration du réseau, comme le photon est le quantum du champ électromagnétique.

## II — Fonctionnement d'un transducteur piézoélectrique

On construit deux modèles du transducteur, l'un électromécanique (II.A), l'autre électrique (II.B), puis on montre qu'ils sont équivalents (II.C). Les questions de II.A sont longues à rédiger : soigner les justifications de symétrie et les approximations.

**Rappels de cours.**

- Électrostatique : $\mathrm{div}\,\vec E = \rho/\varepsilon_0$, théorème de Gauss, symétries et invariances d'une distribution, champ d'un plan infini chargé.
- Oscillateur amorti forcé : forme canonique $1/(1 - x^2 + \mathrm ix/Q)$ avec $x = \omega/\omega_0$ ; il y a résonance en élongation si $Q > 1/\sqrt2$.
- Impédances : un circuit $RLC$ série a pour impédance $R[1 + \mathrm iQ(\omega/\omega_0 - \omega_0/\omega)]$, avec $\omega_0 = 1/\sqrt{LC}$ et $Q = L\omega_0/R$.

## II.A — Modèle électromécanique de la piézoélectricité

**À savoir avant de commencer.** Le vecteur $\vec D$ n'est pas au programme de PSI : tout ce qu'il faut est donné par l'énoncé, à savoir $\rho_{\text{liée}} = -\mathrm{div}\,\vec P$, la définition de $\vec D$ et la loi $\vec P = \varepsilon_0(\varepsilon_r - 1)\vec E$. La méthode reste celle du condensateur plan dans le vide.

### Q14

> [!INDICATION]
> Intégrer l'équation locale sur un volume limité par une surface fermée et appliquer le théorème de Green-Ostrogradski (flux-divergence).

#### Solution

Équation de Maxwell-Gauss :

$$\boxed{\mathrm{div}\,\vec E = \frac{\rho}{\varepsilon_0}}$$

On l'intègre sur un volume $V$ limité par une surface fermée $\Sigma$ orientée vers l'extérieur, et l'on applique le théorème de Green-Ostrogradski :

$$\oint_{\Sigma}\vec E\cdot\mathrm d\vec S = \iiint_V \mathrm{div}\,\vec E\;\mathrm d\tau$$

$$\boxed{\oint_{\Sigma}\vec E\cdot\mathrm d\vec S = \frac{Q_{\mathrm{int}}}{\varepsilon_0}}$$

où $Q_{\mathrm{int}}$, intégrale de $\rho$ sur $V$, est la charge intérieure à $\Sigma$ : c'est le théorème de Gauss.

### Q15

> [!INDICATION]
> Remplacer $\rho$ par $\rho_{\text{liée}} + \rho_{\text{libre}}$, puis faire passer le terme en $\mathrm{div}\,\vec P$ du côté de $\varepsilon_0\,\mathrm{div}\,\vec E$.

#### Solution

Avec $\rho = \rho_{\text{liée}} + \rho_{\text{libre}}$ et $\rho_{\text{liée}} = -\mathrm{div}\,\vec P$, l'équation de Maxwell-Gauss devient :

$$\varepsilon_0\,\mathrm{div}\,\vec E = -\mathrm{div}\,\vec P + \rho_{\text{libre}}$$

$$\mathrm{div}\,\vec D = \rho_{\text{libre}}$$

Le même passage à la forme intégrale qu'en Q14 donne :

$$\boxed{\oint_{\Sigma}\vec D\cdot\mathrm d\vec S = Q_{\text{libre,int}}}$$

Le flux de $\vec D$ sortant d'une surface fermée ne dépend que des charges libres qu'elle contient.

> [!METHODE]
> Le théorème de Gauss pour $\vec D$ s'emploie exactement comme celui pour $\vec E$ dans le vide, mais avec les seules charges libres, que l'on connaît : c'est tout son intérêt dans un diélectrique, où les charges liées sont inconnues a priori.

### Q16.a

> [!INDICATION]
> Négliger les effets de bord, puis utiliser invariances et symétries de la distribution de charges pour trouver la direction de $\vec D$ et la variable dont il dépend.

> [!INDICATION]
> Que vaut $\mathrm{div}\,\vec D$ dans une région sans charge libre ? Que devient cette divergence quand $\vec D$ ne dépend que de $x$ ?

#### Solution

On néglige les effets de bord, car $\ell_y$ et $\ell_z$ sont grands devant $L$ : les armatures sont assimilées à des plans infinis et le diélectrique à une couche infinie d'épaisseur $L$.

- **Invariances** : la distribution des charges, libres et liées, est invariante par toute translation selon $\vec e_y$ et selon $\vec e_z$ ; les champs ne dépendent que de $x$.
- **Symétries** : tout plan parallèle à $(Ox)$ est un plan de symétrie de la distribution ; $\vec E$, puis $\vec P$ et $\vec D$, sont donc portés par $\vec e_x$.

Ainsi $\vec D = D(x)\,\vec e_x$ et $\mathrm{div}\,\vec D = \mathrm dD/\mathrm dx$. Les charges libres ne se trouvent que sur les armatures, en $x = 0$ et $x = L$ : dans chaque zone, $\rho_{\text{libre}} = 0$ et

$$\frac{\mathrm dD}{\mathrm dx} = 0$$

$D$ est donc uniforme dans chacune des zones I ($x < 0$), II ($0 < x < L$) et III ($x > L$), et ne peut varier qu'à la traversée d'une armature chargée.

L'énoncé écrit « $x > 0$ » pour la zone III : il s'agit évidemment de $x > L$.

On note $D_{\mathrm I}$, $D_{\mathrm{II}}$ et $D_{\mathrm{III}}$ ses valeurs dans les trois zones.

> [!PIEGE]
> La coquille « $x > 0$ » de l'énoncé : la signaler en une phrase sur la copie, comme le demande l'en-tête du sujet, puis poursuivre avec $x > L$.

### Q16.b

> [!INDICATION]
> Appliquer le théorème de Gauss à un cylindre qui traverse tout le système.

> [!INDICATION]
> Le théorème de Gauss ne donne qu'une différence de champs. Pour la valeur elle-même, utiliser la neutralité du système : superposer les champs de plans chargés, ou raisonner sur le champ loin d'un système neutre de taille finie.

#### Solution

**Égalité des champs extérieurs.** On applique le théorème de Gauss pour $\vec D$ à un cylindre d'axe parallèle à $(Ox)$ et de section $S_b$, dont une base est dans la zone I et l'autre dans la zone III.

Le flux latéral est nul, car $\vec D$ est parallèle à $\vec e_x$. Le cylindre contient les portions $-QS_b/S$ et $+QS_b/S$ des charges des deux armatures, de somme nulle :

$$\left(D_{\mathrm{III}} - D_{\mathrm I}\right)S_b = 0$$

donc $D_{\mathrm I}$ et $D_{\mathrm{III}}$ sont égaux.

**Valeur nulle.** Le champ étant uniforme dans la zone II, la polarisation $\vec P$ l'est aussi : les charges liées se réduisent à deux densités surfaciques opposées, sur les faces $x = 0$ et $x = L$. Toutes les charges, libres et liées, sont donc portées par ces deux plans, avec des densités totales opposées.

Un plan infini de densité $\sigma$ crée de part et d'autre un champ de norme $\sigma/(2\varepsilon_0)$ ; à l'extérieur de la couche, les contributions des deux plans se compensent. Donc $\vec E$ est nul hors de $\mathcal S$, et $\vec D = \varepsilon_0\vec E$ aussi, puisque l'extérieur est vide. C'est aussi ce qu'impose un système réel, d'extension finie et globalement neutre, qui ne crée aucun champ uniforme s'étendant à l'infini.

$$\boxed{\vec D = \vec 0 \ \text{hors de } \mathcal S}$$

> [!PIEGE]
> Conclure à la nullité « par symétrie » : le plan $x = L/2$ est un plan d'antisymétrie de la distribution, qui impose seulement $D_{\mathrm I} = D_{\mathrm{III}}$, comme le théorème de Gauss. Il faut un argument de plus (superposition, neutralité).

### Q16.c

> [!INDICATION]
> Choisir un cylindre qui ne contient que l'une des deux armatures, avec une base dans une zone où l'on connaît déjà $D$.

#### Solution

On applique le théorème de Gauss à un cylindre de section $S_b$ dont une base est dans la zone I et l'autre dans la zone II. Il contient la seule charge libre $-QS_b/S$ de l'armature $x = 0$, chargée uniformément. Le flux sortant vaut $(D_{\mathrm{II}} - D_{\mathrm I})S_b$, avec $D_{\mathrm I} = 0$ :

$$D_{\mathrm{II}}\,S_b = -\frac{Q}{S}\,S_b$$

Pour $0 < x < L$ :

$$\boxed{\vec D = -\frac{Q}{S}\,\vec e_x}$$

$\vec D$ est dirigé de l'armature positive vers l'armature négative. Le résultat ne dépend pas du diélectrique, qui n'intervient que dans la relation entre $\vec D$ et $\vec E$.

### Q16.d

> [!INDICATION]
> Relier $\vec D$ et $\vec E$ dans le diélectrique, puis calculer $U$ comme la circulation de $-\vec E$ d'une armature à l'autre.

#### Solution

Dans le diélectrique linéaire, homogène et isotrope, $\vec P = \varepsilon_0(\varepsilon_r - 1)\vec E$, donc $\vec D = \varepsilon_0\varepsilon_r\vec E$ :

$$\vec E = -\frac{Q}{\varepsilon_0\varepsilon_r S}\,\vec e_x$$

$$\begin{aligned}
U &= V(L) - V(0)\\
&= -\int_0^L E_x\,\mathrm dx\\
&= \frac{QL}{\varepsilon_0\varepsilon_r S}
\end{aligned}$$

$$C = \frac{Q}{U}$$

$$\boxed{C = \frac{\varepsilon_0\varepsilon_r S}{L}}$$

> [!METHODE]
> Capacité d'un condensateur : charge $Q$, puis champ (théorème de Gauss), puis tension (circulation du champ), puis $C = Q/U$. Le diélectrique multiplie la capacité du condensateur à vide par $\varepsilon_r$.

### Q17

> [!INDICATION]
> Repérer les trois sommets positifs et les trois sommets négatifs : quelle figure chaque famille forme-t-elle, et où est son centre de gravité au repos ?

> [!INDICATION]
> Utiliser la symétrie de la maille déformée par rapport à son axe horizontal. Dans quel sens les deux sommets extrêmes, de signes opposés, se déplacent-ils quand on tire ?

> [!INDICATION]
> Quelle charge totale faut-il placer en chaque barycentre ?

#### Solution

Les ions positifs occupent trois sommets non consécutifs de l'hexagone (en haut à gauche, à droite, en bas à gauche), les ions négatifs les trois autres (en haut à droite, en bas à droite, à gauche). Au repos, chaque famille forme un triangle équilatéral centré sur le centre de l'hexagone : les barycentres $G_+$ et $G_-$ sont confondus.

La maille étirée reste symétrique par rapport à son axe horizontal, parallèle à $\vec F$, qui passe par le sommet négatif de gauche et le sommet positif de droite : $G_+$ et $G_-$ sont sur cet axe. L'étirement écarte surtout ces deux sommets extrêmes : $G_+$ se décale vers le sommet positif de droite, $G_-$ vers le sommet négatif de gauche, et $d_\pm = G_-G_+$.

```text
              (+)---------------(-)
             /                     \
          (-)        G- x   x G+     (+)          F --->
             \                     /
              (+)---------------(-)
```

Pour le chiffrer, on modélise l'étirement par l'ouverture des angles à longueur de liaison $s$ constante. Soit $\beta$ l'angle des côtés obliques avec l'axe, égal à 60° au repos et inférieur à 60° après étirement. Les sommets extrêmes sont aux abscisses $\pm s(1/2 + \cos\beta)$, les quatre autres en $\pm s/2$. D'où :

$$x_{G_+} = \frac{s}{3}\left(\cos\beta - \frac12\right)$$

$$x_{G_-} = -x_{G_+}$$

$$d_\pm = \frac{2s}{3}\left(\cos\beta - \frac12\right)$$

qui est nul au repos et positif après étirement.

Chaque barycentre porte la charge totale de sa famille, pour des ions de charge $\pm e$ : $+3e$ en $G_+$ et $-3e$ en $G_-$.

Le moment dipolaire de la maille est dirigé de $G_-$ vers $G_+$, selon $+\vec e_x$ pour un étirement ; sa norme vaut :

$$\boxed{p_{\mathrm{hex}} = 3e\,d_\pm}$$

Remarque : une dilatation homogène de la maille (affinité de direction $\vec e_x$) conserve les barycentres et laisserait $G_+$ et $G_-$ confondus. Le moment dipolaire vient de ce que la déformation n'est pas homogène à l'échelle de la maille. Dans un cristal, ces moments s'additionnent d'une maille à l'autre et créent une polarisation proportionnelle à la déformation : c'est le terme en $\gamma\xi/L$ de l'équation (10).

> [!PIEGE]
> Écrire $p_{\mathrm{hex}} = e\,d_\pm$ : chaque barycentre porte la charge de trois ions. Plus subtil : affirmer qu'un simple étirement homogène sépare les barycentres. Une affinité conserve les barycentres ; c'est l'ouverture des angles qui crée le dipôle.

### Q18

> [!INDICATION]
> Écrire $\vec D$ avec (10) : le terme piézoélectrique se comporte comme une polarisation uniforme supplémentaire.

> [!INDICATION]
> Le théorème de Gauss pour $\vec D$ ne voit que les charges libres : dans le matériau, $\vec D$ est le même qu'en Q16. En déduire $\vec E$, puis $U$.

#### Solution

Avec l'expression (10), le déplacement électrique devient :

$$\vec D = \varepsilon_0\varepsilon_r\vec E + \varepsilon_0\varepsilon_r\,\frac{\gamma\xi}{L}\,\vec e_x$$

Le raisonnement de Q16 s'applique sans changement. Le théorème de Gauss pour $\vec D$ ne fait intervenir que les charges libres, et le terme piézoélectrique, uniforme dans la couche, n'ajoute que deux charges liées surfaciques opposées. Ainsi, $\vec D$ est nul hors de $\mathcal S$ et vaut $-(Q/S)\,\vec e_x$ dans le matériau, d'où le champ :

$$E_x = -\frac{Q}{\varepsilon_0\varepsilon_r S} - \frac{\gamma\xi}{L}$$

La tension est la circulation de $-\vec E$ de $x = 0$ jusqu'à l'armature mobile, située en $L + \xi$.

On linéarise en $Q$ et en $\xi$ : les produits de ces petites grandeurs sont négligés, et $|\xi| \ll L$. On intègre donc sur $[0, L]$ :

$$\begin{aligned}
U &= -\int_0^{L} E_x\,\mathrm dx\\
&= \frac{QL}{\varepsilon_0\varepsilon_r S} + \gamma\xi
\end{aligned}$$

Avec $C = \varepsilon_0\varepsilon_r S/L$ (Q16.d) :

$$\boxed{U = \frac{Q}{C} + \gamma\xi}$$

Interprétation : à charge nulle, une déformation fait apparaître la tension $\gamma\xi$ entre les armatures. C'est l'effet piézoélectrique direct, utilisé dans les capteurs ; l'équation (12) traduit l'effet inverse, utilisé dans les émetteurs.

> [!PIEGE]
> L'armature mobile est en $L + \xi$ : intégrer jusqu'à $L + \xi$ fait apparaître des termes en $Q\xi$ et en $\xi^2$, d'ordre 2, qu'il faut négliger pour obtenir l'équation linéaire (11). Le dire explicitement.

### Q19

> [!INDICATION]
> $F$ est la force qu'un opérateur doit appliquer pour maintenir l'équilibre : quelle force le matériau exerce-t-il alors sur l'armature ?

> [!INDICATION]
> Appliquer le principe fondamental de la dynamique à l'armature de masse effective $m$, en l'absence d'opérateur.

#### Solution

L'équation (12) donne la force $F\,\vec e_x$ qu'un opérateur doit exercer sur l'armature mobile pour la maintenir en équilibre avec l'allongement $\xi$ et la charge $Q$. Cette force compense celle qu'exerce le matériau (élasticité et couplage piézoélectrique) sur l'armature. La force de rappel exercée sur l'armature de charge $+Q$ est donc :

$$\boxed{\vec f_r = -\left(k\xi + \gamma Q\right)\vec e_x}$$

L'attraction électrostatique directe entre les armatures, d'ordre 2 en $Q$, est négligée dans ce modèle linéaire.

En l'absence d'opérateur, l'armature de masse effective $m$ n'est soumise qu'à $\vec f_r$ et à la force dissipative $\vec f_\xi$ ; le poids est négligé. Le principe fondamental de la dynamique, projeté sur $\vec e_x$, donne :

$$m\,\frac{\mathrm d^2\xi}{\mathrm dt^2} = -k\xi - \gamma Q - \alpha\,\frac{\mathrm d\xi}{\mathrm dt}$$

$$\boxed{m\,\frac{\mathrm d^2\xi}{\mathrm dt^2} + \alpha\,\frac{\mathrm d\xi}{\mathrm dt} + k\xi + \gamma Q = 0}$$

> [!PIEGE]
> Recopier $+F$ comme force sur l'armature : $F$ est la force appliquée par l'extérieur pour maintenir l'équilibre, la force exercée par le matériau est son opposée.

### Q20

> [!INDICATION]
> Passer en notation complexe et éliminer $\underline Q$ entre (11) et (13).

> [!INDICATION]
> Pour la forme canonique, diviser numérateur et dénominateur par le terme constant du dénominateur.

#### Solution

En notation complexe, la dérivation par rapport au temps devient une multiplication par $\mathrm i\omega$. L'équation (11) donne $\underline Q = C(\underline U - \gamma\underline\xi)$, que l'on reporte dans (13) :

$$\left(k - m\omega^2 + \mathrm i\alpha\omega\right)\underline\xi + \gamma C\left(\underline U - \gamma\underline\xi\right) = 0$$

$$\left(k - \gamma^2C - m\omega^2 + \mathrm i\alpha\omega\right)\underline\xi = -\gamma C\,\underline U$$

Comme $k > \gamma^2 C$, on peut diviser par $k - \gamma^2 C$ :

$$\underline H_{\mathrm{elm}}(\omega) = \frac{-\dfrac{\gamma C}{k-\gamma^2C}}{1 - \dfrac{m\omega^2}{k-\gamma^2C} + \mathrm i\,\dfrac{\alpha\omega}{k-\gamma^2C}}$$

On identifie avec la forme (14) :

$$\boxed{H_0 = -\frac{\gamma C}{k - \gamma^2 C}}$$

$$\boxed{\omega_0 = \sqrt{\frac{k - \gamma^2C}{m}}}$$

$$\boxed{Q_{\mathrm{elm}} = \frac{m\,\omega_0}{\alpha}}$$

En effet, $\alpha\omega/(k-\gamma^2C)$ doit valoir $\omega/(Q_{\mathrm{elm}}\omega_0)$ ; on a aussi $Q_{\mathrm{elm}} = \sqrt{m(k-\gamma^2C)}/\alpha$.

Interprétation : à tension imposée, le couplage piézoélectrique abaisse la raideur effective de $k$ à $k - \gamma^2C$. L'hypothèse $k > \gamma^2C$ assure que cette raideur reste positive, donc que l'équilibre est stable.

> [!METHODE]
> Identifier une fonction de transfert : se ramener à « 1 » comme premier terme du dénominateur, puis comparer terme à terme les puissances de $\omega$. Le signe de $H_0$ n'a rien d'anormal : il traduit un déphasage de $\pi$ à basse fréquence.

### Q21

> [!INDICATION]
> Le module est maximal quand le radicande du dénominateur est minimal : l'étudier comme une fonction de $x = \omega^2/\omega_0^2$.

> [!INDICATION]
> La condition d'existence traduit le fait que le minimum doit être atteint pour $x > 0$.

#### Solution

$$|\underline H_{\mathrm{elm}}(\omega)| = \frac{|H_0|}{\sqrt{\left(1 - \dfrac{\omega^2}{\omega_0^2}\right)^2 + \dfrac{\omega^2}{Q_{\mathrm{elm}}^2\,\omega_0^2}}}$$

Le module est maximal quand le radicande est minimal. On pose $x = \omega^2/\omega_0^2$, avec $x \geq 0$ :

$$g(x) = (1-x)^2 + \frac{x}{Q_{\mathrm{elm}}^2}$$

$$g'(x) = -2(1-x) + \frac{1}{Q_{\mathrm{elm}}^2}$$

Le trinôme $g$ est convexe et minimal en $x_m = 1 - 1/(2Q_{\mathrm{elm}}^2)$. Ce minimum correspond à une pulsation $\omega_m > 0$ si et seulement si $x_m > 0$ :

$$\boxed{\omega_m = \omega_0\sqrt{1 - \frac{1}{2Q_{\mathrm{elm}}^2}}}$$

$$\boxed{\omega_m \text{ existe si et seulement si } Q_{\mathrm{elm}} > \frac{1}{\sqrt2}}$$

Si $Q_{\mathrm{elm}} \leq 1/\sqrt2$, $g$ est croissante sur $\mathbb R_+$ et $|\underline H_{\mathrm{elm}}|$ décroît depuis $|H_0|$ : il n'y a pas de résonance.

> [!PIEGE]
> Confondre cette résonance en élongation avec la résonance en vitesse : la réponse en vitesse $\omega|\underline H_{\mathrm{elm}}|$ est maximale exactement en $\omega_0$, quel que soit le facteur de qualité.

### Q22

> [!INDICATION]
> Développer $\omega_m$ au premier ordre en $1/Q_{\mathrm{elm}}^2$, puis calculer $g(x_m)$ pour la hauteur du pic.

> [!INDICATION]
> Chercher un équivalent du dénominateur aux basses fréquences, puis aux hautes fréquences.

#### Solution

Pour $Q_{\mathrm{elm}} \gg 1$ :

$$\omega_m \approx \omega_0\left(1 - \frac{1}{4Q_{\mathrm{elm}}^2}\right)$$

$$\boxed{\omega_m \approx \omega_0}$$

Au maximum, $g(x_m) = (1 - 1/(4Q_{\mathrm{elm}}^2))/Q_{\mathrm{elm}}^2$, d'où :

$$|\underline H_{\mathrm{elm}}(\omega_m)| = \frac{Q_{\mathrm{elm}}\,|H_0|}{\sqrt{1 - \dfrac{1}{4Q_{\mathrm{elm}}^2}}}$$

$$\boxed{|\underline H_{\mathrm{elm}}(\omega_m)| \approx Q_{\mathrm{elm}}\,|H_0|}$$

Comportements asymptotiques :

- pour $\omega \ll \omega_m$, $|\underline H_{\mathrm{elm}}|$ tend vers $|H_0|$ : palier horizontal, l'armature suit la tension de façon quasi statique ;
- pour $\omega \gg \omega_m$, $|\underline H_{\mathrm{elm}}| \approx |H_0|\,\omega_0^2/\omega^2$, qui tend vers 0 (pente de $-40$ dB par décade en diagramme de Bode).

| $\omega$ | $0$ | $\omega_m \approx \omega_0$ | $\omega \to \infty$ |
|---|---|---|---|
| module | $\lvert H_0\rvert$ | $\approx Q_{\mathrm{elm}}\lvert H_0\rvert$ | $0$ |

La courbe part de $|H_0|$ avec une tangente horizontale, monte en un pic étroit de hauteur voisine de $Q_{\mathrm{elm}}|H_0|$ centré sur $\omega_0$, de largeur à $-3$ dB voisine de $\omega_0/Q_{\mathrm{elm}}$, puis décroît vers 0 comme $1/\omega^2$.

```text
 |H_elm|
  Q|H0| +                 *
        |                * *
        |                * *
        |               *   *
        |               *   *
        |              *     *
  |H0|  +* * * * * * *         *
        |                        *  *
        |                              *     *      *
      0 +-----------------+-------------------------------------> ω
        0             ω_m ≈ ω0
```

> [!METHODE]
> Pour tracer une réponse résonante, trois éléments suffisent : les deux asymptotes (ici le palier $|H_0|$ et la décroissance en $1/\omega^2$), qui se coupent en $\omega_0$, et la hauteur du pic, $Q$ fois la valeur des asymptotes en ce point.

### Q23

> [!INDICATION]
> Comparer position, largeur et forme du pic ; repérer où les deux courbes diffèrent.

> [!INDICATION]
> Quelle grandeur le microphone mesure-t-il ? Pour une onde plane, comment la surpression est-elle liée au mouvement de la face émettrice ?

> [!INDICATION]
> Chiffrer l'écart relatif entre $\omega_m$ et $\omega_0$ avec le facteur de qualité lu en Q1.

#### Solution

**Comparaison.** Les deux courbes présentent une résonance aiguë, de facteur de qualité de l'ordre de 25 et située vers 40 kHz sur la figure 2. Elles diffèrent hors résonance : $|\underline H_{\mathrm{elm}}|$ tend vers $|H_0|$, non nul, à basse fréquence (passe-bas d'ordre 2 résonant), alors que la courbe expérimentale tend vers 0 des deux côtés (passe-bande). Ce n'est pas contradictoire :

- la figure 2 ne couvre que $\pm 10$ % environ autour de la résonance. Dans cette fenêtre, la réponse d'un passe-bas de facteur de qualité élevé et celle d'un passe-bande de mêmes $\omega_0$ et $Q$ ne diffèrent que du facteur $\omega_0/\omega$, compris entre 0,9 et 1,1 ; le palier basse fréquence du passe-bas, $1/Q$ fois le pic (4 % environ), est hors de la fenêtre ;
- le microphone ne mesure pas $\xi$ mais la surpression de l'onde émise, liée à la vitesse de la face émettrice. Pour une onde plane, $p = \rho_0 c_a v$ avec $v = \mathrm i\omega\xi$ : la réponse mesurée est proportionnelle à $\omega|\underline H_{\mathrm{elm}}|$, qui est exactement celle d'un passe-bande d'ordre 2 de mêmes $\omega_0$ et $Q_{\mathrm{elm}}$.

Les flancs mesurés décroissent même plus vite qu'une résonance unique ne le prévoit (à 37 kHz, on lit 0,013 au lieu d'environ 0,09) : le récepteur, de même nature que l'émetteur, n'a sans doute pas une réponse tout à fait uniforme.

**Discussion de l'approximation.** La lecture de Q1 donne $Q \approx 26$ : l'hypothèse $Q_{\mathrm{elm}} \gg 1$ est justifiée.

L'écart relatif entre $\omega_m$ et $\omega_0$, égal à $1/(4Q^2)$, vaut environ $4\times10^{-4}$, soit 15 Hz à 40 kHz : c'est bien moins que l'espacement des points de mesure (0,1 à 0,2 kHz).

De même, la hauteur du pic ne diffère de $Q|H_0|$ que de $1/(8Q^2)$ en valeur relative, soit $2\times10^{-4}$. L'approximation de résonance aiguë est excellente.

> [!JURY]
> Exigence générale : une « discussion » attend des arguments chiffrés, ici l'écart relatif en $1/(4Q^2)$ comparé à la précision de la mesure, et non une simple affirmation de validité.

## II.B — Modèle électrocinétique d'un transducteur piézoélectrique

On remplace le transducteur par un dipôle électrique équivalent ; son impédance présente un minimum et un maximum très rapprochés, signature des résonateurs piézoélectriques (quartz).

### Q24

> [!INDICATION]
> Écrire l'impédance de chaque branche, puis celle de l'association en parallèle.

> [!INDICATION]
> Factoriser $R_m$ dans $\underline Z_m$ et dans $\underline Z_m + \underline Z_0$ : chacune est l'impédance d'un circuit $RLC$ série.

#### Solution

Les deux branches sont en parallèle entre A et B :

$$\underline Z_m = R_m + \mathrm iL_m\omega + \frac{1}{\mathrm iC_m\omega}$$

$$\underline Z_0 = \frac{1}{\mathrm iC_0\omega}$$

$$\underline Z_{AB} = \frac{\underline Z_0\,\underline Z_m}{\underline Z_0 + \underline Z_m}$$

On factorise $R_m$. Avec $\omega_r = 1/\sqrt{L_mC_m}$ et $Q_r = L_m\omega_r/R_m$ :

$$\underline Z_m = R_m\left[1 + \mathrm iQ_r\left(\frac{\omega}{\omega_r} - \frac{\omega_r}{\omega}\right)\right]$$

La somme $\underline Z_m + \underline Z_0$ est l'impédance de $R_m$ et $L_m$ en série avec la capacité $C_s = C_mC_0/(C_m + C_0)$, équivalente aux deux condensateurs en série.

Avec $\omega_a = 1/\sqrt{L_mC_s}$ et $Q_a = L_m\omega_a/R_m$ :

$$\underline Z_m + \underline Z_0 = R_m\left[1 + \mathrm iQ_a\left(\frac{\omega}{\omega_a} - \frac{\omega_a}{\omega}\right)\right]$$

Le facteur $R_m$ se simplifie et l'on obtient la forme (15), avec :

$$\boxed{\omega_r = \frac{1}{\sqrt{L_mC_m}}}$$

$$\boxed{Q_r = \frac{1}{R_m}\sqrt{\frac{L_m}{C_m}}}$$

$$\boxed{\omega_a = \sqrt{\frac{C_m + C_0}{L_mC_mC_0}}}$$

$$\boxed{Q_a = \frac{1}{R_m}\sqrt{\frac{L_m\,(C_m + C_0)}{C_mC_0}}}$$

On remarque que $\omega_a = \omega_r\sqrt{1 + C_m/C_0}$, donc $\omega_a > \omega_r$, et que $Q_r/\omega_r$ et $Q_a/\omega_a$ valent tous deux $L_m/R_m$. Le module de l'impédance vaut :

$$|\underline Z_{AB}| = \frac{1}{C_0\,\omega}\;\frac{\sqrt{1 + Q_r^2\left(\dfrac{\omega}{\omega_r} - \dfrac{\omega_r}{\omega}\right)^2}}{\sqrt{1 + Q_a^2\left(\dfrac{\omega}{\omega_a} - \dfrac{\omega_a}{\omega}\right)^2}}$$

> [!METHODE]
> Reconnaître la forme réduite d'un circuit $RLC$ série, $R[1 + \mathrm iQ(\omega/\omega_0 - \omega_0/\omega)]$ avec $\omega_0 = 1/\sqrt{LC}$ et $Q = L\omega_0/R$, évite tout calcul : deux condensateurs en série se combinent comme des résistances en parallèle.

### Q25

> [!INDICATION]
> Chacun des deux facteurs est de la forme $\sqrt{1 + Q^2(\omega/\omega_x - \omega_x/\omega)^2}$ : pour quelle pulsation vaut-il 1 ?

> [!INDICATION]
> Au minimum de l'un, que vaut l'autre, si les résonances sont aiguës ?

#### Solution

Le numérateur $N(\omega) = \sqrt{1 + Q_r^2(\omega/\omega_r - \omega_r/\omega)^2}$ est toujours supérieur ou égal à 1. Il atteint son minimum, égal à 1, pour $\omega = \omega_r$ seulement. De même, le dénominateur $D(\omega)$ est minimal, égal à 1, pour $\omega = \omega_a$ seulement.

- En $\omega = \omega_r$, le numérateur vaut 1 et le dénominateur est grand devant 1 pour une résonance aiguë, c'est-à-dire si $Q_a|\omega_r/\omega_a - \omega_a/\omega_r| \gg 1$. Donc $|\underline Z_{AB}(\omega_r)|$ est très petit : c'est un **minimum** de l'impédance. Il correspond à la résonance série de la branche motionnelle, où $|\underline Z_{AB}(\omega_r)| \approx R_m$ si $R_mC_0\omega_r \ll 1$.
- En $\omega = \omega_a$, le dénominateur vaut 1 et le numérateur est grand : $|\underline Z_{AB}(\omega_a)|$ est un **maximum**. C'est l'antirésonance (résonance parallèle), où $|\underline Z_{AB}(\omega_a)| \approx 1/(R_mC_0^2\omega_a^2)$.

Les extrema exacts de $|\underline Z_{AB}|$ sont légèrement décalés par la variation du préfacteur et de l'autre facteur. Ce décalage relatif, de l'ordre de $C_0/(C_mQ_r^2)$, est petit devant la largeur relative $1/Q_r$ des résonances dans l'hypothèse précédente : il est négligeable. Comme $\omega_r < \omega_a$, l'impédance passe par un minimum puis par un maximum quand $\omega$ croît.

> [!PIEGE]
> Oublier de dire à quelle condition le raisonnement « facteur par facteur » est valable : il faut que les résonances soient aiguës devant l'écart entre $\omega_r$ et $\omega_a$.

### Q26

> [!INDICATION]
> À tension fixée, le courant vaut $U_0/|\underline Z_{AB}|$. Quel courant représente la vibration de la lame ?

> [!INDICATION]
> Calculer la puissance moyenne reçue, dissipée dans la seule résistance $R_m$, aux deux pulsations.

#### Solution

La source impose l'amplitude $U_0$ de la tension. Le courant appelé a pour amplitude $U_0/|\underline Z_{AB}|$ et la puissance moyenne reçue par le transducteur est celle que dissipe la seule résistance $R_m$, parcourue par le courant $\underline U/\underline Z_m$ :

$$\mathcal P = \frac{R_m\,U_0^2}{2\,|\underline Z_m|^2}$$

- En $\omega_r$, $|\underline Z_m| = R_m$ est minimal. Le courant de la branche motionnelle, image de la vitesse de vibration (voir II.C), et la puissance convertie sont maximaux : la lame vibre fortement et émet une onde sonore intense. C'est la **résonance**.
- En $\omega_a$, $|\underline Z_{AB}|$ est maximal : le transducteur n'appelle presque aucun courant à la source (circuit bouchon, le courant circulant surtout entre $C_0$ et la branche motionnelle). La puissance reçue, voisine de $R_mC_0^2\omega_a^2U_0^2/2$, n'est plus qu'une fraction $(R_mC_0\omega_a)^2$, très petite, de sa valeur à la résonance : l'émission est très faible. C'est l'**antirésonance**.

> [!METHODE]
> Pour relier un circuit équivalent à un effet physique, identifier la grandeur électrique qui représente la grandeur mécanique (ici, le courant motionnel représente la vitesse) et raisonner sur la puissance réellement convertie.

## II.C — Lien entre le modèle électromécanique et le circuit équivalent

### Q27

> [!INDICATION]
> Exprimer $\underline I$ en fonction de $\underline Q$, puis éliminer $\underline\xi$ entre (11) et (13) pour obtenir le rapport $\underline U/\underline Q$.

> [!INDICATION]
> Diviser numérateur et dénominateur par $\mathrm i\alpha\omega$ pour faire apparaître des facteurs de la forme $1 + \mathrm iQ(\omega/\omega_x - \omega_x/\omega)$.

#### Solution

Avec les orientations des figures 7 et 8 (convention récepteur, courant entrant par l'armature $+Q$), $I = \mathrm dQ/\mathrm dt$, soit $\underline I = \mathrm i\omega\underline Q$. L'équation (13) en notation complexe donne $\underline\xi$ en fonction de $\underline Q$ :

$$\underline\xi = -\frac{\gamma\,\underline Q}{k - m\omega^2 + \mathrm i\alpha\omega}$$

En reportant dans (11) :

$$\underline U = \underline Q\left[\frac1C - \frac{\gamma^2}{k - m\omega^2 + \mathrm i\alpha\omega}\right]$$

$$\begin{aligned}
\underline Z_S &= \frac{\underline U}{\underline I}\\
&= \frac{1}{\mathrm iC\omega}\left[1 - \frac{\gamma^2C}{k - m\omega^2 + \mathrm i\alpha\omega}\right]\\
&= \frac{1}{\mathrm iC\omega}\;\frac{k - \gamma^2C - m\omega^2 + \mathrm i\alpha\omega}{k - m\omega^2 + \mathrm i\alpha\omega}
\end{aligned}$$

On divise numérateur et dénominateur par $\mathrm i\alpha\omega$. Pour une raideur $\kappa$ quelconque, en posant $\omega_\kappa = \sqrt{\kappa/m}$ :

$$\frac{\kappa - m\omega^2 + \mathrm i\alpha\omega}{\mathrm i\alpha\omega} = 1 + \mathrm i\,\frac{m\,\omega_\kappa}{\alpha}\left(\frac{\omega}{\omega_\kappa} - \frac{\omega_\kappa}{\omega}\right)$$

On l'applique avec $\kappa = k - \gamma^2C$ au numérateur, ce qui fait apparaître $\omega_0$ de Q20, et avec $\kappa = k$ au dénominateur, en notant $\omega_1 = \sqrt{k/m}$ :

$$\underline Z_S = \frac{1}{\mathrm iC\omega}\;\frac{1 + \mathrm i\,\dfrac{m\omega_0}{\alpha}\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)}{1 + \mathrm i\,\dfrac{m\omega_1}{\alpha}\left(\dfrac{\omega}{\omega_1} - \dfrac{\omega_1}{\omega}\right)}$$

C'est exactement la forme (15) de $\underline Z_{AB}$, avec :

- $C_0$ remplacé par $C$ ;
- la résonance en $\omega_0 = \sqrt{(k-\gamma^2C)/m}$, de facteur de qualité $m\omega_0/\alpha$ ;
- l'antirésonance en $\omega_1 = \sqrt{k/m}$, de facteur de qualité $m\omega_1/\alpha$.

Interprétation : à l'antirésonance, le courant est quasi nul et la charge reste constante (circuit ouvert) ; la lame oscille alors avec la raideur $k$. À la résonance, l'impédance est quasi nulle et la tension aussi (court-circuit) ; la raideur effective est $k - \gamma^2C$, comme en Q20.

### Q28

> [!INDICATION]
> Identifier terme à terme et former des rapports qui éliminent des inconnues, comme $Q_r/\omega_r$ et $\omega_a^2/\omega_r^2$.

#### Solution

On identifie les expressions de Q24 et de Q27 :

- $C_0 = C$ ;
- $\omega_r^2 = 1/(L_mC_m)$ et $\omega_r^2 = (k - \gamma^2C)/m$ ;
- $Q_r/\omega_r = L_m/R_m$ et $Q_r/\omega_r = m/\alpha$ ;
- $\omega_a^2/\omega_r^2 = 1 + C_m/C_0$ et $\omega_a^2/\omega_r^2 = k/(k - \gamma^2C)$, donc $C_m/C = \gamma^2C/(k - \gamma^2C)$.

On en déduit :

$$\boxed{C_0 = C}$$

$$\boxed{C_m = \frac{\gamma^2C^2}{k - \gamma^2C}}$$

$$\boxed{L_m = \frac{m}{\gamma^2C^2}}$$

$$\boxed{R_m = \frac{\alpha}{\gamma^2C^2}}$$

Vérification directe : l'admittance du système est

$$\frac{1}{\underline Z_S} = \mathrm iC\omega + \frac{\mathrm i\omega\,\gamma^2C^2}{k - \gamma^2C - m\omega^2 + \mathrm i\alpha\omega}$$

celle de $C$ en parallèle avec une branche d'impédance

$$\underline Z_m = \frac{\alpha}{\gamma^2C^2} + \mathrm i\omega\,\frac{m}{\gamma^2C^2} + \frac{k - \gamma^2C}{\mathrm i\omega\,\gamma^2C^2}$$

c'est-à-dire $R_m$, $L_m$ et $C_m$ en série.

À un facteur $\gamma^2C^2$ près, l'inductance représente l'inertie $m$, la capacité motionnelle la souplesse $1/(k - \gamma^2C)$ et la résistance le frottement $\alpha$.

> [!METHODE]
> Analogie électromécanique : inertie et inductance, raideur et inverse d'une capacité, frottement fluide et résistance, vitesse et intensité. Elle permet de contrôler une identification sans refaire le calcul.

### Q29

> [!INDICATION]
> Quel dipôle du circuit équivalent dissipe de l'énergie ? De quel paramètre mécanique dépend-il ?

> [!INDICATION]
> Pour aller plus loin, comparer la puissance dissipée dans ce dipôle à celle de la force de frottement.

#### Solution

Le seul élément dissipatif du circuit équivalent est la résistance $R_m$, la bobine et les condensateurs étant idéaux. Elle est proportionnelle à $\alpha$, seul terme dissipatif du modèle électromécanique, et s'annule avec lui : c'est cohérent.

Le bilan de puissance le confirme. D'après (11) :

$$\begin{aligned}
\underline I &= \mathrm i\omega\,\underline Q\\
&= \mathrm iC\omega\,\underline U - \gamma C\,\mathrm i\omega\,\underline\xi
\end{aligned}$$

Le premier terme traverse $C_0 = C$ ; le second est le courant de la branche motionnelle, image de la vitesse $v = \mathrm d\xi/\mathrm dt$ de l'armature :

$$I_m = -\gamma C\,v$$

La puissance dissipée dans $R_m$ est alors :

$$\begin{aligned}
R_m\,I_m^2 &= \frac{\alpha}{\gamma^2C^2}\,\gamma^2C^2\,v^2\\
&= \alpha\,v^2
\end{aligned}$$

C'est exactement la puissance dissipée par la force de frottement $-\alpha v\,\vec e_x$.

## III — Analyseur spectral

Le cristal, parcouru par une onde acoustique, dévie et décale en fréquence une partie de la lumière laser. On cherche à remonter aux fréquences acoustiques, d'abord par la mesure de l'angle de déviation, puis par la mesure du décalage de fréquence.

**Rappels de cours.**

- Photon : énergie $\hbar\omega$ et quantité de mouvement $\hbar\vec k$ (relations de Planck-Einstein et de de Broglie).
- Lentilles minces : un rayon issu du foyer objet ressort parallèle à l'axe ; un faisceau parallèle incliné de $\alpha$ converge dans le plan focal image à la distance $f'\alpha$ de l'axe ; un rayon passant par le centre optique n'est pas dévié.
- Détecteur quadratique : il délivre la moyenne de l'éclairement sur son temps de réponse.
- Produit de cosinus : $\cos a\cos b = [\cos(a-b) + \cos(a+b)]/2$.

## III.A — Interaction entre un champ électromagnétique et les phonons

### Q30

> [!INDICATION]
> Rappeler la relation de dispersion des ondes électromagnétiques dans le vide.

#### Solution

Dans le vide, les ondes électromagnétiques se propagent sans dispersion à la célérité $c$ :

$$\boxed{k = \frac{\omega}{c}}$$

### Q31

> [!INDICATION]
> Écrire la conservation de l'énergie avec la relation de Planck-Einstein, sachant que le phonon est absorbé.

#### Solution

L'énergie se conserve lors de l'interaction, au cours de laquelle le phonon est absorbé :

$$\hbar\omega + \hbar\Omega = \hbar\omega'$$

$$\boxed{\omega' = \omega + \Omega}$$

### Q32

> [!INDICATION]
> Comparer les ordres de grandeur des fréquences de la lumière et du son.

> [!INDICATION]
> Différencier $\lambda = c/\nu$ pour obtenir le décalage en longueur d'onde associé au décalage de fréquence $F$, et le comparer à la résolution du spectromètre.

#### Solution

La longueur d'onde $\lambda = 600$ nm correspond à une lumière **orange**, entre le jaune (vers 580 nm) et le rouge (au-delà de 620 nm).

La fréquence de la lumière est $\nu = c/\lambda$, soit $5{,}0\times10^{14}$ Hz, contre $F = 2{,}0\times10^{8}$ Hz pour le son. Le rapport $F/\nu$ vaut $4\times10^{-7}$ : $\Omega \ll \omega$.

La lumière émergente a la fréquence $\nu + F$ et la longueur d'onde $\lambda' = c/(\nu + F)$ :

$$\begin{aligned}
\lambda - \lambda' &\approx \lambda\,\frac{F}{\nu}\\
&= \frac{\lambda^2 F}{c}\\
&\approx 2{,}4\times10^{-13}\ \mathrm m
\end{aligned}$$

Ce décalage, $2{,}4\times10^{-4}$ nm, est environ 4 000 fois plus petit que la résolution $\Delta\lambda_{\mathrm{spec}}$ de 1 nm. Le spectromètre ne distingue pas $\lambda'$ de $\lambda$ : il ne peut mesurer ni $F$ ni, par conséquent, $\Lambda = c_s/F$, qui vaut ici 50 µm.

**Approximations retenues pour la suite** : $\Omega \ll \omega$, donc $\omega' \approx \omega$, $\lambda' \approx \lambda$ et $k_f \approx k_i$.

> [!PIEGE]
> Chercher à mesurer $\Lambda$ directement avec le spectromètre : il mesure des longueurs d'onde lumineuses, et $\Lambda$ n'y apparaît qu'à travers le décalage de fréquence, beaucoup trop petit.

### Q33

> [!INDICATION]
> Écrire la conservation de la quantité de mouvement sous forme vectorielle, puis la projeter sur les vecteurs $\vec u_x$ et $\vec u_y$ de la figure 10.

#### Solution

La quantité de mouvement se conserve lors de l'absorption du phonon :

$$\hbar\vec k_i + \hbar\vec q = \hbar\vec k_f$$

D'après la figure 10, $\vec k_i = k_i\,\vec u_x$ et $\vec q = q\,\vec u_y$, l'onde acoustique se propageant selon $\vec u_y$ ; de plus, $\vec k_f = k_f(\cos\theta\,\vec u_x + \sin\theta\,\vec u_y)$. En projetant sur $\vec u_y$ puis sur $\vec u_x$ :

$$\boxed{q = k_f\sin\theta}$$

$$\boxed{k_i = k_f\cos\theta}$$

Remarque : ces deux relations imposent $k_f^2 = k_i^2 + q^2$, soit $k_f/k_i \approx 1 + \theta^2/2$, de l'ordre de $1 + 7\times10^{-5}$.

La conservation de l'énergie donne au contraire $k_f/k_i = 1 + \Omega/\omega$, de l'ordre de $1 + 4\times10^{-7}$.

En incidence rigoureusement normale, les trois conservations ne sont donc compatibles qu'au premier ordre en $\theta$ ; la compatibilité exacte demanderait une incidence légèrement oblique (incidence de Bragg), sans changer la déviation au premier ordre. À l'ordre de l'énoncé, on confond $k_f$ et $k_i$.

> [!METHODE]
> Une collision photon–phonon se traite comme un choc de particules : conservation de l'énergie (Q31) et de la quantité de mouvement (Q33), avec $E = \hbar\omega$ et $\vec p = \hbar\vec k$ pour chaque partenaire. Le triangle des vecteurs d'onde donne directement la géométrie.

### Q34

> [!INDICATION]
> Exprimer $q$ et $k_f$ en fonction de $F$, $c_s$ et $\lambda$, à l'aide des approximations de Q32.

#### Solution

$$\sin\theta = \frac{q}{k_f}$$

Pour l'onde acoustique, $q = 2\pi/\Lambda$ avec $\Lambda = c_s/F$ : c'est le domaine linéaire de Q12, puisque $\Lambda \gg a$. Pour la lumière, $k_f \approx 2\pi/\lambda$ d'après Q32. D'où :

$$\boxed{\sin\theta \approx \frac{\lambda F}{c_s}}$$

$$\begin{aligned}
\sin\theta &\approx \frac{6{,}00\times10^{-7}\times2{,}00\times10^{8}}{1{,}00\times10^{4}}\\
&\approx 1{,}2\times10^{-2}
\end{aligned}$$

### Q35

> [!INDICATION]
> Quel est l'ordre de grandeur de $\sin\theta$ ? Quelle formule d'optique relie un angle de déviation, une longueur d'onde et un pas spatial ?

#### Solution

Comme $\sin\theta$ est de l'ordre de $10^{-2}$, très petit devant 1, on confond $\theta$ et $\sin\theta$ :

$$\boxed{\theta \approx \frac{\lambda}{\Lambda}}$$

soit $\theta \approx 1{,}2\times10^{-2}$ rad, environ 0,7°.

C'est la relation de la **diffraction par une structure périodique** de pas $\Lambda$. L'onde acoustique module périodiquement l'indice du cristal et forme un réseau de phase de pas $\Lambda$ ; la formule des réseaux en incidence normale donne, à l'ordre 1, $\sin\theta = \lambda/\Lambda$. Le réseau défile à la vitesse $c_s$ : la lumière diffractée est en outre décalée en fréquence de $F$ par effet Doppler, ce que traduit $\omega' = \omega + \Omega$. On a modélisé la diffraction acousto-optique de la lumière (diffusion Brillouin).

> [!METHODE]
> Retenir l'ordre de grandeur universel de la diffraction : un objet de taille ou de pas $\Lambda$ dévie la lumière d'un angle de l'ordre de $\lambda/\Lambda$. Ici, la description corpusculaire et la description ondulatoire donnent la même déviation.

## III.B — Montage optique

Deux mesures complémentaires : l'angle de déviation (III.B.a), qui donne $\Lambda$, et le décalage de fréquence (III.B.b), qui donne $F$.

## III.B.a — Conjugaison des angles

### Q36

> [!INDICATION]
> Où se trouve le cristal par rapport à (L1) ? Que devient un rayon issu d'un foyer objet ?

> [!INDICATION]
> Que fait (L2) d'un rayon parallèle à l'axe ? Où l'objectif est-il placé ?

#### Solution

Le cristal est dans le plan focal objet de (L1) ; (L1) et (L2) forment un système afocal ($F'_1 = F_2$), et l'objectif est placé en $F'_2$. On trace pour chaque faisceau diffracté le rayon issu du point $F_1$ de l'axe, où le laser traverse le cristal :

| Tronçon | Rayon $\theta_1$ (trait plein) | Rayon $\theta_2$ (pointillés) |
|---|---|---|
| cristal → (L1) | part de $F_1$, incliné de $\theta_1$ | part de $F_1$, incliné de $\theta_2 > \theta_1$ |
| (L1) → (L2) | parallèle à l'axe, à la hauteur $f_1\theta_1$ | parallèle à l'axe, à la hauteur $f_1\theta_2$ |
| (L2) → objectif | descend vers $F'_2$, pente $f_1\theta_1/f_2$ | descend vers $F'_2$, pente $f_1\theta_2/f_2$ |
| objectif | passe par le centre optique sans déviation | idem |
| plan de détection | point $C_1$, sous l'axe | point $C_2$, sous l'axe, plus loin de $F'_{\mathrm{obj}}$ |

Justification : un rayon issu du foyer objet $F_1$ ressort de (L1) parallèle à l'axe ; un rayon parallèle à l'axe qui traverse (L2) passe par son foyer image $F'_2$, centre de l'objectif, qu'il traverse sans être dévié. Les deux rayons se croisent en $F'_2$ et frappent la caméra de l'autre côté de l'axe, à une distance de $F'_{\mathrm{obj}}$ d'autant plus grande que $\theta$ est grand.

> [!PIEGE]
> Faire converger les rayons au foyer de (L1) : ils viennent de son foyer objet $F_1$ et ressortent donc parallèles à l'axe. C'est entre (L1) et (L2) qu'ils sont parallèles, pas entre le cristal et (L1).

### Q37

> [!INDICATION]
> Chercher l'angle du faisceau à la sortie du système afocal, puis le point où un faisceau parallèle converge dans le plan focal image de l'objectif.

#### Solution

Après le système afocal, le faisceau parallèle incliné de $\theta_1$ devient un faisceau parallèle incliné de $f_1\theta_1/f_2$ de l'autre côté de l'axe (grandissement angulaire $-f_1/f_2$). L'objectif le focalise dans son plan focal image, au point où arrive le rayon de ce faisceau qui passe par son centre optique sans être dévié. Avec $\tan\alpha \approx \alpha$ :

$$\boxed{F'_{\mathrm{obj}}C_1 = \frac{f_1\,f_{\mathrm{obj}}}{f_2}\,\theta_1}$$

La position de $C_1$ ne dépend que de la direction $\theta_1$ du faisceau, et non du point du cristal d'où il sort : c'est la conjugaison des angles.

> [!METHODE]
> Un faisceau parallèle incliné de $\alpha$ converge dans le plan focal image d'une lentille de focale $f'$ à la distance $f'\alpha$ de l'axe ; on le trouve avec le rayon qui passe par le centre optique. Un système afocal multiplie les angles par $-f_1/f_2$.

### Q38

> [!INDICATION]
> Exprimer $C_1C_2$ en fonction de $\theta_2 - \theta_1$, puis $\theta_2 - \theta_1$ en fonction de $\Delta\Lambda$ au premier ordre.

> [!INDICATION]
> Deux taches sont résolues si elles tombent sur deux pixels différents. Pour la discussion, regarder quelle focale équivalente le montage réalise.

#### Solution

D'après Q35, $\theta_j = \lambda/\Lambda_j$. La distance entre les deux points d'impact est :

$$C_1C_2 = \frac{f_1f_{\mathrm{obj}}}{f_2}\left(\theta_2 - \theta_1\right)$$

$$\begin{aligned}
\theta_2 - \theta_1 &= \lambda\,\frac{\Lambda_1 - \Lambda_2}{\Lambda_1\Lambda_2}\\
&\approx \frac{\lambda\,\Delta\Lambda}{\Lambda_0^2}
\end{aligned}$$

car $\Lambda_1\Lambda_2 = \Lambda_0^2 - \Delta\Lambda^2/4$ est très voisin de $\Lambda_0^2$. Les deux taches sont distinguées si elles tombent sur des pixels différents, c'est-à-dire si $C_1C_2 \geq d_{\mathrm{pixel}}$. L'écart minimal résolu est donc :

$$\boxed{\Delta\Lambda_{\min} = \frac{f_2\,d_{\mathrm{pixel}}\,\Lambda_0^2}{f_1\,f_{\mathrm{obj}}\,\lambda}}$$

Application numérique : $\Lambda_0 = c_s/F$, soit 50 µm, et la focale équivalente du montage $f_1f_{\mathrm{obj}}/f_2$ vaut environ 21 mm.

$$\begin{aligned}
\Delta\Lambda_{\min} &= \frac{0{,}060\times5{,}0\times10^{-5}\times\left(5{,}0\times10^{-5}\right)^2}{0{,}50\times2{,}5\times10^{-3}\times6{,}0\times10^{-7}}\\
&\approx 1{,}0\times10^{-5}\ \mathrm m
\end{aligned}$$

$$\boxed{\Delta\Lambda_{\min} \approx 10\ \mu\mathrm m}$$

La résolution relative, $\Delta\Lambda_{\min}/\Lambda_0 \approx 0{,}2$, est médiocre : elle correspond à un écart de fréquence acoustique d'environ $0{,}2\,F$, soit 40 MHz, plus large que toute la bande [200 ; 230] MHz.

**Choix des focales.** La résolution s'améliore quand $f_1f_{\mathrm{obj}}/f_2$ augmente : grande focale $f_1$, petite focale $f_2$ (le système afocal multiplie les angles par $f_1/f_2$, environ 8) et grande focale d'objectif. Avec un objectif de microscope de 2,5 mm, la focale équivalente (21 mm) est plus petite que $f_1$ : la caméra placée directement dans le plan focal de (L1) donnerait $\Delta\Lambda_{\min} \approx 0{,}4\ \mu$m, soit environ 1,7 MHz. L'augmentation de la focale équivalente est limitée par la taille du capteur, qui doit recevoir toutes les directions utiles, et par la largeur des taches, que fixe la diffraction du faisceau laser.

> [!PIEGE]
> Croire que l'objectif de microscope « grossit » : placé ainsi, il réduit l'écart entre les taches, car la focale équivalente $f_1f_{\mathrm{obj}}/f_2$ est plus petite que $f_1$. Le résultat numérique, une résolution de 20 %, doit d'ailleurs alerter : ce montage ne sépare pas les modes de la bande [200 ; 230] MHz, d'où la seconde technique.

## III.B.b — Superposition d'ondes lumineuses

### Q39

> [!INDICATION]
> Quel faisceau traverse le cristal ? Utiliser Q31.

#### Solution

Le faisceau de référence $s_1$, réfléchi par le miroir, ne traverse pas le cristal : sa pulsation est celle du laser. Le faisceau $s_2$ est le faisceau diffracté par le cristal, dont les photons ont absorbé un phonon (Q31) :

$$\boxed{\omega_1 = \omega}$$

$$\boxed{\omega_2 = \omega + \Omega}$$

### Q40

> [!INDICATION]
> Quelle propriété de l'équation de d'Alembert permet d'ajouter des solutions ?

#### Solution

La grandeur scalaire $s$ obéit à l'équation de d'Alembert, qui est linéaire : toute somme de solutions est solution (principe de superposition). Au point M de la photodiode, où les deux faisceaux se superposent, l'onde résultante est la somme des deux ondes, d'où (16). Ce sont les amplitudes qui s'ajoutent, et non les intensités : les deux faisceaux, issus du même laser et de même polarisation, peuvent interférer.

### Q41

> [!INDICATION]
> Développer le carré et linéariser les produits de cosinus.

> [!INDICATION]
> Comparer chaque période au temps de réponse de la photodiode : quels termes sont moyennés, lesquels sont suivis ?

#### Solution

Les deux amplitudes valent $s_0$ et les phases sont nulles sur la photodiode :

$$\begin{aligned}
I_l(t) &= s_0^2\left[\cos(\omega_1 t) + \cos(\omega_2 t)\right]^2\\
&= s_0^2\left[1 + \frac{\cos(2\omega_1 t) + \cos(2\omega_2 t)}{2} + \cos\big((\omega_1+\omega_2)t\big) + \cos\big((\omega_2-\omega_1)t\big)\right]
\end{aligned}$$

Les termes en $2\omega_1$, $2\omega_2$ et $\omega_1 + \omega_2$ oscillent à des fréquences de l'ordre de $10^{15}$ Hz (périodes de l'ordre de la femtoseconde), très grandes devant l'inverse du temps de réponse de 10 ps : la photodiode n'en délivre que la moyenne, nulle. Le terme en $\omega_2 - \omega_1 = \Omega$ a une période de l'ordre de 5 ns, très grande devant 10 ps : la photodiode le suit. Le signal de sortie est donc :

$$\boxed{u(t) \propto 1 + \cos(\Omega t)}$$

C'est un battement à la pulsation $\Omega$ : la mesure de sa période $2\pi/\Omega$, ou de sa fréquence, donne $\Omega$. C'est le principe de la détection hétérodyne.

> [!METHODE]
> Un détecteur quadratique lent, éclairé par deux ondes de pulsations voisines, délivre un battement à la pulsation différence : la détection hétérodyne ramène une information optique, inaccessible au spectromètre de Q32, dans le domaine des radiofréquences.

## III.C — Traitement du signal obtenu

Le battement, entre 200 et 230 MHz, est trop rapide pour l'oscilloscope : on le ramène à basse fréquence par un second changement de fréquence, électronique cette fois.

### Q42

> [!INDICATION]
> Transformer le produit de deux cosinus en somme.

#### Solution

La composante alternative de $u(t)$ est le terme de battement :

$$\boxed{\omega_{\mathrm{alt}} = \Omega}$$

$$\begin{aligned}
U_m(t) &= K\,u_{\mathrm{alt},0}\,u_{\mathrm{ref},0}\cos(\Omega t)\cos(\omega_{\mathrm{ref}}t)\\
&= \frac{K\,u_{\mathrm{alt},0}\,u_{\mathrm{ref},0}}{2}\Big[\cos\big((\Omega - \omega_{\mathrm{ref}})t\big) + \cos\big((\Omega + \omega_{\mathrm{ref}})t\big)\Big]
\end{aligned}$$

Le premier terme oscille à la fréquence différence $|F - f_{\mathrm{ref}}|$, le second à la fréquence somme $F + f_{\mathrm{ref}}$.

### Q43

> [!INDICATION]
> Où tombent la fréquence différence et la fréquence somme pour les modes de la bande [200 ; 230] MHz ? Que se passerait-il avec une référence placée au milieu de la bande ?

#### Solution

La fréquence de référence, 200 MHz, est la borne inférieure de la bande [200 ; 230] MHz des modes acoustiques. Alors :

- la fréquence différence $F - f_{\mathrm{ref}}$ est comprise entre 0 et 30 MHz, dans la bande passante de l'oscilloscope (100 MHz) ;
- la fréquence somme, comprise entre 400 et 430 MHz, est très éloignée et sera éliminée par le filtre passe-bas ;
- comme $F \geq f_{\mathrm{ref}}$ pour tous les modes, une fréquence observée $f_b$ correspond à un seul mode, de fréquence $f_{\mathrm{ref}} + f_b$. Une référence placée au milieu de la bande confondrait deux modes symétriques par rapport à elle (fréquence image).

> [!METHODE]
> Changement de fréquence : multiplier par une référence puis filtrer ramène une bande de fréquences autour de zéro. On place la référence au bord de la bande utile pour éviter les fréquences images.

### Q44

> [!INDICATION]
> Filtre RC du premier ordre : où placer $R$ et $C$ pour que la sortie soit atténuée à haute fréquence ?

> [!INDICATION]
> Placer la fréquence de coupure entre la plus haute fréquence utile et la plus basse fréquence à éliminer, puis choisir des valeurs de composants courantes.

#### Solution

On utilise un filtre RC : résistance $R$ en série, condensateur $C$ aux bornes de la sortie, celle-ci étant reliée à l'entrée de l'oscilloscope, de grande impédance.

```text
           R
  o------[===]------+------o
                    |
  Um(t)           -----  C        uf(t)
                  -----
                    |
  o-----------------+------o
```

$$\underline H(\omega) = \frac{1}{1 + \mathrm iRC\omega}$$

$$f_c = \frac{1}{2\pi RC}$$

Il faut transmettre les fréquences différence, jusqu'à 30 MHz, et atténuer les fréquences somme, d'au moins 400 MHz : $f_c > 30$ MHz et $f_c \ll 400$ MHz.

On vise $f_c \approx 50$ MHz, soit $RC \approx 3{,}2$ ns. Valeurs réalistes : $R = 100\ \Omega$ et $C = 33$ pF, qui donnent $f_c \approx 48$ MHz.

Le gain vaut alors environ 0,85 à 30 MHz et 0,12 à 400 MHz, et l'oscilloscope, de bande passante 100 MHz, atténue encore la composante somme. La capacité d'entrée de l'oscilloscope, de l'ordre de 10 pF, s'ajoute à $C$ et abaisse un peu $f_c$, qui reste au-dessus de 30 MHz.

> [!PIEGE]
> Inverser $R$ et $C$ (on obtient un passe-haut), ou proposer des valeurs irréalistes : un condensateur de quelques pF serait comparable aux capacités parasites, une résistance de plusieurs mégohms comparable à l'impédance d'entrée de l'oscilloscope.

### Q45

> [!INDICATION]
> Quel outil numérique donne le spectre d'un signal échantillonné ? À quelles conditions est-il fiable ?

#### Solution

On calcule le spectre par **transformée de Fourier discrète**, en pratique par l'algorithme de transformée de Fourier rapide (FFT), appliqué au signal échantillonné par l'oscilloscope numérique (fonction FFT de l'oscilloscope, ou traitement sur ordinateur). Deux conditions :

- la fréquence d'échantillonnage doit dépasser le double de la plus haute fréquence présente (critère de Nyquist-Shannon), soit plus de 60 MHz ici, les fréquences somme étant filtrées ;
- la durée d'acquisition $T$ doit être assez longue pour séparer des raies voisines, la résolution spectrale étant de l'ordre de $1/T$ : 0,1 MHz pour les 10 µs de la figure 14.

### Q46

> [!INDICATION]
> Les raies sont les fréquences différence de Q42 ; en déduire les fréquences des modes, en se servant de Q43 pour lever l'ambiguïté du signe.

#### Solution

Le spectre de la figure 15 présente trois raies, de hauteurs voisines, aux fréquences $f_b \approx 1$ MHz, 3 MHz et 11 MHz (lecture à 0,1 MHz près environ). Ce sont les fréquences différence $F - f_{\mathrm{ref}}$, avec $f_{\mathrm{ref}} = 200$ MHz (Q43). Les modes acoustiques ont donc pour fréquences :

$$\boxed{F_1 \approx 201\ \mathrm{MHz}}$$

$$\boxed{F_2 \approx 203\ \mathrm{MHz}}$$

$$\boxed{F_3 \approx 211\ \mathrm{MHz}}$$

Les valeurs $f_{\mathrm{ref}} - f_b$, inférieures à 200 MHz, sont exclues, puisque les modes sont dans la bande [200 ; 230] MHz.

> [!PIEGE]
> Donner 1, 3 et 11 MHz comme fréquences des modes : ce sont les fréquences après changement de fréquence, auxquelles il faut ajouter la référence.

### Q47

> [!INDICATION]
> Que permet de contrôler l'onde acoustique dans le faisceau diffracté : son intensité, sa direction, sa fréquence ?

#### Solution

Autres utilisations de la modulation acousto-optique (une seule est demandée) :

- **modulation ou commutation rapide d'un faisceau laser** : en modulant ou en coupant l'onde acoustique, on module ou on éteint le faisceau diffracté (découpage d'impulsions, déclenchement d'un laser) ;
- **déflexion et balayage d'un faisceau** : l'angle $\theta \approx \lambda F/c_s$ se règle par la fréquence acoustique (imprimantes laser, pinces optiques, microscopie à balayage) ;
- **décalage de fréquence** d'un faisceau laser d'exactement $F$ (interférométrie hétérodyne, vélocimétrie laser par effet Doppler, refroidissement d'atomes).

## Bilan

**Résultats essentiels.**

| Partie | Résultats |
|---|---|
| I.A | passe-bande résonant : $f_p \approx 39{,}8$ kHz, $\Delta f \approx 1{,}5$ kHz, $Q \approx 26$ ; ultrasons |
| I.B | $c_a = 1/\sqrt{\rho_0\chi_S}$, environ 345 m/s ; mesure : environ 340 m/s |
| I.C | $\omega = 2\sqrt{K/m}\,\lvert\sin(qa/2)\rvert$ ; $q_0 = 2\pi/(Na)$ ; zone $[-\pi/a\,;\,\pi/a[$ ; $c_s = a\sqrt{K/m}$ |
| II.A | $C = \varepsilon_0\varepsilon_rS/L$ ; $p_{\mathrm{hex}} = 3e\,d_\pm$ ; $U = Q/C + \gamma\xi$ ; $\omega_0 = \sqrt{(k-\gamma^2C)/m}$ |
| II.B | minimum d'impédance en $\omega_r = 1/\sqrt{L_mC_m}$, maximum en $\omega_a = \omega_r\sqrt{1 + C_m/C_0}$ |
| II.C | $C_0 = C$ ; $L_m = m/(\gamma^2C^2)$ ; $R_m = \alpha/(\gamma^2C^2)$ ; $C_m = \gamma^2C^2/(k-\gamma^2C)$ |
| III.A | $\omega' = \omega + \Omega$ ; $q = k_f\sin\theta$ ; $\theta \approx \lambda/\Lambda$, soit $1{,}2\times10^{-2}$ rad |
| III.B | $F'_{\mathrm{obj}}C_1 = f_1f_{\mathrm{obj}}\theta_1/f_2$ ; $\Delta\Lambda_{\min} \approx 10$ µm ; $u \propto 1 + \cos(\Omega t)$ |
| III.C | changement de fréquence, filtre RC de coupure voisine de 50 MHz, modes à 201, 203 et 211 MHz |

**Méthodes à retenir.**

- Linéariser des équations autour d'un équilibre (Q3), puis éliminer des inconnues pour obtenir une équation de propagation (Q4, Q7).
- Obtenir une relation de dispersion en reportant une onde plane complexe (Q8), puis délimiter par un critère chiffré le domaine où elle est linéaire (Q12).
- Exploiter invariances, symétries et théorème de Gauss pour un système plan (Q16) ; le théorème de Gauss seul ne fixe jamais la constante, il faut un argument de neutralité ou de superposition.
- Mettre une fonction de transfert ou une impédance sous forme canonique et identifier terme à terme (Q20, Q24, Q27, Q28) ; contrôler par l'analogie électromécanique et par un bilan de puissance (Q29).
- Comparer un modèle à une courbe expérimentale en chiffrant les écarts et les incertitudes (Q1, Q5, Q23).
- Ramener une information haute fréquence à basse fréquence : détecteur quadratique (Q41), multiplieur suivi d'un passe-bas (Q42 à Q44), puis analyse spectrale (Q45, Q46).

**Prérequis à revoir.** Lecture d'une courbe de résonance ; développements limités usuels ; théorème de Gauss et condensateur plan ; oscillateur forcé et facteur de qualité ; impédances complexes ; relations de Planck-Einstein et de de Broglie ; constructions de rayons pour les lentilles minces ; transformée de Fourier discrète et critère de Nyquist-Shannon.

**Questions classiques transposables.**

- Chaîne d'atomes (Q6 à Q12) : même démarche pour la chaîne diatomique, la ligne électrique LC discrète ou la corde plombée.
- Résonance et antirésonance d'un résonateur piézoélectrique (Q24 à Q28) : mêmes calculs pour l'oscillateur à quartz des montres.
- Détection hétérodyne et changement de fréquence (Q41 à Q43) : vélocimétrie laser Doppler, récepteur radio superhétérodyne, interférométrie hétérodyne.
- Conjugaison des angles (Q36 à Q38) : spectroscope à réseau, autocollimation, analyse d'un faisceau dans le plan de Fourier d'une lentille.
