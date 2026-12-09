# Mines-Ponts MP — Physique 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique I du concours commun Mines-Ponts, filière MP, session 2016 (durée 3 h, calculatrice autorisée, énoncé de 7 pages). Le sujet modélise, par raffinements successifs, la passerelle du **Millennium Bridge** de Londres, qui s'est mise à osciller latéralement (amplitude ≈ 75 mm, fréquence ≈ 1 Hz) le jour de son inauguration en 2000, obligeant sa fermeture deux jours plus tard. Les trois parties correspondent à trois niveaux de modélisation :

- **Partie I — Oscillateur simple (Q1–Q9)** : oscillateur masse-ressort-amortisseur soumis au forçage périodique de la marche d'un piéton. Notions mobilisées : équation canonique de l'oscillateur amorti ($\omega_0$, $\xi$), régimes libre (harmonique, pseudo-périodique) et forcé, fonction de transfert complexe, résonance d'amplitude, diagramme de Bode, échantillonnage et analyse spectrale (résolution $\Delta f$, fréquence de Nyquist), amortissement négatif par le vent. C'est la partie « cœur » du sujet : la résonance à ≈ 1 Hz avec faible amortissement explique le désordre.
- **Partie II — Système élastique continu (Q10–Q13)** : on passe du discret au continu. Notions : loi de Hooke, module d'Young et son unité (Pa), équation des ondes longitudinales dans une barre ($c=\sqrt{E/\rho}$), modèle de la corde vibrante (tension uniforme aux petits angles, $c_\ell=\sqrt{T_0/\mu}$).
- **Partie III — Modèle de la poutre élancée (Q14–Q19)** : équation d'Euler-Bernoulli $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$, ondes stationnaires, modes propres d'une poutre en appui simple ($\omega_n\propto n^2$), puis application numérique aux trois travées réelles du pont (70, 144, 108 m) en modes verticaux et latéraux, pour conclure au risque de résonance avec les piétons.

**Difficulté et gestion du temps** : 3 h pour 19 questions, soit environ 9 minutes par question. Les questions de cours directes (Q1–Q4, Q10–Q13, Q15–Q17) rapportent vite : les mener proprement. Q5 et Q8 demandent une lecture de figure (méthode + ordre de grandeur). Q19 est le bilan chiffré de tout le sujet : ne pas la laisser passer. **Questions abordables à ne pas manquer** : Q1–Q4, Q10–Q13, Q15–Q17, Q19 (calcul guidé).

**Limite de la source** : l'énoncé a été extrait en texte sans OCR ; les figures 2, 3, 4 et 6 sont des images partiellement illisibles. Pour les questions qui s'y appuient (Q5, Q8, Q18), la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Oscillateur simple

Cette partie enchaîne la mise en équation de l'oscillateur (Q1–Q2), son forçage par la marche d'un piéton (Q3–Q6), puis l'analyse expérimentale du signal de marche (Q7–Q9). **Rappels de cours** : équation canonique $\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0$ ; équation caractéristique $r^2+2\xi\omega_0 r+\omega_0^2=0$, de discriminant $\Delta=4\omega_0^2(\xi^2-1)$ ; en régime sinusoïdal forcé, on remplace $\mathrm{d}/\mathrm{d}t$ par $i\omega$ en représentation complexe ; le gain en dB vaut $20\log_{10}|H|$.

### Q1
> [!INDICATION]
> Faire le bilan des actions mécaniques sur la masse (poids, ressort, amortisseur) et appliquer la relation fondamentale de la dynamique projetée sur $\vec{u_x}$ ; on rappelle que la longueur du ressort vaut $\ell=x$.

> [!INDICATION]
> Pour éliminer les termes constants (poids, longueur à vide), poser $X=x-\tilde{x}$ où $\tilde{x}$ est la position d'équilibre, définie par un second membre nul à vitesse nulle.

#### Solution

Bilan des actions sur $m$ : poids $-mg\,\vec{u_x}$, rappel du ressort $-k(\ell-\ell_0)\vec{u_x}$ avec $\ell=x$, frottement $-\alpha\dot{x}\vec{u_x}$. La RFD donne :

$$m\ddot{x}=-k(x-\ell_0)-\alpha\dot{x}-mg$$

Position d'équilibre : $\tilde{x}=\ell_0-\frac{mg}{k}$ (soit $\ell_0-g/\omega_0^2$ avec $\omega_0^2=k/m$). Avec $X=x-\tilde{x}$ :

$$\boxed{\ddot{X}+2\xi\omega_0\dot{X}+\omega_0^2 X=0}$$

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

$$\boxed{\xi=\frac{\alpha}{2m\omega_0}}$$

$\omega_0$ est la pulsation propre (rad/s), $\xi$ le coefficient d'amortissement réduit (sans dimension) ; $2\xi\omega_0=\alpha/m$, soit $\xi=\alpha/(2\sqrt{km})$.

> [!METHODE]
> Pour un oscillateur avec termes constants (poids, précontrainte) : toujours se ramener à l'écart à la position d'équilibre, qui vérifie l'équation homogène.

### Q2
> [!INDICATION]
> Résoudre l'équation caractéristique de l'équation canonique ; le signe du discriminant $\omega_0^2(\xi^2-1)$ distingue les régimes. Traiter $\xi=0$ puis $0<\xi<1$ avec les conditions initiales $X(0)=X_0$, $\dot X(0)=V_0$.

> [!INDICATION]
> En régime pseudo-périodique, poser $\omega_p=\omega_0\sqrt{1-\xi^2}$ ; les constantes se déterminent sur la forme $X(t)=e^{-\xi\omega_0 t}[A\cos\omega_p t+B\sin\omega_p t]$.

> [!INDICATION]
> Pour le vent : la force $\beta\dot{x}\vec{u_x}$ s'ajoute au second membre. Quel est alors le signe de l'amortissement effectif ? Que se passe-t-il si $\beta$ dépasse $\alpha$ ?

#### Solution

**Cas $\xi=0$** :

$$\boxed{X(t)=X_0\cos\omega_0 t+\frac{V_0}{\omega_0}\sin\omega_0 t}$$

régime harmonique, période $T_0=2\pi/\omega_0$, amplitude constante $\sqrt{X_0^2+V_0^2/\omega_0^2}$.

**Cas $0<\xi<1$** : pseudo-pulsation $\omega_p=\omega_0\sqrt{1-\xi^2}$, et

$$\boxed{X(t)=e^{-\xi\omega_0 t}\left[X_0\cos\omega_p t+\frac{V_0+\xi\omega_0 X_0}{\omega_p}\sin\omega_p t\right]}$$

régime pseudo-périodique : pseudo-période $T_p=2\pi/\omega_p>T_0$, enveloppes $\pm e^{-\xi\omega_0 t}$, décrément logarithmique $\delta=\xi\omega_0 T_p$, soit $\delta=\frac{2\pi\xi}{\sqrt{1-\xi^2}}$.

**Vent** :

$$\ddot{X}+\left(2\xi\omega_0-\frac{\beta}{m}\right)\dot{X}+\omega_0^2 X=0$$

Si $\beta>\alpha=2\xi\omega_0 m$, l'amortissement effectif est négatif : oscillations auto-entretenues d'amplitude croissante (instabilité aéroélastique) jusqu'aux non-linéarités. **Conséquence : des oscillations de grande amplitude entretenues par le vent.**

> [!PIEGE]
> Ne pas confondre période propre $T_0=2\pi/\omega_0$ et pseudo-période $T_p=2\pi/\omega_p$ ; ne pas oublier que la condition initiale sur la vitesse décale la phase (terme en $V_0+\xi\omega_0 X_0$).

### Q3
> [!INDICATION]
> La composante statique $F_0$ du poids du piéton ne fait que déplacer l'équilibre : poser $Y=X+F_0/(m\omega_0^2)$ pour ne garder que la partie oscillante.

> [!INDICATION]
> Passer en représentation complexe ($\underline{Y}=Y_m e^{i\omega t}$, excitation $\underline{E}=\underline{F_1}/m$) : remplacer $\mathrm{d}/\mathrm{d}t$ par $i\omega$ et identifier $\underline{Y}/\underline{E}$.

#### Solution

Avec $\vec{F}(t)=-(F_0+F_1\cos\omega t)\vec{u_x}$ :

$$m\ddot{x}=-k(x-\ell_0)-\alpha\dot{x}-mg-F_0-F_1\cos\omega t$$

Avec $Y=X+\frac{F_0}{m\omega_0^2}$ :

$$\boxed{\ddot{Y}+2\xi\omega_0\dot{Y}+\omega_0^2 Y=-\frac{F_1}{m}\cos\omega t}$$

En complexe, $(\omega_0^2-\omega^2+2i\xi\omega_0\omega)\underline{Y}=\underline{E}$, d'où

$$\boxed{H(\omega)=\frac{\underline{Y}}{\underline{E}}=\frac{1}{\omega_0^2-\omega^2+2i\xi\omega_0\omega}}$$

et, avec $\Omega=\omega/\omega_0$ :

$$\boxed{H=\frac{1/\omega_0^2}{1-\Omega^2+2i\xi\Omega}}$$

> [!METHODE]
> En sinusoïdal forcé, la fonction de transfert s'obtient mécaniquement en remplaçant $p$ par $i\omega$ dans l'équation écrite avec l'opérateur $p=\mathrm{d}/\mathrm{d}t$.

### Q4
> [!INDICATION]
> Étudier les variations de $|H|^2$ en fonction de $\Omega=\omega/\omega_0$ : le maximum de $|H|$ correspond au minimum du dénominateur $(1-\Omega^2)^2+4\xi^2\Omega^2$.

> [!INDICATION]
> La dérivée du dénominateur ne s'annule en $\Omega_r>0$ que sous une condition sur $\xi$ ; pour le gain à la résonance, faire un développement limité en $\xi^2\ll1$.

#### Solution

Le minimum du dénominateur existe si et seulement si :

$$\boxed{\xi<\frac{1}{\sqrt{2}}}$$

La résonance d'amplitude a lieu pour

$$\boxed{\omega_r=\omega_0\sqrt{1-2\xi^2}}$$

avec le gain

$$|H|(\omega_r)=\frac{1/\omega_0^2}{2\xi\sqrt{1-\xi^2}}$$

soit, quand $\xi^2\ll1$ :

$$\boxed{|H|(\omega_r)\approx\frac{1}{2\xi\omega_0^2}}$$

> [!PIEGE]
> La résonance d'amplitude (max de $|H|$) n'existe que pour $\xi<1/\sqrt2$ ; la résonance de vitesse (max de $\omega|H|$) a toujours lieu en $\omega_0$. Ne pas les confondre.

### Q5
> [!INDICATION]
> Sur le diagramme de Bode en gain de la figure 3 (courbe 1, sans amortisseur) : l'abscisse du pic de résonance est la pulsation propre $\omega_0$.

> [!INDICATION]
> La hauteur du pic au-dessus du plateau basse fréquence (où $|H|\approx1/\omega_0^2$) vaut $20\log_{10}\frac{1}{2\xi}$ : en déduire $\xi$. Cohérence : l'introduction annonce des oscillations « de l'ordre du hertz ».

#### Solution

Lecture graphique : pic vers $\omega\approx6$ rad/s, hauteur $\approx20$ dB au-dessus du plateau, donc $20\log_{10}\frac{1}{2\xi}\approx20$, soit $\frac{1}{2\xi}\approx10$ :

$$\boxed{\omega_0\approx6\ \text{rad}\cdot\text{s}^{-1}}$$

$$\boxed{\xi\approx5\times10^{-2}}$$

($f_0\approx1$ Hz, cohérent avec le texte.)

> [!PIEGE]
> Valeurs de lecture graphique : donner des ordres de grandeur, pas une précision illusoire.

### Q6
> [!INDICATION]
> Relier la question au résultat de Q4 : que vaut le gain à la résonance quand $\xi$ est faible ? Quelles conséquences pour l'amplitude, la sécurité, le confort ?

#### Solution

À la résonance, l'amplitude vaut $\approx\frac{1}{2\xi}$ fois la réponse quasi statique : avec $\xi$ faible, elle devient très grande. D'où inconfort, panique, fatigue et risque de ruine. Connaître les fréquences de résonance permet de décaler les fréquences propres (masse, raideur, géométrie), d'ajouter de l'amortissement, ou d'interdire les excitations dangereuses.

### Q7
> [!INDICATION]
> La marche d'un piéton exerce une force variable sur le sol (ou une accélération du tablier) : chercher les transducteurs qui convertissent une force, une pression ou une accélération en signal électrique.

#### Solution

**Plateforme de force à jauges de déformation** (pont de Wheatstone), **capteur piézoélectrique**, **capteur de pression** capacitif sous le revêtement, ou **accéléromètre** sur le tablier. Tout capteur délivrant un signal électrique image de la sollicitation convient.

### Q8
> [!INDICATION]
> Pour $N=300$ points équirépartis sur une durée $T=t_{max}-t_{min}$ : écrire $\Delta t$, $f_e$, la résolution $\Delta f=1/T$ et la fréquence de Nyquist $f_N=f_e/2$ ; faire le tableau des quatre spectres.

> [!INDICATION]
> Un signal non strictement périodique fuit spectralement : comparer résolution et bande passante de chaque spectre pour dire lesquels sont exploitables et lequel est le plus pertinent.

> [!INDICATION]
> Les fréquences caractéristiques se lisent aussi sur les périodes de la charge combinée et de la charge par pied de la figure 2.

#### Solution

Avec $\Delta t=T/(N-1)$, $f_e=(N-1)/T$, $\Delta f=1/T$, $f_N=f_e/2$ :

| Spectre | $T$ (s) | $\Delta f$ (Hz) | $f_e$ (Hz) | $f_N$ (Hz) | Exploitable ? |
|---|---|---|---|---|---|
| 1 | 179 | $5{,}6\times10^{-3}$ | 1,67 | 0,84 | non : bande insuffisante |
| 2 | 26 | $3{,}8\times10^{-2}$ | 11,5 | 5,8 | oui, le plus pertinent |
| 3 | 89 | $1{,}1\times10^{-2}$ | 3,36 | 1,7 | limite : bande à peine suffisante |
| 4 | 9 | 0,111 | 33,2 | 16,6 | oui, mais résolution grossière |

Le spectre 1 tronque le spectre utile (au-delà de 0,84 Hz) et mélange des régimes non stationnaires ; le spectre 4 a une bande large mais des pics élargis ($\Delta f=0{,}11$ Hz). Le **spectre 2** (27 s) est le meilleur compromis ($\Delta f\approx0{,}04$ Hz, $f_N\approx5{,}8$ Hz). Fréquences caractéristiques :

$$\boxed{f_{\text{cycle}}\approx1\ \text{Hz}}$$

$$\boxed{f_{\text{pas}}\approx2\ \text{Hz}}$$

**Qualitativement prévisible : oui**, par les périodes de la figure 2 (charge combinée ≈ 1 s ; charge par pied ≈ 0,5 s).

> [!METHODE]
> Échantillonnage : résolution $\Delta f=1/T$ (durée totale), fréquence de Nyquist $f_N=f_e/2$ avec $f_e=1/\Delta t$ ; il faut $f_N$ assez grande pour couvrir le spectre du signal et $T$ assez grande pour résoudre les pics, d'où le compromis.

### Q9
> [!INDICATION]
> Mobiliser Q5 (fréquence propre ≈ 1 Hz, amortissement faible) et Q8 (fréquence du forçage latéral ≈ 1 Hz) : y a-t-il coïncidence ? Quel gain à la résonance (Q4) ?

> [!INDICATION]
> Interpréter la courbe 2 de la figure 3 (avec amortisseur harmonique) : que devient le pic de résonance quand l'amortissement augmente ?

#### Solution

La fréquence propre du pont avant travaux ($f_0\approx1$ Hz, Q5) coïncide avec la fréquence latérale du forçage piéton ($\approx1$ Hz, Q8). Avec $\xi\approx5\,\%$, le gain à la résonance vaut $\frac{1}{2\xi}\approx10$ (≈ 20 dB, courbe 1 de la figure 3) : la réponse est fortement amplifiée, d'où les oscillations latérales de 75 mm à ≈ 1 Hz. Les amortisseurs harmoniques (visqueux) augmentent l'amortissement effectif : la courbe 2 ne présente plus de pic, la réponse à $\omega_0$ est ramenée au niveau quasi statique. **Les amortisseurs harmoniques ont supprimé la résonance : le problème est résolu.**

#### Compléments de cours — Partie I (oscillateur amorti, forçage, signaux)

**Équation canonique.** $\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0$. Selon $\xi$ : harmonique ($\xi=0$), pseudo-périodique ($0<\xi<1$, pseudo-pulsation $\omega_p=\omega_0\sqrt{1-\xi^2}$, enveloppes $e^{-\xi\omega_0 t}$), critique ($\xi=1$), apériodique ($\xi>1$). Un terme de « frottement négatif » ($\beta>\alpha$) rend le système instable (amplitude croissante).

**Forçage sinusoïdal.** En complexe, $\underline{Y}=H(\omega)\underline{E}$ avec $H(\omega)=\frac{1}{\omega_0^2-\omega^2+2i\xi\omega_0\omega}$. Résonance d'amplitude si $\xi<1/\sqrt2$, en $\omega_r=\omega_0\sqrt{1-2\xi^2}$, gain $\approx\frac{1}{2\xi\omega_0^2}$ ; sur le diagramme de Bode, le pic dépasse le plateau basse fréquence de $20\log_{10}\frac{1}{2\xi}$ dB.

**Échantillonnage.** $N$ points, durée $T$ : $\Delta f=1/T$, $f_e=(N-1)/T$, $f_N=f_e/2$ (au-delà, repliement). La marche d'un piéton a un spectre riche en harmoniques : fondamental du cycle ≈ 1 Hz, harmonique des appuis ≈ 2 Hz.

## Partie II — Système élastique continu

Cette partie passe du système discret au milieu continu : d'abord la barre en traction-compression (Q10–Q11), puis le modèle de la corde pour le mouvement transverse (Q12–Q13). **Rappels de cours** : loi de Hooke $F=ES\,\Delta L/L$ (E en Pa = N/m²) ; équation de d'Alembert $\partial_t^2 u=c^2\partial_x^2 u$ ; aux petits angles, $\sin\alpha\approx\tan\alpha=\partial y/\partial x$ et $d\ell\approx dx$.

### Q10
> [!INDICATION]
> Repartir de la loi de Hooke $F=ES\,\Delta L/L$ et faire une analyse dimensionnelle de $E=FL/(S\,\Delta L)$.

#### Solution

$$[E]=\frac{\mathrm{N}\cdot\mathrm{m}}{\mathrm{m}^2\cdot\mathrm{m}}$$

soit $\mathrm{N}\cdot\mathrm{m}^{-2}$ :

$$\boxed{[E]=\mathrm{Pa}}$$

($\mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-2}$ en unités de base.) C'est une pression : contrainte divisée par une déformation relative sans dimension.

### Q11
> [!INDICATION]
> Exprimer la longueur déformée de la tranche $[x,x+dx]$ à l'ordre 1 en $\partial X/\partial x$ pour obtenir la variation relative de longueur.

> [!INDICATION]
> La force de traction exercée par la partie droite sur la partie gauche s'obtient par Hooke ; appliquer ensuite la PFD à la tranche de masse $\rho S\,dx$ et faire un développement de Taylor en $x+dx$.

#### Solution

Longueur déformée $d\ell=dx+\frac{\partial X}{\partial x}dx$, donc :

$$\frac{d\ell-dx}{dx}=\frac{\partial X}{\partial x}$$

Force de traction (partie droite sur partie gauche) :

$$
\vec{F}(x,t)=ES\frac{\partial X}{\partial x}\vec{u_x}$$

PFD sur la tranche :

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=F(x+dx,t)-F(x,t)$$

soit, par développement de Taylor à l'ordre 1 en $x+dx$ :

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=\frac{\partial F}{\partial x}\,dx$$

d'où

$$\boxed{\frac{\partial^2 X}{\partial t^2}=\frac{E}{\rho}\frac{\partial^2 X}{\partial x^2}}$$

équation de d'Alembert, célérité $c=\sqrt{E/\rho}$.

> [!METHODE]
> Milieu continu = limite d'une chaîne de masses-ressorts : la PFD sur une tranche avec un développement de Taylor à l'ordre 1 redonne toujours une équation d'onde.

### Q12
> [!INDICATION]
> Appliquer la PFD au tronçon de corde en projection horizontale : les déplacements étant verticaux, l'accélération horizontale est nulle. Que devient $T\cos\alpha$ ?

> [!INDICATION]
> Conclure avec l'hypothèse des petits angles ($\cos\alpha\approx1$).

#### Solution

Projection horizontale de la PFD sur le tronçon de masse $\mu\,d\ell$ :

$$T(x+dx)\cos\alpha(x+dx)-T(x)\cos\alpha(x)=0$$

$T\cos\alpha$ est indépendant de $x$ ; aux petits angles $\cos\alpha\approx1$, donc :

$$\boxed{T(x,t)=T_0\quad\text{indépendant de }x}$$

### Q13
> [!INDICATION]
> Projection verticale de la PFD sur le même tronçon, avec $T=T_0$ : linéariser $\sin\alpha\approx\tan\alpha=\partial y/\partial x$ et $d\ell\approx dx$.

#### Solution

$$\mu\,d\ell\,\frac{\partial^2 y}{\partial t^2}=T_0\left[\sin\alpha(x+dx)-\sin\alpha(x)\right]$$

d'où

$$\boxed{\frac{\partial^2 y}{\partial t^2}=c_\ell^2\frac{\partial^2 y}{\partial x^2}}$$

avec

$$\boxed{c_\ell=\sqrt{\frac{T_0}{\mu}}}$$

#### Compléments de cours — Partie II (ondes élastiques)

**Barre en traction-compression.** $\partial_t^2 X=\frac{E}{\rho}\partial_x^2 X$ : ondes longitudinales de célérité $c=\sqrt{E/\rho}$. La déformation locale est $\varepsilon=\partial X/\partial x$ et la contrainte $\sigma=E\varepsilon$ (loi de Hooke locale), la force de traction $F=S\sigma$.

**Corde vibrante.** Aux petits angles, la tension est uniforme ($T=T_0$) et $\partial_t^2 y=\frac{T_0}{\mu}\partial_x^2 y$ : ondes transversales de célérité $c_\ell=\sqrt{T_0/\mu}$. La poutre de la partie III généralise ce modèle en ajoutant la raideur de flexion.

## Partie III — Modèle de la poutre élancée

Cette partie écrit l'équation d'Euler-Bernoulli (donnée), la résout par séparation des variables (Q14–Q16), applique les conditions d'appui simple (Q17), identifie des modes sur une figure (Q18) et conclut par le calcul numérique des fréquences propres du Millennium Bridge (Q19). **Rappels de cours** : équation $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$ ; séparation des variables : chaque membre divisé par $fg$ est constant, notée $-\omega^2$ ; équation caractéristique de $f''''=\beta^4 f$ : racines $\pm\beta$, $\pm i\beta$ ; appui simple : $y=0$ et $y''=0$ aux extrémités (moment nul).

### Q14
> [!INDICATION]
> Une solution de la forme $y(x,t)=f(x)g(t)$ a une amplitude qui ne dépend pas du temps en chaque point : de quel type d'onde s'agit-il ?

> [!INDICATION]
> Dans quelles hypothèses ce modèle de poutre s'applique-t-il (géométrie élancée, petits déplacements, matériau élastique linéaire) ?

#### Solution

Ce sont des **ondes stationnaires** (modes propres). Hypothèses : poutre élancée ($h\ll L$), petits déplacements ($y\ll h,b$), matériau homogène élastique linéaire (Euler-Bernoulli), sans amortissement ni pesanteur. L'équation est dispersive ($\omega\propto k^2$) : les solutions à variables séparées sont des ondes stationnaires.

### Q15
> [!INDICATION]
> Substituer $y=f(x)g(t)$ et diviser par $fg$ : chaque membre est constant ; noter cette constante $-\omega^2$.

> [!INDICATION]
> L'équation en $g$ est celle d'un oscillateur harmonique de pulsation $\omega$ ; compter les constantes d'intégration des deux équations (ordre 4 pour $f$, ordre 2 pour $g$) et dire qui les fixe (conditions aux limites et initiales).

#### Solution

$$\frac{\ddot{g}}{g}=-\frac{IE}{\rho S}\frac{f''''}{f}$$

Chaque membre, fonction respectivement de $t$ et de $x$, est donc constant ; on note cette constante de séparation $-\omega^2$. L'équation en $g$ devient :

$$\ddot{g}+\omega^2 g=0$$

$g(t)=A\cos\omega t+B\sin\omega t$ : **$g$ périodique de pulsation $\omega$**. $f''''=\beta^4 f$ avec $\beta^4=\rho S\omega^2/(IE)$. Constantes : 4 pour $f$, 2 pour $g$, soit

$$\boxed{6\ \text{constantes d'intégration}}$$

fixées par 4 conditions aux limites et 2 conditions initiales.

### Q16
> [!INDICATION]
> Résoudre l'équation caractéristique de $f''''-\beta^4 f=0$ : quelles sont ses quatre racines ? Écrire la solution générale réelle.

> [!INDICATION]
> Relier $\beta$ à $\omega$ par la constante de séparation de Q15.

#### Solution

Racines $r=\pm\beta$, $r=\pm i\beta$, d'où :

$$\boxed{f(x)=A\cos(\beta x)+B\sin(\beta x)+C\cosh(\beta x)+D\sinh(\beta x)}$$

$$\boxed{\beta=\left(\frac{\rho S\,\omega^2}{IE}\right)^{1/4}}$$

### Q17
> [!INDICATION]
> Appliquer les quatre conditions aux limites $f(0)=f(L)=0$, $f''(0)=f''(L)=0$ à la solution générale de Q16 : quelles constantes s'annulent, quelle condition reste-t-il sur $\beta L$ ?

> [!INDICATION]
> Exprimer $\omega$ en fonction de $\beta$ (Q15) pour obtenir les pulsations propres $\omega_n$.

#### Solution

Les CL donnent $A=C=0$, $D=0$ et $\sin(\beta L)=0$, soit $\beta_n L=n\pi$, $n$ entier positif. D'où

$$\boxed{\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{\frac{IE}{\rho S}}}$$

pour $n=1,2,3,\ldots$, avec la déformée $f_n(x)=B\sin(n\pi x/L)$ ($n$ ventres).

> [!METHODE]
> Poutre en appui simple : seuls les sinus survivent, et la quantification $\beta_n=n\pi/L$ vient de l'annulation en $x=L$ ; remarquer que $\omega_n\propto n^2$ (et non $n$), caractéristique de la flexion.

### Q18
> [!INDICATION]
> Parmi les modes tracés, retenir ceux dont la déformée s'annule aux deux extrémités (nœuds en $x=0$ et $x=L$), comme en appui simple.

> [!INDICATION]
> Pour chaque mode retenu, compter les ventres (maxima de $|y|$) : le nombre de ventres est l'entier $n$ du mode.

#### Solution

Les modes correspondant à l'étude en appui simple sont ceux dont **les deux extrémités sont des nœuds**. Pour chacun, $n$ = nombre de ventres : un ventre central → $n=1$, deux ventres avec nœud médian → $n=2$, trois ventres → $n=3$, etc.

### Q19
> [!INDICATION]
> Calculer $S$, $I=bh^3/12$ (flexion verticale), $\rho S$ et $\sqrt{IE/(\rho S)}$ ; appliquer la formule de Q17 à chaque travée $L_1,L_2,L_3$ : $f_n=\frac{n^2\pi}{2L^2}\sqrt{IE/(\rho S)}$.

> [!INDICATION]
> Comparer les $f_n$ obtenus à la bande 1–2 Hz du forçage piéton (Q8) ; refaire le calcul en mode latéral avec l'inertie $hb^3/12$ (flexion selon la largeur).

#### Solution

$S=4{,}28\ \mathrm{m^2}$, $I\approx0{,}408\ \mathrm{m^4}$, $\rho S\approx1{,}16\times10^4\ \mathrm{kg}\cdot\mathrm{m}^{-1}$, $\sqrt{IE/(\rho S)}\approx1{,}56\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$.

**Modes verticaux** :

| Travée | $f_1$ | $f_2$ | $f_3$ | $f_4$ |
|---|---|---|---|---|
| $L_1=70$ m | 0,50 Hz | 2,0 Hz | 4,5 Hz | 8,0 Hz |
| $L_2=144$ m | 0,12 Hz | 0,47 Hz | 1,06 Hz | 1,89 Hz |
| $L_3=108$ m | 0,21 Hz | 0,84 Hz | 1,89 Hz | 3,4 Hz |

**Modes latéraux** ($I_{\mathrm{lat}}=\frac{hb^3}{12}\approx5{,}71\ \mathrm{m^4}$, $\sqrt{IE_{\mathrm{lat}}/(\rho S)}\approx5{,}84\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$) :

| Travée | $f_1$ | $f_2$ |
|---|---|---|
| $L_1=70$ m | 1,87 Hz | 7,5 Hz |
| $L_2=144$ m | 0,44 Hz | 1,77 Hz |
| $L_3=108$ m | 0,79 Hz | 3,1 Hz |

**Oui**, des modes sont susceptibles d'entrer en résonance avec les piétons (forçage 1–2 Hz) : en vertical, $n=3$ de $L_2$ (≈ 1,06 Hz), $n=4$ de $L_2$ et $n=3$ de $L_3$ (≈ 1,9 Hz), $n=2$ de $L_1$ (≈ 2,0 Hz) ; en latéral, $n=1$ de $L_1$ (1,87 Hz), $n=2$ de $L_2$ (1,77 Hz), $n=1$ de $L_3$ (0,79 Hz). Avec l'amortissement faible de Q5, ces résonances sont fortement amplifiées : c'est le mécanisme des oscillations observées.

> [!PIEGE]
> En mode latéral, l'inertie de flexion change : c'est $hb^3/12$ (et non $bh^3/12$) ; ne pas oublier que $\omega_n\propto n^2$, donc ce ne sont pas les premiers modes qui tombent dans la bande 1–2 Hz.

#### Compléments de cours — Partie III (poutre d'Euler-Bernoulli)

**Équation et dispersion.** $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$. Onde progressive $y\propto e^{i(kx-\omega t)}$ : relation de dispersion $\omega^2=\frac{IE}{\rho S}k^4$, donc $\omega=\sqrt{\frac{IE}{\rho S}}k^2$ : la poutre est un milieu dispersif (la célérité de phase $c_\varphi=\omega/k$ dépend de $k$). D'où les ondes stationnaires $y=f(x)g(t)$.

**Modes propres en appui simple.** $f_n(x)=B\sin(n\pi x/L)$, $\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{\frac{IE}{\rho S}}$ : les fréquences propres croissent en $n^2$. Conditions aux limites de l'appui simple : déplacement nul et moment nul ($y''=0$) à chaque extrémité.

**Application numérique.** Pour chaque travée $L$, $f_n=\frac{n^2\pi}{2L^2}\sqrt{\frac{IE}{\rho S}}$ ; comparer à la bande spectrale du forçage (marche : ≈ 1–2 Hz). Changer d'inertie ($bh^3/12$ vertical, $hb^3/12$ latéral) change les fréquences d'un facteur $\sqrt{b^2/h^2}=b/h\approx3{,}7$.

## Bilan

**Méthodes à retenir** :

- Oscillateur amorti : se ramener à l'écart à l'équilibre ; équation canonique, $\omega_0=\sqrt{k/m}$, $\xi=\alpha/(2\sqrt{km})$ ; régimes selon $\xi$ ; en forcé, $H(\omega)=1/(\omega_0^2-\omega^2+2i\xi\omega_0\omega)$ obtenu en remplaçant $\mathrm{d}/\mathrm{d}t$ par $i\omega$ ; résonance d'amplitude si $\xi<1/\sqrt2$ (Q1–Q4).
- Lecture de Bode : abscisse du pic = $\omega_0$, hauteur du pic au-dessus du plateau = $20\log_{10}\frac{1}{2\xi}$ (Q5).
- Signaux : $\Delta f=1/T$, $f_N=f_e/2$ avec $f_e=(N-1)/T$ ; compromis résolution/bande ; spectre de la marche ≈ 1 Hz et 2 Hz (Q8).
- Milieux continus : PFD sur une tranche + développement de Taylor à l'ordre 1 → équation d'onde ; barre : $c=\sqrt{E/\rho}$ ; corde : $T$ uniforme aux petits angles, $c_\ell=\sqrt{T_0/\mu}$ (Q10–Q13).
- Poutre d'Euler-Bernoulli : séparation des variables → ondes stationnaires ; appui simple → $\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{IE/(\rho S)}$, déformée en sinus, $n$ ventres (Q14–Q18) ; comparaison des fréquences propres aux fréquences d'excitation pour conclure au risque de résonance (Q19).

**Pré-requis à revoir** : équation caractéristique et régimes de l'oscillateur du 2nd ordre, représentation complexe en sinusoïdal forcé, diagramme de Bode, théorème de Shannon (Nyquist), loi de Hooke et analyse dimensionnelle, équations aux dérivées partielles des ondes (corde, barre), séparation des variables et conditions aux limites d'appui simple.

**Questions classiques transposables** : Q2 (régimes de l'oscillateur, amortissement négatif), Q3–Q4 (fonction de transfert et résonance du 2nd ordre), Q5 (lecture de Bode), Q8 (résolution/Nyquist), Q11–Q13 (passage discret → continu), Q17 (modes propres d'une poutre), Q19 (résonance d'une structure réelle avec un forçage humain).

**Limites** : figures 2, 3, 4 et 6 partiellement illisibles en extraction texte ; lectures graphiques (Q5, Q8) données par la méthode avec les valeurs déduites du texte ; Q18 traité par le critère (nœuds aux extrémités, nombre de ventres) sans attribution des lettres a–h. Voir la revue.
