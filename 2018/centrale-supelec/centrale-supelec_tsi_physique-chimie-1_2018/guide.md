# Centrale-Supélec TSI — Physique-chimie 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un verre frappé émet un son ; un verre placé devant un hautparleur ne vibre fortement qu’à certaines fréquences. Est-ce pour autant le verre qui fixe la fréquence du sifflement quand on reboucle un microphone sur le hautparleur ? L’intérêt de l’épreuve est de **séparer ces trois expériences** avant de rapprocher leurs résultats.

| Partie | Ce qu’on cherche | Outils |
|---|---|---|
| I, Q1–Q12 | La fréquence libre du verre et le temps pendant lequel il « sonne » | Spectre, équation de Newton, oscillations amorties |
| II, Q13–Q31 | La fréquence, la largeur et l’amplitude de la résonance forcée | Amplitudes complexes, interférences, stroboscopie |
| III, Q32–Q55 | La fréquence qui s’entretient dans une boucle électroacoustique | Propagation, condition de phase, théorème de Gauss, circuit à capacité variable, filtrage |

**Organisation possible des 4 heures :** 45 min pour I, 1 h 25 pour II, 1 h 35 pour III et 15 min de contrôle. La longueur est une difficulté autant que les calculs. Les questions sur le régime libre, la méthode complexe, la symétrie du champ et la cavité laser peuvent être travaillées indépendamment d’une lecture graphique manquée. Les passages les plus délicats sont la géométrie du miroir mobile et la linéarisation du circuit.

Dans le texte fourni, les axes sont souvent conservés alors que les courbes et les franges ont disparu. Une graduation permet de fixer une échelle, mais ne remplace pas un point de mesure. Les solutions indiquent dans ces cas **quoi mesurer**, et exploitent les données encore accessibles.

## Partie I — Analyse expérimentale des vibrations du verre

On commence par identifier ce qui oscille. On remplace ensuite **un mode du verre**, et non tout son spectre, par un oscillateur à un degré de liberté.

### I.A – Analyse qualitative de l’enregistrement

### Q1
> [!INDICATION]
> Distinguer ce qui dépend de l’objet de ce qui dépend de la façon dont on le frappe.

#### Solution

Après le choc, le marteau n’impose plus aucun rythme. Si des raies restent présentes, c’est que le verre possède des mouvements libres à des fréquences déterminées par sa géométrie, ses liaisons, sa masse et son élasticité. Une forme de vibration associée à l’une de ces fréquences est un **mode propre**. La position et l’intensité du choc déterminent la part de chaque mode dans le son.

Le mode de plus basse fréquence est le **fondamental**. Les composantes de fréquence plus élevée sont des **partiels** ; on parle d’**harmoniques** pour les multiples entiers de la fondamentale.

> [!PIEGE]
> « Propre » et « harmonique » n’ont pas le même sens : une structure élastique peut avoir des fréquences propres qui ne sont pas des multiples entiers les unes des autres.

### Q2
> [!INDICATION]
> Chercher une durée de répétition du motif, ou l’abscisse de sa première raie. Quelle autre figure indique dans quelle bande se trouve le mode 1 ?

#### Solution

Une mesure temporelle consiste à compter $N$ motifs complets sur une durée $\Delta t$ : on estime $f_1=N/\Delta t$. En fréquence, on repère la fondamentale, pas nécessairement la raie la plus haute.

La figure 11 est consacrée à la résonance du mode 1 et son axe couvre 538–541 Hz. À la précision voulue ici, on en déduit **$f_1\simeq540\ \mathrm{Hz}$**, soit $T_1\simeq1{,}85\ \mathrm{ms}$. Le signal amorti n’est pas périodique au sens strict : cette période décrit le motif rapide, pas son enveloppe.

### Q3
> [!INDICATION]
> Dérouler mentalement le bord du verre. Quelle longueur est disponible pour y loger une ou plusieurs périodes spatiales de la déformation ?

> [!INDICATION]
> Expliciter l’hypothèse spatiale avant d’utiliser la relation entre fréquence et célérité.

#### Solution

Le bord a pour longueur $P=\pi D\simeq0{,}377\ \mathrm m$. Si une longueur d’onde correspond au tour du bord, la déformation parcourt cette distance en $T_1$ :

$$v\simeq\frac{\pi D}{T_1}\simeq2{,}0\times10^2\ \mathrm{m\,s^{-1}}.$$

La condition géométrique plus générale est $P=p\lambda$, avec $p$ entier. Avec deux longueurs d’onde sur le tour, par exemple, il faudrait diviser l’estimation par deux. Pour les premiers modes, on retient donc **une vitesse de phase de l’ordre de $10^2\ \mathrm{m\,s^{-1}}$**. Sans image de la forme modale ni mesure de retard entre deux points du verre, le coefficient exact n’est pas déterminé.

> [!PIEGE]
> Ce calcul concerne la propagation d’une déformation du bord. Remplacer sa vitesse par $340\ \mathrm{m\,s^{-1}}$, célérité du son dans l’air, changerait de phénomène.

### Q4
> [!INDICATION]
> Diviser les abscisses des raies par la fréquence du mode 1. Ce sont les rapports, et non les hauteurs, qui testent une relation harmonique.

#### Solution

Pour une série harmonique, le rapport $f_n/f_1$ est le rang entier $n$. Avec la fondamentale de Q2, la relation **$f_n=nf_1$** place les raies comme suit :

| Rang | Fréquence attendue (kHz) |
|---|---:|
| 1 | 0,54 |
| 2 | 1,08 |
| 3 | 1,62 |
| 4 | 2,16 |

Le rang suivant serait au-delà de 2,5 kHz, limite de la fenêtre représentée. Cette liste donne les abscisses à chercher. Le tracé des pics ayant disparu, on ne peut pas certifier à partir de l’extrait que chacun de ces rangs a une amplitude mesurable.

### Q5
> [!INDICATION]
> Imaginer deux composantes acoustiques d’amplitudes égales reçues par un microphone plus sensible à l’une qu’à l’autre.

#### Solution

Si $H_m(f)$ est la sensibilité du microphone, l’amplitude électrique à la fréquence $f$ est l’amplitude acoustique multipliée par $|H_m(f)|$. Pour que le rapport de deux amplitudes ne soit pas modifié, il faut **un module sensiblement constant sur toutes les fréquences utiles**, ici de la fondamentale jusqu’aux derniers harmoniques étudiés. Un gain uniforme différent de 1 modifie l’échelle verticale, pas la forme du spectre.

Pour le chronogramme, une phase qui correspond simplement à un retard commun préserve en outre la forme de l’onde. La courbe en décibels renseigne directement sur le module, non sur cette dernière propriété.

### Q6
> [!INDICATION]
> Comparer d’abord une même colonne de fréquences aux différentes dates, puis les hauteurs relatives des raies à une même date.

#### Solution

La position d’une raie identifie le mode ; sa hauteur indique la contribution de ce mode à l’instant de l’analyse. En suivant la même raie sur les quatre spectres, on peut mesurer **sa loi d’extinction**. En comparant les raies, on peut savoir **quels modes persistent et comment évolue le timbre**.

En particulier, des harmoniques qui s’effacent tandis que la fondamentale reste visible correspondent à un son qui devient de plus en plus sinusoïdal. Les figures extraites ne permettent pas de donner les rapports de hauteur ni de classer avec certitude tous les modes par durée de vie.

### I.B – Estimation du facteur de qualité $Q$

### Q7
> [!INDICATION]
> Projeter les forces sur l’axe du déplacement compté depuis l’équilibre. Quel coefficient doit être égal à 1 avant d’identifier les paramètres ?

#### Solution

Le déplacement positif étire le ressort, qui exerce la force $-kx$. Le frottement $-\alpha\dot x$ s’oppose à la vitesse, quel que soit son signe. Les deux termes ont ainsi des rôles différents : l’un ramène la masse vers l’équilibre, l’autre dissipe l’énergie.

$$m\ddot x+\alpha\dot x+kx=0.$$

Une fois cette équation divisée par $m$, le coefficient de $x$ est $\omega_0^2=k/m$, celui de $\dot x$ est $\omega_0/Q=\alpha/m$. Ainsi

$$\boxed{\omega_0=\sqrt{k/m}}$$

$$\boxed{Q=\frac{m\omega_0}{\alpha}=\frac{\sqrt{km}}{\alpha}}$$

### Q8
> [!INDICATION]
> Considérer d’une part la limite sans frottement, d’autre part deux oscillateurs de même pulsation dont l’un perd plus d’énergie par cycle.

#### Solution

Dans la limite $\alpha=0$, on obtient un mouvement sinusoïdal de pulsation **$\omega_0$**, la pulsation propre non amortie. Elle s’exprime en **$\mathrm{rad\,s^{-1}}$** ; la fréquence en hertz est $f_0=\omega_0/(2\pi)$.

Le facteur de qualité **$Q$ est sans dimension**. À faible amortissement, il s’interprète comme $2\pi$ fois le rapport de l’énergie stockée à l’énergie perdue pendant un cycle. Un grand $Q$ signifie donc une perte faible par cycle. On retrouvera cette propriété sous une autre forme : le pic en régime forcé est d’autant plus étroit que $Q$ est grand.

### Q9
> [!INDICATION]
> Chercher les deux racines de l’équation caractéristique. Séparer leur partie réelle de leur partie imaginaire.

> [!INDICATION]
> Imposer la position initiale avant de calculer la pente à l’origine.

#### Solution

Avec $\gamma=\omega_0/(2Q)$, les racines sont $-\gamma\pm j\omega_d$ lorsque $Q>1/2$, où

$$\omega_d=\omega_0\sqrt{1-\frac{1}{4Q^2}}.$$

La solution réelle est une combinaison de sinus et de cosinus, multipliée par $e^{-\gamma t}$. À $t=0$, le cosinus serait le seul terme non nul : son coefficient doit être nul. La dérivée en zéro du terme restant vaut son coefficient multiplié par $\omega_d$. On obtient

$$x(t)=\frac{V_0}{\omega_d}e^{-\gamma t}\sin(\omega_dt).$$

Pour $Q\gg1$, on remplace $\omega_d$ par $\omega_0$ à la précision étudiée :

$$\boxed{x(t)\simeq\frac{V_0}{\omega_0}e^{-t/\tau_A}\sin(\omega_0t)},\qquad \tau_A=\frac{2Q}{\omega_0}.$$

**Pour le croquis :** tracer les enveloppes opposées d’amplitude $|V_0|e^{-t/\tau_A}/\omega_0$, puis une sinusoïde partant de l’origine avec la pente $V_0$. Les passages par zéro sont régulièrement espacés d’une demi-pseudo-période.

> [!PIEGE]
> « Faible amortissement » permet de simplifier la pseudo-pulsation, pas de supprimer l’exponentielle quand l’expérience dure autant que le temps d’extinction.

### Q10
> [!INDICATION]
> Quel tracé permettrait de distinguer une enveloppe exponentielle d’une enveloppe qui diminuerait de la même quantité à chaque période ?

#### Solution

Le modèle prévoit une décroissance d’une **même fraction** par pseudo-période. Si $b_k$ est l’amplitude d’une crête et $T_d$ la pseudo-période, le rapport $b_{k+1}/b_k$ vaut $e^{-T_d/\tau_A}$ pour des crêtes de même signe. Sur un graphique de $\ln b_k$ en fonction du temps, les points doivent donc s’aligner.

Une oscillation dont l’amplitude diminue sur de nombreux cycles, avec une enveloppe d’allure exponentielle, est compatible avec le frottement fluide. La comparaison est meilleure sur la portion dominée par un mode : des battements ou une superposition d’harmoniques au début ne réfutent pas le modèle de **chaque** mode. L’extraction ne permet pas de contrôler l’ajustement sur la figure 3.

### Q11
> [!INDICATION]
> Suivre uniquement le pic du mode 1. Prendre un rapport d’amplitudes pour éliminer la sensibilité du microphone.

> [!INDICATION]
> Le logarithme transforme une décroissance exponentielle en relation affine entre deux dates.

#### Solution

La hauteur $a(t)$ de la raie du mode 1 est proportionnelle à son amplitude. En prenant par exemple $t_a=1\ \mathrm s$ et $t_b=4\ \mathrm s$, on forme

$$\ln\frac{a(t_a)}{a(t_b)}=\frac{t_b-t_a}{\tau_A}.$$

À faible amortissement, on peut remplacer $f_0$ par $f_1$. La mesure à effectuer est donc

$$\boxed{Q\simeq\frac{\pi f_1(t_b-t_a)}{\ln[a(t_a)/a(t_b)]}}.$$

Pour ces deux dates, le numérateur vaut environ $5{,}1\times10^3$. Autre façon de donner l’échelle : **chaque seconde de constante de décroissance d’amplitude correspond à $Q\simeq1{,}7\times10^3$**. Si l’extinction significative a lieu à l’échelle de la seconde, l’ordre de grandeur suggéré est le millier. On ne peut pas le préciser par une mesure indépendante sans les ordonnées des pics.

> [!METHODE]
> Un spectre gradué en volts mesure ici une amplitude. L’énergie est proportionnelle au carré de cette amplitude et décroît deux fois plus vite dans l’exponentielle.

### Q12
> [!INDICATION]
> Écrire mentalement la réponse comme la somme d’une réponse permanente et d’un terme qui dépend des conditions initiales. Lequel doit disparaître ?

#### Solution

Lorsque l’excitation sinusoïdale commence, le déplacement n’est pas encore celui de la solution forcée. La différence obéit à l’équation homogène de Q7 et son enveloppe décroît comme $e^{-t/\tau_A}$. Pour ne garder qu’une fraction $\epsilon$ du transitoire initial, il faut attendre

$$t_\epsilon=\tau_A\ln(1/\epsilon).$$

On attend ainsi environ $3\tau_A$ pour 5 %, ou $4{,}6\tau_A$ pour 1 %. À l’échelle déduite en Q11, cela représente **quelques secondes**, et non quelques périodes de 1,85 ms. Un balayage trop rapide en fréquence ne donnerait donc pas la courbe de réponse permanente.

## Partie II — Étude de la résonance en amplitude du verre en régime sinusoïdal forcé

L’excitation a maintenant une fréquence imposée. On prédit l’amplitude du déplacement, puis on la mesure à partir d’une longueur optique observable : l’interfrange.

### II.A – Approche théorique

### Q13
> [!INDICATION]
> Identifier, dans la représentation complexe, ce qui reste constant pendant que le facteur temporel tourne.

#### Solution

On écrit $x(t)=\operatorname{Re}(\underline X e^{j\omega t})$. Le coefficient **$\underline X=Xe^{j\varphi}$ est l’amplitude complexe**. Il ne dépend pas du temps en régime forcé permanent. Son module est le déplacement maximal par rapport à l’équilibre ; son argument est la phase initiale $\varphi$ du déplacement.

Si l’excitation commence avec une phase $\Phi$ non nulle, son avance ou son retard relativement au déplacement fait intervenir **la différence des phases**, et non $\varphi$ seule : la phase de la réponse moins celle de l’excitation vaut $\varphi-\Phi$.

### Q14
> [!INDICATION]
> Transformer chaque dérivée en multiplication complexe. Ne prendre le module qu’après avoir additionné les termes du dénominateur.

#### Solution

La dérivée seconde apporte $-\omega^2$, la dérivée première $j\omega$. On obtient donc

$$\underline X=\frac{A_0e^{j\Phi}}{(\omega_0^2-\omega^2)+j\omega_0\omega/Q}.$$

Le module de $a+jb$ est $\sqrt{a^2+b^2}$ et celui de $e^{j\Phi}$ vaut 1. D’où, pour une amplitude d’excitation positive,

$$\boxed{X=\frac{A_0}{\sqrt{(\omega_0^2-\omega^2)^2+(\omega_0\omega/Q)^2}}}.$$

L’amplitude $A_0$ a les dimensions d’une accélération ; le dénominateur a celles de $\mathrm{s^{-2}}$. Le résultat est bien un déplacement.

### Q15
> [!INDICATION]
> Tester successivement la sollicitation constante, une sollicitation très rapide et le voisinage de la pulsation propre.

#### Solution

À $\omega=0$, l’équation forcée se réduit à l’équilibre statique : $X(0)=A_0/\omega_0^2$. Le graphe **ne part donc pas de zéro**. À grande pulsation, l’inertie domine et $X\simeq A_0/\omega^2$ : le graphe **revient vers zéro**. Enfin à $\omega=\omega_0$, le terme réel du dénominateur s’annule ; pour un grand $Q$, la réponse y est nettement plus grande qu’à fréquence nulle.

On doit choisir **la courbe qui part d’une valeur finie non nulle, présente un pic et décroît ensuite vers zéro**. Les quatre légendes « Graphe 1 » à « Graphe 4 » sont présentes sans les courbes : elles ne permettent pas d’attribuer un numéro.

> [!PIEGE]
> Une courbe très sélective en déplacement ressemble près du sommet à un passe-bande. C’est la limite statique qui permet de ne pas les confondre.

### Q16
> [!INDICATION]
> Au lieu de dériver une expression avec racine au dénominateur, chercher le minimum de son dénominateur au carré.

> [!INDICATION]
> Prendre comme variable le carré de la pulsation réduite et contrôler le domaine de cette variable.

#### Solution

Avec $u=\omega^2/\omega_0^2$, le dénominateur au carré, divisé par $\omega_0^4$, s’écrit

$$D(u)=(1-u)^2+\frac{u}{Q^2}.$$

C’est un trinôme à coefficient dominant positif. Sa dérivée $2(u-1)+1/Q^2$ s’annule en $u_r=1-1/(2Q^2)$. Il n’y a de pic à pulsation **non nulle** que si ce sommet est à l’intérieur du domaine $u>0$, soit

$$\boxed{Q>Q_0=\frac{1}{\sqrt2}}.$$

À l’égalité, le maximum est encore à la pulsation nulle.

> [!PIEGE]
> Le seuil d’apparition d’oscillations libres amorties est $1/2$ ; celui de la résonance forcée **en déplacement** est $1/\sqrt2$. Les deux expériences ne posent pas la même question.

### Q17
> [!INDICATION]
> Revenir de la variable du trinôme à une pulsation positive.

#### Solution

Le minimum est atteint pour $\omega_r^2/\omega_0^2=u_r$. En prenant la racine positive,

$$\boxed{\omega_r=\omega_0\sqrt{1-\frac{1}{2Q^2}}}.$$

Le maximum du déplacement se trouve donc **légèrement au-dessous** de la pulsation propre non amortie.

### Q18
> [!INDICATION]
> Évaluer l’ordre de la correction relative à la pulsation propre lorsque les pertes deviennent faibles.

#### Solution

Le développement de la racine donne $\omega_r/\omega_0\simeq1-1/(4Q^2)$. Pour le verre, la précision recherchée ne justifie pas de conserver cette correction :

$$\boxed{\omega_r\simeq\omega_0}.$$

Ainsi la mesure de fréquence libre fournit une très bonne fréquence de départ pour rechercher le pic forcé.

### Q19
> [!INDICATION]
> Utiliser la réponse à la pulsation trouvée en Q17. Dans la limite de Q18, quel terme empêche l’amplitude de diverger ?

#### Solution

Pour le calcul exact, on remplace $u$ par $u_r$ dans $D(u)$ :

$$D(u_r)=\frac{1}{Q^2}\left(1-\frac{1}{4Q^2}\right).$$

Il s’ensuit

$$X_r=\frac{A_0Q}{\omega_0^2\sqrt{1-1/(4Q^2)}}.$$

Pour le grand $Q$ envisagé, on trouve plus directement le même résultat approché en évaluant Q14 en $\omega_0$ : il ne reste que le terme d’amortissement au dénominateur. Ainsi

$$\boxed{X_r\simeq Q\frac{A_0}{\omega_0^2}}.$$

**Le pic amplifie le déplacement statique d’un facteur voisin de $Q$**, pour la même amplitude de force fournie.

### Q20
> [!INDICATION]
> Rappeler à quel rapport d’amplitudes correspond une baisse de 3 dB. Mesurer la largeur du pic, pas sa demi-largeur.

#### Solution

On définit $\omega_1<\omega_r<\omega_2$ par $X(\omega_1)=X(\omega_2)=X_r/\sqrt2$. Pour retrouver la largeur, posons $\eta=(\omega-\omega_0)/\omega_0$. Près du sommet, $1-(\omega/\omega_0)^2\simeq-2\eta$. Dans le terme d’amortissement déjà petit, on peut remplacer $\omega/\omega_0$ par 1. Alors

$$\left(\frac{X_r}{X}\right)^2\simeq 1+4Q^2\eta^2.$$

Aux coupures, le membre de gauche vaut 2 : les écarts relatifs valent environ $-1/(2Q)$ et $+1/(2Q)$. On obtient

$$\boxed{\Delta\omega\simeq\frac{\omega_0}{Q}}.$$

La même relation existe en hertz : $\Delta f\simeq f_0/Q$. Pour la résonance en **déplacement**, on l’utilise ici à grand $Q$.

### II.B – Tracé expérimental

### Q21
> [!INDICATION]
> Remplacer le trajet brisé par le miroir par un trajet rectiligne issu de l’image virtuelle. Qu’est-ce qui limite physiquement le faisceau réfléchi ?

#### Solution

Notons $A$ et $B$ les bords gauche et droit du miroir. Procéder ainsi sur la figure A :

1. Relier $S$ à $A$ et à $B$ pour les rayons incidents limites.
2. Depuis $S'$, tracer les droites passant par $A$ et par $B$. Prolonger chacune **au-delà du point de réflexion** jusqu’à l’écran. Le segment allant du miroir à l’écran est le rayon réfléchi physique.
3. Hachurer la partie de l’écran **entre ces impacts** qui reçoit également la lumière directe de $S$.

Pour un point de cette zone, la droite $S'M$ coupe effectivement le miroir ; la droite $SM$ fournit le second rayon. En dehors, disposer de deux sources géométriques sur le dessin ne suffit pas : l’un des deux trajets physiques manque.

### Q22
> [!INDICATION]
> Écrire les deux distances par le théorème de Pythagore, en plaçant l’origine des cotes dans le plan du miroir.

> [!INDICATION]
> Rationaliser la différence de racines ou développer chacune d’elles. Traiter seulement ensuite la phase à la réflexion.

#### Solution

Posons $L_s=\ell+d$. Pour le rayon direct, l’écart transversal entre source et point d’observation vaut $x-\Delta$ ; pour le rayon réfléchi, il faut partir de l’image, d’où $x+\Delta$. La différence géométrique est $S'M-SM$. En multipliant et divisant par la somme des deux distances,

$$\delta_g=\frac{(x+\Delta)^2-(x-\Delta)^2}{S'M+SM}.$$

Le numérateur vaut exactement $4x\Delta$. À petits angles, le dénominateur vaut environ $2L_s$. Donc

$$\boxed{\delta_g\simeq\frac{2x\Delta}{\ell+d}}.$$

Une phase de $\pi$ est équivalente à une marche de $\lambda/2$, si bien que la différence de marche qui intervient dans les interférences vaut

$$\boxed{\delta=\delta_g+\frac{\lambda}{2}\pmod{\lambda}}.$$

> [!METHODE]
> Séparer géométrie et phase évite d’attribuer à la réflexion un allongement matériel du trajet. Ajouter ou retrancher $\lambda/2$ donne ici la même phase modulo $2\pi$.

### Q23
> [!INDICATION]
> Comparer les conditions d’interférence pour deux franges consécutives de même nature.

#### Solution

Deux franges brillantes consécutives correspondent aux différences de marche $m\lambda$ et $(m+1)\lambda$. En soustrayant ces conditions, le terme constant $\lambda/2$ disparaît :

$$\delta(x+i)-\delta(x)=\frac{2\Delta}{L_s}\,i.$$

Cette différence vaut $\lambda$. Il en résulte

$$\boxed{i=\frac{\lambda L_s}{2\Delta}}.$$

La réflexion échange les positions des franges brillantes et sombres par rapport au calcul purement géométrique, **pas l’interfrange**.

### Q24
> [!INDICATION]
> Garder la source réelle fixe et chercher où se trouve son symétrique lorsque le plan du miroir se déplace.

#### Solution

La source reste à la cote $\Delta$, tandis que le plan du miroir se trouve maintenant à $x_m$. La cote de l’image est $2x_m-\Delta$, car le miroir est à mi-distance entre source et image. Leur séparation devient donc $2(\Delta-x_m)$ pour $x_m<\Delta$.

Le déplacement du plan médian déplace aussi les franges, mais pour calculer **l’écart entre franges**, c’est la séparation des deux sources qui compte. Avec l’axe positif orienté vers la source et $X<\Delta$,

$$\boxed{i(t)=\frac{\lambda(\ell+d)}{2[\Delta-X\cos(\omega t+\varphi)]}}.$$

Vérification du signe : quand le miroir se rapproche de la source, les sources réelle et virtuelle se rapprochent ; les franges s’écartent.

### Q25
> [!INDICATION]
> Écrire les deux valeurs extrêmes du dénominateur. Dans quelle grandeur le déplacement intervient-il linéairement ?

#### Solution

À $x_m=+X$, l’interfrange est maximal ; à $x_m=-X$, il est minimal. Écrivons les inverses :

$$\frac{1}{i_{\max}}=\frac{2(\Delta-X)}{\lambda L_s},$$

$$\frac{1}{i_{\min}}=\frac{2(\Delta+X)}{\lambda L_s}.$$

La différence élimine $\Delta$ :

$$\boxed{X=\frac{\lambda L_s}{4}\left(\frac1{i_{\min}}-\frac1{i_{\max}}\right)}.$$

Le signe est positif puisque $i_{\min}<i_{\max}$. Le facteur $1/4$ rend compte à la fois de la séparation source–image et de la différence entre les deux déplacements extrêmes.

### Q26
> [!INDICATION]
> Comparer la période calculée en partie I à la durée sur laquelle l’œil intègre la lumière.

#### Solution

Près du mode 1, l’interfrange parcourt toutes ses valeurs en environ $1{,}85\ \mathrm{ms}$. Plusieurs oscillations se produisent pendant le temps d’intégration visuelle. **On ne peut pas suivre à l’œil l’élargissement et le resserrement successifs des franges.** Un grossissement optique seul ne résoudrait pas ce problème temporel.

### Q27
> [!INDICATION]
> Comparer la phase du mouvement à deux instants de prise de vue successifs. Imposer une condition qui demeure vraie quand on règle la phase du générateur.

#### Solution

Deux images séparées de $T_i=1/f_i$ correspondent à des phases séparées de $\omega T_i$. Pour photographier systématiquement la même phase, on impose $\omega T_i=2\pi k$ :

$$\boxed{f_i=\frac{f}{k}=\frac{\omega}{2\pi k},\qquad k\in\mathbb N^*}.$$

Le plafond de la caméra donne $k\geq\lceil f/(100\ \mathrm{Hz})\rceil$. Près de 540 Hz, le premier choix possible est $k=6$, soit environ **90 images par seconde**. Chaque pose doit être assez courte pour que les franges ne soient pas brouillées pendant l’exposition.

> [!PIEGE]
> Il s’agit de figer **une phase**, pas de filmer toutes les phases pour reconstruire la vibration. Une immobilité accidentelle serait aussi possible en photographiant alternativement deux passages par $x_m=0$ séparés d’un nombre impair de demi-périodes ; elle ne persisterait pas quand on changerait la phase initiale en Q28.

### Q28
> [!INDICATION]
> Une image fixe renseigne-t-elle sur l’ensemble du mouvement, ou sur un instant particulier du cycle ?

#### Solution

La stroboscopie donne toujours la valeur de l’interfrange à **la même phase relative entre le mouvement et l’horloge de la caméra**. Rien ne garantit qu’à cette phase le miroir soit à une extrémité de sa course.

À fréquence fixée, le déphasage du verre par rapport à l’excitation est constant. Modifier $\Phi$ fait donc varier $\varphi$ de la même quantité, sans changer $X$. On explore ainsi les différentes valeurs de $i$ et l’on cherche les deux extrema de Q25. Le réglage de phase n’est pas nécessaire pour mesurer **un** interfrange sur une image : il est nécessaire pour déduire l’amplitude complète du mouvement.

### Q29
> [!INDICATION]
> Mesurer plusieurs interfranges d’un coup entre centres de franges de même nature. Quelle image correspond au plus grand inverse de l’interfrange ?

> [!INDICATION]
> Convertir la distance entre pixels en longueur sur le capteur et utiliser la différence obtenue en Q25.

#### Solution

Sur chaque image, prendre deux centres de franges brillantes, éloignés et bien repérés. S’ils sont à $p$ pixels l’un de l’autre et qu’il y a $N$ **intervalles** entre eux, on a

$$i=\frac{p}{N}\times1\ \mu\mathrm m.$$

La figure la plus serrée donne $i_{\min}$, la plus lâche donne $i_{\max}$. Comme $L_s=0{,}50\ \mathrm m$ et $\lambda=633\ \mathrm{nm}$, la formule prête à l’emploi est

$$X\simeq (7{,}9\times10^{-8}\ \mathrm{m^2})\left(\frac1{i_{\min}}-\frac1{i_{\max}}\right).$$

Autre exploitation : sur une même largeur $W$, compter les nombres d’interfranges $N_{\mathrm{serré}}$ et $N_{\mathrm{large}}$, fractions d’intervalle comprises. Leur différence vaut $W(1/i_{\min}-1/i_{\max})$. Pour $W=100\ \mu\mathrm m$, une différence d’un intervalle correspondrait à environ **0,79 mm de déplacement d’amplitude** dans ce montage. Ce facteur de conversion n’est pas la valeur mesurée de $X$.

Les images extraites ne montrent pas les franges, donc ni $p/N$ ni la différence des nombres d’intervalles ne sont disponibles. En pratique, si les six phases ne capturent pas tout à fait les extrema, leur exploitation sous-estime $X$.

### Q30
> [!INDICATION]
> Le graphe est normalisé en amplitude. Repérer le sommet, puis choisir l’horizontale permettant d’appliquer Q20.

#### Solution

L’abscisse du sommet donne $f_r$. Le domaine exploré situe ce sommet **vers 540 Hz**, en accord avec le fondamental repéré dans l’analyse libre. Pour obtenir $Q$, il faut lire deux abscisses, de part et d’autre du pic, à la hauteur $1/\sqrt2\simeq0{,}707$, puis calculer

$$\boxed{Q\simeq\frac{f_r}{f_+-f_-}}.$$

Si les deux intersections sont dans la fenêtre de 3 Hz, on sait déjà que $Q$ est au moins de l’ordre de $540/3=180$. Pour comparaison, $Q$ de l’ordre de $10^3$ correspondrait à une largeur de l’ordre de $0{,}5\ \mathrm{Hz}$. Le tracé manquant interdit de transformer cet ordre de grandeur issu de la partie I en une deuxième mesure indépendante.

Le rapprochement avec II.A se fait sur **deux critères distincts** : le sommet doit être très proche de $f_0$, et sa largeur relative doit être petite devant 1.

### Q31
> [!INDICATION]
> Comparer des grandeurs dans la même unité : traduire la précision annoncée en hertz près du mode 1, puis la comparer à la tolérance de désaccord.

#### Solution

La gamme du GBF n’est pas l’obstacle : elle contient largement 540 Hz. En revanche, pour une précision de 0,5 % de la fréquence, l’incertitude à cette fréquence est

$$\delta f_{\mathrm{GBF}}\simeq0{,}005\times540\ \mathrm{Hz}\simeq2{,}7\ \mathrm{Hz}.$$

Pour rester entre les coupures, le désaccord par rapport au sommet ne devrait pas dépasser environ $f_r/(2Q)$. Cette tolérance est bien plus petite que 2,7 Hz pour le $Q$ envisagé. **Afficher la fréquence nominale ne garantit donc pas la résonance.**

Il faut distinguer précision absolue, finesse de réglage et stabilité. Un appareil imparfaitement étalonné pourrait encore convenir si l’on cherche lentement le maximum observé et si le réglage est suffisamment fin et stable. La fiche fournie ne le garantit pas.

## Partie III — Mise en résonance du verre par rétroaction : Effet Larsen

On change de question : il n’y a plus de fréquence imposée par un GBF. Pour qu’un sifflement naisse, il faut à la fois que le signal se retrouve en phase après un tour et qu’il soit assez amplifié. La cavité acoustique, le microphone et le hautparleur sont étudiés séparément pour identifier leur rôle dans ces deux conditions.

### III.A – Première analyse de l’effet Larsen

### Q32
> [!INDICATION]
> Partir d’une petite fluctuation de pression au microphone et la suivre jusqu’à son retour au même point.

#### Solution

Le **microphone** convertit la fluctuation de pression en tension. L’**amplificateur** augmente le signal électrique qui commande le **hautparleur**. Celui-ci produit une nouvelle variation de pression, qui se propage à travers l’air jusqu’au microphone.

Si le retour est en phase et si, pour les petites amplitudes, son module est supérieur à celui de la perturbation initiale, le signal croît de tour en tour. Le bruit suffit à amorcer l’oscillation. En régime établi, des limitations telles que la saturation empêchent la croissance indéfinie. Le verre pourrait rayonner lui aussi, mais **le son direct du hautparleur atteint le microphone sans avoir besoin du verre** : une boucle indépendante du mode 1 est déjà fermée.

### Q33
> [!INDICATION]
> Relier la notion de sifflement pur à son spectre. Choisir le signe du retard correspondant à une propagation vers le microphone.

#### Solution

Le modèle du sifflement est une **onde acoustique progressive quasi sinusoïdale** : une raie domine le spectre, contrairement au son multimodal initial du verre. Si $z=0$ est la position du hautparleur, l’oscillation en $z$ reproduit celle de la source avec le retard $z/c$. Dans le modèle sans atténuation,

$$\boxed{s(z,t)=S_0\cos\!\left[2\pi f\left(t-\frac{z}{c}\right)+\phi_0\right]}.$$

La constante $\phi_0$ dépend du choix de l’origine des temps. Une crête correspond à $t-z/c$ constant : elle se déplace bien vers les $z$ croissants.

### Q34
> [!INDICATION]
> Examiner la phase, et non seulement l’amplitude, à la fin d’un tour de boucle.

#### Solution

Entre le hautparleur et le microphone, le déphasage de propagation vaut en valeur absolue $2\pi f d/c$. Le retour électrique est supposé sans retard et sans déphasage supplémentaire. Pour que le nouveau signal du hautparleur reproduise en phase celui qui avait lancé l’onde, le retard doit donc valoir un nombre entier de périodes :

$$\frac{d}{c}=\frac{n}{f}.$$

Comme $\lambda=c/f$, on obtient

$$\boxed{d=n\lambda_n,\qquad n\in\mathbb N^*}.$$

> [!PIEGE]
> Ce n’est pas la condition de deux nœuds aux extrémités d’un tuyau. Ici l’onde acoustique parcourt la distance $d$ **dans un seul sens**, puis le signal revient électriquement.

### Q35
> [!INDICATION]
> Maintenir le numéro de mode fixé en faisant varier la longueur de la cavité.

#### Solution

Pour le rang $n$, la longueur d’onde est $d/n$. La fréquence correspondante est donc

$$\boxed{f_n(d)=\frac{nc}{d}}.$$

Le produit $f_nd$ est constant et vaut **$K_n=nc$**. Chaque entier donne ainsi sa propre hyperbole. À distance fixée, en revanche, les fréquences sont régulièrement espacées de $c/d$.

### Q36
> [!INDICATION]
> Distinguer les points réellement mesurés du prolongement des courbes et des limites de l’axe vertical.

#### Solution

Tracer mentalement deux horizontales : l’une passe par le point expérimental le plus bas, l’autre par le plus haut, **sans se limiter à une seule hyperbole**. Leurs ordonnées donnent respectivement $f_1$ et $f_2$ de la partie III. Ici, $f_1$ désigne la borne basse des sifflements, et non le fondamental du verre de la partie I.

Les graduations de 2,6 à 3,4 kHz placent l’expérience dans une bande **autour de 3 kHz**. La valeur des deux ordonnées extrêmes ne peut pas être confirmée sans les points : recopier la première et la dernière graduation ne constituerait pas une mesure.

### III.B – Le microphone électrostatique

### III.B.1) Capacité du condensateur au repos

### Q37
> [!INDICATION]
> Pour la direction du champ, chercher des plans de symétrie passant par le point d’observation. Pour ses variables, chercher des translations laissant la distribution inchangée.

#### Solution

On étudie d’abord **la plaque $P_1$ seule**. Par un point $M$ extérieur à cette plaque passent deux plans distincts, chacun contenant la normale à la plaque en direction de $M$. La réflexion dans chacun de ces plans conserve la répartition uniforme des charges. Le champ en $M$ doit appartenir aux deux plans : il est donc porté par leur intersection, la normale.

Par ailleurs, translater $M$ parallèlement à la plaque ne change rien à la configuration relative de la nappe infinie. Les deux coordonnées tangentielles n’interviennent pas :

$$\boxed{\vec E_1(M)=E_{1x}(x)\vec e_x}.$$

À ce stade, on ne sait pas encore par ce seul argument si le module dépend de la distance à la plaque.

### Q38
> [!INDICATION]
> Cette fois, utiliser le plan chargé lui-même comme plan de symétrie et réfléchir aussi le vecteur champ.

#### Solution

Si $M'$ est le reflet de $M$ dans $P_1$, le champ en $M'$ est le reflet du champ en $M$, puisque la distribution de charges est sa propre image. La composante normale d’un vecteur change de signe lors de cette réflexion ; le champ n’a pas d’autre composante. On obtient donc

$$\boxed{\vec E_1(M')=-\vec E_1(M)}.$$

Les deux champs ont le même module. C’est ce qui permet d’évaluer le flux suivant avec une seule inconnue.

### Q39
> [!INDICATION]
> Construire une surface fermée pour laquelle le flux latéral est nul et les deux autres contributions sont égales.

#### Solution

Prenons une « boîte de Gauss » cylindrique traversant $P_1$, d’axe normal au plan. Ses deux faces d’aire $B$ sont dans des plans parallèles à $P_1$, à distances égales de la nappe. Sur la paroi latérale, le champ est tangent : le flux y est nul.

Notons $E_{1x}(a)$ la composante du côté $x=a>0$. Le flux de la face droite vaut $BE_{1x}(a)$ ; celui de la face gauche a **le même signe**, car le champ et la normale sortante ont tous deux changé de sens. Gauss donne

$$2BE_{1x}(a)=\frac{\sigma B}{\varepsilon_0}.$$

L’aire se simplifie et la distance $a$ n’intervient pas. Pour tout $x\ne0$,

$$\boxed{\vec E_1(x)=\frac{\sigma}{2\varepsilon_0}\operatorname{sgn}(x)\vec e_x}.$$

Le champ est dirigé **vers l’extérieur** de la nappe positive.

### Q40
> [!INDICATION]
> Dessiner les deux flèches de champ séparément dans chacune des trois régions. La seconde plaque porte une charge négative.

#### Solution

La plaque négative crée un champ de même module que la plaque positive, mais dirigé **vers** $P_2$. Pour $x<0$, les deux champs sont opposés ; il en va de même pour $x>e$. Entre $0$ et $e$, ils pointent tous deux vers $P_2$ et s’ajoutent :

$$\vec E(x)=
\begin{cases}
\vec 0 & x<0,\\
\dfrac{\sigma}{\varepsilon_0}\vec e_x & 0<x<e,\\
\vec 0 & x>e .
\end{cases}$$

Ce **champ uniforme entre les plaques, nul à l’extérieur** est le résultat du modèle sans effets de bord. Pour une nappe de charge d’épaisseur nulle, on donne les deux limites du champ à la surface plutôt qu’une valeur unique sur la nappe.

### Q41
> [!INDICATION]
> Intégrer le champ d’une armature à l’autre en contrôlant le signe : à quel endroit le potentiel doit-il être le plus élevé ?

#### Solution

Le potentiel décroît dans le sens du champ, de $P_1$ vers $P_2$. On a donc

$$u_c=V_{P_1}-V_{P_2}=\int_0^e E_x\,\mathrm dx.$$

Le champ est uniforme, d’où $u_c=\sigma e/\varepsilon_0$. En remplaçant $\sigma$ par $q/S$ et en identifiant avec $u_c=q/C_0$, on trouve

$$\boxed{C_0=\frac{\varepsilon_0 S}{e}}.$$

Une plus grande surface augmente la capacité ; écarter les armatures la diminue. Ces deux tendances serviront à contrôler le signe en Q42.

### III.B.2) Réponse du circuit électrique en régime permanent sinusoïdal

### Q42
> [!INDICATION]
> Exprimer l’entrefer et non la position de la membrane seule. Former ensuite un petit paramètre sans dimension.

#### Solution

La plaque fixe est en $x=e$. Quand la plaque mobile avance de $x_1>0$, l’entrefer diminue : il vaut $e-x_1$. Le même calcul électrostatique donne instantanément

$$C(t)=\frac{C_0}{1-x_1(t)/e}.$$

Comme $|x_1|/e\ll1$, le développement de $1/(1-y)$ au premier ordre donne $1+y$. Ainsi

$$C(t)\simeq C_0+C_1\cos(\omega t),$$

avec

$$\boxed{C_1=C_0\frac{X_1}{e}}.$$

Le signe positif est cohérent : la capacité est maximale quand l’entrefer est minimal.

### Q43
> [!INDICATION]
> Partir de la charge de l’armature positive. Quelle expression doit être dérivée lorsque la capacité elle-même varie ?

#### Solution

La résistance et le condensateur se partagent la tension de polarisation : $u_c=U_0-u$. La charge positive vaut donc $q=C(t)(U_0-u)$. Avec le courant de charge pour convention, on a simultanément $i=\dot q$ et $u=Ri$. La relation du circuit est

$$\boxed{\frac{u}{R}=\frac{\mathrm d}{\mathrm dt}\big[C(t)(U_0-u)\big]}.$$

Sous forme développée, elle s’écrit aussi

$$RC(t)\dot u+[1+R\dot C(t)]u=RU_0\dot C(t).$$

> [!PIEGE]
> Écrire $i=C\dot u_c$ comme pour un condensateur fixe ferait perdre le terme $\dot C\,u_c$. C’est précisément ce terme qui produit le signal à partir de la polarisation continue.

### Q44
> [!INDICATION]
> Déterminer d’abord le point de repos. Développer ensuite la charge en comptant les ordres en $X_1/e$ avant de dériver.

#### Solution

Au repos permanent, le courant est nul, donc $u=0$ et $q=C_0U_0$. Écrivons $C=C_0+\delta C$. La tension mesurée $u$ et la variation $\delta C$ sont du premier ordre en la petite amplitude mécanique. Dans le produit donnant la charge, il reste au premier ordre

$$q\simeq C_0U_0+U_0\delta C-C_0u.$$

On a négligé $-\delta C\,u$, du second ordre. En dérivant et en utilisant $u/R=\dot q$, on obtient

$$\dot u+\frac{u}{RC_0}=\frac{U_0}{C_0}\dot{\delta C}.$$

Or $\delta C=C_1\cos(\omega t)$, et $-\sin(\omega t)=\cos(\omega t+\pi/2)$. Finalement,

$$\boxed{\dot u+\omega_0u=\omega A\cos(\omega t+\pi/2)}.$$

Ici **$\omega_0=1/(RC_0)$ est une pulsation de coupure électrique**, non la pulsation propre du verre. L’amplitude $A=U_0C_1/C_0=U_0X_1/e$ a les dimensions d’une tension.

### Q45
> [!INDICATION]
> Reprendre la méthode complexe de Q14, en tenant compte de la phase du second membre et du fait que l’équation est du premier ordre.

#### Solution

La phase $+\pi/2$ fournit un facteur $j$. L’amplitude complexe de la tension est

$$\underline U=A\frac{j\omega}{\omega_0+j\omega}.$$

Son module, pour $U_0>0$, vaut donc

$$\boxed{U=\frac{U_0X_1}{e}\frac{\omega}{\sqrt{\omega^2+\omega_0^2}}}.$$

À fréquence nulle, la capacité se fixe et le courant de la résistance disparaît. Pour $\omega\gg\omega_0$, à déplacement donné, la tension tend au contraire vers $A$. Ces limites contrôlent le sens du filtrage.

### Q46
> [!INDICATION]
> Construire les asymptotes à déplacement fixé, puis convertir les rapports d’amplitudes en décibels. Utiliser l’échelle logarithmique de fréquence de la figure 2.

#### Solution

Tant que la mécanique de la membrane ne fournit pas elle-même de sélectivité marquée, on compare les réponses électriques à $X_1$ donné. En prenant comme référence la valeur du palier $A$, le diagramme s’écrit

$$G_{\mathrm{dB}}=20\log_{10}(U/A)=-10\log_{10}\left[1+(\omega_0/\omega)^2\right].$$

- Pour $\omega\ll\omega_0$, $U/A\simeq\omega/\omega_0$ : multiplier la fréquence par dix ajoute 20 dB.
- Pour $\omega\gg\omega_0$, $U/A\simeq1$ : la réponse électrique est plate.
- À $\omega=\omega_0$, le module est à environ 3 dB sous le palier.

C’est le profil d’un **passe-haut du premier ordre**, compatible sous 10 kHz avec une atténuation des basses fréquences suivie d’une zone de sensibilité constante. Passer de $\log\omega$ à $\log f$ ne change pas la pente. Le contrôle chiffré des asymptotes demanderait le tracé de la figure 2.

### Q47
> [!INDICATION]
> Repérer la coupure du filtre électrique par rapport à son palier, et non par rapport au sommet du pic mécanique.

#### Solution

Il faut lire $f_c$ au niveau « palier moins 3 dB », ou à l’intersection des deux asymptotes du premier ordre. L’identification $\omega_0=2\pi f_c=1/(RC_0)$ donne

$$\boxed{C_0=\frac{1}{2\pi Rf_c}}.$$

Avec $R=10\ \mathrm{k\Omega}$, le produit $C_0f_c$ vaut environ $1{,}59\times10^{-5}\ \mathrm{F\,Hz}$. Il suffit donc de diviser cette valeur par la fréquence lue en hertz pour obtenir la capacité en farads. **Les graduations en fréquence sans la courbe ne déterminent pas cette coupure**, même en ordre de grandeur fiable.

### Q48
> [!INDICATION]
> Quelle fréquence faut-il utiliser maintenant : la coupure du circuit ou celle que révèle une résonance de la membrane ? Contrôler l’unité demandée.

#### Solution

Pour une masse $m_e$ rappelée par une raideur $k_e$, la pulsation propre mécanique vaut $\sqrt{k_e/m_e}$. En ordre de grandeur, c’est la pulsation associée au pic et non la coupure basse du microphone :

$$\sqrt{\frac{k_e}{m_e}}\sim2\pi f_{\mathrm{pic}}.$$

L’énoncé situe le phénomène au-delà de $10^4\ \mathrm{Hz}$ dans la zone haute fréquence de la figure, dont l’échelle s’étend à $10^5\ \mathrm{Hz}$. Pour une résonance dans les dizaines de kilohertz, on retient **une échelle de $10^5\ \mathrm{rad\,s^{-1}}$**. Une valeur plus précise exigerait l’abscisse du pic.

### Q49
> [!INDICATION]
> Superposer mentalement la bande des sifflements, le palier électrique et la zone de résonance mécanique.

#### Solution

Les sifflements se groupent autour de 3 kHz. Dans cette zone, le microphone a une réponse pratiquement plate ; le pic de sa membrane intervient à des fréquences nettement plus élevées. Deux modes voisins de la boucle, de part et d’autre de 3 kHz, sont donc convertis en tension avec des sensibilités voisines.

Le microphone est nécessaire pour fermer la boucle, mais **il n’explique pas la sélection d’une bande étroite autour du sifflement**. Il reste à rechercher un élément dont le gain varie fortement dans cette bande.

### III.C – Rôle du hautparleur dans la cavité acoustique

### Q50
> [!INDICATION]
> À tension d’excitation constante, que représente la tension du microphone dans sa plage de réponse uniforme ? Choisir le bon niveau pour lire les coupures.

#### Solution

Le montage de la figure 16 est utilisé **en boucle ouverte** : un GBF impose la fréquence et l’on mesure la réponse. Le microphone est presque uniforme dans la bande d’intérêt. À géométrie fixée, sa tension efficace est donc proportionnelle à l’amplitude de pression délivrée par le hautparleur.

Le profil qui privilégie une bande autour de son maximum est celui d’un **filtre passe-bande**. Sur la figure 17, il faut chercher le maximum $U_{m,\max}$, tracer une horizontale à $U_{m,\max}/\sqrt2$ et lire les deux intersections, $f_{c1}$ à gauche, $f_{c2}$ à droite. Le voltmètre donnant déjà une valeur efficace, aucune autre conversion crête–efficace n’est requise pour ce rapport. Les coupures ne peuvent pas être chiffrées sans la courbe.

### Q51
> [!INDICATION]
> La condition de phase et la condition d’amplification jouent-elles le même rôle dans la sélection ?

#### Solution

Pour une distance $d$ donnée, les fréquences qui reviennent en phase sont $nc/d$ : elles constituent une liste discrète. Mais une fréquence de cette liste ne donnera pas un sifflement si, après un tour, la fluctuation correspondante a diminué.

Le profil passe-bande du hautparleur favorise **les rangs dont la fréquence est dans sa bande de gain élevé**. Cela explique que, lorsque $d$ varie, les points de la figure 14 occupent plusieurs hyperboles tout en restant dans la même zone de fréquences. La cavité fixe les possibilités ; le hautparleur contribue à choisir celle qui s’entretient. Il n’est pas nécessaire que les limites observées soient exactement les coupures à $-3\ \mathrm{dB}$, puisque le seuil porte sur le gain total de boucle.

### Q52
> [!INDICATION]
> Suivre le chemin physique de la lumière jusqu’au retour au même point et dans le même sens. Comparer avec le trajet du son en Q34.

#### Solution

Les deux miroirs renvoient la lumière l’un vers l’autre. L’onde se propage donc dans **les deux sens** dans la cavité, et leur superposition forme une onde stationnaire. Après un aller-retour, la distance parcourue est $2L$ : l’accord de phase impose $2L=p\lambda$. On peut aussi dire qu’une longueur $L$ contient un nombre entier de demi-longueurs d’onde de l’onde stationnaire.

Dans la cavité acoustique de l’épreuve, le son va du hautparleur au microphone, mais aucun retour **acoustique** n’est nécessaire. C’est la différence entre ce trajet simple et l’aller-retour optique qui produit **le facteur $1/2$ dans $L=p\lambda/2$**.

### Q53
> [!INDICATION]
> Calculer d’abord le pas du peigne en hertz. Seulement ensuite placer ses multiples sur l’axe en kilohertz de la figure B.

#### Solution

À $d=1{,}22\ \mathrm m$, l’écart entre deux fréquences possibles successives est

$$\Delta f_{\mathrm{modes}}=\frac{c}{d}\simeq278{,}7\ \mathrm{Hz}.$$

Il faut donc tracer **des traits verticaux aux abscisses $0{,}2787\,n$ en kHz**, pour tous les entiers positifs du domaine du graphique. Pour faciliter le report autour de la zone utile :

| Rang | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|
| Abscisse (kHz) | 2,51 | 2,79 | 3,07 | 3,34 | 3,62 |

Si l’on représente les modes pondérés, on arrête chaque trait à la hauteur du profil du hautparleur à cette fréquence. **L’abscisse vient de la longueur $d$ ; l’enveloppe vient de la réponse du hautparleur.** Le tracé du peigne en fréquence ne nécessite donc pas de connaître les hauteurs manquantes de l’annexe.

### Q54
> [!INDICATION]
> Une longueur de cavité donnée définit-elle un mode unique ? Considérer combien de dents du peigne peuvent rester suffisamment amplifiées.

#### Solution

La distance fixe l’espacement entre modes, mais ne fixe pas un seul entier $n$. Si deux dents du peigne sont bien placées sous le profil de réponse, chacune peut remplir simultanément les conditions de phase et de gain. Deux essais à la même distance peuvent ainsi sélectionner **deux fréquences différentes**, suivant les conditions d’amorçage. Les deux points ne prouvent pas que les deux sifflements étaient simultanés.

Pour vérifier l’attribution sur la figure 14, il faudrait calculer $fd/c$ pour chaque ordonnée : on devrait retrouver deux entiers. À cette distance, deux rangs consécutifs diffèrent d’environ $0{,}279\ \mathrm{kHz}$. Les candidats dans la plage graduée sont notamment 2,79, 3,07 et 3,34 kHz ; sans les deux points ou le profil utilisable, on ne peut pas désigner avec certitude la paire observée.

### Q55
> [!INDICATION]
> Séparer ce qui se passe le long d’une branche et ce qui se passe au changement de branche. Dans quel sens faut-il changer le rang pour rester près du maximum du hautparleur ?

#### Solution

Tant que le même rang s’entretient, sa fréquence $nc/d$ **diminue continûment** quand $d$ augmente. Le mode glisse alors vers le côté basse fréquence du profil. Un mode de rang supérieur peut se rapprocher du maximum et acquérir un gain de boucle plus élevé, ou devenir le seul qui puisse s’entretenir.

Le sifflement **saute alors vers une fréquence supérieure** à la même distance, généralement du rang $n$ au rang $n+1$. Sa fréquence recommence ensuite à décroître le long de la nouvelle hyperbole. Ainsi, sur une grande plage de distances, le rang augmente par sauts alors que les fréquences restent dans une bande limitée.

## Bilan

- **Reconnaître deux mesures du même amortissement.** L’extinction libre fournit $Q$ à partir d’un rapport d’amplitudes ; le pic forcé le fournit à partir d’une largeur à $-3\ \mathrm{dB}$. La vérification commune est $\tau_A\Delta f\simeq1/\pi$ à grand $Q$.
- **Identifier la grandeur optique qui varie linéairement.** Ce n’est pas l’interfrange, mais son inverse qui est affine en déplacement du miroir. La différence des inverses aux deux extrema élimine la position de repos inconnue.
- **Partir d’une loi exacte avant de linéariser.** Pour le microphone, c’est $q=C(t)u_c(t)$ qu’il faut dériver. L’ordre des petites variations décide ensuite quels produits négliger.
- **Séparer accord de phase et sélection en gain.** Le retard acoustique fixe un peigne ; le passe-bande du hautparleur favorise certains de ses modes. Ce raisonnement se transpose au laser en remplaçant le trajet simple par un aller-retour.

Le verre résonne près de 540 Hz, alors que la boucle directe siffle vers 3 kHz : **entendre un son intense ne prouve pas que le verre vibre fortement**. Le sujet établit les conditions d’une résonance, mais ne fournit pas de critère mécanique de rupture.
