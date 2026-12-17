# Centrale-Supélec MP — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aab5d1685847f3ba691590396a40f52ac50c4da3#diff-eecb93aabf6233877a7ed0d8437b7403de7f6bcb7b8697beb17f8e6784ccef6d) |

## Présentation du sujet

Le Sled emporte un siège, un passager et des capteurs sur une plateforme mobile. Le problème de conception est double : produire un mouvement longitudinal prescrit dans une salle de longueur limitée et savoir à quel point une simulation prédit le mouvement effectivement subi par le passager.

| Partie | Ce que l'on cherche à établir | Outils |
|---|---|---|
| I | Quel dispositif et quelles limites étudie-t-on ? | Lecture du cahier des charges |
| II, Q1–Q12 | La course tient-elle dans la salle ? Un appui risque-t-il de se soulever ? | Cinématique, torseur dynamique, actions de contact |
| III, Q13–Q35 | Peut-on régler l'accélération avec un retour de vitesse ? | Laplace, second ordre, Bode, correcteurs P et PI |
| IV, Q36–Q46 | Le moteur convient-il ? Qu'apportent les essais ? | Cinématique des courroies, énergie cinétique, analyse de signaux |
| V, Q47–Q48 | Qu'est-ce qui reste à valider ? | Critères temporels et graphe d'états |

**Organisation possible des 4 heures :** 45 min pour le prédimensionnement, 95 min pour l'asservissement, 60 min pour la réalisation et les essais, 30 min pour la synthèse, 10 min de relecture. Q1–Q3, Q8, Q27–Q32 et Q36–Q39 sont des enchaînements courts. La difficulté de Q40 réside moins dans le calcul que dans le choix de la frontière du système. Pour les lectures graphiques, commencer par écrire la grandeur à mesurer et son seuil : les axes seuls, sans les courbes, ne donnent pas une mesure.

## Partie I — Support d’étude

**I.A — Contexte.** La cinématique du chariot est étudiée, non la biomécanique cervicale. Pour la version avec volontaire, chaque phase dure $T=1\,\mathrm s$ et l'amplitude nominale vaut $a_c=0{,}3g$, avec $g=9{,}81\,\mathrm{m\,s^{-2}}$.

**I.B — Diagramme partiel des exigences du Sled pour les versions 0,3 g et 1 g.** Conserver la figure A à portée de main. En particulier, un dépassement de 20 % ou une erreur statique de 10 % est **à la limite exclue** (« inférieur »), tandis qu'un temps de réponse de $0{,}25\,\mathrm s$ est encore accepté (« ne doit pas dépasser »). Les masses de 30 à 150 kg sont celles du passager, distinctes de la masse mobile totale.

## Partie II — Pré-dimensionnement du Sled 0,3 g

On commence avec un mouvement imposé : aucune loi de moteur n'est nécessaire. On cherche ensuite si les forces permettant ce mouvement sont compatibles avec des contacts qui ne peuvent que pousser.

### II.A — Encombrement spatial du Sled 0,3 g

### Q1
> [!INDICATION]
> Quelle grandeur a pour dérivée l'accélération ? Utiliser le repos initial pour fixer la constante d'intégration.

#### Solution

La composante horizontale de l'accélération est constante entre 0 et $T$. Sur cet intervalle, on intègre $\dot v(t)=a_c$ à partir de la vitesse initiale nulle.

$$\boxed{v(t)=a_ct}$$

L'accélération passe brusquement de zéro à $a_c$ dans ce modèle ; la vitesse, elle, part continûment de zéro.

### Q2
> [!INDICATION]
> Étudier le signe de la pente de la vitesse de part et d'autre de l'instant de commutation.

#### Solution

Avant $T$, la pente est $+a_c$ ; après $T$, elle vaut $-a_c$. Le sommet du diagramme de vitesse se situe donc à $T$, et non à la fin des deux secondes.

$$V_{\max}=a_cT=0{,}3\times9{,}81\times1\,\mathrm{m\,s^{-1}}.$$

**$V_{\max}=2{,}943\,\mathrm{m\,s^{-1}}$** : le Sled idéal satisfait la limite de $3\,\mathrm{m\,s^{-1}}$ (Id 1.1.2).

### Q3
> [!INDICATION]
> Esquisser la vitesse sur les deux secondes. Que représente l'aire sous cette courbe ?

#### Solution

La vitesse redescend de $V_{\max}$ à zéro sur la deuxième seconde. Sa loi y est $v(t)=a_c(2T-t)$. Elle ne change pas de signe : le point le plus éloigné de la position initiale est atteint en fin de freinage. Chaque phase fait parcourir $a_cT^2/2$, d'où :

$$\boxed{x_{\max}=a_cT^2=2{,}943\,\mathrm m}$$

La course seule laisse environ $1{,}56\,\mathrm m$ sur les $4{,}5\,\mathrm m$ admissibles (Id 1.2). La compatibilité est donc possible, mais il faut encore loger le mobile.

> [!PIEGE]
> Une accélération négative n'est pas un mouvement de retour. Sur la deuxième seconde le chariot avance en ralentissant.

### II.B — Dimensionnement spatial de l’ensemble mobile

**II.B.1 — Détermination de l’effort normal $Y_B$.** Pour savoir si $B$ se soulève, on calcule sa réaction en supposant le contact établi, puis on vérifie le signe trouvé.

### Q4
> [!INDICATION]
> Tracer la frontière autour de tout ce qui se translate. Ne retenir que les actions qui traversent cette frontière.

#### Solution

Le système isolé est $S$ tout entier : passager, siège, plateforme et capteurs. Il est soumis :

- à la pesanteur, de résultante $-m_Sg\vec y_0$ appliquée en $G_S$ ;
- aux actions de contact du bâti en $A$ et $B$, respectivement $Y_A\vec y_0$ et $Y_B\vec y_0$ ;
- à la traction motrice $R\vec x_0$ en $C$.

Les contacts sont ponctuels, sans frottement dans ce modèle plan ; leur moment au point de contact est nul. Il n'y a pas à ajouter les forces entre le passager et le siège : elles sont intérieures au système choisi.

### Q5
> [!INDICATION]
> Distinguer le moment dynamique au centre de masse de celui en un autre point.

> [!INDICATION]
> Dans le transport de $G_S$ vers $A$, seule une composante de $\overrightarrow{AG_S}$ a un produit vectoriel non nul avec l'accélération.

#### Solution

Dans une translation, la vitesse angulaire est nulle et le moment cinétique propre du solide est nul. En son centre de masse, on a donc $\vec\delta_{G_S}=\vec 0$. Le torseur dynamique a en revanche une résultante $m_Sa_c\vec x_0$. Le moment transporté vaut :

$$\vec\delta_A=\overrightarrow{AG_S}\wedge m_Sa_c\vec x_0.$$

La composante verticale de $\overrightarrow{AG_S}$ est $h\vec y_0$. Comme $\vec y_0\wedge\vec x_0=-\vec z_0$, on trouve :

$$\boxed{\vec\delta_A=-m_Sa_ch\vec z_0}$$

> [!PIEGE]
> « Pas de rotation » ne donne pas un moment dynamique nul en tout point. En $A$, la résultante dynamique a un bras de levier $h$.

### Q6
> [!INDICATION]
> En quel point la réaction inconnue $Y_A$ a-t-elle un moment nul ?

> [!INDICATION]
> Pour chaque force, prendre la distance perpendiculaire entre $A$ et sa droite d'action ; déterminer ensuite le signe du moment.

#### Solution

On applique le théorème du moment dynamique à $S$ dans $R_0$ au point $A$, en projection sur $\vec z_0$. La réaction en $B$ tend à faire tourner dans le sens positif. Le poids appliqué à mi-entraxe et l'effort horizontal appliqué à la hauteur $d$ ont des moments négatifs. On obtient :

$$LY_B-\frac L2m_Sg-dR=-hm_Sa_c.$$

La réaction cherchée est donc :

$$\boxed{Y_B=\frac{m_Sg}{2}+\frac{dR-hm_Sa_c}{L}}$$

Contrôle : sans entraînement ni accélération, les deux appuis symétriques portent chacun la moitié du poids.

### II.B.2 — Détermination de la longueur $L$

### Q7
> [!INDICATION]
> Quel sens d'effort un sol peut-il exercer sur un objet simplement posé ?

#### Solution

L'appui est unilatéral. La solution calculée en supposant le contact établi n'est admissible que pour **$Y_B\geq 0$**. Une réaction négative supposerait que le sol retienne le chariot vers le bas. Pour $Y_B=0$, on est au seuil de basculement autour de $(A,\vec z_0)$ ; on conserve $Y_B>0$ si l'on veut éviter ce cas limite.

### Q8
> [!INDICATION]
> Reprendre le bilan extérieur de Q4 et choisir la projection où ne figure aucune réaction de contact.

#### Solution

On isole toujours $S$ dans le repère galiléen du bâti. Le théorème de la résultante dynamique s'écrit $\sum\vec F_{\mathrm{ext}}=m_S\vec a_{G_S}$. En projection horizontale, il ne reste que :

$$\boxed{R=m_Sa_c}$$

La projection verticale, indépendante, donne $Y_A+Y_B=m_Sg$.

### Q9
> [!INDICATION]
> Éliminer $R$ dans la réaction en $B$. Imposer ensuite l'admissibilité du contact.

#### Solution

Les efforts $R$ et $m_Sa_c$ ont la même intensité. Le terme qui décharge $B$ provient de la **différence des hauteurs** de leurs droites d'action dans le bilan de moments :

$$Y_B=\frac{m_Sg}{2}-m_Sa_c\frac{h-d}{L}.$$

Ici $h>d$, donc raccourcir le guidage décharge davantage $B$. La condition $Y_B\geq 0$ donne :

$$\boxed{L\geq \frac{2a_c(h-d)}{g}=L_{\min}}$$

À la limite, $A$ porte tout le poids. Pour conserver les deux points en appui avec une réaction non nulle, choisir $L>L_{\min}$.

### II.B.3 — Validation des exigences associées à la sécurité des passagers et à l’encombrement

### Q10
> [!INDICATION]
> Identifier ce qui dépend de la masse dans les deux termes de la réaction de Q9.

#### Solution

La part statique de $Y_B$ et le transfert de charge dynamique sont tous deux proportionnels à $m_S$. La masse se simplifie dans leur comparaison : **le même entraxe convient aux différentes masses**, avec les hypothèses de la figure 5. Cela suppose que $h$ et le centrage longitudinal de $G_S$ restent ceux du calcul. L'indépendance vis-à-vis de la masse n'est pas une indépendance vis-à-vis de la position du passager.

### Q11
> [!INDICATION]
> Le rapport $a_c/g$ est sans dimension. Exprimer les deux hauteurs dans la même unité avant la soustraction.

#### Solution

La différence de hauteur entre le centre de masse et la traction est de $1100-220=880\,\mathrm{mm}$. À $0{,}3g$, il vient :

$$L_{\min}=2\times 0{,}3\times 880\,\mathrm{mm}.$$

**L'entraxe limite vaut $528\,\mathrm{mm}$.** L'exigence 1.3, pour le basculement étudié en phase d'accélération, appelle un entraxe supérieur à cette cote si l'on veut une réserve. Sur le dispositif retenu, les galets au-dessus et en dessous du rail changent en outre la nature unilatérale du contact modélisé ici.

### Q12
> [!INDICATION]
> Distinguer la distance parcourue par un point, la longueur de rail nécessaire aux deux appuis et la longueur balayée par tout le mobile.

#### Solution

Les appuis peuvent être espacés de plus de $0{,}528\,\mathrm m$ sans sortir de la longueur $D=1\,\mathrm m$ du mobile. Quand le point arrière se déplace de $x_{\max}$, le point avant termine une longueur $D$ plus loin que la position initiale du point arrière. L'enveloppe longitudinale correspondante est :

$$x_{\max}+D=2{,}943+1{,}000=3{,}943\,\mathrm m.$$

Pour les seuls points de guidage, il faut un rail utile de longueur $x_{\max}+L$ (au moins $3{,}471\,\mathrm m$ à la limite). **Le prédimensionnement satisfait la contrainte d'emprise de 4,5 m**, avec environ $0{,}56\,\mathrm m$ au-delà de l'enveloppe balayée, à ne pas dépasser par les accessoires.

## Partie III — Mise en place d’un modèle numérique pour le Sled 0,3 g

La consigne d'essai est une accélération, le comparateur agit sur des vitesses. Le point décisif est d'identifier la fonction de transfert à laquelle s'appliquent les critères temporels. Les marges, elles, se lisent sur la boucle **ouverte**.

### III.A — Commande en vitesse sans correction

### Q13
> [!INDICATION]
> Comparer les grandeurs physiques désirées à l'entrée de l'essai, au comparateur et à la sortie de l'essai. Utiliser la figure 7 pour interpréter la figure 20.

#### Solution

A **intègre la consigne d'accélération** pour produire la consigne de vitesse, qui est une rampe pendant la première seconde. B **dérive la vitesse simulée** pour produire l'accélération simulée. Le signal du capteur de vitesse alimente le retour en amont de B. La figure 7 représente donc A par $1/p$ et B par $p$.

### Q14
> [!INDICATION]
> Parcourir la chaîne de la consigne d'accélération à l'accélération simulée en traitant d'abord la boucle de vitesse comme un seul bloc.

#### Solution

À conditions initiales nulles, $V_{\mathrm{consigne}}=a_{\mathrm{consigne}}/p$. La vitesse simulée s'en déduit par $H_{\mathrm{BF}}$. Enfin, $a_{\text{simulée}}=pV_{\text{simulée}}$. Les deux transformations en cascade se compensent.

$$\boxed{H_{\mathrm{acc}}(p)=p\,H_{\mathrm{BF}}(p)\frac1p=H_{\mathrm{BF}}(p)}$$

Le bureau d'études peut donc travailler sur une boucle mesurant la vitesse et prédire la réponse en accélération avec la même fonction de transfert. Cela ne veut pas dire que les deux **signaux** de sortie sont identiques.

### Q15
> [!INDICATION]
> Avant de mesurer une distance angulaire ou verticale sur Bode, vérifier que le croisement qui la définit existe.

#### Solution

Pour la marge de phase, il faudrait une pulsation à laquelle le module vaut 1. Sur la figure 8, même au sommet de la résonance, le gain est d'environ $-40\,\mathrm{dB}$ ($-40{,}4\,\mathrm{dB}$ d'après les données du sujet). Pour lire la marge de gain, on cherche la pulsation à laquelle la phase atteint $-180^\circ$. Pour ce second ordre, elle tend vers cette valeur à fréquence infinie, où le gain tend vers zéro.

**Marge de gain infinie ; pas de coupure à 0 dB et donc pas de valeur finie de marge de phase** (convention fréquente : marge infinie). Au sens des marges de sécurité, l'exigence 1.1.1.1.1 n'est pas mise en défaut. La stabilité de la BF se vérifie aussi avec son dénominateur du second degré à coefficients positifs.

> [!PIEGE]
> La distance de $40{,}4\,\mathrm{dB}$ entre le sommet de la courbe et l'axe $0\,\mathrm{dB}$ n'est pas la marge de gain. Il faut impérativement la phase critique pour lire cette dernière.

### Q16
> [!INDICATION]
> Utiliser deux informations différentes : la hauteur du plateau pour le gain statique, l'écart du pic au plateau pour l'amortissement.

> [!INDICATION]
> Élever au carré la relation de résonance et poser $X=\xi_{\mathrm{BO}}^2$. Une seule racine correspond à un pic à pulsation non nulle.

#### Solution

En basse fréquence, le gain est $20\log_{10}K_{\mathrm{BO}}$. On en tire **$K_{\mathrm{BO}}=10^{-41{,}5/20}\simeq 0{,}00841$**. Le rapport entre module au pic et module statique est $M_r=10^{1{,}1/20}$. L'équation pour l'amortissement est :

$$4X(1-X)=M_r^{-2}.$$

La résonance demande $X<1/2$. Cela sélectionne $X=(1-\sqrt{1-M_r^{-2}})/2$, d'où **$\xi_{\mathrm{BO}}\simeq 0{,}513$**. Pour ce second ordre, le maximum du module est atteint à $\omega_r=\omega_{0\,\mathrm{BO}}\sqrt{1-2X}$ ; cette relation se retrouve en minimisant le carré du module du dénominateur. Ainsi :

$$\boxed{\omega_{0\,\mathrm{BO}}=\frac{49{,}4}{\sqrt{1-2X}}\simeq 71{,}8\,\mathrm{rad\,s^{-1}}}$$

Garder l'amortissement non arrondi jusqu'à ce dernier calcul. Pour les questions suivantes, utiliser les paramètres arrondis indiqués dans le sujet.

### Q17
> [!INDICATION]
> Fermer le retour négatif unitaire, puis normaliser le dénominateur avant de comparer ses coefficients à la forme canonique.

#### Solution

Posons $K=K_{\mathrm{BO}}$, $\xi=\xi_{\mathrm{BO}}$ et $\omega_0=\omega_{0\,\mathrm{BO}}$. Avec le retour unitaire, $H_{\mathrm{BF}}=H_{\mathrm{BO}}/(1+H_{\mathrm{BO}})$, donc :

$$H_{\mathrm{BF}}(p)=\frac{K}{1+K+2\xi p/\omega_0+p^2/\omega_0^2}.$$

Le coefficient constant du dénominateur doit être ramené à 1. Le coefficient en $p^2$ donne alors la pulsation propre, puis celui en $p$ donne l'amortissement :

$$
\begin{aligned}
K_{\mathrm{BF}}&=\frac{K}{1+K},\\
\omega_{0\,\mathrm{BF}}&=\omega_0\sqrt{1+K},\\
\xi_{\mathrm{BF}}&=\frac{\xi}{\sqrt{1+K}}.
\end{aligned}
$$

> [!METHODE]
> Identifier d'abord le terme quadratique évite de confondre le facteur d'amortissement $\xi$ et le coefficient de $p$, qui dépend aussi de $\omega_0$.

### Q18
> [!INDICATION]
> L'abaque s'applique à l'amortissement en boucle fermée. Identifier l'unité portée en ordonnée avant de lire un pourcentage.

#### Solution

À $\xi_{\mathrm{BF}}=0{,}5$, la figure 9 donne une ordonnée d'environ $0{,}16$. La loi du premier dépassement d'un second ordre sans zéro confirme la lecture.

$$D_1=\exp\left(\frac{-\pi\times 0{,}5}{\sqrt{1-0{,}5^2}}\right)\simeq 0{,}163.$$

La première crête est donc à $1{,}163$ fois la valeur finale. **16,3 % est inférieur à 20 % : Id 1.1.1.1.2 satisfaite.** Cette évaluation ne dit pas si la valeur finale elle-même est proche de la consigne.

### Q19
> [!INDICATION]
> Pour une BF stable, que donne son gain statique pour une entrée constante ? Former ensuite l'écart consigne moins sortie.

#### Solution

À un échelon d'amplitude $a_c$ correspond une valeur établie $a_\infty=H_{\mathrm{acc}}(0)a_c$. D'après Q14 et Q17, le gain statique est $K_{\mathrm{BO}}/(1+K_{\mathrm{BO}})$. On en déduit :

$$\boxed{\varepsilon_a=a_c-a_\infty=\frac{a_c}{1+K_{\mathrm{BO}}}}$$

Numériquement, on divise $2{,}943$ par $1{,}0084$, d'où **$\varepsilon_a\simeq 2{,}92\,\mathrm{m\,s^{-2}}$**. La sortie ne se stabilise qu'à environ $0{,}025\,\mathrm{m\,s^{-2}}$.

### Q20
> [!INDICATION]
> Rapporter l'écart à la grandeur demandée, non à la petite grandeur obtenue.

#### Solution

L'erreur relative indicielle est le quotient de l'erreur absolue par l'amplitude de l'échelon :

$$e_{\mathrm{rel}}=\frac{|\varepsilon_a|}{a_c}=\frac{1}{1+0{,}0084}.$$

Elle vaut **99,2 %**, loin des moins de 10 % requis par Id 1.1.1.2.1. Il n'y a pas de contradiction avec Q18 : une réponse peut être bien amortie tout en ayant un très mauvais gain statique.

### III.B — Introduction d’une correction

**III.B.1 — Réglage d’un correcteur proportionnel vis-à-vis du critère de précision.** Le retour reste unitaire. C'est le gain de la **chaîne directe** qui est multiplié par le gain du correcteur.

### Q21
> [!INDICATION]
> Reprendre le résultat de Q19 en remplaçant le gain statique de la boucle ouverte par celui de la boucle ouverte corrigée.

#### Solution

Appelons $K_P$ le gain $K_{\mathrm{corr.gain.pur}}$. La BO a désormais pour gain statique $K_PK_{\mathrm{BO}}$. En conséquence :

$$e_{\mathrm{rel}}(K_P)=\frac{1}{1+K_PK_{\mathrm{BO}}}.$$

Le dénominateur croît avec $K_P$, donc l'erreur décroît. **Tout $K_P>1$ améliore l'erreur constatée à Q20.** Le résultat porte sur le régime permanent ; il reste à contrôler le transitoire.

### Q22
> [!INDICATION]
> Écrire « erreur inférieure à 10 % » sous la forme d'une inégalité sur le dénominateur de Q21.

#### Solution

Le dénominateur est positif. Il faut $1+K_PK_{\mathrm{BO}}>10$, d'où :

$$K_P>\frac9{K_{\mathrm{BO}}}.$$

Avec $K_{\mathrm{BO}}=8{,}4\times 10^{-3}$, le seuil est $1071{,}43$ environ. **Prendre, par exemple, $K_P=1072$** si l'on souhaite un entier. Le nombre élevé provient du très faible gain initial de la chaîne directe.

### III.B.2 — Réglage d’un correcteur proportionnel vis-à-vis du critère de dépassement

### Q23
> [!INDICATION]
> Dans Q17, agir sur le gain de BO mais pas sur les pôles de la BO. Examiner l'effet sur les pôles de la BF par l'intermédiaire de l'amortissement.

#### Solution

Le produit par un gain pur ne change ni $\xi_{\mathrm{BO}}$ ni $\omega_{0\,\mathrm{BO}}$. En revanche, les expressions obtenues après fermeture de la boucle changent :

$$\xi_{\mathrm{BF,corr}}=\frac{\xi_{\mathrm{BO}}}{\sqrt{1+K_PK_{\mathrm{BO}}}}.$$

L'amortissement diminue lorsque le gain augmente. Dans le domaine sous-amorti étudié, la figure 9 donne un dépassement plus important lorsque $\xi$ est plus petit. **Augmenter $K_P$ pour la précision augmente donc aussi le dépassement.**

### Q24
> [!INDICATION]
> Réutiliser le dénominateur numérique associé au seuil de précision. Ne pas reprendre directement l'amortissement non corrigé dans l'abaque.

#### Solution

Avec $K_P=1072$, le produit $K_PK_{\mathrm{BO}}$ vaut environ 9 et l'amortissement fermé vaut $0{,}5/\sqrt{10}\simeq 0{,}158$. En introduisant cette valeur dans la relation de Q18 :

$$D_1\simeq \exp\left(-\frac{\pi\times0{,}158}{\sqrt{1-0{,}158^2}}\right)\simeq 0{,}605.$$

**Le dépassement est d'environ 60 %, soit trois fois la limite.** Id 1.1.1.1.2 n'est pas satisfaite, et un gain encore plus fort ne peut pas rétablir cette performance.

### III.B.3 — Choix et réglage d’un correcteur proportionnel-intégral

### Q25
> [!INDICATION]
> Faut-il un fort gain à toutes les fréquences, ou surtout en basse fréquence pour suivre un échelon ?

#### Solution

Avec un P, le même facteur multiplie toute la courbe de gain. On ne peut satisfaire la précision qu'en dégradant trop l'amortissement. Avec le PI, $C(p)=K_{\mathrm{corr}}(1+1/(T_{\mathrm{corr}}p))$, le gain devient très élevé aux basses fréquences, mais tend seulement vers $K_{\mathrm{corr}}$ aux hautes fréquences.

L'intégrateur rend le **gain statique de la BF égal à 1** si la boucle est stable. Cela annule l'erreur permanente pour un échelon d'accélération. Le réglage de la cassure et du gain permet ensuite de rechercher une coupure convenable sans dégrader excessivement la phase. La présence de l'intégrateur ne garantit pas, à elle seule, la stabilité.

> [!METHODE]
> La consigne de vitesse est ici une rampe. Un écart de vitesse qui tend vers une constante est compatible avec une erreur d'accélération qui tend vers zéro : la seconde est la dérivée du premier.

### Q26
> [!INDICATION]
> Écrire le PI comme produit d'un gain, d'un zéro du premier ordre et d'un intégrateur. Additionner les phases.

#### Solution

Pour un gain positif, le numérateur contribue par $\arctan(\omega T_{\mathrm{corr}})$, l'intégrateur par $-90^\circ$. La phase réelle est donc :

$$\boxed{\varphi_C(\omega)=\arctan(\omega T_{\mathrm{corr}})-90^\circ}$$

Placer une abscisse logarithmique et tracer les horizontales de basse et haute fréquence, à $-90^\circ$ et à $0^\circ$. La transition est centrée sur $\omega_{\mathrm{corr}}=1/T_{\mathrm{corr}}$. Le diagramme asymptotique à paliers change de palier à cette abscisse. Pour l'approximation continue à trois segments, raccorder les paliers sur deux décades, avec une pente de $+45^\circ$ par décade.

```text
Phase (°)
     0 │                     ┌──────────────── palier asymptotique
       │                     │         ·●····  courbe réelle
       │                     │    ·····  ↕ 5,7°
   −45 │                     ●···
       │                ·····│
       │     ···●·······     │
   −90 │─────────────────────┘                 palier asymptotique
       └────────┬────────────┬──────────┬─────→ ω/ωcorr (échelle log)
               0,1           1          10
```

| Abscisse | $0{,}1\omega_{\mathrm{corr}}$ | $\omega_{\mathrm{corr}}$ | $10\omega_{\mathrm{corr}}$ |
|---|---:|---:|---:|
| Approximation continue | $-90^\circ$ | $-45^\circ$ | $0^\circ$ |
| Courbe réelle | $-84{,}29^\circ$ | $-45^\circ$ | $-5{,}71^\circ$ |

Relier les points réels par une courbe lisse croissante qui tend vers les deux asymptotes. Le gain $K_{\mathrm{corr}}$ ne déplace pas cette courbe de phase.

### Q27
> [!INDICATION]
> La marge de phase est la distance entre la phase de BO et la phase critique à la coupure en gain.

#### Solution

À $\omega_c=\omega_{c\,0\,\mathrm{dB}}$, le gain de la boucle **corrigée** est de $0\,\mathrm{dB}$. La marge est la quantité qu'il faudrait encore retrancher à sa phase pour atteindre $-180^\circ$. Ainsi :

$$\boxed{\Phi(H_{\mathrm{BO}}(j\omega_c))=-180^\circ+MP}$$

### Q28
> [!INDICATION]
> Comparer la boucle avant et après insertion de $C$ en série, à la même pulsation.

#### Solution

La BO corrigée vaut $C(j\omega)H_{\mathrm{BO\,nc}}(j\omega)$. Les arguments s'ajoutent. Avec la phase du PI de Q26, on a :

$$\Phi(H_{\mathrm{BO}}(j\omega_c))=\Phi(H_{\mathrm{BO\,nc}}(j\omega_c))+\arctan(\omega_c T_{\mathrm{corr}})-90^\circ.$$

Le terme ajouté est **négatif** : à pulsation fixée, ce correcteur occasionne un retard de phase.

### Q29
> [!INDICATION]
> La phase finale est imposée par Q27. Isoler la phase qu'il faut chercher sur la courbe non corrigée.

#### Solution

Il faut soustraire de la phase souhaitée la contribution du PI. En degrés :

$$\Phi(H_{\mathrm{BO\,nc}}(j\omega_c))=MP-180^\circ+90^\circ-\arctan(\omega_cT_{\mathrm{corr}}).$$

Pour $x>0$, $90^\circ-\arctan x=\arctan(1/x)$. La cible est donc :

$$\boxed{\Phi(H_{\mathrm{BO\,nc}}(j\omega_c))=MP-180^\circ+\arctan\!\left(\frac1{\omega_cT_{\mathrm{corr}}}\right)}$$

Elle est moins négative que la phase finale : il faut laisser une réserve pour le retard du PI.

### Q30
> [!INDICATION]
> Distinguer la pulsation stockée dans `Omega[i]` de celle enregistrée dans `Omega_corr`.

#### Solution

Le tableau Python parcourt les pulsations de 1 à $10^3\,\mathrm{rad\,s^{-1}}$, avec un pas constant sur leur logarithme. La boucle s'arrête au premier point dont la phase est dans la tolérance de $0{,}5^\circ$. Si le point est trouvé, sa pulsation $\omega_i$ est prise comme coupure visée.

La ligne 26 place la cassure **une décade plus bas**, à $\omega_{\mathrm{corr}}=\omega_i/10$. La ligne suivante calcule $T_{\mathrm{corr}}=1/\omega_{\mathrm{corr}}$. Il ne s'agit pas de diviser une coupure à 0 dB déjà présente sur la courbe initiale : justement, à Q15 cette coupure n'existait pas.

### Q31
> [!INDICATION]
> Introduire le rapport des deux pulsations imposé ligne 26 dans la cible de Q29.

#### Solution

La méthode impose $\omega_iT_{\mathrm{corr}}=\omega_i/\omega_{\mathrm{corr}}=10$. La correction angulaire à prévoir avant insertion du PI est :

$$90^\circ-\arctan(10)=\arctan(0{,}1)\simeq 5{,}71^\circ.$$

D'où **`M_phi - 180 + 5.7`** : le code ajoute la réserve de phase que le PI consommera.

### Q32
> [!INDICATION]
> Le nombre demandé est-il une phase de la courbe réelle, une marge du système ou un écart à une asymptote ?

#### Solution

La flèche de Q26 se place **une décade à droite de la cassure**. Elle relie l'ordonnée $-5{,}71^\circ$ de la courbe réelle à l'asymptote $0^\circ$. Sa longueur de **$5{,}71^\circ$** mesure le retard de phase du PI à la coupure visée.

Le module du PI y est déjà très voisin de $K_{\mathrm{corr}}$ : le facteur supplémentaire est $\sqrt{1+0{,}1^2}$. Cela explique pourquoi la ligne 28 règle le gain en compensant simplement le gain en dB non corrigé au point choisi.

### III.B.4 — Validation des exigences

### Q33
> [!INDICATION]
> Sur les deux diagrammes de Bode, utiliser la même verticale : partir de la coupure en gain et descendre sur la courbe de phase.

#### Solution

Sur le diagramme de gain de la figure 11, le passage à $0\,\mathrm{dB}$ se trouve un peu à droite de $10^2\,\mathrm{rad\,s^{-1}}$, vers $111\,\mathrm{rad\,s^{-1}}$. À la même abscisse sur le diagramme inférieur, on lit environ $-142^\circ$. La marge est l'écart à la phase critique.

$$MP\simeq 180^\circ-142^\circ=38^\circ.$$

La marge dépasse les $30^\circ$ requis. La phase tend vers $-180^\circ$ en haute fréquence, sans atteindre cette valeur à pulsation finie. La marge de gain est infinie. **Id 1.1.1.1.1 est satisfaite.**

### Q34
> [!INDICATION]
> Sur le zoom de la figure 12, relever la première crête et le plateau du même échelon. Le dépassement relatif se rapporte à ce plateau.

#### Solution

Le zoom montre un premier pic vers $0{,}025\,\mathrm s$ à environ $3{,}56\,\mathrm{m\,s^{-2}}$. Le plateau de cette réponse est voisin de $3{,}00\,\mathrm{m\,s^{-2}}$. La crête admissible doit rester sous $1{,}20$ fois ce plateau, soit environ $3{,}60\,\mathrm{m\,s^{-2}}$.

$$D_1\simeq\frac{3{,}56-3{,}00}{3{,}00}\simeq 18{,}7\,\%.$$

**Id 1.1.1.1.2 est satisfaite**, puisque $D_1$ est inférieur à 20 %.

> [!PIEGE]
> La formule de Q18 ne s'applique plus : la boucle fermée corrigée contient trois pôles et un zéro. De même, une marge de phase supérieure à $30^\circ$ n'est pas une preuve de dépassement inférieur à 20 %.

### Q35
> [!INDICATION]
> Examiner le comportement de la BO à fréquence nulle avant de calculer le gain statique fermé.

#### Solution

Quand $p$ tend vers zéro, le gain de BO diverge à cause du terme intégral du PI. En notant $L$ la fonction de transfert de BO corrigée, le gain statique de $H=L/(1+L)$ vaut donc 1. La boucle étant stable, le théorème de la valeur finale donne $a_\infty=a_c$ pour l'échelon. **L'erreur relative permanente est nulle dans le modèle.** La lecture du plateau à $3{,}00\,\mathrm{m\,s^{-2}}$ sur la figure 12 donne, par comparaison à la consigne nominale $2{,}943\,\mathrm{m\,s^{-2}}$, un écart apparent d'environ 2 %. Id 1.1.1.2.1 est satisfaite au seuil de 10 %.

## Partie IV — Réalisation d’un Sled 0,3 g

Le prototype utilise deux étages à courroies. L'inertie donnée pour $P_2$ tient déjà compte de plusieurs pièces : il ne faut pas les recompter une par une. La démarche la plus courte est de réduire toutes les vitesses à la vitesse moteur avant d'écrire le bilan de puissance.

### IV.A — Validation du choix de la motorisation effectué par le bureau d’études

### Q36
> [!INDICATION]
> Pour deux poulies entraînées par la même courroie sans glissement, quelles vitesses sont égales : angulaires ou périphériques ?

#### Solution

La vitesse de C1 au contact de la poulie 1 a le même module qu'au contact de la poulie 2. Pour une courroie non croisée, les deux poulies tournent aussi dans le même sens. On a donc $(D_1/2)\omega_1=(D_2/2)\omega_2$ et :

$$\boxed{k=\frac{\omega_1}{\omega_2}=\frac{100}{35}\simeq 2{,}86}$$

La petite poulie moteur tourne plus vite que la grande : le rapport demandé est bien supérieur à 1.

### Q37
> [!INDICATION]
> Passer de la poulie 2 à la poulie 3, puis de la poulie 3 au brin portant le chariot. Pour le signe, calculer la vitesse du point de tangence.

#### Solution

Les poulies 2 et 3 ont la même vitesse angulaire car elles sont solidaires. Le chariot a la vitesse de C2 à laquelle il est fixé. On suppose les deux courroies inextensibles, le contact aux diamètres donnés sans glissement et les axes de poulies fixes. On en déduit :

$$|v|=\frac{D_3}{2k}|\omega_1|.$$

Or $D_3=D_2$, donc le facteur cinématique se réduit à **$D_1/2$**. La figure 14 montre que le chariot est attaché au brin supérieur de C2. Au point haut de la poulie, le rayon est suivant $+\vec y_0$. Une rotation positive suivant $\vec z_0$ donne alors une vitesse suivant $-\vec x_0$. Dans les axes du sujet,

$$\boxed{v=-\frac{D_1}{2}\omega_1}.$$

> [!METHODE]
> Séparer la réduction en module du signe géométrique. Changer l'orientation de l'axe moteur change les signes de sa vitesse et de son couple, mais pas celui de leur produit.

### Q38
> [!INDICATION]
> Employer pour chaque sous-ensemble sa propre formule d'énergie. Ce n'est qu'ensuite qu'il faut introduire la même vitesse de référence.

#### Solution

Pour $P_1$, en rotation autour de l'axe moteur, on utilise le moment d'inertie sur cet axe. Pour $P_2$, on utilise l'inertie équivalente déjà rapportée à l'axe 2, où $\omega_2=\omega_1/k$. Enfin $S$ a une translation de vitesse $v$. Les résultats sont :

$$
\begin{aligned}
E_c(P_1/S_0)&=\tfrac12J_{P1}\omega_1^2,\\
E_c(P_2/S_0)&=\tfrac12J_{P2}\left(\frac{\omega_1}{k}\right)^2,\\
E_c(S/S_0)&=\tfrac12m_S\left(\frac{D_1\omega_1}{2}\right)^2.
\end{aligned}
$$

Le signe de Q37 disparaît dans le carré. La courroie C1 ne fournit pas de terme d'énergie cinétique dans les hypothèses du sujet.

### Q39
> [!INDICATION]
> L'inertie équivalente est définie par une égalité d'énergies, pas par une égalité de couples.

#### Solution

L'énergie totale des pièces mobiles est la somme des trois termes précédents. En mettant $\omega_1^2/2$ en facteur, le coefficient qui reste est l'inertie équivalente sur l'axe moteur :

$$\boxed{J_{\mathrm{eq}}=J_{P1}+\frac{J_{P2}}{k^2}+\frac{m_SD_1^2}{4}}$$

Chaque terme a l'unité $\mathrm{kg\,m^2}$. Ramener une inertie de l'arbre lent sur l'arbre rapide la **divise par le carré du rapport** $k=\omega_1/\omega_2$. Le rendement n'intervient pas dans le stockage d'énergie cinétique.

### Q40
> [!INDICATION]
> Inclure les courroies dans le système, mais pas le stator. Classer alors le couple moteur, les réactions du bâti et les efforts échangés entre poulies et courroies.

> [!INDICATION]
> Un contact peut transmettre une puissance à une pièce tout en ayant une puissance intérieure totale nulle. Regrouper les dissipations selon la seule information disponible : le rendement global.

#### Solution

On isole $\Sigma=\{P_1,P_2,\mathrm{C1},S\}$, c'est-à-dire toutes les parties en mouvement. C2 est incluse dans $P_2$. On travaille dans $R_0$ galiléen.

| Nature | Action ou interaction | Puissance |
|---|---|---|
| Extérieure | Stator sur rotor | $C_m\omega_1$ |
| Extérieure | Poids | Nulle au total : chariot horizontal, centres des parties équilibrées sur leurs axes fixes, pas de variation d'énergie potentielle globale des courroies |
| Extérieure | Parties idéales des pivots sur le bâti et de la liaison de guidage | Nulle : pas de mouvement dans les directions contraintes |
| Intérieure | Pièces solidaires, attache du chariot, contact idéal de chaque courroie sur ses poulies | Nulle pour chaque interaction : pas de mouvement relatif au contact |
| Extérieure et/ou intérieure selon le siège de la perte | Frottements secs et fluides des liaisons et de la transmission | Somme algébrique $-(1-\eta)C_m\omega_1$ selon le modèle de pertes en marche motrice |

On n'a pas de ventilation numérique des dissipations entre le bâti et les différentes pièces. Il ne faut pas appliquer le rendement à chaque poulie. Le théorème de l'énergie cinétique donne **une seule** équation pour toute la chaîne :

$$\frac{\mathrm d}{\mathrm dt}\left(\frac12J_{\mathrm{eq}}\omega_1^2\right)=\mathcal P_{\mathrm{ext}}+\mathcal P_{\mathrm{int}}.$$

Le membre de droite est la puissance fournie moins les pertes, soit $\eta C_m\omega_1$. Comme $J_{\mathrm{eq}}$ est constant, il vient, pour $\omega_1\ne 0$ :

$$\boxed{C_m=\frac{J_{\mathrm{eq}}\dot\omega_1}{\eta}}$$

Les valeurs aux bords des phases se comprennent par limite unilatérale ; l'équation de puissance à l'instant isolé où tout est au repos ne suffit pas à déterminer le couple.

### Q41
> [!INDICATION]
> Dériver la relation entre vitesse linéaire et vitesse angulaire, en gardant la convention de signe de Q37.

#### Solution

De Q37, on déduit $\dot\omega_1=-(2/D_1)\dot v$. En reportant dans Q40, on obtient la loi du couple orienté sur $\vec z_0$.

$$
\begin{aligned}
C_m&=\alpha\frac{\mathrm dv}{\mathrm dt},\\
\alpha&=-\frac{2J_{\mathrm{eq}}}{\eta D_1}.
\end{aligned}
$$

Le module de $\alpha$ vaut environ $6{,}65\,\mathrm{kg\,m}$ avec les données numériques de la suite. Multiplié par une accélération, il donne bien des $\mathrm{N\,m}$.

### Q42
> [!INDICATION]
> Le couple est proportionnel à la pente du graphe de vitesse. Quelle est cette pente sur chacun des deux segments ?

#### Solution

Le premier segment a pour pente $+a_c$ et le second pour pente $-a_c$ ; hors de ces deux phases le modèle est au repos. La valeur absolue commune aux deux paliers est :

$$C_*=\frac{2\times0{,}064\times(0{,}3\times9{,}81)}{0{,}55\times0{,}035}\,\mathrm{N\,m}\simeq 19{,}6\,\mathrm{N\,m}.$$

Sur l'axe $\vec z_0$, le couple est négatif pendant l'accélération et positif pendant le freinage. Le modèle donne des sauts à $0$, $1$ et $2\,\mathrm s$.

```text
 Cₘ (N·m)
 +19,6           ┌────────┐
     0 ─┬────────┼────────┴──────→ t (s)
 −19,6  └────────┘
        0        1        2
```

Le couple a donc le signe de la vitesse angulaire en accélération et le signe opposé en décélération. **C'est le tracé de la loi à $\alpha$ constant demandée.** Pour calculer finement un freinage réel avec inversion du flux de puissance, il faudrait distinguer régime moteur et régime récepteur dans le modèle des pertes.

### Q43
> [!INDICATION]
> Pour comparer à la donnée constructeur, prendre la plus grande valeur absolue et non la moyenne sur le cycle.

#### Solution

Le constructeur annonce $C_{m,\max}=32\,\mathrm{N\,m}$. La sollicitation maximale est $C_*\simeq 19{,}6\,\mathrm{N\,m}$, soit environ 61 % de cette valeur. **Le choix du moteur est validé sur le critère demandé.** Cette comparaison ne vérifie pas à elle seule la vitesse maximale du moteur, sa tenue thermique sur une série d'essais ou la capacité du variateur en freinage.

### IV.B — Analyse des essais réalisés sur le prototype du Sled pour les conditions ±0,3 g

### Q44
> [!INDICATION]
> Séparer trois repères sur le croquis : le départ, la première crête et le plateau du même échelon. Ne pas utiliser le minimum au changement de signe de la consigne.

#### Solution

Sur la figure 16, suivre l'essai 1 (trait plein) jusqu'à $1\,\mathrm s$. La première crête est voisine de $3{,}84\,\mathrm{m\,s^{-2}}$ à $0{,}16\,\mathrm s$. Le premier creux est proche de $2{,}4\,\mathrm{m\,s^{-2}}$ à $0{,}35\,\mathrm s$. Ensuite, la courbe oscille autour d'un niveau d'environ $2{,}9\,\mathrm{m\,s^{-2}}$ avant l'inversion.

```text
a (m·s⁻²)
4,0 │        ●
    │       • ••
    │           ••
3,0 │······•······••······••••••••··••••··•••····••·····
    │     •         ••  ••        ••    ••   •  •  ••••
    │                 •●                      ••       •
2,0 │    •
    │   •
    │  •
1,0 │
    │ •
    │•
0,0 └┬───────┬─────────┬───────────────────────────────┬→ t (s)
     0      0,16      0,35                           1
```

Le dépassement relatif à ce niveau établi vaut

$$D_1\simeq\frac{3{,}84-2{,}9}{2{,}9}\simeq 32\,\%.$$

**Id 1.1.1.1.2 n'est pas satisfaite.** Le verdict est le même avec un plateau arrondi à $3{,}0\,\mathrm{m\,s^{-2}}$, qui donne un dépassement d'environ 28 %.

### Q45
> [!INDICATION]
> Il y a trois paires distinctes de courbes. Sur quelles parties le dénominateur de l'écart relatif représente-t-il une accélération établie non nulle ?

#### Solution

Pour chaque couple d'essais, la figure 17 représente $r_{ij}=100(a_i-a_j)/a_i$. Il faut encadrer ces **trois** courbes par les horizontales $-5\,\%$ et $+5\,\%$ sur les parties retenues des plateaux. En valeur absolue, le test est :

$$|a_i-a_j|<0{,}05|a_i|.$$

Sur les plateaux, les trois tracés de la figure 17 restent entre environ $-3\,\%$ et $+3\,\%$ **selon la graduation affichée**. Le pic d'écart autour du changement de signe de l'accélération appartient à la transition exclue par l'énoncé. La lecture demandée donne ainsi **Id 1.1.1.3.1 satisfaite** pour les trois essais à 80 kg.

Un contrôle sur la figure 16 révèle une incohérence d'échelle. Vers $0{,}70\,\mathrm s$, les essais 1 et 2 donnent respectivement environ $2{,}80$ et $2{,}30\,\mathrm{m\,s^{-2}}$.

$$\frac{2{,}80-2{,}30}{2{,}80}\simeq 0{,}18.$$

Cette fraction représente **18 %**, alors que l'ordonnée correspondante de la figure 17 est voisine de $0{,}18$ sur un axe étiqueté en pourcentage. La conformité déduite de la graduation de la figure 17 reste donc à confirmer sur les données expérimentales.

### IV.C — Évolutions du modèle multiphysique

### Q46
> [!INDICATION]
> Quel organe transmet effectivement le mouvement au chariot ? Le comparer à la transmission supposée parfaitement rigide du premier modèle.

#### Solution

Dans le premier modèle, une transformation rigide associe directement translation et rotation. Sur le prototype, le chariot est entraîné par la **courroie C2 entre les poulies 3 et 4**. Dans l'ovale de la figure 21, le ressort et l'amortisseur en parallèle représentent respectivement sa souplesse et la dissipation. L'allongement de la courroie permet de stocker de l'énergie élastique. Couplé aux inerties, ce stockage explique les oscillations supplémentaires qu'on observe sur la figure 18.

## Partie V — Synthèse des performances réalisées par le modèle multiphysique n°2 et évolution du prototype (ou dispositif expérimental) du Sled 0,3 g

Le dernier changement de point de vue est important : on ne compare plus seulement deux performances à **une** masse, on cherche le domaine de validité d'une conception. Un succès à 80 kg ne suffit pas si l'exigence porte sur les passagers de 30 à 150 kg.

### Q47
> [!INDICATION]
> Séparer ce qui se lit sur un échelon isolé de ce qui demande un diagramme fréquentiel, une répétition d'essai ou une mesure géométrique.

> [!INDICATION]
> Préparer une ligne par masse et trois colonnes : plateau, premier maximum, temps d'entrée définitive dans la bande à 5 %.

#### Solution

Sur chacune des cinq simulations positives, on peut en principe vérifier le niveau atteint et les trois critères temporels suivants :

| Critère | Construction sur le graphe | Condition de non-validation |
|---|---|---|
| Id 1.1.1.1.2, dépassement | Lire le premier maximum $a_1$ et le plateau $a_\infty$ | $(a_1-a_\infty)/a_\infty\geq 0{,}20$ |
| Id 1.1.1.2.1, précision | Comparer $a_\infty$ à $a_c=2{,}943\,\mathrm{m\,s^{-2}}$ | $a_\infty$ hors de l'intervalle **ouvert** $(0{,}9a_c\,;\,1{,}1a_c)$ |
| Id 1.1.1.4.1, rapidité | Repérer l'entrée après laquelle la courbe ne ressort plus de $[0{,}95a_\infty\,;\,1{,}05a_\infty]$ avant la fin du palier | $t_{r,5\,\%}>0{,}25\,\mathrm s$ |

La figure 19 donne un plateau voisin de $3{,}0\,\mathrm{m\,s^{-2}}$ pour les courbes établies. Sur le quadrillage, cela place la crête limite à $3{,}60\,\mathrm{m\,s^{-2}}$ et la bande à 5 % entre $2{,}85$ et $3{,}15\,\mathrm{m\,s^{-2}}$. On relève les valeurs approximatives suivantes.

| Masse du passager (kg) | 30 | 50 | 80 | 100 | 150 |
|---|---:|---:|---:|---:|---:|
| Première crête ($\mathrm{m\,s^{-2}}$) | 3,71 | 3,89 | 4,11 | 4,22 | 4,50 |
| Dépassement par rapport à 3,0 ($\%$) | 24 | 30 | 37 | 41 | 50 |
| Entrée définitive dans la bande à 5 % (s) | 0,31 | 0,35 | 0,52 | 0,71 | Au-delà du tracé |

Le dépassement (Id 1.1.1.1.2) et le temps de réponse (Id 1.1.1.4.1) sont **non validés dès la première masse testée, 30 kg**. Pour cette masse, la crête dépasse déjà $3{,}60\,\mathrm{m\,s^{-2}}$ et le retour définitif dans la bande a lieu après $0{,}25\,\mathrm s$. Les masses supérieures échouent également sur ces deux critères.

Les courbes établies sont à environ 2 % de la consigne nominale, dans la tolérance de précision de 10 %. La courbe à 150 kg oscille encore à $1\,\mathrm s$, donc sa dernière valeur affichée ne suffit pas pour mesurer l'erreur en régime permanent.

> [!PIEGE]
> Pour le temps de réponse à 5 %, la première traversée de la bande ne suffit pas : une oscillation ultérieure peut en ressortir. Pour la précision, à l'inverse, le pic transitoire n'est pas le niveau à comparer à la consigne.

### Q48
> [!INDICATION]
> Suivre les objets dans l'ordre de leur apparition : modèle non corrigé, réglage nominal, prototype, modèle mécanique enrichi. À chaque losange, préciser **quelles** performances sont comparées.

#### Solution

Sur la figure B, repasser le chemin suivant :

1. Du **Début** aller au **Prédimensionnement**, puis au **Modèle sans correction** et à l'initialisation $(0,0)$ des compteurs. Le premier test **simulé/attendu** a pour réponse **Oui, il y a un écart**, puisque la précision est très insuffisante.
2. Descendre vers **Modèle avec correction**. Le P est écarté au calcul sur le compromis précision/dépassement. La version corrigée simulée et retenue pour construire le Sled est le modèle n°1 avec PI.
3. Suivre **« Non et $n_{\mathrm{exp}}=0$ »** vers **Dispositif expérimental**. Les vérifications de Q33 à Q35 valident les critères examinés pour ce réglage nominal.
4. Après le premier prototype, le test porte cette fois sur **simulé/expérimental**. La réponse est **Oui, il y a un écart** : la réponse mesurée est plus oscillatoire que celle du modèle n°1 corrigé. Revenir à **Modèle avec correction** : on conserve le PI mais on améliore la modélisation de la transmission, d'où le modèle n°2.
5. **Entourer le losange « Écart entre les performances simulées et attendues ? »** sous « Modèle avec correction », au stade du modèle n°2. Les deux écarts établis à Q47 conduisent à la branche **Oui**, vers une nouvelle correction à effectuer.

En ne comptant que les versions corrigées effectivement soumises à simulation, et non le P écarté par calcul, on a **deux versions corrigées et un dispositif expérimental**, soit $(2,1)$. Rien dans le parcours ne correspond à la construction du Sled $1g$.

## Bilan

Trois méthodes sont particulièrement réutilisables :

- **Pour un risque de décollement**, calculer la réaction en supposant le contact établi, puis vérifier son signe. La condition sur $L$ dépend ici d'un rapport d'accélérations et d'une différence de hauteurs, pas de la masse seule.
- **Pour un asservissement**, identifier la véritable fonction de transfert entre la consigne d'essai et la sortie étudiée. Distinguer le gain statique, les marges en BO et le dépassement en BF : le correcteur qui résout l'un de ces problèmes ne résout pas nécessairement les autres.
- **Pour une motorisation**, ramener les énergies à une vitesse commune avant d'écrire les puissances. Pour une validation, conserver la même discipline : préciser si la valeur comparée au seuil vient d'un calcul, d'une simulation ou d'un essai.

Le passage à une transmission déformable illustre l'utilité de l'expérience : elle ne sert pas seulement à accepter ou refuser le prototype, mais aussi à identifier ce que le premier modèle avait éliminé.
