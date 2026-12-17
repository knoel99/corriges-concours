# Mines-Ponts PSI — Physique 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi un clap revient-il sous la forme d'un son dont la hauteur varie ? Comment la Lune peut-elle rester visible lorsqu'elle est entièrement dans l'ombre de la Terre ? Ces deux questions organisent l'épreuve « Au temps des Mayas » (3 h, sans calculatrice).

- **Partie I, Q1 à Q14.** On apprend d'abord à lire un sonogramme. Le passage de la géométrie des marches à la hauteur de l'écho se fait ensuite en trois étapes : distance, retard, déphasage. La difficulté est de choisir la bonne distance à chacune d'elles.
- **Partie II, Q15 à Q29.** On écarte la diffraction, puis on étudie l'atmosphère. Un même profil de densité intervient dans deux raisonnements différents : bilan de puissance pour l'atténuation, gradient d'indice pour la réfraction. Ils se rejoignent à la dernière question.

**Gestion possible des 3 h :** 70 min pour la première partie, 95 min pour la seconde et 15 min pour les tracés et les vérifications. Les Q3, Q6 à Q9, Q17 et Q19 à Q23 sont des applications de cours à ne pas sacrifier à une lecture de figure difficile. Les Q10 et Q25 demandent le même réflexe algébrique : factoriser une différence de carrés avant de l'approcher.

L'extrait contient les axes de plusieurs graphiques, mais pas leurs courbes. Dans ce cas, le guide précise quelle lecture ferait le candidat sur l'original. Pour l'escalier, on peut même remplacer entièrement l'abaque manquant par la géométrie.

## Partie I — Écho de la grande pyramide de Chichén Itzá

On utilise deux représentations complémentaires : le signal temporel, qui montre les retards, et le spectre, qui révèle les fréquences renforcées par ces retards.

### I.A. — Sonogramme

### Q1
> [!INDICATION]
> Le « pic 1 » est une raie : distinguer les coordonnées du sommet de la raie et la position de son étiquette.

> [!INDICATION]
> Pour éliminer la référence inconnue d'une échelle en décibels, prendre une différence de niveaux. Vérifier s'il s'agit d'amplitudes ou de puissances.

#### Solution

La projection du sommet du pic 1 sur l'axe horizontal donne $f_1$, en kHz sur la figure. Pour l'amplitude, notons $a_{\mathrm{réf}}$ la référence commune de l'échelle verticale. Le niveau d'une raie est $L_i=20\log_{10}(a_i/a_{\mathrm{réf}})$. La référence disparaît dans la différence :

$$L_2-L_1=20\log_{10}\!\left(\frac{a_2}{a_1}\right).$$

Connaissant $a_1=100\ \mathrm{mV}$, on en déduit

$$\boxed{a_2=(100\ \mathrm{mV})\,10^{(L_2-L_1)/20}.}$$

Si le deuxième pic est plus bas que le premier, l'exposant est négatif, ce qui donne bien $a_2<a_1$. Dans l'extrait, les sommets ont disparu. Ni la position des textes « Pic 1 » et « Pic 2 », ni l'aide de calcul $10^{0{,}5}\simeq3{,}16$ ne constituent une mesure des coordonnées.

> [!PIEGE]
> Le coefficient 10 s'applique au logarithme d'un rapport de puissances. Ici, les grandeurs comparées sont des tensions ; la puissance associée est proportionnelle au carré de la tension.

### Q2
> [!INDICATION]
> Deux contraintes portent sur deux réglages différents : lequel évite le repliement du spectre, et lequel permet de séparer deux raies voisines ?

#### Solution

Le signal est supposé ne contenir que deux raies. C'est donc la plus haute en fréquence, $f_2$, qui fixe le seuil d'échantillonnage :

$$\boxed{f_{e,\min}=2f_2.}$$

Cette valeur désigne le seuil théorique. On choisit une fréquence **strictement supérieure** pour ne pas échantillonner une sinusoïde exactement à la fréquence de Nyquist, cas où le résultat dépend de sa phase. Pour un pic 2 de rang harmonique 2, le seuil serait $4f_1$. Il manque la lecture de fréquence de la figure 3 pour donner un nombre en Hz.

La résolution, elle, est spécifiée dans l'énoncé. Par conséquent,

$$\boxed{T_a=\frac{1}{\Delta f}=\frac{1}{100\ \mathrm{Hz}}=10\ \mathrm{ms}.}$$

> [!METHODE]
> À durée d'acquisition fixée, échantillonner plus vite étend la bande de fréquences exploitable. Cela n'affine pas le pas spectral $1/T_a$.

### Q3
> [!INDICATION]
> Demander quelles données sont effectivement utilisées pour fabriquer une seule colonne du sonogramme.

> [!INDICATION]
> Paver un rectangle : diviser chacune de ses dimensions par le pas sur l'axe correspondant.

#### Solution

Une seule fenêtre de durée $T_a$ entre dans le calcul d'un spectre. **Le pas en fréquence vaut donc $\Delta f=1/T_a$**, même si l'enregistrement complet est beaucoup plus long. La durée totale $\tau$ détermine le nombre de spectres successifs.

Les fenêtres ne se recouvrent pas dans la construction du sujet. Les nombres de cases en temps et en fréquence, pour des intervalles exactement pavés, sont

$$\begin{aligned}
N_t&=\tau/T_a,\\
N_f&=f_M/\Delta f.
\end{aligned}$$

Numériquement, $500\ \mathrm{ms}$ contiennent 50 fenêtres de $10\ \mathrm{ms}$, et $3\,500\ \mathrm{Hz}$ contiennent 35 bandes de $100\ \mathrm{Hz}$. Ainsi,

$$\boxed{N_tN_f=\tau f_M=1\,750.}$$

On compte bien des **rectangles**, non les graduations qui les délimitent. À durée et bande totale fixées, allonger une fenêtre donne plus de lignes fréquentielles, mais moins de colonnes temporelles.

### Q4
> [!INDICATION]
> Examiner d'abord combien de colonnes couvrent la descente. Puis estimer combien de cases en fréquence le fondamental parcourt *pendant* le calcul d'une seule colonne.

> [!INDICATION]
> Dans un son harmonique, raisonner sur le rapport de deux fréquences instantanées, et non sur leur écart en hertz.

#### Solution

Pour suivre un mouvement sur plusieurs colonnes, la fenêtre doit être courte à l'échelle de la descente : $T_a\ll\tau_d$, l'intervalle à représenter étant de durée $\tau_d/2$. On peut préciser ce critère si l'on veut que la raie reste fine. Sa vitesse de balayage en valeur absolue vaut $f_1/\tau_d$. L'excursion en fréquence pendant une analyse est donc

$$\delta f_{\mathrm{fenêtre}}=\frac{f_1}{\tau_d}T_a.$$

Demander que cette excursion reste au plus de l'ordre de $\Delta f$ conduit à **$\tau_d\gtrsim f_1T_a^2$**. À l'autre échelle, la variation sur tout l'intervalle observé, ici $f_1/2$, doit dépasser le pas spectral pour être perceptible. Ce ne sont pas deux exigences contradictoires : on veut une faible variation *dans* chaque fenêtre, une variation visible *entre le début et la fin*.

Si $p=f_2/f_1$ est le rang harmonique du deuxième pic, sa fréquence instantanée est $p f'_1(t)$. Le sonogramme simplifié a donc pour équations

$$\begin{aligned}
f'_1(t)&=f_1(1-t/\tau_d),\\
f'_2(t)&=f_2(1-t/\tau_d).
\end{aligned}$$

**Tracé :** en abscisse, graduer $0$, $\tau_d/4$, $\tau_d/2$. En ordonnée, placer les fréquences suivantes et relier chaque série par un segment :

| Trace | À $0$ | À $\tau_d/4$ | À $\tau_d/2$ |
|---|---:|---:|---:|
| Basse | $f_1$ | $3f_1/4$ | $f_1/2$ |
| Haute | $f_2$ | $3f_2/4$ | $f_2/2$ |

Si les deux raies sont de rangs 1 et 2, la haute finit au niveau où la basse a commencé. Les deux pentes sont alors dans le rapport 2, elles ne sont pas égales.

### Q5
> [!INDICATION]
> Une durée se lit horizontalement. Pour les fréquences, changer de construction et tracer une seule verticale.

#### Solution

Repérer la première et la dernière colonne où le chant est visible. La durée cherchée est **$\tau_q=t_{\mathrm{fin}}-t_{\mathrm{début}}$** ; la date de fin n'est la durée que si le chant commence à l'origine.

Ensuite, porter $140\ \mathrm{ms}$ sur l'axe du temps et remonter à travers les traces. On lit d'abord la fréquence du fondamental $f_{q,1}$, puis les autres ordonnées à **cette même date**. La vérification est $f_{q,i}/f_{q,1}\simeq i$ pour chaque rang $i$ repéré. Il ne faut pas ajouter des harmoniques sous prétexte que leurs fréquences seraient des multiples possibles : la question porte sur ceux qui sont **visibles**. La figure 5 n'a conservé ni ses pistes ni ses échelles dans le texte ; aucune durée ou liste de fréquences numérique n'est ainsi attestée.

### I.B. — Diffraction du son par une marche de l'escalier

### Q6
> [!INDICATION]
> Suivre un même détail du clap, par exemple son maximum : quand arrive-t-il à la marche, puis quand revient-il au point de départ ?

#### Solution

Une onde à une dimension qui se propage sans dispersion ni variation d'amplitude conserve la forme du signal. Pour le trajet de $S$ à $S_n$, la distance parcourue est $d_n$. Il faut donc prendre à la source la valeur du signal à une date **antérieure** de $d_n/c_s$ :

$$\psi(S_n,t)=s\!\left(t-\frac{d_n}{c_s}\right).$$

Au point de diffraction, l'onde de retour vaut $\kappa$ fois l'onde reçue. Elle doit ensuite parcourir une nouvelle fois $d_n$. On obtient pour une arête

$$\boxed{\psi'_n(S,t)=\kappa\,s\!\left(t-\frac{2d_n}{c_s}\right).}$$

Si $\psi'$ désigne l'écho complet, la linéarité donne $\psi'(S,t)=\sum_{n=0}^N\psi'_n(S,t)$. Le clap direct n'est pas un terme de cette somme de retours.

> [!PIEGE]
> Écrire $s(t+d_n/c_s)$ ferait arriver une information avant son émission. Le trajet de retour change le sens de propagation, pas le signe du temps de parcours.

### Q7
> [!INDICATION]
> Introduire le retard trouvé à la question précédente dans l'argument du cosinus.

#### Solution

La contribution de pulsation $\omega$ après aller-retour est

$$\kappa s_m\cos\!\left[\omega\!\left(t-\frac{2d_n}{c_s}\right)\right].$$

Sa phase, avec $\kappa$ conservé comme coefficient d'amplitude, est donc

$$\boxed{\varphi'_n(t)=\omega t-\frac{2\omega d_n}{c_s}\pmod{2\pi}.}$$

Si $\kappa<0$, on peut préférer une amplitude $|\kappa|s_m$ et ajouter $\pi$ à la phase. Comme le même facteur intervient sur toutes les marches, ce choix n'aura aucun effet sur les interférences.

### I.C. — Superposition constructive en S

### Q8
> [!INDICATION]
> Écrire les deux phases à la même date d'observation et respecter l'ordre de la différence demandé.

#### Solution

Le signal qui revient de $S_{n+1}$ a subi le plus grand retard. Sa phase est donc la plus petite dans la convention $\omega t-\omega t_{\mathrm{trajet}}$. En retranchant cette phase de celle du retour de $S_n$, il reste

$$\boxed{\Delta\varphi'_n=\frac{2\omega}{c_s}(d_{n+1}-d_n).}$$

La différence est indépendante de $t$. Le facteur 2 multiplie la **différence de distances simples** car chacune est parcourue à l'aller et au retour.

### Q9
> [!INDICATION]
> À quel retard, mesuré en périodes de la composante étudiée, correspond le retour d'une crête sur une crête ?

#### Solution

Pour deux ondes de même pulsation, les amplitudes s'ajoutent au maximum lorsque les phases sont égales modulo $2\pi$. Ici, la différence des temps de trajet est

$$\Delta t_n=\frac{2(d_{n+1}-d_n)}{c_s}.$$

La condition constructive est $\nu\Delta t_n=m$ pour un entier $m$. Ainsi, le fondamental et les harmoniques renforcés sont donnés par

$$\boxed{\nu_m=\frac{m}{\Delta t_n}=\frac{m c_s}{2(d_{n+1}-d_n)}.}$$

Il faut $m\ge1$ et une fréquence dans la bande audible. L'exclusion de toutes les autres fréquences est une **hypothèse du sujet** : pour deux ondes en général, une interférence non maximale n'est pas nécessairement une extinction.

### Q10
> [!INDICATION]
> Dans le triangle de l'aller simple, où intervient le recul initial $a$ ? Intervient-il aussi dans la hauteur ?

> [!INDICATION]
> Pour soustraire deux distances voisines contenant des racines carrées, commencer par soustraire leurs carrés.

#### Solution

Prenons $S$ pour origine et l'axe horizontal dirigé vers la pyramide. En passant de $S_0$ à $S_n$, on avance de $nb$ et on monte de $nb$. Les coordonnées utiles sont donc $(a+nb,nb)$, d'où

$$d_n^2=(a+nb)^2+(nb)^2.$$

Cela donne **$d_n=\sqrt{(a+nb)^2+(nb)^2}$**. Pour passer au rang suivant, le terme linéaire en $n$ augmente de $2ab$ et le terme quadratique augmente de $2b^2[(n+1)^2-n^2]$. Par conséquent,

$$\boxed{d_{n+1}^2-d_n^2=2b[a+(2n+1)b].}$$

L'approximation n'intervient que maintenant. La différence des distances est le quotient de la différence des carrés par la somme des distances ; on approche **la somme** par $2d_n$. Ainsi,

$$d_{n+1}-d_n\simeq\frac{b[a+(2n+1)b]}{d_n}.$$

En reportant au dénominateur de la fréquence de Q9 et en mettant $a$ en facteur, on identifie

$$\boxed{\nu_1\simeq\frac{c_s}{2ab}\,g(n)d_n,\qquad g(n)=\frac{1}{1+(2n+1)b/a}.}$$

> [!METHODE]
> L'approximation $d_{n+1}\simeq d_n$ est excellente dans une somme mais désastreuse dans la petite différence que l'on cherche. La factorisation permet de ne perdre que la précision inutile.

### Q11
> [!INDICATION]
> Sur la figure 7, quelle grandeur est portée en abscisse ? Si le dernier point n'est pas lisible, reconstruire ses coordonnées géométriques.

#### Solution

Le sommet est à $91\times0{,}263\simeq23{,}9\ \mathrm m$ au-dessus du sol. Sa distance horizontale à $S$ est donc $43{,}9\ \mathrm m$, et non $23{,}9\ \mathrm m$. La dernière abscisse attendue est

$$d_N\simeq\sqrt{(43{,}9\ \mathrm m)^2+(23{,}9\ \mathrm m)^2}\simeq50\ \mathrm m.$$

Pour le premier retour, la distance **simple** est seulement $a=20\ \mathrm m$. Le temps de vol se calcule avec les distances doubles :

$$\begin{aligned}
t_1&=\frac{2d_0}{c_s}\simeq\frac{40}{340}\ \mathrm s\simeq118\ \mathrm{ms},\\
t_N&=\frac{2d_N}{c_s}\simeq\frac{100}{340}\ \mathrm s\simeq294\ \mathrm{ms}.
\end{aligned}$$

**La durée de l'écho est $t_N-t_1\simeq177\ \mathrm{ms}$.** Le symbole $t_1$ du sujet désigne le début du phénomène ; le modèle numérote l'arête du bas $S_0$.

> [!PIEGE]
> La date de fin, mesurée depuis le clap, comprend environ $118\ \mathrm{ms}$ de silence avant le premier retour. Elle ne représente pas la durée du son renvoyé.

### Q12
> [!INDICATION]
> Après l'abscisse extrême de la figure 7, on a cette fois besoin de ses ordonnées, ou de leur expression calculée en Q10.

#### Solution

Le facteur commun vaut

$$\frac{c_s}{2ab}\simeq\frac{340}{2\times20\times0{,}263}\ \mathrm{Hz\,m^{-1}}\simeq32{,}3\ \mathrm{Hz\,m^{-1}}.$$

À l'entrée, on utilise $n=0$ : l'ordonnée $g(0)d_0$ vaut environ $19{,}7\ \mathrm m$. À la fin on utilise la dernière paire existante, $S_{90}$ et $S_{91}$ : $g(90)d_{90}$ vaut environ $14{,}7\ \mathrm m$. La multiplication de chaque longueur par le facteur commun donne

$$\boxed{\nu_1(t_1)\simeq 640\ \mathrm{Hz},\qquad \nu_1(t_N)\simeq 475\ \mathrm{Hz}.}$$

Le sens de variation se comprend sans l'abaque. Vu du bas, le déplacement d'une arête à la suivante projette surtout sa composante horizontale sur la ligne de visée. Plus haut, les deux composantes contribuent davantage à l'allongement du trajet. Le retard entre voisins augmente, donc son inverse diminue.

### Q13
> [!INDICATION]
> Remplacer l'abscisse « distance » par une abscisse « temps d'aller-retour ». Une fois le fondamental tracé, quelle opération construit les autres courbes ?

> [!INDICATION]
> Pour passer des seules extrémités à l'allure de la courbe, calculer une ordonnée intermédiaire, par exemple à $t=200\ \mathrm{ms}$.

#### Solution

Un tracé paramétrique consiste à placer, pour chaque paire de marches, le point d'abscisse $2d_n/c_s$ et d'ordonnée $c_sg(n)d_n/(2ab)$. L'intervalle entre deux retours voisins est très court à l'échelle du sonogramme : on relie les points pour représenter l'allure. Les extrémités temporelles sont celles de Q11.

On peut aussi éliminer $n$. En développant $d_n^2$, on trouve $(a+2nb)^2=2d_n^2-a^2$. La formule d'interpolation du fondamental est donc

$$\nu_1(t)\simeq\frac{c_s}{2b}\frac{d}{\sqrt{2d^2-a^2}+b},\qquad d=\frac{c_st}{2}.$$

À $200\ \mathrm{ms}$ par exemple, $d=34\ \mathrm m$ et $\nu_1\simeq0{,}50\ \mathrm{kHz}$. Les autres fréquences à cette date sont **deux, trois et quatre fois** celle-ci. Voici de quoi reproduire le tracé, les croix étant à reporter sur chaque courbe :

| Temps depuis le clap (ms) | $\nu_1$ (kHz) | $\nu_2$ (kHz) | $\nu_3$ (kHz) | $\nu_4$ (kHz) |
|---:|---:|---:|---:|---:|
| 118 | × 0,64 | × 1,28 | × 1,92 | × 2,56 |
| 140 | 0,56 | 1,13 | 1,69 | 2,25 |
| 200 | 0,50 | 1,00 | 1,50 | 2,00 |
| 294 | × 0,48 | × 0,95 | × 1,43 | × 1,90 |

À la différence de Q4, il ne faut pas joindre les deux extrémités par une droite : l'essentiel de la descente a lieu au début. Les courbes s'aplatissent vers la fin. La grille originale de la feuille réponse n'est pas nécessaire pour définir ces quatre traces.

### Q14
> [!INDICATION]
> Séparer trois comparaisons : durée du son, forme des traces, valeur du fondamental. Une coïncidence sur l'un des critères ne vaut pas coïncidence sur les trois.

#### Solution

Le résultat du modèle est un son bref, d'environ $0{,}18\ \mathrm s$, à plusieurs harmoniques de hauteur décroissante. Pour tester la ressemblance évoquée dans l'énoncé, il faudrait retrouver ces caractères sur la figure 5 : même ordre de grandeur de durée, même sens de variation, traces organisées en multiples.

La comparaison des hauteurs a un repère numérique. Avec les origines de temps des tracés convenablement identifiées, à $140\ \mathrm{ms}$ sur le tracé de l'écho on trouve $0{,}56\ \mathrm{kHz}$ pour le fondamental. C'est donc l'écart **$|f_{q,1}-0{,}56\ \mathrm{kHz}|$**, rapporté par exemple à la fréquence de l'écho, et confronté à la précision de lecture, qui permet de conclure. La figure du jeune quetzal manque : on ne peut déclarer cet écart petit, ni le chiffrer.

L'interprétation attendue d'un changement d'âge est une comparaison de hauteurs : **si** le jeune chante trop aigu par rapport à l'écho, une voix adulte plus grave allant vers la bande de l'écho améliorerait l'accord. Le modèle acoustique des marches n'est pas un modèle de l'appareil vocal du quetzal ; il ne prédit pas à lui seul la fréquence du chant adulte.

## Partie II — Couleur de la Lune totalement éclipsée

Il faut ici expliquer deux observations différentes : il arrive de la lumière sur la Lune, et cette lumière n'a pas la couleur du rayonnement solaire direct. Une explication du trajet n'est pas encore une explication du spectre.

### II.A. — Sources de lumière éclairant la Lune

### Q15
> [!INDICATION]
> Orienter le disque photographié, puis distinguer le bord avant et le bord arrière dans le déplacement *par rapport à l'ombre*.

#### Solution

Les contacts 1 et 4 sont extérieurs au cercle d'ombre ; les contacts 2 et 3 sont intérieurs. Sur le parcours de totalité de la figure 8b, on lit ainsi :

| Position dans la chronologie | Aspect à rechercher |
|---|---|
| Entre 1 et 2 : entrée | Le bord avant entre dans l'ombre ; la partie encore directement éclairée est à l'arrière. |
| Entre 2 et 3 : totalité | Le disque entier est dans l'ombre, sans portion éclairée directement par la photosphère solaire. |
| Entre 3 et 4 : sortie | Le bord avant est ressorti ; c'est lui qui retrouve l'éclairage direct en premier. |

« Avant » désigne le côté orienté de la position 1 vers la position 4, et non nécessairement le haut de l'image. L'indication de zénith sert à ne pas identifier une direction de la page à une direction céleste sans réorienter la photographie. Ici, le texte conserve la mention du zénith et la date, **pas la répartition de lumière sur le disque**. Ces deux mentions ne datent pas la prise de vue par rapport aux contacts.

### Q16
> [!INDICATION]
> Employer le diamètre de l'obstacle pour l'angle de diffraction. À quelle distance de cet obstacle se trouve l'écran d'observation ?

#### Solution

On suit l'hypothèse explicite d'une diffraction analogue à celle d'une ouverture circulaire de diamètre $D=2R_T$. Dans le visible, choisissons $\lambda\simeq5\times10^{-7}\ \mathrm m$. Le rayon angulaire de la tache est de l'ordre de $\lambda/D$ ; avec le coefficient du premier minimum,

$$\theta_d\simeq1{,}22\frac{5\times10^{-7}}{1{,}27\times10^7}\ \mathrm{rad}\simeq5\times10^{-14}\ \mathrm{rad}.$$

À petit angle, la taille transversale est le produit de l'angle en radians par la distance à l'obstacle. L'écran est ici le plan de l'orbite lunaire :

$$\boxed{a_d\simeq r_L\theta_d\simeq2\times10^{-5}\ \mathrm m.}$$

C'est un **rayon** caractéristique ; le diamètre est le double. Même une tache centrale lumineuse de cette taille serait négligeable par rapport aux quelque $1\,740\ \mathrm{km}$ de rayon de la Lune. La diffraction envisagée ne peut pas rendre visible l'ensemble du disque.

Sans atmosphère terrestre, la lumière d'autres étoiles et la lumière solaire renvoyée par des planètes peuvent encore parvenir à la Lune. Ces sources sont faibles. En particulier, dans la configuration centrale considérée, la face diurne de la Terre n'est pas tournée vers la Lune.

### II.B. — Modèle d'atmosphère isotherme

### Q17
> [!INDICATION]
> Écrire une loi mécanique pour le gradient de pression, puis une loi d'état pour éliminer la pression.

#### Solution

Dans l'axe vertical orienté vers le haut, le poids volumique est dirigé vers les $Z$ décroissants. L'équilibre et la loi d'état du gaz parfait donnent respectivement

$$\begin{aligned}
\frac{\mathrm dp}{\mathrm dZ}&=-\rho_a g,\\
p&=\rho_a\frac{RT}{M_a}.
\end{aligned}$$

L'hypothèse isotherme est essentielle : le quotient $RT/M_a$ étant constant, la dérivée de la pression est proportionnelle à celle de la masse volumique. Ainsi,

$$\frac{\mathrm d\rho_a}{\rho_a}=-\frac{M_ag}{RT}\,\mathrm dZ.$$

L'intégration de 0 à $Z$, avec la valeur au sol comme condition à la limite, donne

$$\boxed{\rho_a(Z)=\rho_a(0)e^{-Z/H_c},\qquad H_c=\frac{RT}{M_ag}.}$$

Le numérateur vaut environ $8{,}31\times293\ \mathrm{J\,mol^{-1}}$, le dénominateur $0{,}029\times9{,}80\ \mathrm{N\,mol^{-1}}$. Leur quotient est bien une longueur : **$H_c\simeq8{,}6\ \mathrm{km}$**. Après une telle montée, pression et masse volumique sont toutes deux divisées par $e$.

> [!PIEGE]
> Mettre $20$ à la place de $293$ dans $RT$ n'est pas un arrondi : la loi du gaz parfait utilise la température absolue. De même, convertir les grammes de la masse molaire en kilogrammes.

### Q18
> [!INDICATION]
> Faire deux calculs distincts au sommet : la prédiction à partir du niveau de la mer, puis la densité issue des mesures locales.

#### Solution

Au niveau de la mer, $p(0)\simeq10^5\ \mathrm{Pa}$. Le gaz parfait donne

$$\rho_a(0)=\frac{10^5\times0{,}029}{8{,}31\times293}\ \mathrm{kg\,m^{-3}}\simeq1{,}19\ \mathrm{kg\,m^{-3}}.$$

L'altitude du sommet représente $8848/8570\simeq1{,}03$ hauteur caractéristique. On y prévoit **$\rho_{\mathrm{iso}}\simeq1{,}19\,e^{-1{,}03}\simeq0{,}42\ \mathrm{kg\,m^{-3}}$**. L'indication $e^{-1}\simeq1/3$ permet de trouver $0{,}4\ \mathrm{kg\,m^{-3}}$ de tête. Le même facteur appliqué à la pression conduit à environ $356\ \mathrm{hPa}$.

La mesure de pression est plus basse : $321\ \mathrm{hPa}=32\,100\ \mathrm{Pa}$. Avec la lecture physiquement vraisemblable de la température, $-23\ ^\circ\mathrm C$ soit $250\ \mathrm K$, on en déduit

$$\rho_{\mathrm{mes}}=\frac{32\,100\times0{,}029}{8{,}31\times250}\ \mathrm{kg\,m^{-3}}\simeq0{,}45\ \mathrm{kg\,m^{-3}}.$$

Le modèle surestime alors aussi bien la pression que la température au sommet. Dans leur **rapport** $p/T$, ces écarts se compensent en partie : une masse volumique assez juste ne valide donc pas l'hypothèse isotherme. Si l'on conserve à la lettre le « $23\ ^\circ\mathrm C$ » sans signe de l'extrait, la même exploitation des mesures, avec $296\ \mathrm K$, donne $0{,}38\ \mathrm{kg\,m^{-3}}$. Le constat robuste dans les deux lectures est un ordre de grandeur correct et un écart sur la pression.

### II.C. — Onde électromagnétique incidente

### Q19
> [!INDICATION]
> Vérifier séparément la direction de déplacement d'une phase constante et l'orientation du trièdre formé par la propagation et les deux champs.

#### Solution

Une phase $\omega t-kx$, avec $k=\omega/c>0$, se déplace vers les $x$ croissants : à phase constante, $\mathrm dx/\mathrm dt=c$. La phase initiale nulle conduit à écrire le champ électrique sous la forme

$$\mathbf E=E_m\cos(\omega t-kx)\,\mathbf e_y.$$

Pour une onde plane progressive dans le vide, le champ magnétique est $\mathbf e_x\times\mathbf E/c$. Comme $\mathbf e_x\times\mathbf e_y=\mathbf e_z$, on obtient

$$\boxed{\mathbf B=\frac{E_m}{c}\cos(\omega t-kx)\,\mathbf e_z,\qquad B_m=\frac{E_m}{c}.}$$

**Représentation à date fixée.** Sur une même abscisse $x$, prendre deux ordonnées normalisées pour que les amplitudes, de dimensions différentes, soient comparables. À partir du maximum $x=ct$, tracer des cosinusoïdes passant par les points suivants :

| $(x-ct)/\lambda$ | 0 | $1/4$ | $1/2$ | $3/4$ | 1 |
|---|---:|---:|---:|---:|---:|
| $E_y/E_m$ | 1 | 0 | −1 | 0 | 1 |
| $B_z/B_m$ | 1 | 0 | −1 | 0 | 1 |

Les deux tracés se superposent, et se répètent par translation de $\lambda=2\pi/k$. Les **vecteurs** sont orthogonaux dans l'espace ; leurs **composantes** sont en phase.

### Q20
> [!INDICATION]
> Calculer d'abord le flux instantané. À quel moment faut-il prendre une moyenne pour utiliser l'intensité annoncée ?

#### Solution

La densité de flux d'énergie est $\mathbf E\times\mathbf B/\mu_0$. Les deux facteurs du produit ont la même dépendance sinusoïdale, et $\mathbf e_y\times\mathbf e_z=\mathbf e_x$. Ainsi,

$$\boxed{\mathbf R(x,t)=\frac{E_m^2}{\mu_0c}\cos^2(\omega t-kx)\,\mathbf e_x.}$$

Le flux est toujours orienté vers les $x$ croissants, y compris lorsque les deux champs changent simultanément de signe. L'intensité est la valeur moyenne de sa composante suivant la propagation :

$$I_0=\frac{E_m^2}{2\mu_0c}.$$

Finalement,

$$E_m=\sqrt{2\mu_0cI_0}\simeq\sqrt{2\times10^{-6}\times3\times10^8\times10^3}\ \mathrm{V\,m^{-1}}.$$

Cela représente environ **$8\times10^2\ \mathrm{V\,m^{-1}}$**, soit un ordre de grandeur de $10^3\ \mathrm{V\,m^{-1}}$. Le facteur 2 sous la racine vient du fait qu'on cherche l'amplitude crête, pas le champ efficace.

### II.D. — Transfert du rayonnement solaire à travers l'atmosphère terrestre

### Q21
> [!INDICATION]
> Passer des kilogrammes aux moles, puis des moles au nombre de molécules, dans un même volume.

#### Solution

La quantité de matière par unité de volume est $\rho_a(x)/M_a$. Une mole représentant $N_A$ molécules, il vient

$$\boxed{\eta_a(x)=\frac{N_A\rho_a(x)}{M_a}.}$$

Avec une masse volumique en $\mathrm{kg\,m^{-3}}$ et une masse molaire en $\mathrm{kg\,mol^{-1}}$, $\eta_a$ est un nombre par mètre cube. Le long d'un rayon dont l'altitude varie, $\rho_a(x)$ est la densité **à l'altitude du point d'abscisse curviligne ou longitudinale considéré**, et non un profil obtenu en remplaçant automatiquement $Z$ par $x$ dans l'exponentielle.

### Q22
> [!INDICATION]
> Choisir une section transverse finie : cela permet de compter les molécules et de travailler d'abord avec des puissances en watts.

> [!INDICATION]
> De la puissance diffusée et de la puissance absorbée, laquelle reste dans le faisceau direct dont on suit l'intensité ?

#### Solution

Prenons une section $A$ normale à la propagation. Il entre $A I(x)$ et il sort $A I(x+\mathrm dx)$ par unité de temps. La tranche contient $\eta_a(x)A\,\mathrm dx$ molécules et $\eta_p(x)A\,\mathrm dx$ poussières, au premier ordre en $\mathrm dx$. En multipliant chaque effectif par la puissance retirée par un diffuseur ou un absorbeur, on obtient

$$A[I(x)-I(x+\mathrm dx)]=[\eta_a(x)P_a+\eta_p(x)P_p]A\,\mathrm dx.$$

Les deux pertes s'ajoutent : il n'est pas nécessaire que l'énergie diffusée soit détruite pour qu'elle manque dans le faisceau direct. En évaluant les puissances individuelles avec l'intensité locale $I(x)$, on trouve le coefficient d'extinction

$$\alpha(x)=k_a\eta_a(x)(\omega/\omega_0)^4+k_p\eta_p(x).$$

La section s'élimine, et la réponse est

$$\boxed{I(x+\mathrm dx)=I(x)[1-\alpha(x)\,\mathrm dx]+o(\mathrm dx).}$$

> [!METHODE]
> Contrôle dimensionnel : $k_a$ et $k_p$ ont la dimension d'une surface, car leur produit par une intensité donne une puissance. Multipliés par un nombre de particules par volume, ils donnent bien un coefficient en $\mathrm{m^{-1}}$.

### Q23
> [!INDICATION]
> Le coefficient d'extinction varie le long du rayon. Quelle quantité doit-on intégrer pour conserver cette variation ?

#### Solution

À la limite différentielle de Q22,

$$\frac{1}{I(x)}\frac{\mathrm dI}{\mathrm dx}=-\alpha(x).$$

Le membre de gauche est la dérivée de $\ln I(x)$. En intégrant entre l'entrée et le point d'observation, on trouve $I(x)/I(0)=\exp[-d_o(x)]$, avec

$$\boxed{d_o(x)=k_a\left(\frac{\omega}{\omega_0}\right)^4\int_0^x\eta_a(\xi)\,\mathrm d\xi+k_p\int_0^x\eta_p(\xi)\,\mathrm d\xi.}$$

Les intégrales sont des **nombres de particules par unité de surface** sur le trajet. La première est pondérée par un facteur dépendant de la couleur ; la seconde ne l'est pas. Le signe moins dans l'exponentielle est imposé par le bilan : pour une traversée passive, $0<I(x)/I(0)\le1$.

> [!PIEGE]
> Écrire $d_o(x)=\alpha(x)x$ ne serait justifié que pour un coefficient constant sur le trajet. Les poussières, notamment, ne sont pas réparties uniformément.

### II.E. — Réfraction atmosphérique

### Q24
> [!INDICATION]
> Imaginer un empilement de couches sphériques très minces. Comparer l'indice d'une couche à celui de sa voisine plus proche du sol.

#### Solution

La masse volumique diminue quand on monte. Or la loi de l'énoncé fait de $n-1$ une grandeur proportionnelle à $\rho_a$ pour une longueur d'onde fixée. Les couches basses ont donc un indice plus grand que les couches hautes. Les réfractions successives d'un rayon oblique aux interfaces fictives des couches ont pour limite une trajectoire courbe, **concave vers les indices élevés**. Un rayon passant au voisinage du limbe terrestre est ainsi rabattu vers l'intérieur de l'ombre.

Ce n'est pas le simple fait que $n$ diffère de 1 qui courbe la trajectoire à l'intérieur de l'air : une propagation en milieu homogène y serait rectiligne. C'est la **variation spatiale** de $n$ qui importe.

### Q25
> [!INDICATION]
> La quantité sous la racine serait nulle si l'on remplaçait immédiatement les deux rayons par $R_T$. Isoler leur petite différence avant d'approximer les autres facteurs.

> [!INDICATION]
> Pour différencier la densité, l'écrire en prenant $Z_0$, et non le sol, comme origine de la variation d'altitude.

#### Solution

Les identités exactes sont $r-r_0=u$ et $r+r_0=2R_T+Z+Z_0$. Par conséquent,

$$\sqrt{\frac{r^2}{r_0^2}-1}=\frac{\sqrt{u(2R_T+Z+Z_0)}}{R_T+Z_0}.$$

Au voisinage de la Terre, on peut négliger les altitudes devant le rayon dans la somme et au dénominateur, mais on conserve $u$ au numérateur. Il reste

$$\boxed{\sqrt{\frac{r^2}{r_0^2}-1}\simeq\sqrt{\frac{2u}{R_T}}.}$$

La longueur d'onde est fixe pour chaque rayon ; on différencie alors $n=1+\varepsilon\rho_a/\rho_a(0)$ à $\varepsilon$ constant :

$$\mathrm dn=\frac{\varepsilon}{\rho_a(0)}\,\mathrm d\rho_a.$$

Enfin, $\rho_a(Z_0+u)=\rho_a(Z_0)e^{-u/H_c}$. Sa différentielle est

$$\boxed{\mathrm d\rho_a=-\frac{\rho_a(Z_0)}{H_c}e^{-u/H_c}\,\mathrm du.}$$

En allant vers les hautes altitudes, $\mathrm du>0$, tandis que $\mathrm dn<0$. Cette opposition de signes fixe le sens des bornes à la question suivante.

### Q26
> [!INDICATION]
> Associer à chacune des bornes en indice, $1$ et $n_0$, une borne en altitude. Ne pas ajouter un deuxième facteur d'aller-retour à la formule fournie.

> [!INDICATION]
> Rendre la variable d'intégration sans dimension pour reconnaître exactement l'intégrale donnée.

#### Solution

Le facteur géométrique inverse sous l'intégrale devient $\sqrt{R_T/(2u)}$. À la borne $n=1$, on est hors atmosphère, donc $u\to+\infty$ ; à $n=n_0$, on est au point le plus bas du rayon, donc $u=0$. L'inversion de ces bornes compense le signe négatif de $\mathrm dn/\mathrm du$.

Comme $\rho_a(Z_0)/\rho_a(0)=e^{-Z_0/H_c}$, la déviation positive s'écrit

$$\theta_d\simeq2\varepsilon e^{-Z_0/H_c}\frac{1}{H_c}\sqrt{\frac{R_T}{2}}\int_0^\infty u^{-1/2}e^{-u/H_c}\,\mathrm du.$$

En posant $u=H_cv$, on obtient

$$\int_0^\infty u^{-1/2}e^{-u/H_c}\,\mathrm du=\sqrt{H_c}\int_0^\infty v^{-1/2}e^{-v}\,\mathrm dv=\sqrt{\pi H_c}.$$

On peut donc séparer la dépendance en altitude de la dépendance chromatique :

$$\boxed{\theta_d(Z_0,\lambda)\simeq\Theta(Z_0)\varepsilon(\lambda),\qquad \Theta(Z_0)=e^{-Z_0/H_c}\sqrt{\frac{2\pi R_T}{H_c}}.}$$

$\Theta$ est sans dimension, comme doit l'être un angle exprimé en radians. L'exponentielle montre qu'un rayon haut placé est peu dévié. Pour les rayons non arrêtés par le sol, **le maximum est atteint à la limite rasante $Z_m=0$**.

### Q27
> [!INDICATION]
> Comparer les deux rayons à altitude minimale fixée. Quel terme de la loi d'indice disparaît dans la soustraction ?

#### Solution

La fonction $\Theta(Z_0)$ est identique pour les deux rayons. Dans $\varepsilon(\lambda)=a+\lambda_r^2/\lambda^2$, la constante $a$ est indépendante de la longueur d'onde. Pour $\lambda_2=\lambda+\Delta\lambda$ et $\lambda_1=\lambda$, la différence finie s'écrit dans l'approximation de Q26

$$\Delta\theta_d\simeq\Theta(Z_0)\lambda_r^2\left(\frac{1}{\lambda_2^2}-\frac{1}{\lambda_1^2}\right).$$

Si l'on demande l'expression différentielle, la dérivée de $\lambda^{-2}$ vaut $-2\lambda^{-3}$, d'où

$$\boxed{\Delta\theta_d\simeq-2\Theta(Z_0)\left(\frac{\lambda_r}{\lambda}\right)^2\frac{\Delta\lambda}{\lambda}.}$$

Cette dernière expression est du premier ordre ; pour un grand intervalle spectral, la différence finie évite la linéarisation. Le signe indique qu'un rayon bleu est un peu **plus** dévié qu'un rayon rouge. Le sujet fournit l'estimation $|\Delta\theta_d|\simeq0{,}25'$ à comparer à environ $70'$ de déviation maximale. On peut donc négliger la séparation angulaire des couleurs pour la construction en Q28.

> [!PIEGE]
> La minute d'arc vaut un soixantième de degré. Surtout, « déviation presque indépendante de la couleur » ne signifie pas « transmission indépendante de la couleur » : Q23 montre précisément le contraire.

### Q28
> [!INDICATION]
> Commencer par un rayon provenant du centre du Soleil et passant près du bord terrestre. Dessiner la direction qu'il doit prendre après sa déviation pour rencontrer $N$.

> [!INDICATION]
> Remplacer ensuite le centre solaire ponctuel par un disque. Pour éclairer $N$, faut-il que toutes les directions du disque conviennent ?

#### Solution

Prenons le bord supérieur de la Terre sur une coupe par l'axe. On assimile le point de passage $A$ à un point situé à la hauteur $R_T$ au-dessus de cet axe. La très petite correction due à l'altitude atmosphérique est négligeable à cette échelle.

```text
incident central → → A · · · · · · · · → parallèle à ST
                     │ ╲  déviation vers le bas
                  RT │   ╲
                     │     ↘
axe ST ───────────── T ───── N
```

La direction sortante requise est $AN$. Son angle avec l'horizontale vaut, en valeur absolue, $\arctan(R_T/r_L)\simeq\theta_T=57'$. Pour un rayon incident de direction centrale, il suffit donc d'une déviation de $57'$ ; cette valeur est accessible puisque la déviation varie continûment de presque zéro à $70'$.

Pour préciser le rôle de la taille du Soleil, donnons un angle incident signé $\alpha$, positif vers le haut. Le disque solaire fournit $-\theta_S\le\alpha\le\theta_S$. La direction finale étant à $-57'$, la déviation requise vers le bas vaut $\alpha+\theta_T$. D'où l'intervalle

$$[\theta_T-\theta_S,\ \theta_T+\theta_S]=[41',73'].$$

**Cet intervalle recoupe largement celui des déviations disponibles : la lumière solaire peut atteindre $N$.** Le bord du Soleil qui demanderait $73'$ pour ce passage ne convient pas, mais une seule famille de directions transmises suffit à éclairer le point. La construction répond à une question de trajet, pas encore à une question de puissance reçue.

### II.F. — Prévision du spectre de la lumière reçue par la Lune

### Q29
> [!INDICATION]
> Les ordonnées des deux graphiques n'ont pas les mêmes unités. Quelle opération, effectuée à longueur d'onde identique, restitue un éclairement spectral ?

> [!INDICATION]
> Dans la densité optique, comparer la contribution moléculaire à deux longueurs d'onde du visible ; distinguer cette comparaison de celle des déviations.

#### Solution

À gauche de la figure 12, il faut lire $S_\lambda$, en $\mathrm{W\,m^{-2}\,nm^{-1}}$. À droite, on lit $\mathcal T_\lambda=\exp[-d_o(\lambda)]$, nombre sans dimension. Une fraction $\mathcal T_\lambda$ de l'éclairement initial de cette couleur est transmise dans le modèle, d'où

$$\boxed{S_{\lambda,N}=S_\lambda\mathcal T_\lambda.}$$

La construction point par point commence par exemple avec le tableau ci-dessous. L'indice numérique y est la longueur d'onde en nm.

| Abscisse (nm) | Lecture à gauche | Lecture à droite | Ordonnée à reporter |
|---:|---|---|---|
| 400 | $S_{400}$ | $\mathcal T_{400}$ | $S_{400}\mathcal T_{400}$ |
| 500 | $S_{500}$ | $\mathcal T_{500}$ | $S_{500}\mathcal T_{500}$ |
| 600 | $S_{600}$ | $\mathcal T_{600}$ | $S_{600}\mathcal T_{600}$ |
| 700 | $S_{700}$ | $\mathcal T_{700}$ | $S_{700}\mathcal T_{700}$ |

Il faudrait ajouter des points dans les zones de variation rapide, puis relier les produits sur des axes en nm et en $\mathrm{W\,m^{-2}\,nm^{-1}}$. L'extrait restitue les graduations mais pas les valeurs des courbes : une graduation de $0{,}20$ sur un axe, par exemple, n'est pas une transmission mesurée à une longueur d'onde particulière.

**La conclusion physique reste accessible.** Pour un même trajet, la contribution moléculaire à $d_o$ est proportionnelle à $\omega^4$, donc à $\lambda^{-4}$. À 400 nm, elle est environ $(700/400)^4\simeq9$ fois celle à 700 nm. Ce rapport porte sur la **densité optique moléculaire**, pas directement sur le flux ; la transmission, exponentielle décroissante de $d_o$, défavorise fortement le bleu. Les poussières réduisent aussi le flux, sans sélectionner une couleur dans le modèle. La Lune renvoie donc vers l'observateur une lumière appauvrie en bleu : **elle apparaît rougeâtre ou cuivrée**, sans que cela exige une lumière monochromatique.

## Bilan

Trois vérifications permettent de retrouver l'essentiel du raisonnement :

1. **Quelle est l'échelle de temps ?** Pour le sonogramme, $T_a$ fixe la résolution ; pour la date de l'écho, il faut le temps d'aller-retour ; pour sa hauteur, il faut la *différence* entre deux temps de retour. Ces trois temps n'ont pas le même rôle.
2. **Quelle approximation conserve la grandeur cherchée ?** En Q10 comme en Q25, soustraire deux longueurs après les avoir rendues égales détruirait l'information. On isole d'abord la petite différence par une identité exacte.
3. **Suit-on un rayon ou son énergie ?** Le gradient d'indice détermine où le rayon arrive. Le bilan de puissance détermine quelle fraction de chaque couleur subsiste à l'arrivée. C'est l'association de ces deux résultats, et non une forte dispersion du rouge, qui explique la Lune cuivrée.
