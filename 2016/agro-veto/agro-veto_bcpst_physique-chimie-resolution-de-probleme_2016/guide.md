# Agro-Véto BCPST — Physique-chimie, résolution de problème 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |
| Retouches | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## A. Écoulement dans l’artère

### A.1.1. Lignes de courant et régimes

Une ligne de courant est tangente, en chacun de ses points et à l’instant considéré, au champ de vitesse. Dans un écoulement incompressible, le volume d’une particule fluide se conserve et $\nabla\cdot\vec v=0$. En régime laminaire, les couches de fluide glissent de manière ordonnée. En régime turbulent, des fluctuations et des tourbillons assurent un brassage transversal. Le nombre de Reynolds $\mathrm{Re}=\rho v_mD/\eta$ compare inertie et viscosité, avec $D=2R$. Pour un tube circulaire, la transition commence typiquement vers $\mathrm{Re}=2\,000$ à $2\,300$, selon les perturbations.

> En régime permanent, trajectoires et lignes de courant coïncident. Leur définition ne requiert toutefois pas cette hypothèse.

### A.1.2. Débits

À travers une section orientée $S$, $Q_v=\int_S\vec v\cdot d\vec S$ est le volume traversant la section par unité de temps, et $Q_m=\int_S\rho\vec v\cdot d\vec S$ est la masse correspondante par unité de temps. Dans un volume de contrôle imperméable sur ses côtés, la masse ne s’accumule pas en régime permanent, donc $Q_{m,\mathrm{entrée}}=Q_{m,\mathrm{sortie}}$. Pour une masse volumique uniforme, $Q_m=\rho Q_v$.

### A.1.3. Symétrie et chute de pression

Le tube est rectiligne et circulaire, ses parois sont fixes et le régime est établi loin des extrémités. L’invariance par rotation autour de l’axe et l’absence de forçage en rotation excluent une dépendance azimutale et une composante tourbillonnante. En régime pleinement développé, la vitesse axiale ne varie pas avec $x$ et il n’y a pas de débit radial. Ainsi $\vec v=v(r)\vec e_x$. La pression diminue vers l’aval car le gradient de pression compense les forces visqueuses.

### A.1.4. Profil

L’adhérence impose $v(R)=0$, la symétrie impose $v'(0)=0$. Le profil $v(r)=(\Delta P/4\eta L)(R^2-r^2)$ est maximal sur l’axe. Les flèches du panneau gauche représentent la vitesse locale.

![Figure 1 — Profil parabolique dans le tube et lignes de courant à travers une sténose.](figures/ecoulement.svg)

### A.1.5. Intégration du débit

> Penser en couronnes concentriques. La largeur de la couronne est dr et son périmètre augmente avec son rayon. Une moyenne arithmétique des valeurs de vitesse sur un rayon donnerait donc un autre résultat.

Un anneau de rayon $r$ et d’épaisseur $dr$ a pour aire $2\pi r\,dr$. Par conséquent,
$$
Q_v=\frac{\Delta P}{4\eta L}\int_0^R(R^2-r^2)\,2\pi r\,dr
=\frac{\pi R^4\Delta P}{8\eta L},\qquad
v_m=\frac{Q_v}{\pi R^2}=\frac{R^2\Delta P}{8\eta L}.
$$
La vitesse moyenne est la moitié de la vitesse sur l’axe.

### A.1.6. Résistance hydraulique

Par définition, $R_h=\Delta P/Q_v=8\eta L/(\pi R^4)$, en $\mathrm{Pa\,s\,m^{-3}}$. À longueur et viscosité constantes, diviser le rayon par deux multiplie la résistance par seize.

### A.1.7. Artère uniforme

Avec $R=6,0\times10^{-3}\ \mathrm m$, $L=0,080\ \mathrm m$ et $\eta=6,0\times10^{-3}\ \mathrm{Pa\,s}$, on trouve $v_m=0,375\ \mathrm{m\,s^{-1}}$. Alors $\mathrm{Re}=1060\times0,375\times0,012/0,006\simeq795$. L’hypothèse laminaire est cohérente.

### A.2.1. Trajet des filets

Les lignes de courant convergent à l’entrée du passage étroit puis divergent vers la section large. Sur l’axe, une ligne reste rectiligne. Le panneau droit de la figure 1 représente cet écoulement dans le modèle sans zones de recirculation.

### A.2.2. Conservation en série

La masse volumique est uniforme, l’écoulement permanent et la paroi imperméable. Ainsi $Q_1=Q_2=Q_3=Q_v$. Comme $v_m=Q_v/S$, on a $v_{m,2}/v_{m,1}=(R/R_s)^2$. La vitesse augmente dans la zone sténosée.

### A.2.3. Résistance des trois tronçons

> Écrire la relation de perte de pression pour chaque tronçon, avec le même débit, avant de sommer les différences de pression. Le raisonnement change si le circuit se divise en plusieurs branches.

$\Delta P=P_e-P_s=R_{h,\mathrm{tot}}Q_v$. Les trois chutes de pression s’ajoutent et le même débit traverse les tronçons. On obtient $R_{h,\mathrm{tot}}=R_{h1}+R_{h2}+R_{h3}$.

### A.2.4. Chute de pression locale

Si $P_1$ et $P_2$ sont les pressions à l’entrée et à la sortie du passage étroit, alors
$$
P_1-P_2=R_{h2}Q_v=\frac{R_{h2}}{R_{h1}+R_{h2}+R_{h3}}\,(P_e-P_s).
$$

### A.2.5. Vitesse et régimes locaux

Dans le modèle des trois résistances de Poiseuille, $2L=0,070\ \mathrm m$, $L_s=0,010\ \mathrm m$ et $R_s=0,0020\ \mathrm m$. Le débit est
$$
Q_v=\frac{\pi\Delta P}{8\eta(2L/R^4+L_s/R_s^4)}=3,86\times10^{-6}\ \mathrm{m^3\,s^{-1}}.
$$
Les vitesses moyennes sont respectivement $0,034$ et $0,307\ \mathrm{m\,s^{-1}}$ dans la partie large et dans le passage étroit. Avec les diamètres locaux, les Reynolds valent environ $72$ et $217$. Ils sont compatibles avec un régime laminaire dans les tronçons. La vitesse locale, neuf fois plus élevée dans le passage étroit, est détectable par échographie Doppler.

> La donnée de $40\ \mathrm{Pa}$ concerne l’artère entière. L’imposer séparément à chaque tronçon donnerait trois débits incompatibles.

## B. Vélocimétrie ultrasonore

### B.1.1. Géométrie

On oriente $x$ de la sonde fixe vers l’hématie. Pour $v>0$, l’hématie s’éloigne. L’onde incidente va vers $+x$, l’écho vers $-x$.

![Figure 2 — Onde incidente, écho et vitesse d’une hématie en éloignement.](figures/doppler.svg)

### B.1.2. Signe du décalage

Par définition $\Delta f=f_2-f_0$. Un décalage positif signifie que les maxima de l’écho parviennent plus rapprochés dans le temps. L’hématie se rapproche de la sonde.

### B.1.3. Première réception

> Se placer sur une crête et comparer sa vitesse de propagation à la vitesse de l’hématie. Une distance entre crêtes et une vitesse relative suffisent pour déterminer la période reçue.

La distance entre deux crêtes incidentes est $\lambda_0=c/f_0$. Elles rattrapent l’hématie à la vitesse relative $c-v$. L’intervalle entre deux réceptions et la fréquence apparente sont donc $\Delta t_1=\lambda_0/(c-v)$ et $f_1=f_0(1-v/c)$.

### B.1.4. Retour vers la sonde

> Distinguer le temps entre deux émissions de l’écho et la durée de propagation de chaque écho. Le second trajet est plus long dans la convention de mouvement choisie.

Deux maxima sont réémis à un intervalle $1/f_1$. Entre ces émissions l’hématie s’est éloignée de $v/f_1$, ce qui allonge de $v/(cf_1)$ le trajet temporel du second maximum. D’où $\Delta t_2=(1+v/c)/f_1$ et
$$
f_2=f_0\frac{c-v}{c+v}.
$$

### B.1.5. Faibles vitesses

Pour $|v|/c\ll1$, $(1-v/c)/(1+v/c)=1-2v/c+O((v/c)^2)$. Le facteur deux provient des deux trajets de l’onde. Ainsi $\Delta f\simeq-2f_0v/c$.

### B.1.6. Mesure oblique

La projection sur le faisceau remplace $v$ par $v\cos\theta$. Pour $\theta=0$ on retrouve B.1.5. La valeur absolue de la vitesse donnée par les mesures vaut
$$
|v|=\frac{1500\times2000}{2\times4,0\times10^6\cos20^\circ}
\simeq0,40\ \mathrm{m\,s^{-1}}.
$$
Un $\Delta f$ positif indique ici un mouvement vers la sonde. L’angle réel est connu avec une incertitude, les vitesses varient dans la section du vaisseau et pendant le cycle cardiaque. Un faisceau de largeur finie reçoit donc un ensemble d’échos.

### B.1.7. Interprétation médicale

Une augmentation localisée de la vitesse par rapport aux points situés en amont et en aval peut révéler un rétrécissement du vaisseau. L’interprétation tient compte de l’angle, du débit et de l’image anatomique.

### B.1.8. Spectre du signal

> Interroger séparément la position et la largeur d’une raie. Sa position renseigne sur une vitesse projetée, sa largeur sur la dispersion des vitesses qui contribuent au signal.

Un spectre étroit correspond à une faible dispersion des composantes de vitesse mesurées. Un spectre large traduit la coexistence de vitesses projetées variées, par exemple dans une zone de jet ou de perturbation. L’absence de signal Doppler est compatible avec une absence de flux, mais aussi avec un faisceau perpendiculaire au flux ou une sensibilité insuffisante.

## B.2. Filtre du récepteur

### B.2.1. Notation complexe

En régime sinusoïdal forcé, la dérivation temporelle correspond à la multiplication par $j\omega$. On conserve ainsi amplitude et phase tout en transformant les équations différentielles linéaires en équations algébriques. L’impédance complexe d’un dipôle en convention récepteur est $Z=\underline U/\underline I$.

### B.2.2. Limites

À basse fréquence le condensateur équivaut à un circuit ouvert. La sortie étant à vide, $H\to1$. À haute fréquence le condensateur se comporte comme un court-circuit vers la masse, donc $H\to0$. Ce passe-bas conserve la composante de différence $|f_2-f_0|$ utile pour la vitesse et atténue la composante de somme.

### B.2.3. Fonction de transfert

> Vérifier après calcul que la fonction de transfert tend vers un à fréquence nulle et vers zéro à fréquence très élevée. Ces deux vérifications détectent une inversion de la tension de sortie.

La sortie est prise aux bornes du condensateur. Avec $Z_C=1/(j\omega C)$, le diviseur de tension donne $H=Z_C/(R+Z_C)=1/(1+j\omega RC)$. Les constantes demandées sont $a=1$ et $\omega_0=1/(RC)$.

### B.2.4. Gain

$G(\omega)=|H|=1/\sqrt{1+(\omega/\omega_0)^2}$. La valeur $1/\sqrt2$ est atteinte à la coupure.

### B.2.5. Choix de la coupure

Pour transmettre presque intégralement la différence et rejeter la somme, on viserait $2\pi |f_2-f_0|\ll\omega_0\ll2\pi(f_2+f_0)$. Les valeurs données conduisent à $f_c=1/(2\pi RC)=2,65\ \mathrm{kHz}$. La somme, proche de $8\ \mathrm{MHz}$, est très atténuée. La différence de $2,0\ \mathrm{kHz}$ est dans la bande passante mais assez près de la coupure pour donner $G\simeq0,80$.

> Une fréquence en hertz se compare à $f_c$, et une pulsation en radians par seconde à $\omega_0$.

## B.3. Transmission aux tissus

### B.3.1. Impédance du tissu mou

$c_t=1/\sqrt{\rho\chi}\simeq1,49\times10^3\ \mathrm{m\,s^{-1}}$, puis $Z_t=\rho c_t\simeq1,49\times10^6\ \mathrm{kg\,m^{-2}\,s^{-1}}$. La célérité est environ quatre fois celle du son dans l’air, mais l’impédance est plus de trois mille fois plus grande.

### B.3.2. Raccordement à l’interface

Les deux milieux restent en contact, donc leurs vitesses normales sont égales. Une interface sans masse n’entretient pas de saut de pression. Par superposition, au contact $u_i+u_r=u_t$ et $p_i+p_r=p_t$, avec $p_i=Z_1u_i$, $p_r=-Z_1u_r$ et $p_t=Z_2u_t$.

### B.3.3. Énergie réfléchie et transmise

> Le signe de l’impédance reliant pression et vitesse change pour l’onde réfléchie. Une fois les amplitudes obtenues, passer à un rapport d’énergie avant de calculer la transmission.

La résolution du système donne $u_r/u_i=(Z_1-Z_2)/(Z_1+Z_2)$. Les deux ondes étant dans le même milieu côté incident, le rapport des énergies est le carré de ce rapport. Ainsi
$$
R=\left(\frac{Z_1-Z_2}{Z_1+Z_2}\right)^2,\qquad
T=1-R=\frac{4Z_1Z_2}{(Z_1+Z_2)^2}.
$$

### B.3.4. Interface air–tissu

Avec $Z_{\rm air}=400$ et $Z_t=1,49\times10^6$ en unités SI, $R\simeq0,9989$ et $T\simeq0,0011$. Seulement environ $0,11\,\%$ de l’énergie incidente franchit cette interface dans le modèle. Une couche d’air compromettrait fortement l’émission dans le tissu et la réception des échos.

### B.3.5. Rôle du gel

Le gel remplit les interstices et chasse l’air. Une impédance proche de celle des tissus, de l’ordre de $1,5\times10^6\ \mathrm{kg\,m^{-2}\,s^{-1}}$, diminue fortement la réflexion à l’interface gel–peau.

## Références

[Sujet du concours](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_a_bcpst_physique_chimie_resolution_probleme_2016_1.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2016_physique_resolution_probleme_v_def_1.pdf)
