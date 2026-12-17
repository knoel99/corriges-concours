# Mines-Ponts PC — Physique 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi un escalier renvoie-t-il un écho dont on peut suivre la mélodie ? Pourquoi voit-on encore la Lune quand le disque solaire lui est entièrement caché par la Terre ? Ces deux questions organisent l'épreuve « Au temps des Mayas ».

- **Partie I, Q1 à Q14.** On apprend à lire un sonogramme, puis on en construit un à partir des seules dimensions de l'escalier. L'étape décisive est de faire la différence entre le temps de retour d'une marche et l'intervalle de temps qui sépare deux retours.
- **Partie II, Q15 à Q29.** Après avoir testé l'hypothèse de la diffraction, on étudie une atmosphère dont la densité varie avec l'altitude. Elle infléchit les rayons solaires et modifie leur spectre. Les outils sont l'hydrostatique, les ondes électromagnétiques planes, un bilan de puissance et un calcul de déviation dans l'approximation d'une atmosphère mince.

**Organisation possible des trois heures, sans calculatrice :** environ 1 h 10 pour la partie I, 1 h 40 pour la partie II et 10 minutes pour vérifier les ordres de grandeur et les tracés. Les retards de propagation (Q6–Q9) et les questions de cours Q17–Q23 peuvent être abordés même si une lecture graphique a posé problème. Le calcul le plus délicat est celui de Q25–Q26 : mieux vaut y écrire explicitement les bornes que tenter de retrouver le signe à la fin.

Dans la version textuelle fournie, plusieurs figures ont perdu leurs tracés. Le guide précise ce qu'il faudrait mesurer sur l'original. En revanche, tout le sonogramme théorique de l'écho peut être reconstitué sans la figure 7 ni la feuille réponse.

## Partie I — Écho de la grande pyramide de Chichén Itzá

### I.A — Sonogramme

Un **spectre** donne des amplitudes en fonction de la fréquence. Un **sonogramme** juxtapose des spectres pris à des dates successives : la position horizontale repère la date, la position verticale la fréquence et, dans la version complète, le niveau de gris l'amplitude.

### Q1
> [!INDICATION]
> Repérer ce qui se lit sur l'axe horizontal et ce qui se lit sur l'axe vertical. Pour éliminer le niveau de référence inconnu des décibels, comparer les deux pics.

> [!INDICATION]
> Le microphone délivre une tension : l'ordonnée est un niveau d'amplitude, non un niveau de puissance.

#### Solution

Le pic fondamental se lit en projetant le sommet de la première raie sur l'axe des fréquences. Si son abscisse est lue en kHz, on la multiplie par $10^3$ pour exprimer $f_1$ en Hz.

Pour les ordonnées, introduisons une amplitude de référence $a_{\mathrm{ref}}$. Le niveau de la raie $i$ est $L_i=20\log_{10}(a_i/a_{\mathrm{ref}})$. La soustraction supprime la référence :

$$L_2-L_1=20\log_{10}\!\left(\frac{a_2}{a_1}\right).$$

L'amplitude demandée est donc

$$\boxed{a_2=(100\,\mathrm{mV})\,10^{-(L_1-L_2)/20}}$$

Chaque baisse de $10\,\mathrm{dB}$ divise l'amplitude par $10^{0{,}5}\simeq3{,}16$. Le résultat doit bien être inférieur à $100\,\mathrm{mV}$ si le deuxième pic est plus bas. Dans l'extraction, les légendes des pics ne donnent pas la position de leurs sommets : on ne peut fixer ni $f_1$ ni la baisse effective en dB.

> [!PIEGE]
> Une graduation « −50 » n'est pas en elle-même le niveau d'une raie. Et soustraire les niveaux donne un **rapport** d'amplitudes après conversion, pas une différence de tensions.

### Q2
> [!INDICATION]
> Séparer deux choix expérimentaux : à quelle cadence prendre des échantillons, et pendant combien de temps en prendre pour calculer un spectre ?

#### Solution

La cadence doit être choisie à partir de la **plus haute fréquence présente**, ici $f_2$, abscisse du second pic. Le seuil théorique de Nyquist-Shannon vaut

$$\boxed{f_{e,\min}=2f_2}$$

Pour deux harmoniques de rangs 1 et 2, c'est $4f_1$. On prend une cadence strictement supérieure si l'on veut éviter le cas limite d'une sinusoïde échantillonnée exactement deux fois par période. La valeur numérique du seuil pour ce son nécessite la figure 3 lisible. La borne d'affichage $3{,}5\,\mathrm{kHz}$ de Q3 ne doit pas être identifiée à une fréquence de raie.

La durée, elle, se déduit de la résolution annoncée :

$$\boxed{T_a=(\Delta f)^{-1}=10^{-2}\,\mathrm s}$$

Il faut donc une acquisition de **10 ms** pour espacer les fréquences du spectre de $100\,\mathrm{Hz}$.

### Q3
> [!INDICATION]
> Imaginer un quadrillage. Quelle est la largeur temporelle d'une colonne ? Quelle est la hauteur fréquentielle d'une case de cette colonne ?

#### Solution

Pour fabriquer la colonne numéro $n$, on ne conserve que le signal compris entre $nT_a$ et $(n+1)T_a$. Les données des autres colonnes ne participent pas à ce spectre. C'est donc **$T_a$ et non $\tau$** qui détermine $\Delta f=1/T_a$.

En supposant les divisions entières, les dimensions du quadrillage sont :

$$\begin{aligned}
N_t&=\tau/T_a,\\
N_f&=f_M/\Delta f.
\end{aligned}$$

D'où $N_tN_f=f_M\tau$. Numériquement, $500\,\mathrm{ms}$ contiennent 50 fenêtres de $10\,\mathrm{ms}$ ; $3\,500\,\mathrm{Hz}$ contiennent 35 bandes de $100\,\mathrm{Hz}$. Le diagramme compte **$50\times35=1\,750$ pixels**. On compte les rectangles, pas les lignes qui les délimitent.

> [!METHODE]
> À durée totale fixée, doubler la durée d'une fenêtre divise le nombre de colonnes par deux, mais double le nombre de bandes fréquentielles. Le nombre de cases est conservé ; leur forme change.

### Q4
> [!INDICATION]
> Comparer l'échelle d'évolution du son à la durée d'une fenêtre. Pour préciser le critère, calculer le glissement de fréquence pendant une seule fenêtre.

> [!INDICATION]
> À chaque date, quel rapport doit rester constant entre la fréquence d'un harmonique et celle du fondamental ?

#### Solution

Pour décrire la descente par une succession de spectres locaux, il faut tout d'abord **$T_a\ll\tau_d$**. On peut préciser ce que signifie « local » sur l'axe fréquentiel. La pente du fondamental a pour valeur absolue $f_1/\tau_d$ ; pendant une acquisition la fréquence balaie donc une largeur $f_1T_a/\tau_d$. Une condition pour qu'elle n'occupe pas plus d'environ un intervalle de résolution du fait du balayage est

$$\boxed{\tau_d\gtrsim\frac{f_1T_a}{\Delta f}=f_1T_a^2}$$

Une raie plus large peut encore manifester une tendance, mais son ordonnée est moins précise. Inversement, pour **voir** la variation sur l'ensemble du tracé, le glissement total doit être discernable devant $\Delta f$ ; il vaut ici $f_1/2$.

Pour tracer, on met le temps en abscisse de $0$ à $\tau_d/2$. Le fondamental suit la droite $f'_1(t)=f_1(1-t/\tau_d)$. La fréquence de la deuxième harmonique vaut $2f'_1(t)$ à chaque instant. Il suffit donc de joindre les points de chaque ligne :

| Segment | Point initial $(t,f)$ | Point final $(t,f)$ |
|---|---|---|
| Fondamental | $(0,f_1)$ | $(\tau_d/2,f_1/2)$ |
| Rang 2 | $(0,2f_1)$ | $(\tau_d/2,f_1)$ |

Si l'autre harmonique est repéré sur un spectre par sa fréquence initiale $f_2$ plutôt que par son rang, il suffit de le tracer de $(0,f_2)$ à $(\tau_d/2,f_2/2)$. Les segments ne sont pas parallèles : **c'est le rapport des ordonnées, non leur différence, qui est constant.**

### Q5
> [!INDICATION]
> Effectuer deux lectures distinctes : une projection sur l'axe du temps pour la durée, puis une coupe verticale à la date prescrite pour les fréquences.

#### Solution

La durée est la différence entre la date où cesse la trace du chant et celle où elle commence. Ce n'est pas nécessairement toute la largeur du sonogramme. Ensuite, sur la verticale à $140\,\mathrm{ms}$, on relève les fréquences des bandes du chant. Pour une série harmonique de fondamental $f_{q,1}$, les ordonnées sont

$$\boxed{f_{q,i}=i f_{q,1}}$$

Si le fondamental est peu marqué, l'espacement entre deux rangs **consécutifs** permet de le retrouver. Il faut ensuite ne citer que les rangs effectivement visibles à la date demandée. Aucune bande ni échelle de la figure 5 n'est reproduite dans le texte : les valeurs de $\tau_q$, de $f_{q,1}$ et la liste des rangs ne peuvent en être tirées.

### I.B — Diffraction du son par une marche de l'escalier

La diffraction est ici modélisée simplement : chaque arête renvoie vers $S$ une copie du signal reçu, multipliée par un même facteur. La géométrie agit par les retards, et non par une loi d'amplitude en fonction de la distance.

### Q6
> [!INDICATION]
> Se demander à quel instant le signal observé maintenant à l'arête a quitté les mains. Refaire le raisonnement pour le trajet de retour.

#### Solution

Un signal produit en $S$ à la date $t_{\mathrm e}$ passe en $S_n$ à la date $t_{\mathrm e}+d_n/c_s$. On en déduit l'onde incidente en $S_n$ à une date imposée $t$ :

$$\boxed{\psi(S_n,t)=s\!\left(t-\frac{d_n}{c_s}\right)}$$

À l'arête, l'onde retour est $\kappa$ fois l'onde incidente. Pour obtenir sa valeur en $S$, il faut prendre sa valeur à l'arête **un temps $d_n/c_s$ plus tôt**. La contribution de cette marche est donc

$$\boxed{\psi'_n(S,t)=\kappa s\!\left(t-\frac{2d_n}{c_s}\right)}$$

Le signal complet s'obtiendrait par addition des contributions présentes à la date considérée. Aucun facteur de décroissance géométrique n'est à ajouter dans le modèle imposé.

### Q7
> [!INDICATION]
> Remplacer le temps dans le cosinus du signal émis par le temps retardé. Distinguer ce qui multiplie le cosinus de son argument.

#### Solution

À la pulsation $\omega$, la contribution reçue est $\kappa s_m\cos[\omega(t-2d_n/c_s)]$. On lit l'argument :

$$\boxed{\phi'_n(t)=\omega t-\frac{2\omega d_n}{c_s}\pmod{2\pi}}$$

Si $\kappa$ était négatif et que l'on choisissait de représenter chaque onde avec une amplitude positive, il faudrait ajouter $\pi$ à la phase. Ce déphasage serait commun à toutes les marches et ne modifierait pas les interférences.

### I.C — Superposition constructive en S

### Q8
> [!INDICATION]
> Écrire les phases de deux retours **au même point et à la même date**. Respecter l'ordre de la différence demandé dans le sujet.

#### Solution

Le terme $\omega t$ est identique pour les deux marches. La marche la plus éloignée a le retard le plus grand, donc la phase retardée la plus petite. Avec la convention « rang $n$ moins rang $n+1$ », on trouve

$$\boxed{\Delta\phi'_n=\frac{2\omega}{c_s}(d_{n+1}-d_n)}$$

On peut le lire comme le produit de la pulsation par l'écart des temps de retour. La différence ne dépend plus du temps.

### Q9
> [!INDICATION]
> De combien de périodes peut-on décaler une sinusoïde sans changer son état de vibration ? Appliquer cette condition à l'écart des temps de retour.

#### Solution

Posons $\delta t_n=2(d_{n+1}-d_n)/c_s$. Pour que les deux retours de fréquence $\nu$ s'ajoutent en phase, il faut que leur décalage représente un nombre entier de périodes : $\nu\,\delta t_n=m$. De façon équivalente, l'écart de phase vaut $2\pi m$. D'où

$$\boxed{\nu_m=\frac{m}{\delta t_n}=\frac{m c_s}{2(d_{n+1}-d_n)}}$$

Pour le son, on garde les valeurs positives situées dans le domaine audible. La série est harmonique bien que le clap émis ait un spectre continu : c'est la **sélection par les différences de marche** qui produit les rangs entiers dans ce modèle.

> [!PIEGE]
> $2d_n/c_s$ donne la date d'un retour. C'est l'inverse de la **différence entre deux** de ces dates qui donne la fréquence fondamentale, pas l'inverse de la date d'arrivée.

### Q10
> [!INDICATION]
> Dessiner le triangle rectangle de sommets $S$, $S_n$ et la projection au sol de $S_n$. Ne pas oublier le recul horizontal de l'arête quand $n$ augmente.

> [!INDICATION]
> Au lieu de soustraire deux racines proches, multiplier leur différence par leur somme. N'utiliser l'approximation de l'énoncé qu'après ce calcul.

#### Solution

À la marche $n$, on a gagné $nb$ en hauteur et parcouru $nb$ horizontalement depuis le pied. La distance à l'auditeur vérifie

$$d_n^2=(a+nb)^2+n^2b^2.$$

La racine positive donne $d_n$. La forme développée $a^2+2abn+2b^2n^2$ est utile pour passer à l'indice suivant :

$$\begin{aligned}
d_{n+1}^2-d_n^2
&=2ab+2b^2[(n+1)^2-n^2]\\
&=2b[a+(2n+1)b].
\end{aligned}$$

Ceci est **exact**. La différence des distances se déduit maintenant de la différence des carrés :

$$d_{n+1}-d_n\simeq\frac{b[a+(2n+1)b]}{d_n}.$$

En reportant dans Q9 pour $m=1$, on reconnaît l'écriture demandée :

$$\boxed{\nu_1\simeq\frac{c_s}{2ab}\,g(n)d_n}$$

$$\boxed{g(n)=\frac{a}{a+(2n+1)b}}$$

> [!PIEGE]
> $b$ est petit devant $a$, mais $nb$ ne l'est pas nécessairement : au sommet, $Nb$ approche $24\,\mathrm m$ pour $a=20\,\mathrm m$. Négliger tout le recul de l'escalier supprimerait précisément l'effet recherché.

### Q11
> [!INDICATION]
> Repérer ce que représente la dernière abscisse de la figure 7. En l'absence des points de la figure, quelle donnée géométrique fournit cette même distance ?

#### Solution

La figure 7 porte en abscisse la distance, pas le numéro de la marche. L'abscisse maximale correspond donc au sommet. La géométrie permet d'en retrouver la valeur sans lecture graphique : la hauteur vaut $91\times0{,}263\simeq23{,}9\,\mathrm m$ et la base horizontale du triangle environ $43{,}9\,\mathrm m$. L'hypoténuse vaut **$d_N\simeq50{,}0\,\mathrm m$**.

L'origine des temps est le clap. L'aller-retour le plus court mesure $2a=40\,\mathrm m$ ; le plus long environ $100\,\mathrm m$. Il vient

$$\begin{aligned}
t_1&=\frac{2a}{c_s}\simeq0{,}118\,\mathrm s,\\
t_N&=\frac{2d_N}{c_s}\simeq0{,}294\,\mathrm s,\\
t_N-t_1&=\frac{2(d_N-a)}{c_s}\simeq0{,}177\,\mathrm s.
\end{aligned}$$

La notation $t_1$ désigne ici le **début de l'écho**, le pied étant noté $S_0$ dans le dessin. Si l'on prend l'arête $S_1$ comme première arête sonore, on trouve environ $0{,}119\,\mathrm s$ au lieu de $0{,}118\,\mathrm s$, sans incidence à la précision du problème.

### Q12
> [!INDICATION]
> La figure 7 ne porte pas une fréquence en ordonnée. Identifier le facteur de conversion et son unité avant d'utiliser les deux valeurs extrêmes.

#### Solution

L'ordonnée $g(n)d_n$ est une longueur. Il faut la multiplier par $c_s/(2ab)$, qui a bien la dimension d'une fréquence par mètre. Avec $b$ exprimé en mètres, ce facteur vaut environ $340/10{,}52\simeq32{,}3\,\mathrm{Hz\,m^{-1}}$.

On peut recalculer les deux ordonnées avec Q10. Au départ, pour $n=0$, on trouve $19{,}7\,\mathrm m$. À l'autre extrémité, on utilise $n=90$ puisque la dernière **paire** joint les arêtes 90 et 91 ; on trouve $14{,}7\,\mathrm m$. Les fréquences associées sont donc

$$\begin{aligned}
\nu_1(t_1)&\simeq 6{,}4\times10^2\,\mathrm{Hz},\\
\nu_1(t_N)&\simeq 4{,}8\times10^2\,\mathrm{Hz}.
\end{aligned}$$

Le sens d'évolution se comprend aussi géométriquement : vu de $S$, le déplacement d'une arête à la suivante se fait de plus en plus dans la direction du trajet sonore. Il augmente donc davantage la longueur du trajet et espace davantage les retours.

### Q13
> [!INDICATION]
> Construire d'abord la courbe de rang 1 en transformant une distance en date et l'ordonnée de la figure 7 en fréquence. Puis déduire les trois autres courbes sans recalculer de distance.

#### Solution

Pour une arête intérieure $S_n$, l'abscisse à placer est $t=2d_n/c_s$. L'ordonnée du fondamental est donnée par Q10. Par exemple, $n=30$ donne $d_{30}\simeq29{,}0\,\mathrm m$, soit $t\simeq171\,\mathrm{ms}$ et $\nu_1\simeq520\,\mathrm{Hz}$. Ce point intérieur est utile : une droite tracée entre les deux points extrêmes donnerait une mauvaise allure.

Voici les coordonnées pour un tracé sur papier, temps en ms et fréquences en kHz. Les **huit croix** sont les points extrêmes demandés :

| Rang | 118 | 171 | 230 | 294 |
|---|---:|---:|---:|---:|
| 1 | $\times\,0{,}64$ | 0,52 | 0,49 | $\times\,0{,}48$ |
| 2 | $\times\,1{,}28$ | 1,04 | 0,98 | $\times\,0{,}95$ |
| 3 | $\times\,1{,}91$ | 1,56 | 1,46 | $\times\,1{,}43$ |
| 4 | $\times\,2{,}55$ | 2,08 | 1,95 | $\times\,1{,}90$ |

On relie chaque ligne du tableau par une courbe lisse qui descend d'abord assez vite puis s'aplatit. Les trois courbes supérieures sont obtenues par multiplication des **ordonnées seules** par 2, 3 et 4. Sur une verticale, l'écart entre deux rangs successifs vaut toujours l'ordonnée du fondamental. Avant $118\,\mathrm{ms}$, il peut y avoir le clap initial mais il n'y a pas encore son écho.

### Q14
> [!INDICATION]
> Séparer la ressemblance du motif temps-fréquence de l'identité des hauteurs. Pour comparer les hauteurs, travailler à rang égal et à des instants homologues du motif.

#### Solution

Le motif théorique dure environ $177\,\mathrm{ms}$. Il comporte une série de bandes dont toutes les fréquences descendent en même temps, avec une pente de plus en plus faible. Ce sont ces caractères et la durée qu'il faut examiner sur le chant du quetzal, en recalant le début des deux motifs si nécessaire.

Vient ensuite une comparaison quantitative distincte. Le fondamental de l'écho descend de $0{,}64$ à $0{,}48\,\mathrm{kHz}$ ; par exemple, à $140\,\mathrm{ms}$ **après le clap**, le modèle donne environ $0{,}56\,\mathrm{kHz}$. La hauteur du chant s'obtient, elle, sur la figure 5, pas en confondant une bande supérieure de l'écho avec le fondamental de l'oiseau. Dans la source fournie, la lecture sur l'oiseau manque : **la ressemblance rapportée à l'oreille n'établit pas que l'écart de fréquence soit négligeable**.

Un oiseau adulte de plus grande taille peut produire un chant plus grave. Si le fondamental du jeune se situe au-dessus de celui de l'écho, une telle baisse peut rapprocher les deux hauteurs. Sans spectre lisible du jeune ni enregistrement de l'adulte, cette dernière proposition reste conditionnelle.

## Partie II — Couleur de la Lune totalement éclipsée

La présence de lumière et sa couleur posent deux problèmes différents. Avant de calculer un spectre, il faut trouver un mécanisme capable d'amener de la lumière là où l'optique géométrique du système sans atmosphère prévoit de l'ombre.

### II.A — Sources de lumière éclairant la Lune

### Q15
> [!INDICATION]
> Sur la photographie, chercher quelle fraction du disque reçoit encore de la lumière solaire directe. S'il y a un bord resté clair, le comparer au sens de progression de la Lune à travers l'ombre.

#### Solution

Dans la chronologie de la figure 8b, la Lune entre dans l'ombre entre les contacts 1 et 2. La partie **avant** du disque est alors déjà dans l'ombre ; la partie restée directement éclairée se trouve du côté d'où vient la Lune. Entre 2 et 3, le disque entier est dans l'ombre : c'est la totalité, même si le disque reste visible. Entre 3 et 4, c'est au contraire la partie **avant** qui retrouve la lumière directe.

Il faut donc orienter le cliché à l'aide de ses repères, dont la direction du zénith, puis examiner la position du limbe éclairé par rapport au mouvement. Or l'extrait garde l'inscription « Direction du zénith », mais pas le disque photographié. **L'intervalle correspondant effectivement au cliché est indéterminable.** Une photographie prise « lors de l'éclipse totale » peut aussi en montrer l'entrée ou la sortie.

### Q16
> [!INDICATION]
> Former l'angle de diffraction avec une longueur d'onde visible et le diamètre de l'obstacle équivalent. Passer ensuite d'un angle à une longueur dans le plan lunaire.

#### Solution

L'énoncé autorise l'estimation par une ouverture circulaire de même diamètre que la Terre. Pour $\lambda\simeq500\,\mathrm{nm}$ et $D=2R_T\simeq1{,}27\times10^7\,\mathrm m$, elle donne

$$\theta_d\sim\frac{\lambda}{D}\simeq4\times10^{-14}\,\mathrm{rad}.$$

L'angle est si petit que le rayon caractéristique de la figure à la distance lunaire est simplement $a_d\sim r_L\theta_d$, soit environ $1{,}5\times10^{-5}\,\mathrm m$. Avec le facteur $1{,}22$ correspondant au premier minimum circulaire, on obtiendrait environ $1{,}9\times10^{-5}\,\mathrm m$. Que l'on parle du rayon ou du diamètre, c'est **une échelle micrométrique, et non une échelle comparable aux milliers de kilomètres du disque lunaire**.

Cette diffraction ne peut rendre compte de l'éclairement observé. En l'absence d'atmosphère, on pourrait encore invoquer les étoiles autres que le Soleil et la lumière réfléchie par les planètes ; elles sont beaucoup trop faibles. Le clair de Terre ordinaire n'est pas une bonne explication : c'est sa face nocturne que la Terre présente ici à la Lune.

### II.B — Modèle d'atmosphère isotherme

### Q17
> [!INDICATION]
> L'équilibre vertical relie un gradient de pression à la masse volumique. Quelle autre loi permet d'éliminer la pression à température fixée ?

#### Solution

L'axe $Z$ est dirigé vers le haut et la pesanteur vers le bas. La pression diminue avec $Z$ :

$$\frac{dP}{dZ}=-\rho_a g.$$

Pour l'air assimilé à un gaz parfait, $P=\rho_a RT/M_a$. La température étant supposée constante, on peut dériver cette relation en ne dérivant que $\rho_a$. L'équation devient

$$\frac{d\rho_a}{\rho_a}=-\frac{M_a g}{RT}\,dZ.$$

L'intégrale entre le sol et l'altitude $Z$ donne le profil :

$$\boxed{\rho_a(Z)=\rho_a(0)e^{-Z/H_c}}$$

$$\boxed{H_c=\frac{RT}{M_ag}\simeq8{,}6\times10^3\,\mathrm m}$$

Pour le calcul, $RT$ vaut environ $8{,}31\times293\simeq2{,}44\times10^3\,\mathrm{J\,mol^{-1}}$ et $M_a g$ environ $0{,}284\,\mathrm{N\,mol^{-1}}$. Leur quotient est bien une longueur. Une élévation de $H_c$ divise la masse volumique, et aussi la pression dans ce modèle, par $e$.

> [!PIEGE]
> La loi des gaz parfaits utilise une température absolue. Introduire 20 au lieu de 293, ou 29 au lieu de 0,029 pour la masse molaire en unités SI, change entièrement l'échelle de hauteur.

### Q18
> [!INDICATION]
> Faire deux calculs indépendants au sommet : une prédiction à partir du sol et une estimation à partir des mesures locales. La comparaison d'une seule grandeur ne valide pas toutes les hypothèses.

#### Solution

Au sol, $1\,\mathrm{bar}=10^5\,\mathrm{Pa}$. La masse volumique déduite de la loi des gaz parfaits vaut

$$\rho_a(0)=\frac{10^5\times0{,}029}{8{,}31\times293}\simeq1{,}19\,\mathrm{kg\,m^{-3}}.$$

Le sommet est un peu plus haut qu'une hauteur caractéristique : $Z_E/H_c\simeq1{,}03$. Il y reste environ $0{,}36$ fois la densité du sol, d'où **$\rho_a(Z_E)\simeq0{,}42\,\mathrm{kg\,m^{-3}}$**. L'approximation $e^{-1}\simeq1/3$ proposée dans le sujet conduit, de manière suffisante, à environ $0{,}4\,\mathrm{kg\,m^{-3}}$.

La pression prévue est voisine de $356\,\mathrm{hPa}$ au lieu des $321\,\mathrm{hPa}$ observés. En lisant la température du sommet comme $-23\,^\circ\mathrm C$, soit environ $250\,\mathrm K$, la loi des gaz parfaits donne sur place

$$\rho_{\mathrm{obs}}\simeq\frac{32\,100\times0{,}029}{8{,}31\times250}\simeq0{,}45\,\mathrm{kg\,m^{-3}}.$$

**Le modèle est utile pour estimer la densité, pas pour décrire le profil thermique.** La température du sommet est alors très différente de celle du sol. Le signe de la température n'apparaît pas dans le texte extrait : si l'on conserve littéralement $+23\,^\circ\mathrm C$, on trouve $0{,}38\,\mathrm{kg\,m^{-3}}$. L'ordre de grandeur reste correct ; avec cette lecture, ce n'est plus le contraste entre les deux températures qui permet de critiquer le modèle.

### II.C — Onde électromagnétique incidente

### Q19
> [!INDICATION]
> Choisir une phase constante qui se déplace vers les $x$ croissants. Utiliser ensuite l'orientation du trièdre formé par la propagation, le champ électrique et le champ magnétique.

#### Solution

Avec $k=\omega/c$, les points de phase $\omega t-kx$ constante avancent à la vitesse $c$ vers $+x$. Il n'y a pas de constante de phase à ajouter. La polarisation impose

$$\mathbf E(x,t)=E_m\cos(\omega t-kx)\,\mathbf e_y.$$

Pour une onde plane progressive dans le vide, $\mathbf B=\mathbf e_x\times\mathbf E/c$. Comme $\mathbf e_x\times\mathbf e_y=\mathbf e_z$,

$$\boxed{\mathbf B(x,t)=\frac{E_m}{c}\cos(\omega t-kx)\,\mathbf e_z}$$

On a donc $B_m=E_m/c$. Pour faire **un même graphique** malgré les unités différentes, on gradue l'ordonnée en $E_y/E_m$ et $B_z/B_m$. À l'instant choisi, on place les points suivants et on les joint par un cosinus, répété de période $\lambda=2\pi/k$ :

| Abscisse $x$ | $ct$ | $ct+\lambda/4$ | $ct+\lambda/2$ | $ct+3\lambda/4$ | $ct+\lambda$ |
|---|---:|---:|---:|---:|---:|
| $E_y/E_m$ | 1 | 0 | −1 | 0 | 1 |
| $B_z/B_m$ | 1 | 0 | −1 | 0 | 1 |

Les courbes normalisées coïncident. L'orthogonalité des **directions des champs** ne correspond pas à un déphasage de leurs composantes.

### Q20
> [!INDICATION]
> Calculer d'abord le flux d'énergie instantané. Quelle moyenne temporelle permet de le relier à l'intensité annoncée ?

#### Solution

Le vecteur de Poynting dans le vide est $\mathbf R=\mathbf E\times\mathbf B/\mu_0$. Le produit vectoriel est dirigé vers $+x$, car $\mathbf e_y\times\mathbf e_z=\mathbf e_x$. Les deux champs ont le même facteur sinusoïdal :

$$\boxed{\mathbf R(x,t)=\frac{E_m^2}{\mu_0c}\cos^2(\omega t-kx)\,\mathbf e_x}$$

La moyenne de $\cos^2$ sur une période vaut $1/2$. En identifiant l'intensité $I_0$ à la puissance moyenne par unité de surface normale à la propagation, on en déduit

$$E_m=\sqrt{2\mu_0 c I_0}.$$

Avec la valeur arrondie de $\mu_0$ fournie dans le sujet, le nombre sous la racine vaut environ $6\times10^5$ en unités SI. Ainsi **$E_m\simeq8\times10^2\,\mathrm{V\,m^{-1}}$**, soit un ordre de grandeur de $10^3\,\mathrm{V\,m^{-1}}$.

### II.D — Transfert du rayonnement solaire à travers l'atmosphère terrestre

### Q21
> [!INDICATION]
> Passer de la masse d'un mètre cube d'air à sa quantité de matière, puis à son nombre de molécules.

#### Solution

Le rapport $\rho_a/M_a$ est une quantité de matière **par unité de volume**, en $\mathrm{mol\,m^{-3}}$. Chaque mole contient $N_A$ molécules. La densité en nombre cherchée est donc

$$\boxed{\eta_a(x)=N_A\frac{\rho_a(x)}{M_a}}$$

Elle s'exprime en $\mathrm{m^{-3}}$. Il faut utiliser la même unité de masse pour $\rho_a$ et pour $M_a$.

### Q22
> [!INDICATION]
> Prendre une tranche de section finie. Compter les molécules et les poussières dans cette tranche avant de multiplier par les puissances individuelles.

> [!INDICATION]
> C'est la puissance **du faisceau transmis** que l'on suit. Une puissance diffusée hors de ce faisceau en est retranchée, même si elle existe toujours dans d'autres directions.

#### Solution

Soit $A$ la section normale au rayon. La puissance entrante est $AI(x)$ et la puissance sortante $AI(x+dx)$. Au premier ordre, la tranche contient $\eta_a(x)A\,dx$ molécules et $\eta_p(x)A\,dx$ poussières. La puissance manquant à la sortie est la somme des puissances retirées par ces deux populations :

$$A[I(x)-I(x+dx)]=[\eta_a(x)P_a+\eta_p(x)P_p]A\,dx+o(dx).$$

On évalue les puissances individuelles avec l'intensité locale $I(x)$, non avec l'intensité avant l'entrée dans l'atmosphère. La section s'élimine. En introduisant le coefficient d'extinction

$$\alpha_\omega(x)=k_a\left(\frac{\omega}{\omega_0}\right)^4\eta_a(x)+k_p\eta_p(x),$$

on obtient la relation cherchée :

$$\boxed{I(x+dx)=I(x)[1-\alpha_\omega(x)\,dx]+o(dx)}$$

> [!METHODE]
> Une vérification rapide consiste à regarder $\alpha_\omega\,dx$ : c'est la fraction de puissance perdue sur la tranche. Elle doit être positive et sans dimension. Les constantes $k_a$ et $k_p$ ont donc les dimensions d'une surface.

### Q23
> [!INDICATION]
> Passer du bilan sur une tranche à une équation différentielle. Ne pas sortir les densités de particules de l'intégrale : elles peuvent varier le long du trajet.

#### Solution

Le bilan différentiel donne $dI/dx=-\alpha_\omega(x)I(x)$. En divisant par $I$ puis en intégrant, on trouve

$$\ln\frac{I(x)}{I(0)}=-\int_0^x\alpha_\omega(\xi)\,d\xi.$$

Il s'agit donc d'une atténuation exponentielle $I(x)=I(0)\exp[-d_o(x)]$. La densité optique est

$$\boxed{d_o(x)=k_a\left(\frac{\omega}{\omega_0}\right)^4\int_0^x\eta_a(\xi)\,d\xi+k_p\int_0^x\eta_p(\xi)\,d\xi}$$

Chaque intégrale de densité en nombre représente un nombre de particules **par unité de surface** sur la colonne traversée. Les deux contributions à $d_o$ s'ajoutent ; leurs facteurs de transmission, eux, se multiplient. Seule la contribution moléculaire porte ici la dépendance en fréquence.

### II.E — Réfraction atmosphérique

### Q24
> [!INDICATION]
> Imaginer une succession de couches d'air d'épaisseur de plus en plus petite. Qu'est-ce qui distingue optiquement deux couches voisines ?

#### Solution

La masse volumique décroît avec l'altitude. Or la loi donnée rend $n(Z)-1$ proportionnel à $\rho_a(Z)$ à longueur d'onde fixée. L'air est donc optiquement **inhomogène** : le rayon traverse des régions d'indices différents.

Pour un trajet oblique, les changements de direction que décrirait la loi de Snell-Descartes à des interfaces successives deviennent une courbure continue lorsque les couches sont très minces. Le rayon s'infléchit vers la région de plus fort indice, donc vers les basses altitudes. Ce n'est pas l'atténuation du faisceau qui produit cette déviation.

### Q25
> [!INDICATION]
> Factoriser la différence $r^2-r_0^2$ avant toute approximation. Une simplification trop précoce par $R_T$ ferait disparaître le terme cherché.

> [!INDICATION]
> Réécrire la loi barométrique en prenant $Z_0$, et non le niveau de la mer, comme altitude de départ pour le déplacement $u$.

#### Solution

Sur l'une ou l'autre branche du trajet, $u=Z-Z_0$ est positif ou nul. On part de l'identité $r=r_0+u$. Alors

$$\frac{r^2}{r_0^2}-1=\frac{2u}{r_0}+\frac{u^2}{r_0^2}.$$

Le terme quadratique est petit devant le premier dans les couches atmosphériques utiles. On peut ensuite remplacer $r_0$ par $R_T$ dans le terme restant :

$$\boxed{\sqrt{\frac{r^2}{r_0^2}-1}\simeq\sqrt{\frac{2u}{R_T}}}$$

À longueur d'onde fixée, la différentiation de la loi d'indice donne $dn=\varepsilon\,d\rho_a/\rho_a(0)$. Attention : le dénominateur reste la densité **au sol**. Pour le numérateur, on utilise $\rho_a(Z_0+u)=\rho_a(Z_0)e^{-u/H_c}$, d'où

$$\boxed{d\rho_a=-\frac{\rho_a(Z_0)}{H_c}e^{-u/H_c}\,du}$$

Le signe a un sens physique : lorsque $u$ croît, la densité et l'indice diminuent.

### Q26
> [!INDICATION]
> Traduire séparément les deux bornes de l'intégrale en indice en bornes pour l'altitude relative. Puis rendre l'exposant sans dimension pour retrouver l'intégrale fournie.

#### Solution

L'indice tend vers 1 loin de la Terre, donc $n=1$ correspond à $u\to+\infty$. Au point le plus proche du sol, $n=n_0$ correspond à $u=0$. Lorsqu'on récrit l'intégrale avec des bornes allant de 0 à l'infini, le changement de sens compense le signe négatif de $dn/du$ trouvé à Q25.

Après insertion de l'approximation géométrique et du différentiel de l'indice, on obtient

$$\theta_d\simeq\frac{2\varepsilon}{H_c}\frac{\rho_a(Z_0)}{\rho_a(0)}\sqrt{\frac{R_T}{2}}\int_0^\infty \frac{e^{-u/H_c}}{\sqrt u}\,du.$$

Le rapport des densités vaut $e^{-Z_0/H_c}$. Dans l'intégrale, le changement $v=u/H_c$ fournit un facteur $\sqrt{H_c}$, car $du=H_c\,dv$ tandis que $\sqrt u=\sqrt{H_c}\sqrt v$. Avec l'intégrale donnée, il reste

$$\boxed{\theta_d(Z_0,\lambda)\simeq\varepsilon(\lambda)\sqrt{\frac{2\pi R_T}{H_c}}\,e^{-Z_0/H_c}}$$

Le facteur qui multiplie $\varepsilon$ est la fonction $\Theta(Z_0)$. Elle est sans dimension et strictement décroissante. Parmi les rayons qui ne rencontrent pas le sol, la déviation maximale est atteinte à la limite **$Z_m=0$**.

> [!METHODE]
> Deux contrôles vérifient le calcul : l'angle doit tendre vers zéro quand le rayon passe très haut, et il doit s'annuler si l'indice est partout celui du vide, c'est-à-dire si $\varepsilon=0$.

### Q27
> [!INDICATION]
> Garder fixe le paramètre géométrique $Z_0$. Dans l'expression obtenue, identifier le seul terme qui change quand on change de longueur d'onde.

#### Solution

Écrivons $\varepsilon(\lambda)=a+\lambda_r^2/\lambda^2$, avec $\lambda_r=0{,}42\,\mathrm{nm}$. Le terme constant $a$ disparaît dans la différence. Pour deux longueurs d'onde $\lambda$ et $\lambda+\Delta\lambda$, la différence finie dans le modèle de Q26 est

$$\Delta\theta_d\simeq\Theta(Z_0)\lambda_r^2\left[(\lambda+\Delta\lambda)^{-2}-\lambda^{-2}\right].$$

En différentiant pour estimer la dispersion au voisinage de $\lambda$, on trouve au premier ordre

$$\boxed{\Delta\theta_d\simeq-2\Theta(Z_0)\frac{\lambda_r^2}{\lambda^3}\,\Delta\lambda}$$

Si $\Delta\lambda>0$, la déviation diminue : le rouge est un peu moins dévié que le bleu. La différence finie est à préférer pour un calcul précis sur un large intervalle ; la formule différentielle en fournit une estimation. Le sujet donne une dispersion d'environ un quart de minute d'arc, contre une déviation maximale de 70 minutes d'arc. **On négligera donc la dispersion des trajets, pas la dépendance en couleur de l'atténuation.**

### Q28
> [!INDICATION]
> Faire un dessin au bord supérieur de la Terre. Comparer la direction du rayon qui part vers $N$ d'abord à une incidente parallèle à l'axe, puis à une incidente provenant d'un bord du Soleil.

#### Solution

Au point $P$ voisin du bord terrestre supérieur, la direction émergente $PN$ est inclinée vers le bas. Son angle avec une parallèle à l'axe Soleil-Terre est pratiquement celui sous lequel le rayon terrestre est vu de $N$, soit $57'$. On néglige ici l'altitude atmosphérique devant le rayon terrestre.

```text
rayon incident du bord solaire haut  ↘
rayon incident du centre  → → → → → P · · · · · → parallèle à ST
                                    │ ╲
                                    │   ╲ direction de sortie
                                    │     ╲
axe Soleil-Terre  ───────────────── T ────── N
```

Pour l'incidente issue du centre du disque solaire, presque parallèle à l'axe, la déviation requise est donc voisine de $57'$. Pour une incidente issue du bord solaire **supérieur**, l'inclinaison initiale est déjà de $16'$ vers le bas : la réfraction n'a plus à fournir que $57'-16'=41'$. Pour le bord **inférieur**, elle devrait fournir $57'+16'=73'$.

Or la déviation décroît continûment de $70'$ à une valeur proche de zéro quand l'altitude de passage augmente. **Des déviations de $41'$ ou de $57'$ sont possibles : le point $N$ peut être éclairé.** Il n'est pas nécessaire que, par le même bord de la Terre, tous les points du Soleil puissent éclairer $N$.

> [!PIEGE]
> Comparer uniquement $70'$ à $73'$ et conclure à l'obscurité revient à imposer le trajet le plus exigeant. La question porte sur l'existence de rayons, non sur la transmission de tout le disque solaire.

### II.F — Prévision du spectre de la lumière reçue par la Lune

### Q29
> [!INDICATION]
> Choisir une longueur d'onde et ne plus en changer pendant les deux lectures graphiques. Examiner l'unité du graphe de droite pour savoir comment combiner les ordonnées.

> [!INDICATION]
> Pour expliquer la couleur, comparer les pertes sur le bleu et le rouge dans la loi de Q23. Distinguer une variation de couleur d'un simple assombrissement.

#### Solution

Notons $S_\lambda$ l'éclairement spectral solaire incident et $\mathcal T_\lambda$ la transmission atmosphérique pour la lumière reçue en $N$. Cette dernière est une fraction sans unité. L'ordonnée du spectre transmis est donc le **produit à la même longueur d'onde** :

$$\boxed{S_{\lambda,N}=S_\lambda\mathcal T_\lambda}$$

Voici comment constituer le relevé à reporter sur la feuille réponse :

| $\lambda$ en nm | Lecture à gauche | Lecture à droite | Ordonnée à reporter en $\mathrm{W\,m^{-2}\,nm^{-1}}$ |
|---:|---|---|---|
| 400 | $S_{400}$ | $\mathcal T_{400}$ | $S_{400}\mathcal T_{400}$ |
| 500 | $S_{500}$ | $\mathcal T_{500}$ | $S_{500}\mathcal T_{500}$ |
| 600 | $S_{600}$ | $\mathcal T_{600}$ | $S_{600}\mathcal T_{600}$ |
| 700 | $S_{700}$ | $\mathcal T_{700}$ | $S_{700}\mathcal T_{700}$ |

On relie ensuite les points en tenant compte des variations intermédiaires des deux courbes. L'extrait conserve les axes de la figure 12 mais pas les spectres tracés ; il ne permet pas de remplir le tableau avec des **mesures numériques**.

Le sens du filtrage s'obtient néanmoins par le calcul. À colonne de gaz traversée identique, la partie moléculaire de $d_o$ est proportionnelle à $\omega^4$, donc à $\lambda^{-4}$. À $400\,\mathrm{nm}$, cette contribution est environ $(700/400)^4\simeq9{,}4$ fois celle à $700\,\mathrm{nm}$. Ce rapport concerne les **densités optiques**, pas directement les intensités, puisque la transmission est exponentielle. Le long trajet atmosphérique appauvrit ainsi la lumière en bleu et favorise relativement le rouge. L'absorption grise par les poussières réduit encore la luminosité sans produire par elle-même cette sélection. On attend une **Lune rouge orangé à cuivrée**, non une Lune émettant sa propre lumière rouge.

## Bilan

Trois raisonnements de cette épreuve se transposent à d'autres problèmes :

- **Choisir la bonne durée.** Celle d'une fenêtre fixe la résolution d'un spectre ; celle d'un aller-retour fixe la position d'un écho ; la différence de deux temps de retour fixe les fréquences constructives. Ces trois temps ne jouent pas le même rôle.
- **Simplifier après avoir isolé le petit terme.** Pour l'escalier, on factorise une différence de carrés avant d'approcher la somme des distances. Pour l'atmosphère, on fait apparaître $u=r-r_0$ avant de remplacer $r_0$ par $R_T$.
- **Distinguer direction et puissance.** La réfraction détermine si un rayon peut atteindre la Lune. Le bilan local de puissance puis son intégration déterminent combien de lumière de chaque couleur y arrive. Une réfraction presque achromatique est donc tout à fait compatible avec une Lune fortement rougie.
