# X PC — Physique A 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cf6b632db34d60d8132d699470658d24cc0bda33#diff-93f3882d3c97cc55deec65b2512142745fa5a1679041af927fce7934ce2ec8a4) |

## Présentation du sujet

Une impulsion traverse un nuage de sodium plus court qu’un quart de millimètre. Le détecteur enregistre son maximum plusieurs microsecondes après celui de l’impulsion de référence. Pourtant, à la fréquence choisie, l’article *La lumière ralentie* annonce un indice égal à 1. Comment concilier ces observations ?

L’épreuve comporte **32 questions en quatre heures, sans calculatrice**. L’énoncé réserve environ 30 minutes à la lecture. Pendant cette lecture, repérer les étapes du refroidissement, dessiner les trois niveaux d’énergie et relever ce que mesure chaque figure. Une répartition possible des 210 minutes restantes est la suivante.

| Partie | Questions | Temps | Travail principal |
|---|---|---|---|
| I | Q1 à Q7 | 30 min | Passer de l’échelle d’un photon à celle du nuage froid. |
| II | Q8 à Q19 | 85 min | Établir le système couplé, calculer la réponse forcée et interpréter son profil. |
| III | Q20 à Q25 | 35 min | Relier la puissance absorbée à la transmission de la sonde. |
| IV | Q26 à Q32 | 45 min | Expliquer et mesurer le ralentissement de l’enveloppe. |
| Relecture | Ensemble | 15 min | Contrôler les signes, les largeurs et les unités. |

Le passage délicat se situe entre Q13 et Q19. La seconde équation de Q13 suffit déjà pour traiter le cas central de Q16. En cas de blocage sur le profil complet, les estimations de Q20 et Q21, la dérivation de Q27 et la lecture de Q30 restent accessibles. Un seul chiffre significatif est demandé pour les applications numériques.

## I — Le dispositif expérimental

Le four produit un jet dirigé. Le nuage final, lui, est au repos en moyenne, mais ses atomes restent animés de vitesses aléatoires. La première partie distingue le freinage du jet du refroidissement de cette agitation.

**Rappel de cours.** Un photon de longueur d’onde $\lambda$ dans le vide a une quantité de mouvement de norme $h/\lambda$ dans le sens de propagation. Dans un gaz classique à l’équilibre, chaque terme quadratique de l’énergie cinétique apporte en moyenne $k_BT/2$ par particule.

### Q1

> [!INDICATION]
> Imaginer un atome qui suit les fronts d’onde, puis un atome qui va à leur rencontre. Dans quel cas deux crêtes successives passent-elles plus vite devant lui ?

> [!INDICATION]
> Évaluer la phase de l’onde à la position de l’atome et identifier le coefficient du temps.

#### Solution

Il s’agit de l’**effet Doppler-Fizeau**. On travaille dans le référentiel de la source et on oriente l’axe $z$ dans le sens du faisceau. La composante de vitesse pertinente est $v_\parallel$ selon cet axe. La phase de l’onde est $2\pi\nu(t-z/c)$. Pour une vitesse constante, on y remplace $z$ par $z_0+v_\parallel t$.

$$\varphi_{\mathrm{at}}(t)=2\pi\nu\left(1-\frac{v_\parallel}{c}\right)t-\frac{2\pi\nu z_0}{c}$$

Au premier ordre en $v/c$, le temps de la source convient aussi à l’atome. On lit alors

$$\boxed{\nu_{\mathrm{at}}\simeq\nu\left(1-\frac{v_\parallel}{c}\right)}$$

Un atome qui vient à la rencontre du faisceau a $v_\parallel<0$. Il perçoit une fréquence plus élevée. Dans le nuage, la dispersion des vitesses longitudinales produit donc une dispersion des fréquences perçues.

### Q2

> [!INDICATION]
> Faire un bilan de quantité de mouvement sur un atome pendant un cycle d’absorption et de réémission. Comparer les directions des deux photons.

> [!INDICATION]
> Pour passer de la masse molaire à la masse de l’atome, utiliser la constante d’Avogadro. Pour estimer la longueur d’onde, retrouver dans l’article la couleur de la transition.

#### Solution

Choisissons cette fois l’axe du jet sortant du four. Les photons du faisceau de freinage se propagent en sens inverse. Un photon absorbé communique donc à l’atome une quantité de mouvement longitudinale $-h/\lambda$. Les photons réémis spontanément se répartissent dans toutes les directions. Leurs reculs se compensent en moyenne au cours d’un grand nombre de cycles.

La masse d’un atome et la variation moyenne de sa quantité de mouvement vérifient

$$m_{\mathrm{Na}}=\frac{M}{N_A}$$

$$m_{\mathrm{Na}}(v_f-v_i)=-N\frac{h}{\lambda}$$

La donnée du sujet est la constante de Planck réduite. En utilisant $h=2\pi\hbar$, on obtient

$$\boxed{N=\frac{M(v_i-v_f)\lambda}{2\pi\hbar N_A}}$$

Le jaune correspond à $\lambda\simeq6\times10^{-7}\,\mathrm m$. Avec $M\simeq 20\,\mathrm{g\,mol^{-1}}$, la masse d’un atome est voisine de $3\times10^{-26}\,\mathrm{kg}$. Un photon apporte environ $10^{-27}\,\mathrm{kg\,m\,s^{-1}}$. Il faut perdre $680\,\mathrm{m\,s^{-1}}$ entre la sortie du four et la fin de ce premier ralentissement.

$$\boxed{N\simeq 2\times10^4\ \text{photons absorbés par atome}}$$

> [!PIEGE]
> Diviser la perte d’énergie cinétique par l’énergie d’un photon oublierait l’énergie emportée par la lumière réémise. Le caractère directionnel de l’absorption rend ici le bilan de quantité de mouvement particulièrement simple.

### Q3

> [!INDICATION]
> Tracer un puits de potentiel et deux droites horizontales représentant des énergies mécaniques différentes. Abaisser le seuil de sortie du puits.

#### Solution

À la position $\vec r$, l’énergie mécanique d’un atome est la somme de son énergie cinétique et de son énergie potentielle magnétique $U(\vec r)$. Soit $U_s$ la valeur du potentiel qu’il faut atteindre pour sortir du piège. L’échappement devient énergétiquement possible quand

$$\frac12m_{\mathrm{Na}}v^2+U(\vec r)\geq U_s$$

Pour une position donnée, la vitesse seuil est donc

$$v_s(\vec r)=\sqrt{\frac{2[U_s-U(\vec r)]}{m_{\mathrm{Na}}}}$$

En diminuant progressivement la profondeur du piège, on abaisse cette vitesse seuil. **Les atomes de plus grande énergie mécanique peuvent s’échapper les premiers.** Au fond du puits, ce sont les atomes les plus rapides.

### Q4

> [!INDICATION]
> Comparer l’énergie moyenne d’un atome qui part à celle d’un atome pris au hasard. Quelle grandeur doit diminuer pour que le gaz refroidisse ?

#### Solution

Supposons que le piège contienne $N_{\mathrm{at}}$ atomes d’énergie totale $E$ à un instant donné. Un atome qui franchit le seuil emporte typiquement une énergie $\varepsilon$ supérieure à la moyenne $E/N_{\mathrm{at}}$. Lors de ce départ, à potentiel donné,

$$\frac{E-\varepsilon}{N_{\mathrm{at}}-1}<\frac{E}{N_{\mathrm{at}}}$$

La distribution a perdu une partie de ses atomes les plus énergétiques. Les collisions élastiques entre les atomes restants redistribuent l’énergie. Quand l’équilibre est rétabli, l’agitation thermique est moindre. **Le gaz a refroidi par évaporation.**

> [!METHODE]
> Lorsqu’un système perd des particules, suivre l’énergie par particule. En prélevant des atomes au hasard, on ferait baisser l’énergie totale sans modifier en moyenne la température du gaz.

### Q5

> [!INDICATION]
> Repérer la dernière température de la préparation, une fois les six faisceaux éteints et l’évaporation terminée.

> [!INDICATION]
> Estimer le carré de la vitesse d’agitation à partir des trois composantes de l’énergie cinétique.

#### Solution

Le palier atteint avec les lasers est de $50\,\mu\mathrm K$. L’évaporation conduit ensuite à $500\,\mathrm{nK}$, soit $5\times10^{-7}\,\mathrm K$. La valeur de $450\,\mathrm{nK}$ indiquée pour la mesure de la figure 3 conduirait au même ordre de grandeur.

Pour une estimation classique, l’équipartition donne

$$\frac12m_{\mathrm{Na}}\langle v^2\rangle=\frac32 k_BT$$

La vitesse quadratique moyenne est donc

$$v_{\mathrm{qm}}=\sqrt{\frac{3k_BT N_A}{M}}$$

Avec la masse atomique estimée en Q2, on trouve un carré de vitesse de l’ordre de quelques $10^{-4}\,\mathrm{m^2\,s^{-2}}$. La moyenne des normes est du même ordre que la vitesse quadratique moyenne.

$$\boxed{v_{\mathrm{qm}}\simeq 2\times10^{-2}\,\mathrm{m\,s^{-1}}}$$

La vitesse moyenne en norme est donc de l’ordre de **quelques centimètres par seconde**.

> [!PIEGE]
> Dans un nuage au repos, les vitesses de sens opposés se compensent dans la moyenne vectorielle. La moyenne de leurs normes reste positive et mesure l’agitation.

### Q6

> [!INDICATION]
> Comparer l’énergie cinétique typique d’une molécule restée à température ambiante à celle d’un atome piégé. Imaginer une collision entre les deux.

#### Solution

La pression résiduelle vaut environ $10^{-14}$ fois la pression atmosphérique, soit $10^{-9}\,\mathrm{Pa}$. À température ambiante, l’énergie d’agitation d’une molécule est des centaines de millions de fois plus grande que celle d’un atome du nuage. Même un faible transfert d’énergie peut suffire à faire franchir le seuil du piège.

**Le vide poussé limite les collisions avec le gaz résiduel**, donc les pertes d’atomes, le réchauffement et les perturbations des états atomiques pendant l’expérience. Les collisions entre atomes froids, elles, ont permis la remise à l’équilibre en Q4.

### Q7

> [!INDICATION]
> Écrire l’énergie du photon en fonction de la fréquence, puis passer à la pulsation.

#### Solution

La relation de Planck-Einstein donne l’énergie $h\nu$ du photon. La pulsation est $\omega=2\pi\nu$. Le bilan d’énergie en absorption comme en émission s’écrit donc

$$\boxed{|E_f-E_i|=\hbar\omega}$$

En émission, l’atome perd cette énergie. Dans le cas de la lumière jaune de l’article, il passe du niveau 3 au niveau 1.

## II — Étude de l’analogie mécanique

Le faisceau sonde exerce l’équivalent d’une force sur la masse 1. Le laser de couplage modifie les ressorts. On cherche comment cette modification peut annuler le travail moyen d’une force qui reste appliquée.

**Rappel de cours.** En régime sinusoïdal forcé, les deux oscillateurs répondent à la pulsation de l’excitation. On peut chercher leurs amplitudes complexes par un système linéaire. En l’absence d’amortissement, les pulsations propres sont celles pour lesquelles le système homogène admet un mouvement non nul.

### Q8

> [!INDICATION]
> Dessiner les niveaux 1, 2 et 3. Écrire les deux énergies de transition et former leur écart relatif.

#### Solution

La transition de la sonde relie les niveaux 1 et 3. Le laser de couplage est accordé sur la transition entre 2 et 3. D’après Q7,

$$\hbar\omega_1=E_3-E_1$$

$$\hbar\omega_2=E_3-E_2$$

Le niveau supérieur disparaît par soustraction. On évalue ainsi l’écart relatif des pulsations sans convertir les énergies en joules.

$$\frac{\omega_1-\omega_2}{\omega_1}=\frac{E_2-E_1}{E_3-E_1}$$

Les lignes 85 à 91 donnent un écart de $7{,}4\,\mu\mathrm{eV}$ pour une énergie optique de $2{,}1\,\mathrm{eV}$. On obtient

$$\frac{\omega_1-\omega_2}{\omega_1}\simeq 4\times10^{-6}$$

Il est donc raisonnable d’**employer une même pulsation optique dans l’analogie mécanique**, comme le propose le sujet.

> [!PIEGE]
> Une très petite différence relative à l’échelle optique peut être grande devant la largeur d’une raie. Les deux lasers sont bien ajustés séparément dans l’expérience.

### Q9

> [!INDICATION]
> Choisir le même sens positif pour les deux masses. Si la masse 2 se déplace seule vers la droite, dans quel sens tire-t-elle la masse 1 ?

> [!INDICATION]
> Relever sur la figure 1 les raideurs des ressorts fixés aux murs. Regrouper ensuite tous les termes proportionnels au déplacement de la masse étudiée.

#### Solution

Les déplacements sont comptés vers la droite à partir de l’équilibre. Le ressort central s’allonge de $x_2-x_1$. Il exerce des forces opposées sur les deux masses. Pour la masse 1, les contributions élastiques sont donc

$$F_1^{\mathrm{el}}=-(k_1-K)x_1+K(x_2-x_1)$$

La somme se réduit à $-k_1x_1+Kx_2$. Pour la seconde masse, on obtient de même $-k_2x_2+Kx_1$. Le forçage extérieur agit uniquement sur la première. La deuxième loi de Newton donne

$$m\ddot x_1=-k_1 x_1+Kx_2-m\gamma_1\dot x_1+F(t)$$

$$m\ddot x_2=-k_2 x_2+Kx_1-m\gamma_2\dot x_2$$

Ici $m$ est la masse d’un oscillateur du modèle. En divisant par $m$, puis en utilisant $K=m\Omega^2$ et l’égalité des pulsations, on trouve

$$\boxed{\ddot x_1+\gamma_1\dot x_1+\omega_1^2x_1-\Omega^2x_2=\frac{F(t)}{m}}$$

$$\boxed{\ddot x_2+\gamma_2\dot x_2+\omega_1^2x_2-\Omega^2x_1=0}$$

> [!METHODE]
> Faire subir aux deux masses le même déplacement. Le ressort central ne doit alors exercer aucune force supplémentaire. Sur la masse 1, il doit rester le rappel du seul ressort latéral de raideur $k_1-K$.

### Q10

> [!INDICATION]
> Choisir un signe dans l’exponentielle temporelle, puis traduire une dérivée première et une dérivée seconde dans cette convention.

#### Solution

On note $X_j$ l’amplitude complexe $\underline{x}_j$ de l’énoncé et on choisit

$$x_j(t)=\operatorname{Re}\!\left(X_j e^{-i\omega t}\right)$$

On écrit la force de la même manière avec l’amplitude $F$. La vitesse a pour amplitude $-i\omega X_j$, et l’accélération $-\omega^2X_j$. On peut donc regrouper les termes propres à chaque masse dans le coefficient

$$D_j=\omega_1^2-\omega^2-i\gamma_j\omega$$

Le système devient

$$\boxed{\begin{pmatrix}D_1&-\Omega^2\\-\Omega^2&D_2\end{pmatrix}\begin{pmatrix}X_1\\X_2\end{pmatrix}=\begin{pmatrix}F/m\\0\end{pmatrix}}$$

La symétrie des deux termes de couplage vient des actions réciproques du ressort central. Tous les coefficients de la matrice ont la dimension d’une pulsation au carré.

### Q11

> [!INDICATION]
> Pour deux oscillateurs identiques sans amortissement, quelles combinaisons des déplacements séparent les mouvements en phase et en opposition de phase ?

> [!INDICATION]
> Pour calculer un petit écart de pulsations, utiliser la différence de leurs carrés avant toute approximation.

#### Solution

On annule les deux amortissements pour cette question. Les combinaisons $s=x_1+x_2$ et $d=x_1-x_2$ vérifient les deux équations indépendantes

$$\ddot s+(\omega_1^2-\Omega^2)s=\frac{F(t)}m$$

$$\ddot d+(\omega_1^2+\Omega^2)d=\frac{F(t)}m$$

Les deux mouvements sont excités par la force. Le mouvement en phase ne déforme pas le ressort central et correspond à la plus petite pulsation. Le mouvement en opposition le déforme et correspond à la plus grande.

$$\boxed{\omega_-=\sqrt{\omega_1^2-\Omega^2}}$$

$$\boxed{\omega_+=\sqrt{\omega_1^2+\Omega^2}}$$

On a $\omega_+^2-\omega_-^2=2\Omega^2$. En factorisant le membre de gauche, on obtient l’écart exact

$$\Omega_r=\frac{2\Omega^2}{\omega_++\omega_-}$$

Si $\Omega\ll\omega_1$, on peut remplacer chaque pulsation du dénominateur par $\omega_1$ au premier ordre utile.

$$\boxed{\Omega_r\simeq\frac{\Omega^2}{\omega_1}}$$

> [!PIEGE]
> Remplacer d’emblée les deux racines par $\omega_1$ dans une différence efface tout l’effet recherché. Dans leur somme, les termes dominants s’ajoutent.

### Q12

> [!INDICATION]
> Revenir à Q10 avec le seul amortissement de la masse 1. Développer le carré de la pulsation excitatrice.

> [!INDICATION]
> L’écart des pulsations propres est connu. Pour retrouver leur somme, ajouter le carré de la somme au carré de l’écart.

#### Solution

Notons $\delta=\delta\omega$ le désaccord, de sorte que $\omega=\omega_1+\delta$. La partie réelle des deux coefficients diagonaux est

$$D=-2\omega_1\delta-\delta^2$$

Pour éliminer $\Omega$ exactement, on utilise les deux racines obtenues en Q11. Comme $\omega_+^2+\omega_-^2=2\omega_1^2$, l’identité sur la somme et la différence donne

$$(\omega_++\omega_-)^2+\Omega_r^2=4\omega_1^2$$

Le produit de leur somme par leur différence vaut $2\Omega^2$. On peut donc remplacer $\Omega^2$ par la quantité

$$B=\Omega_r\sqrt{\omega_1^2-\frac{\Omega_r^2}{4}}$$

En prenant désormais $\gamma_2=0$ et $\gamma_1>0$, on obtient, sans résoudre,

$$\boxed{\begin{pmatrix}D-i\gamma_1(\omega_1+\delta)&-B\\-B&D\end{pmatrix}\begin{pmatrix}X_1\\X_2\end{pmatrix}=\begin{pmatrix}F/m\\0\end{pmatrix}}$$

La limite de faible couplage de Q11 donne aussi directement l’expression approchée $B\simeq\omega_1\Omega_r$.

### Q13

> [!INDICATION]
> Comparer les deux termes de $D$, puis les deux contributions du terme de frottement. Chercher le facteur commun aux coefficients restants.

#### Solution

Dans $D$, le rapport du terme quadratique au terme linéaire en valeur absolue est $|\delta|/(2\omega_1)$. Dans le terme d’amortissement, la correction relative est de l’ordre de $|\delta|/\omega_1$. Enfin, dans $B$, la correction sous la racine est d’ordre $(\Omega_r/\omega_1)^2$. Ces trois corrections sont petites. On garde donc

$$D\simeq-2\omega_1\delta$$

$$-i\gamma_1\omega\simeq-i\gamma_1\omega_1$$

$$B\simeq\omega_1\Omega_r$$

On divise chaque ligne par $-\omega_1$. Avec $f=F/(m\omega_1)$, le système à conserver pour la suite est

$$\boxed{(2\delta+i\gamma_1)X_1+\Omega_rX_2=-f}$$

$$\boxed{\Omega_rX_1+2\delta X_2=0}$$

> [!PIEGE]
> La petite taille de $\gamma_1$ devant $\omega_1$ ne justifie pas de supprimer l’amortissement. Après la soustraction des deux grandes pulsations au carré, c’est à $2|\delta|$ que $\gamma_1$ se compare. À la résonance, le terme en $\delta$ disparaît.

### Q14

> [!INDICATION]
> Identifier le point d’application de la force et la grandeur à multiplier par cette force pour obtenir une puissance.

> [!INDICATION]
> Écrire l’amplitude comme la somme d’une partie réelle et d’une partie imaginaire, puis revenir aux sinus et cosinus avant de prendre la moyenne.

#### Solution

La puissance instantanée apportée au système est $F\cos(\omega t)\dot x_1(t)$. Avec $X_1=a+ib$ et notre convention temporelle,

$$x_1(t)=a\cos(\omega t)+b\sin(\omega t)$$

$$\dot x_1(t)=-a\omega\sin(\omega t)+b\omega\cos(\omega t)$$

Sur une période, le produit d’un sinus par un cosinus de même argument a une moyenne nulle, tandis que le carré du cosinus a pour moyenne $1/2$. Il vient exactement

$$\overline P=\frac{F\omega}{2}\operatorname{Im}(X_1)$$

On remplace alors $\omega$ par $\omega_1$ dans le facteur qui varie lentement sur la résonance.

$$\boxed{\overline P\simeq\frac{F\omega_1}{2}\operatorname{Im}(X_1)}$$

Avec l’exponentielle temporelle de signe opposé, les amplitudes seraient conjuguées et le signe devant la partie imaginaire changerait.

> [!METHODE]
> En régime périodique, la variation d’énergie mécanique sur une période est nulle. L’unique dissipation étant celle du frottement sur la masse 1, la puissance moyenne reçue doit valoir $m\gamma_1\langle\dot x_1^2\rangle$. Sa positivité contrôle le signe du calcul complexe.

### Q15

> [!INDICATION]
> Sur la figure 2a, le laser de couplage est éteint. Isoler la réponse de la première masse et faire apparaître sa partie imaginaire.

> [!INDICATION]
> Normaliser la puissance par sa valeur au sommet. Chercher ensuite les deux abscisses où cette courbe normalisée vaut un demi.

#### Solution

On prend $\Omega_r=0$ dans la première équation de Q13. La réponse de la première masse s’en déduit directement.

$$X_1=-\frac{f}{2\delta+i\gamma_1}$$

On multiplie le numérateur et le dénominateur par le conjugué du dénominateur.

$$X_1=\frac{f(-2\delta+i\gamma_1)}{4\delta^2+\gamma_1^2}$$

Avec la formule de Q14, la puissance au centre vaut $P_0=F^2/(2m\gamma_1)$. Le profil de la figure 2a s’écrit donc

$$\boxed{\overline P(\delta)=\frac{P_0}{1+4\delta^2/\gamma_1^2}}$$

Cette lorentzienne est paire, maximale au centre et tend vers zéro dans les ailes. Pour diviser la puissance par deux, il faut doubler le dénominateur. Les points cherchés se situent en $\delta=\pm\gamma_1/2$. Leur distance donne la largeur totale

$$\boxed{\Delta\omega_{1/2}=\gamma_1}$$

### Q16

> [!INDICATION]
> Substituer la valeur du désaccord dans la seconde équation avant de chercher à exprimer une amplitude en fonction de l’autre.

> [!INDICATION]
> Faire le bilan des forces sur la masse directement excitée. Quelle masse peut dissiper de l’énergie ?

#### Solution

Pour $\delta=0$, la seconde équation de Q13 se réduit à $\Omega_rX_1=0$. Le couplage est non nul, donc $X_1=0$. La première équation donne alors

$$X_2=-\frac{f}{\Omega_r}$$

On peut même revenir au système exact de Q10. À $\omega=\omega_1$, la seconde masse n’est pas amortie et son coefficient diagonal s’annule. La première ligne se réduit alors à $-KX_2=F$. En régime établi,

$$\boxed{x_1(t)=0}$$

$$\boxed{x_2(t)=-\frac{F}{K}\cos(\omega_1 t)}$$

La masse 2 oscille en opposition de phase avec l’excitation. Elle tire sur le ressort central de telle façon que la force sur la masse 1 compense à chaque instant la force extérieure. Celle-ci s’applique à un point immobile. **La puissance fournie est nulle.** L’énergie s’échange sans perte entre l’énergie cinétique de la masse 2 et l’énergie élastique des ressorts puisque $\gamma_2=0$.

> [!METHODE]
> Une antirésonance se reconnaît à l’annulation de la réponse observée malgré une excitation non nulle. En comparant Q15 et Q16 à la même pulsation, on voit que le couplage peut transformer un maximum d’absorption en un zéro.

### Q17

> [!INDICATION]
> Éliminer $X_2$ par une combinaison linéaire des deux équations qui reste licite au centre de la raie.

#### Solution

Une division par $\delta$ ferait perdre le cas étudié en Q16. On multiplie donc la première ligne de Q13 par $2\delta$ et la seconde par $\Omega_r$. Les coefficients de $X_2$ sont alors identiques. La soustraction donne

$$\left[2\delta(2\delta+i\gamma_1)-\Omega_r^2\right]X_1=-2f\delta$$

On change les signes au numérateur et au dénominateur pour garder un terme constant positif dans ce dernier.

$$\boxed{X_1(\delta)=\frac{F}{m\omega_1}\frac{2\delta}{\Omega_r^2-4\delta^2-2i\gamma_1\delta}}$$

À couplage fixé non nul, le numérateur s’annule seul en $\delta=0$, comme attendu. À désaccord fixé non nul, couper le couplage permet de simplifier la fraction par $2\delta$ et redonne la réponse de Q15.

### Q18

> [!INDICATION]
> Comparer séparément chacun des deux termes qui dépendent du désaccord au terme constant du dénominateur.

> [!INDICATION]
> Pour prévoir l’absorption au fond du creux, conserver le premier terme qui possède une partie imaginaire.

#### Solution

L’hypothèse $|\delta|\ll\Omega_r$ autorise à supprimer le terme $4\delta^2$ devant $\Omega_r^2$. Elle ne fixe pas la taille relative du terme $2\gamma_1|\delta|$ si l’amortissement est grand devant $\Omega_r$. La simplification valable avec la seule hypothèse de la question est donc

$$\boxed{X_1(\delta)\simeq\frac{2f\delta}{\Omega_r^2-2i\gamma_1\delta}}$$

En multipliant par le conjugué du dénominateur, on obtient en particulier

$$\operatorname{Im}(X_1)\simeq\frac{4f\gamma_1\delta^2}{\Omega_r^4+4\gamma_1^2\delta^2}$$

Tout près du centre, $2\gamma_1|\delta|\ll\Omega_r^2$. À couplage fixé, le développement de la réponse de Q17 donne alors

$$X_1(\delta)=\frac{2f}{\Omega_r^2}\delta+i\frac{4f\gamma_1}{\Omega_r^4}\delta^2+O(\delta^3)$$

La partie réelle change de signe avec une pente non nulle, tandis que la partie imaginaire s’annule avec une tangente horizontale. Cette différence d’allure permet de concilier forte dispersion et faible absorption.

### Q19

> [!INDICATION]
> Prendre la partie imaginaire de la réponse complète et diviser la puissance par le maximum trouvé sans couplage.

> [!INDICATION]
> Chercher le comportement près du centre et dans les ailes. Pour repérer les deux sommets sans dériver, comparer le numérateur et le dénominateur de la puissance normalisée.

> [!INDICATION]
> Une horizontale à mi-hauteur coupe le profil en quatre points. Repérer sur la figure 2c les deux qui encadrent directement le creux.

#### Solution

**Profil d’absorption.** En multipliant la fraction de Q17 par le conjugué de son dénominateur en haut et en bas, on obtient

$$\operatorname{Im}(X_1)=\frac{4f\gamma_1\delta^2}{(\Omega_r^2-4\delta^2)^2+4\gamma_1^2\delta^2}$$

La formule de Q14 et la valeur de $P_0$ en Q15 donnent

$$\boxed{\frac{\overline P}{P_0}=\frac{4\gamma_1^2\delta^2}{(\Omega_r^2-4\delta^2)^2+4\gamma_1^2\delta^2}}$$

**Allure de la courbe.** Elle est symétrique par rapport au désaccord nul. Pour la tracer, on peut se limiter aux désaccords positifs.

- Au voisinage immédiat de zéro, le dénominateur tend vers $\Omega_r^4$. Le fond est parabolique, avec $\overline P/P_0\simeq 4\gamma_1^2\delta^2/\Omega_r^4$.
- La puissance ne dépasse jamais $P_0$. Elle l’atteint lorsque le carré supplémentaire au dénominateur s’annule, donc en $\delta=\Omega_r/2$ sur la branche positive.
- Pour un désaccord grand devant $\Omega_r$ et $\gamma_1$, le dénominateur est dominé par $16\delta^4$. La puissance retrouve la décroissance $\overline P/P_0\simeq\gamma_1^2/(4\delta^2)$ de l’oscillateur seul. On suppose toujours $|\delta|\ll\omega_1$.

Le profil de la figure 2b ressemble à celui de la figure 2a avec une entaille très fine. Quand le couplage augmente, les deux sommets s’écartent et le creux s’élargit, comme sur la figure 2c.

**Largeur à mi-hauteur.** On cherche les points qui donnent $\overline P=P_0/2$. Dans le dénominateur, les deux termes doivent être égaux. D’où

$$|\Omega_r^2-4\delta^2|=2\gamma_1|\delta|$$

Entre les sommets, le terme dans la valeur absolue de gauche est positif. Soit $d$ l’abscisse positive du point intérieur à mi-hauteur. Elle satisfait

$$4d^2+2\gamma_1d-\Omega_r^2=0$$

On garde la racine positive. En doublant $d$, on obtient la largeur cherchée.

$$\boxed{W=\frac{\sqrt{\gamma_1^2+4\Omega_r^2}-\gamma_1}{2}}$$

Pour étudier un creux étroit, il est commode de multiplier par la quantité conjuguée.

$$W=\frac{2\Omega_r^2}{\sqrt{\gamma_1^2+4\Omega_r^2}+\gamma_1}$$

Si $\Omega_r\ll\gamma_1$, le dénominateur est proche de $2\gamma_1$. On trouve alors

$$\boxed{W\simeq\frac{\Omega_r^2}{\gamma_1}}$$

> [!PIEGE]
> La distance entre les sommets vaut $\Omega_r$. Celle entre les deux points intérieurs à mi-hauteur vaut $W$. Le rapport de ces deux longueurs, $W/\Omega_r$, devient très petit en couplage faible. C’est pourquoi le choix des points est décisif sur la figure 2b.

## III — Transparence induite

L’énoncé relie maintenant l’indice complexe du gaz à la réponse de la masse 1 par $n=1+CX_1/F$. Dans cette analogie, $C$ est un coefficient réel positif proportionnel à la densité du nuage. La partie imaginaire de la réponse mécanique permet de prévoir où la sonde sera absorbée.

### Q20

> [!INDICATION]
> Partir d’une longueur d’onde du domaine jaune dans le vide. Distinguer le nombre de cycles par seconde du nombre de radians par seconde.

#### Solution

Pour le jaune du sodium, on peut prendre $\lambda\simeq 600\,\mathrm{nm}$. La fréquence correspondante est $\nu_1=c/\lambda$, soit environ $5\times10^{14}\,\mathrm{Hz}$. Pour obtenir la pulsation, on compte $2\pi$ radians par cycle.

$$\omega_1=\frac{2\pi c}{\lambda}$$

$$\boxed{\omega_1\simeq 3\times10^{15}\,\mathrm{rad\,s^{-1}}}$$

### Q21

> [!INDICATION]
> Recenser les trois quantités à comparer à la pulsation optique en Q13. Pour celle que le texte de la question ne chiffre pas, regarder l’étendue de l’axe horizontal de la figure 3.

#### Solution

La pulsation de Q20 sert d’échelle commune. L’énoncé donne $\gamma_1=6{,}3\times10^7\,\mathrm{rad\,s^{-1}}$ et $\Omega_r=0{,}2\gamma_1$. Les deux premiers rapports sont donc

$$\frac{\gamma_1}{\omega_1}\simeq 2\times10^{-8}$$

$$\frac{\Omega_r}{\omega_1}\simeq 4\times10^{-9}$$

L’axe des désaccords sur la figure 3 s’étend de $-30$ à $+30$ en unités de $10^6\,\mathrm{rad\,s^{-1}}$. Même à ses extrémités,

$$\frac{|\delta|}{\omega_1}\lesssim 10^{-8}$$

**L’approximation de Q13 est donc justifiée sur tout le domaine représenté**, à plus forte raison au voisinage du pic de transmission.

### Q22

> [!INDICATION]
> Revenir aux lignes 126 à 131. Quelle grandeur mécanique l’article relie-t-il directement à l’intensité du laser ? La réécrire à l’aide de Q11.

#### Solution

Notons $I_c$ l’intensité du laser de couplage. Le modèle de l’article suppose que la raideur du ressort central obéit à $K=\alpha I_c$, où $\alpha$ est une constante. Par définition, $\Omega^2=K/m$. La séparation des pulsations propres calculée en Q11 est alors

$$\Omega_r\simeq\frac{K}{m\omega_1}$$

À paramètres mécaniques et à pulsation optique fixés,

$$\boxed{\Omega_r\propto I_c}$$

> [!PIEGE]
> Les symboles $\Omega$ et $\Omega_r$ représentent deux pulsations distinctes. Dans le modèle imposé, $\Omega$ varie comme la racine carrée de l’intensité. C’est le carré de $\Omega$ qui intervient dans l’écart des résonances.

### Q23

> [!INDICATION]
> Écrire le nombre d’onde dans le vide, puis introduire l’indice. Garder la convention temporelle choisie en Q10.

#### Solution

Dans le vide, $k_0=\omega/c$. L’indice complexe est le rapport du nombre d’onde du milieu à celui du vide. On a donc

$$\boxed{k(\omega)=\frac{\omega n(\omega)}{c}}$$

**Rappel de cours.** Une onde plane allant vers les $z$ croissants s’écrit en notation complexe avec le facteur $e^{i(kz-\omega t)}$. Avec $n=n_r+i n_i$, ce facteur se décompose en

$$e^{i(kz-\omega t)}=e^{-\omega n_i z/c}\,e^{i(\omega n_r z/c-\omega t)}$$

La partie réelle de l’indice fixe la phase. Sa partie imaginaire, positive pour un milieu absorbant avec cette convention, fixe l’atténuation de l’amplitude.

### Q24

> [!INDICATION]
> À la résonance de la sonde, comparer la réponse de la masse 1 avec et sans ressort central. Traduire cette comparaison dans l’expression de l’indice.

> [!INDICATION]
> Pour comprendre ce qui se passe de part et d’autre de la résonance, regarder les premières puissances non nulles du désaccord dans les deux parties de la réponse.

#### Solution

L’indice donné par l’énoncé a pour partie imaginaire

$$n_i=\frac{C}{F}\operatorname{Im}(X_1)$$

Sans couplage, Q15 donne $X_1=if/\gamma_1$ à $\delta=0$. Le coefficient d’atténuation est alors maximal à l’approximation de Q13. La sonde accordée sur la transition 1–3 est fortement absorbée.

En présence du laser accordé sur la transition 2–3, la compensation des forces de Q16 annule la réponse de la première masse. À la même pulsation, les deux parties de $X_1$ sont nulles. Il reste

$$\boxed{n(\omega_1)=1}$$

Dans le modèle idéal, la sonde à cette pulsation traverse le gaz sans être absorbée. Au voisinage immédiat, Q18 montre que $n_i$ croît comme le carré du désaccord. L’absorption reste faible sur une bande étroite. En revanche, $n_r-1$ est du premier ordre en désaccord. **Le gaz peut être transparent tout en ayant un indice très variable avec la pulsation.**

### Q25

> [!INDICATION]
> Se donner un critère de largeur sur la figure 2c, puis utiliser la formule de Q19. Dans quelle limite peut-on en extraire une loi de puissance simple ?

> [!INDICATION]
> Sur la figure 3a, repérer le sommet du pic, puis les deux abscisses correspondant à la moitié de cette hauteur. La légende signale un déplacement du centre.

> [!INDICATION]
> Comment passe-t-on du facteur d’atténuation de l’amplitude sur une longueur donnée à la fraction d’intensité transmise ?

#### Solution

**Estimation par le creux d’absorption.** Le modèle sans perte sur la seconde masse donne une transparence parfaite au centre. Pour définir un intervalle de faible absorption, on choisit les deux points intérieurs à mi-hauteur de la puissance absorbée. Au voisinage de la résonance, cette puissance et $n_i$ sont proportionnels. En négligeant le décalage Stark, on retient donc

$$|\omega-\omega_1|\lesssim\frac{W}{2}$$

En mettant $\gamma_1$ en facteur dans l’expression de Q19, on obtient

$$W=\frac{\gamma_1}{2}\left(\sqrt{1+4(\Omega_r/\gamma_1)^2}-1\right)$$

Pour $\Omega_r/\gamma_1=0{,}2$, le nombre sous la racine vaut $1{,}16$. On peut encadrer sa racine entre $1{,}07$ et $1{,}08$ en élevant ces nombres au carré. La largeur représente ainsi un peu moins de $4\,\%$ de $\gamma_1$. À un chiffre significatif, la formule complète donne

$$\boxed{W\simeq 2\times10^6\,\mathrm{rad\,s^{-1}}}$$

Cela correspond à des désaccords de l’ordre de $10^6\,\mathrm{rad\,s^{-1}}$ de part et d’autre du centre.

**Comparaison à la figure 3a.** La transmission maximale vaut environ $0{,}65$. On trace mentalement l’horizontale d’ordonnée $0{,}32$. Les deux intersections se lisent approximativement à $-1{,}3$ et $+0{,}1$ en unités de $10^6\,\mathrm{rad\,s^{-1}}$.

On obtient bien une largeur de l’ordre de $10^6\,\mathrm{rad\,s^{-1}}$. Le pic se situe à gauche de l’origine, vers $-0{,}6\times10^6\,\mathrm{rad\,s^{-1}}$. La légende attribue ce décalage à l’effet Stark dynamique.

La figure 3a représente la fraction d’intensité transmise. L’intensité étant proportionnelle au carré du module de l’amplitude, on élève au carré le facteur d’atténuation de Q23 sur la longueur $L$. En négligeant les réflexions, on trouve

$$\mathcal T=\exp\!\left(-\frac{2\omega L n_i}{c}\right)$$

À mi-hauteur du pic de transmission, l’exposant a diminué de $\ln 2$ par rapport à sa valeur au sommet. Ce critère diffère en général de celui qui définit la mi-profondeur du creux du coefficient d’absorption. De plus, le maximum observé est inférieur à l’unité, alors que le modèle idéal prédit une transmission parfaite au centre.

**Effet de l’intensité.** Pour $\Omega_r\ll\gamma_1$, la formule de Q19 se réduit à $W\simeq\Omega_r^2/\gamma_1$. À amortissement fixé, la relation de Q22 entraîne

$$\boxed{W\propto I_c^2}$$

> [!METHODE]
> Une translation horizontale du pic modifie sa position et conserve sa largeur. Pour mesurer celle-ci, prendre la différence des deux abscisses à mi-hauteur. Doubler la distance entre l’origine et un seul flanc donnerait ici un résultat biaisé.

## IV — Lumière ralentie

Deux mesures interviennent dans l’article. On peut suivre une crête de l’oscillation lumineuse ou repérer le maximum de l’enveloppe de l’impulsion. L’appendice propose de distinguer ces mouvements en superposant deux ondes de pulsations proches.

**Rappel de cours.** Lorsque l’atténuation est faible et que le paquet d’ondes se déforme peu, le déplacement de l’enveloppe dépend de la façon dont varie la phase relative de ses composantes. C’est la partie réelle du nombre d’onde qui détermine cette phase.

### Q26

> [!INDICATION]
> Suivre un point de phase constante d’une onde monochromatique. Quelle valeur de l’indice faut-il alors employer ?

#### Solution

Notons $k_r=\operatorname{Re}k$. Le point suivi vérifie $k_r z-\omega t=\text{constante}$. En dérivant par rapport au temps, on obtient $k_r v_\varphi=\omega$. D’après Q23,

$$v_\varphi(\omega)=\frac{c}{n_r(\omega)}$$

Or la valeur de l’indice à la résonance idéale est 1 d’après Q24. Ainsi,

$$\boxed{v_\varphi(\omega_1)=c}$$

Ce calcul concerne une seule composante sinusoïdale. L’expérience de la figure 4 suit l’évolution d’une impulsion.

### Q27

> [!INDICATION]
> Dans la construction à deux ondes de l’appendice, écrire la condition pour que la différence de phase reste constante quand le point d’observation avance.

> [!INDICATION]
> Faire tendre l’écart des deux pulsations vers zéro. Dans le nombre d’onde, les deux facteurs du produit dépendent de la pulsation.

#### Solution

Pour deux composantes proches, la différence de phase s’écrit $\Delta k_r\,z-\Delta\omega\,t$. Une crête de l’enveloppe suit un point où cette différence reste constante. Sa vitesse vaut donc $\Delta\omega/\Delta k_r$. En faisant tendre l’écart vers zéro, on obtient

$$\frac{1}{v_g}=\frac{\mathrm dk_r}{\mathrm d\omega}$$

Par ailleurs, la dérivation du nombre d’onde complexe de Q23 donne

$$\frac{\mathrm dk}{\mathrm d\omega}=\frac{n(\omega)+\omega n'(\omega)}{c}$$

La partie réelle de cette dérivée fournit alors

$$\boxed{v_g(\omega)=\frac{c}{n_r(\omega)+\omega n'_r(\omega)}}$$

Pour une impulsion comportant de nombreuses fréquences, cette vitesse décrit bien le maximum si la phase est presque affine en pulsation sur le spectre utile et si l’absorption déforme peu ce spectre.

> [!METHODE]
> Contrôler la formule dans un milieu dont l’indice est indépendant de la fréquence. Le terme de dérivée s’annule et les deux vitesses coïncident, conformément à l’appendice.

### Q28

> [!INDICATION]
> Sur la figure 3b, chercher ce qui rend le dénominateur de Q27 particulièrement grand. Comparer les tangentes à la courbe, en tenant compte de leur signe.

> [!INDICATION]
> Repérer les deux extremums qui encadrent la branche centrale. À l’intérieur, isoler la portion presque rectiligne et comparer ses abscisses à celles du pic de la figure 3a.

#### Solution

L’indice reste très voisin de 1 et la variation relative de la pulsation est infime. Le terme qui peut rendre l’indice de groupe très grand est donc $\omega n'_r$. Il faut chercher **la plus forte pente positive** de l’indice.

Sur la figure 3b, l’abscisse est le désaccord $\delta=\omega-\omega_1$, en unités de $10^6\,\mathrm{rad\,s^{-1}}$. La remontée centrale va du minimum vers $-4{,}4$ au maximum vers $+3{,}6$ dans ces unités. Près des deux extrémités, la tangente redevient horizontale. La partie intérieure la plus raide est presque droite, approximativement sur

$$\boxed{\omega-\omega_1\in[-3{,}5\,;\,+2{,}5]\times10^6\,\mathrm{rad\,s^{-1}}}$$

Le tracé ne fixe pas de seuil précis pour délimiter cette portion. Son centre est proche du désaccord $-0{,}6\times10^6\,\mathrm{rad\,s^{-1}}$. Le pic de transmission de Q25, pris à mi-hauteur, s’y trouve tout entier. Pour observer le retard avec un signal encore mesurable, il faut placer le spectre de l’impulsion dans ce pic plus étroit.

> [!PIEGE]
> Au maximum de l’indice, sa dérivée est nulle. Une forte pente négative, comme sur les deux branches descendantes voisines, ne produit pas non plus le grand indice de groupe positif recherché ici.

### Q29

> [!INDICATION]
> Reprendre la fraction de Q17. Pour déterminer sa pente en zéro, remarquer que son numérateur s’y annule et étudier la réponse divisée par le désaccord.

> [!INDICATION]
> Traduire cette pente en une dérivée de l’indice réel, puis revenir à Q27.

#### Solution

On revient au modèle centré en $\omega_1$, sans le déplacement Stark de la figure 3. Comme $X_1(0)=0$, la dérivée de la réponse de Q17 en zéro s’obtient avec le taux d’accroissement

$$\frac{X_1(\delta)-X_1(0)}{\delta}=\frac{2F}{m\omega_1(\Omega_r^2-4\delta^2-2i\gamma_1\delta)}$$

Sa limite est réelle. En multipliant par $C/F$, on obtient directement la pente de l’indice réel, puisque $\mathrm d\delta/\mathrm d\omega=1$.

$$n'_r(\omega_1)=\frac{2C}{m\omega_1\Omega_r^2}$$

Dans le dénominateur de Q27, l’indice réel vaut 1. En multipliant la pente par $\omega_1$, on élimine la pulsation optique. Il reste

$$\boxed{v_g(\omega_1)=\frac{c}{1+\dfrac{2C}{m\Omega_r^2}}}$$

> [!METHODE]
> Contrôle d’homogénéité. Le produit $CX_1/F$ est sans dimension, donc $C$ a la dimension d’une raideur. Il en va de même de $m\Omega_r^2$. Leur rapport peut bien s’ajouter à l’unité.

### Q30

> [!INDICATION]
> Mesurer l’écart horizontal entre les maxima des deux courbes ajustées. Relever la longueur parcourue dans le gaz dans la légende de la figure 3.

> [!INDICATION]
> Écrire séparément les temps de parcours de la même longueur avec et sans gaz. Estimer le plus petit avant de le négliger.

#### Solution

Sur la figure 4, les points blancs repèrent la référence et les points noirs l’impulsion qui a traversé le gaz. Les ajustements ont des maxima vers $0$ et $7\,\mu\mathrm s$. La séparation horizontale fournit le retard $\tau$.

Le trajet extérieur au nuage est commun aux deux mesures. Pour la longueur $L=229\,\mu\mathrm m$ de la légende de la figure 3, il reste

$$\tau=\frac{L}{v_g}-\frac{L}{c}$$

On en déduit la vitesse de groupe.

$$v_g=\frac{L}{\tau+L/c}$$

Le temps de parcours dans le vide est voisin de $8\times10^{-13}\,\mathrm s$. Il est négligeable devant les quelques microsecondes de retard. On peut donc diviser directement la longueur en micromètres par le retard en microsecondes, les deux préfixes se simplifiant.

$$\boxed{v_g\simeq 3\times10^1\,\mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> Le signal retardé est plus faible. Comparer les instants de franchissement d’un même seuil de tension mélangerait les effets de l’atténuation et du retard. Les sommets des ajustements permettent de les séparer.

### Q31

> [!INDICATION]
> Évaluer le rapport entre la vitesse dans le vide et celle de Q30. À quelle quantité de la formule de Q29 correspond ce rapport ?

> [!INDICATION]
> À densité atomique fixée, identifier le seul paramètre du dénominateur qui dépend de l’intensité du laser de couplage.

#### Solution

L’indice de groupe est le rapport de la célérité dans le vide à la vitesse mesurée en Q30.

$$\frac{c}{v_g}\simeq 10^7$$

Or Q29 identifie ce rapport à $1+2C/(m\Omega_r^2)$. Le terme de dispersion est donc très grand devant l’unité. Dans ce régime,

$$\boxed{v_g(\omega_1)\simeq\frac{mc\Omega_r^2}{2C}}$$

La densité du nuage reste fixée, donc $C$ aussi. La séparation $\Omega_r$ est proportionnelle à l’intensité $I_c$ d’après Q22. Le modèle du sujet conduit ainsi à

$$\boxed{v_g(\omega_1)\propto I_c^2}$$

Cette loi approchée exige un fort ralentissement. Si le terme de dispersion cessait d’être grand devant 1, il faudrait conserver la formule de Q29. À couplage strictement nul, la transparence au centre disparaît comme en Q15.

### Q32

> [!INDICATION]
> Comparer l’effet d’une variation de l’intensité sur les résultats de Q25 et Q31. Que demande-t-on à la fenêtre de transmission pour laisser passer une impulsion brève ?

#### Solution

**Avantage.** L’augmentation du couplage élargit la fenêtre de transparence. Une impulsion courte contient un spectre étendu. Si davantage de ses composantes traversent le nuage, elle subit moins de filtrage et sa forme est mieux préservée. On peut donc travailler avec des impulsions plus brèves.

**Inconvénient.** Le couplage plus intense réduit la pente de l’indice au centre. L’impulsion avance plus vite et, à longueur de nuage fixée, son retard diminue.

Dans la limite commune où le creux est étroit et le ralentissement marqué, doubler l’intensité multiplie approximativement par quatre la largeur de la fenêtre et la vitesse de groupe. Le retard est alors divisé par quatre. **Le réglage doit concilier la durée de l’impulsion et le retard recherché.**

## Bilan

Le paradoxe initial se résout en distinguant la valeur et la pente d’une même fonction. Au centre de la fenêtre, l’indice réel vaut 1 dans le modèle, ce qui donne une vitesse de phase égale à $c$. Sa pente positive est assez forte pour que le maximum de l’impulsion mette environ $7\,\mu\mathrm s$ à traverser le nuage de $229\,\mu\mathrm m$.

Trois raisonnements se réutilisent dans d’autres problèmes d’ondes et de résonance.

- **Passer d’un mouvement forcé à une puissance.** La force travaille avec la vitesse de son point d’application. Comparer la puissance moyenne reçue aux pertes permet de contrôler le signe de la partie imaginaire.
- **Interpréter une courbe avant de mesurer une largeur.** Selon l’ordonnée, un même phénomène se traduit par un creux d’absorption, un pic de transmission ou une zone de forte pente. Préciser le critère et choisir les intersections associées.
- **Reconnaître une vitesse de groupe.** Suivre la phase relative de deux composantes proches, puis faire tendre leur écart vers zéro. Cette construction explique pourquoi la dérivée de l’indice intervient.

Pour reprendre le sujet sans aide, refaire Q16 à partir du seul bilan des forces, retrouver les deux points intérieurs de Q19 et déduire Q29 directement de la pente de la réponse complexe.
