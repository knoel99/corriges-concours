# Centrale-Supélec MP — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le navire doit mettre à l’eau un ROV de 13 tonnes malgré une houle d’amplitude $5\ \mathrm m$. Deux situations mécaniques se succèdent : **accroché au portique**, le robot charge les vérins de mise à l’eau ; **suspendu au câble**, il peut être stabilisé par un compensateur. La question finale porte sur le mouvement du robot, même si le capteur de l’asservissement mesure une **tension**.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I — Bateau seul | Q1–Q2 | Passer d’une exigence en mètres à un gabarit de gain |
| II — Portique | Q3–Q9 | Fermer une chaîne géométrique, calculer un effort puis une pression |
| III — PHC | Q10–Q18 | Linéariser autour de l’équilibre, construire et exploiter un transfert |
| IV — AHC | Q19–Q24 | Ramener une inertie, modéliser un entraînement, interpréter simulations et essai |
| V — Validation | Q25 | Distinguer essai concluant et qualification sur un domaine |

**Organisation possible des 4 h.** Consacrer 15 min à la prise en main et à la partie I, 1 h au portique, 1 h 15 au PHC, 1 h 15 à l’AHC, puis 15 min à la conclusion et aux vérifications. Les questions les plus délicates sont celles où change le système isolé ou l’entrée du transfert. Q1, Q4, Q11 et Q23–Q24 sont abordables sans avoir mené à bien toute l’étude.

Les figures de l’extrait ont parfois conservé leurs axes mais perdu leurs courbes. Le guide distingue ce qu’on peut **retrouver par le calcul** de ce qui nécessiterait réellement le document graphique. Les valeurs numériques utilisent $g\simeq10\ \mathrm{m\,s^{-2}}$ et $P_{\rm atm}\simeq1\ \mathrm{bar}$.

## Partie I — Introduction

### I.A — Étude de l’effet de la houle sur les mouvements du ROV au début de l’étape 1

Le ROV étant accroché au portique, on commence par le déplacement du point d’ancrage. Le test est fréquentiel : à chaque pulsation de la bande, une houle sinusoïdale d’amplitude donnée doit produire un déplacement inférieur à la limite.

### Q1
> [!INDICATION]
> Écrire d’abord le rapport « amplitude maximale autorisée en sortie / amplitude imposée en entrée ». Identifier si ce rapport porte sur des amplitudes ou des puissances.

#### Solution

Pour une houle sinusoïdale, le module $|B(j\omega)|$ est le facteur qui multiplie l’amplitude d’entrée pour donner celle du point d’ancrage. Le gain en décibels est donc

$$B_{\rm dB}(\omega)=20\log_{10}|B(j\omega)|.$$

À une amplitude d’entrée de $5\ \mathrm m$ doit correspondre une amplitude de sortie inférieure à $1\ \mathrm m$. Il faut que le module soit inférieur à $0{,}2$. Le logarithme décimal étant croissant, le sens de l’inégalité est conservé :

$$\boxed{B_{\rm dB}(\omega)<20\log_{10}(0{,}2)\simeq-13{,}98\ \mathrm{dB}.}$$

> [!PIEGE]
> Une atténuation de $14\ \mathrm{dB}$ correspond à un **gain négatif** en décibels. Le facteur 20 s’applique ici à un rapport d’amplitudes, non de puissances.

### Q2
> [!INDICATION]
> Transformer séparément la plage de pulsations et la borne d’amplitude en traits de construction. Demander ensuite si la courbe satisfait le gabarit partout, et pas seulement à l’une des bornes.

#### Solution

Tracer sur la figure A deux verticales aux abscisses $0{,}5$ et $1{,}7\ \mathrm{rad\,s^{-1}}$. Sur l’axe logarithmique, la première est entre $10^{-1}$ et $10^0$, la seconde juste à droite de $10^0$. Tracer l’horizontale à $-14\ \mathrm{dB}$ et marquer comme admissible la portion de la bande située **au-dessous** de cette droite.

Le sujet indique que la courbe du bateau ne reste pas sous ce seuil dans tout l’intervalle. Il existe donc une pulsation d’utilisation pour laquelle le mouvement du point d’ancrage est trop grand. **Le bateau seul ne suffit pas.** Le texte transmis permet cette conclusion, mais pas une mesure de la largeur de la zone en défaut.

### I.B — Conclusion

Le problème n’est pas seulement de disposer d’une grue assez puissante. Même parfaitement rigide et correctement dimensionnée, elle transmettrait le mouvement de son support. La suite dissocie ces deux difficultés.

## Partie II — Transfert du ROV : étude de l’actionneur de mise à l’eau

La fermeture du triangle ACB sert deux fois : elle donne la course, puis le bras de levier de l’effort du vérin. Le poids à utiliser pour la statique de départ est celui du ROV de 13 tonnes ; la majoration normative sera appliquée séparément.

### Q3
> [!INDICATION]
> Aller de A à B en passant par C. Le vecteur de longueur $r$ n’est dirigé ni suivant la verticale du bateau ni exactement suivant l’axe du bras.

> [!INDICATION]
> Projeter sur les deux axes du bâti. Pour obtenir la longueur du vérin sans calculer son orientation, prendre la norme.

#### Solution

L’axe $\vec y_1$ est tourné de $\theta$ par rapport à $\vec y_0$, et $\vec{\jmath}$ est encore tourné de $\delta$ dans le même sens. Posons $\phi=\theta+\delta$. La projection horizontale de $\vec{\jmath}$ est négative pour la configuration représentée :

$$\vec{\jmath}=-\sin\phi\,\vec x_0+\cos\phi\,\vec y_0.$$

En écrivant $x\vec u=\ell\vec x_0+r\vec{\jmath}$, on lit les deux composantes de $\overrightarrow{AB}$ :

$$
\begin{aligned}
x\cos\psi&=\ell-r\sin\phi,\\
x\sin\psi&=r\cos\phi.
\end{aligned}
$$

On élève ces deux relations au carré puis on les additionne. Le terme en $r^2$ a pour coefficient $\sin^2\phi+\cos^2\phi=1$. La racine positive donne

$$\boxed{x=\sqrt{\ell^2+r^2-2\ell r\sin(\theta+\delta)}.}$$

> [!METHODE]
> Garder aussi les deux projections sur le brouillon. La relation en norme suffit pour la course, mais les projections permettront de calculer un effort sans résoudre une équation trigonométrique en $\psi$.

### Q4
> [!INDICATION]
> La course est un écart de longueurs. Vérifier que les positions angulaires extrêmes correspondent bien aux longueurs extrêmes.

#### Solution

Ici $\theta$ parcourt $[-12^\circ;53^\circ]$, donc $\phi$ parcourt $[4^\circ;69^\circ]$. Sur cet intervalle, la projection $-r\sin\phi$ devient de plus en plus négative. Plus précisément, $x^2$ décroît puisque $\sin\phi$ croît ; $x$, positif, décroît aussi.

En posant $\theta_-=-12^\circ$ et $\theta_+=53^\circ$, la formule littérale est

$$c=\sqrt{\ell^2+r^2-2\ell r\sin(\theta_-+\delta)}-\sqrt{\ell^2+r^2-2\ell r\sin(\theta_++\delta)}.$$

Les distances entre axes d’articulation sont $x(\theta_-)\simeq6{,}888\ \mathrm m$ et $x(\theta_+)\simeq3{,}461\ \mathrm m$. Le vérin doit donc pouvoir modifier sa longueur de

$$\boxed{c\simeq3{,}428\ \mathrm m.}$$

> [!PIEGE]
> Les $6{,}888\ \mathrm m$ sont une longueur du vérin monté, corps et tige compris. Ils ne sont pas à comparer à la course catalogue.

### Q5
> [!INDICATION]
> Reconstituer d’abord la boucle fermée du mécanisme avec quatre solides : le bâti, le bras, le corps et la tige. Placer ensuite seulement les repères A, B et C.

#### Solution

Depuis le bâti du bateau, on peut atteindre le bras de deux manières : directement par le pivot C ou indirectement en passant par le vérin. Ces deux chemins doivent aboutir au **même solide bras** dans le modèle. Le câblage mécanique est :

1. repère C du bâti → pivot C d’axe $\vec z_0$ → repère C du bras ;
2. repère A du bâti → articulation A → corps du vérin ;
3. corps → liaison autorisant la variation de longueur suivant $(AB)$ → tige ;
4. tige → articulation B → repère B du bras.

Les liaisons en A et B permettent l’orientation du vérin ; pour les efforts on les représente par des rotules. Le modèle géométrique n’a pas besoin de la chaîne d’enroulement : **tambour, trancannage et câble ombilical non porteur** ne sont pas des maillons de cette boucle. Le bateau sert de bâti. Un seul vérin représente les deux vérins réels ; l’ensemble ROV–snubber est pris en compte dans le calcul statique par sa force en E. Il n’est pas possible d’associer ces connexions à des icônes ou à des numéros de ports invisibles sur la figure B extraite.

### Q6
> [!INDICATION]
> Une simulation peut utiliser le déplacement de la tige par rapport à une position de référence, alors que Q3 donne la distance entre deux centres de liaison. Chercher une grandeur indépendante de cette référence.

#### Solution

Relever sur la figure 7 l’ordonnée la plus haute et l’ordonnée la plus basse **sur la course angulaire autorisée**, puis effectuer leur différence en millimètres. Si le déplacement simulé est défini, par exemple, par $s(\theta)=x(\theta)-x(53^\circ)$, son minimum est nul et son maximum vaut $x(-12^\circ)-x(53^\circ)$. Tout autre décalage constant donnerait la même course.

L’ordre de grandeur à retrouver est donc **$3{,}4\times10^3\ \mathrm{mm}$**, à comparer aux $3\,428\ \mathrm{mm}$ calculés. L’extrait conserve les graduations, non le trait : on dispose d’une prédiction quantitative, mais pas d’un écart mesuré entre simulation et calcul.

### Q7
> [!INDICATION]
> Pour justifier la direction de l’effort, choisir un système isolé sur lequel les forces de pression internes au vérin ne figurent pas.

> [!INDICATION]
> Changer ensuite de système isolé. Choisir un axe de moment qui élimine la réaction inconnue du bâti sur le bras.

#### Solution

**Premier isolement : le vérin équivalent entier.** Les actions mutuelles de la tige, du fluide et du corps sont intérieures. Restent, en négligeant le poids, deux forces appliquées en A et B, sans couples transmis par les rotules. La résultante nulle les impose opposées ; le moment nul en A impose que la force en B soit portée par $(AB)$. Par action réciproque, la force sur le bras est donc $F\vec u$. Le scalaire $F$ peut être négatif.

**Deuxième isolement : le bras.** La réaction du pivot C peut être inconnue, mais son moment suivant son propre axe est nul. Le bras reçoit la charge $-Mg\vec y_0$ en E et la force $F\vec u$ en B. On appelle $h$ la distance $CE$ utilisée en Q7 ; la notation $d$ apparaît pour cette même longueur dans le paramétrage extrait.

Les moments algébriques sur $(C,\vec z_0)$ sont

$$
\begin{aligned}
(\overrightarrow{CE}\mathbin{\times}(-Mg\vec y_0))\cdot\vec z_0
 &=Mgh\sin\theta,\\
(\overrightarrow{CB}\mathbin{\times}F\vec u)\cdot\vec z_0
 &=-rF\cos(\theta+\delta-\psi).
\end{aligned}
$$

Leur somme est nulle. L’effort recherché avant application de la norme est

$$\boxed{\vec B_{\rm tige\to bras}=\frac{Mgh\sin\theta}{r\cos(\theta+\delta-\psi)}\,\vec u.}$$

À $\theta=0$, le poids passe par C ; il est cohérent de trouver un effort statique nul dans le vérin dans ce modèle sans poids propre du portique.

### Q8
> [!INDICATION]
> Passer de l’effort statique équivalent à l’effort normatif **par vérin** avant de choisir une surface hydraulique. La figure 8 a déjà effectué ce passage.

> [!INDICATION]
> Comparer la pression en poussée sur la pleine section et la pression en traction sur la section annulaire. Si la courbe manque, éliminer $\psi$ à l’aide de Q3.

#### Solution

La norme double la charge statique. Comme deux vérins reprennent symétriquement cette charge, chacun doit fournir $2F/2$, où $F$ est l’effort de Q7. Il ne faut donc **ni redoubler l’ordonnée de la figure 8, ni la diviser encore par deux**.

Pour retrouver le résultat sans la courbe, reprenons $\phi=\theta+\delta$. Avec les projections de Q3 :

$$
\begin{aligned}
x\cos(\phi-\psi)
 &=\cos\phi\,(\ell-r\sin\phi)+\sin\phi\,r\cos\phi\\
 &=\ell\cos\phi .
\end{aligned}
$$

Dans Q7, l’effort par vérin devient proportionnel à $f(\theta)=x\sin\theta/\cos\phi$. On peut contrôler que ses extrêmes se trouvent bien aux bornes. En dérivant avec les angles en radians :

$$f'(\theta)=\frac{x\cos\delta}{\cos^2\phi}-\frac{\ell r\sin\theta}{x}.$$

Or $x^2=\ell^2\cos^2\phi+(r-\ell\sin\phi)^2$. En multipliant $f'$ par $x>0$, on obtient une minoration par $\ell^2\cos\delta-\ell r\sin\theta$, strictement positive avec les dimensions données. L’effort est donc croissant. Il vaut environ $-83{,}6\ \mathrm{kN}$ à $-12^\circ$ et $+449\ \mathrm{kN}$ à $53^\circ$.

- **Vérin en poussée.** Le port A agit sur le fond du piston. La surface est $S_A=\pi(0{,}250)^2/4\simeq0{,}0491\ \mathrm{m^2}$. Pour $449\ \mathrm{kN}$, il faut environ $9{,}15\ \mathrm{MPa}$.
- **Vérin en traction.** Le port B agit côté tige. La surface est $S_B=\pi(0{,}250^2-0{,}180^2)/4\simeq0{,}0236\ \mathrm{m^2}$. Pour $83{,}6\ \mathrm{kN}$, il faut environ $3{,}54\ \mathrm{MPa}$.

Ces valeurs supposent la chambre opposée au retour et négligent les pertes. La plus élevée correspond à la poussée : **environ $92\ \mathrm{bar}$, contre $200\ \mathrm{bar}$ disponibles**.

> [!METHODE]
> Pour un vérin à tige simple, le maximum de $\lvert F\rvert$ et le maximum de pression ne coïncident pas nécessairement. C’est la comparaison des deux rapports « effort / surface active » qui tranche.

### Q9
> [!INDICATION]
> Revenir aux deux critères annoncés au début de la partie II. Une vérification de pression n’est pas une vérification de débattement.

#### Solution

Le débattement nécessaire de $3{,}43\ \mathrm m$ laisse environ $0{,}37\ \mathrm m$ sur la course disponible de $3{,}80\ \mathrm m$. Le circuit peut en outre maintenir la charge dans la pire configuration étudiée : la pression théorique majorée est inférieure à $200\ \mathrm{bar}$.

**Le choix est compatible avec la géométrie et avec la fourniture de pression.** Cela ne permet pas, à soi seul, de conclure que les mouvements dus à la houle sont compensés : c’est précisément l’objet des parties suivantes.

## Partie III — Étude du système de compensation de houle PHC (Passiv Heave Compensator)

Le vérin de compensation n’est pas le vérin de manœuvre de la partie II. Il possède deux surfaces actives égales et travaille avec un accumulateur de gaz. On sépare le support du poids à l’équilibre et la réponse aux petits mouvements autour de cet équilibre.

### Q10
> [!INDICATION]
> Inventorier les efforts sur l’ensemble proposé, et non sur le ROV seul. Examiner ce que deviennent les tractions du câble après projection verticale.

> [!INDICATION]
> Les surfaces du piston sont égales : identifier les pressions agissant sur ses deux côtés, puis annuler les forces qui dépendent d’une vitesse relative à l’équilibre.

#### Solution

Pour $\Sigma=\{\text{ROV, snubber, piston, poulie mobile}\}$, il faut retenir :

- le poids $-Mg\vec y_0$, les autres poids étant négligés devant celui de la masse suspendue ;
- l’action de l’huile et celle de l’atmosphère, de résultante verticale $A(p_E-P_{\rm atm})$ vers le haut en valeur algébrique ;
- les tractions du câble : la charge reçoit une traction ascendante, tandis qu’une composante de même intensité agit vers le bas sur la poulie mobile ; le brin entre les poulies est supposé horizontal ;
- l’action du guidage du piston et l’effort d’amortissement visqueux. Le guidage idéal ne porte pas axialement ; l’amortissement s’annule au repos.

Il n’y a pas à introduire de poussée hydrostatique de l’eau sur le ROV : on étudie le ROV hors de l’eau. Le théorème de la résultante statique en projection verticale impose que l’excès de pression sur la pression atmosphérique supporte le poids :

$$\boxed{P_{E0}=P_{\rm atm}+\frac{Mg}{A}.}$$

### Q11
> [!INDICATION]
> Vérifier la masse propre à la partie III et convertir la différence de pressions en pascals avant de diviser le poids par cette différence.

#### Solution

La membrane au repos transmet la pression : $P_{E0}=P_{G0}=180\ \mathrm{bar}$. En revanche, la pression **utile au soutien** est la différence avec l’atmosphère, soit environ $179\ \mathrm{bar}$. Avec $M=26\ \mathrm t$, il vient

$$A=\frac{Mg}{P_{E0}-P_{\rm atm}}\simeq\frac{26\,000\times10}{179\times10^5}\ \mathrm{m^2}.$$

D’où **$A\simeq1{,}45\times10^{-2}\ \mathrm{m^2}$**. C’est cohérent avec la valeur arrondie $0{,}015\ \mathrm{m^2}$ qui sera imposée. Employer les 13 tonnes du seul ROV donnerait à tort une surface divisée par deux.

### Q12
> [!INDICATION]
> Reprendre le bilan précédent en mouvement. Écrire la force d’amortissement à partir de la vitesse du piston **par rapport au corps**, puis retrancher l’équilibre.

#### Solution

L’amortisseur doit s’opposer au mouvement relatif. Si le ROV monte plus vite que le bateau, la force visqueuse sur l’ensemble mobile est donc dirigée vers le bas. En suivant $\vec y_0$ ascendant :

$$M\ddot y_{\rm ROV}=A(p_E-P_{\rm atm})-Mg-c(\dot y_{\rm ROV}-\dot y_h).$$

Décomposons $p_E=P_{E0}+\Delta p_E$. Le terme constant $A(P_{E0}-P_{\rm atm})-Mg$ s’annule par Q10. On retrouve exactement la forme demandée :

$$\boxed{M\ddot y_{\rm ROV}+c(\dot y_{\rm ROV}-\dot y_h)=A\Delta p_E.}$$

La masse inertielle donne $\alpha=M$, l’amortissement donne $\beta=c$ et la conversion pression–force donne $\gamma=A$.

### Q13
> [!INDICATION]
> Mettre d’un côté de (III.1) le débit stocké par compression, de l’autre le bilan des débits. Identifier lequel est négligeable pour une huile incompressible.

> [!INDICATION]
> Utiliser d’abord la différence des deux pressions dans l’équation du gaz. Retrouver ensuite la pression du vérin en ajoutant la perte de charge à celle du gaz.

#### Solution

Multiplions (III.1) par $V_E/K$. Quand la compression de l’huile est négligeable, le terme de stockage du premier membre disparaît. Tout le débit lié au mouvement relatif passe alors vers l’accumulateur :

$$A(\dot y_h-\dot y_{\rm ROV})=C_{qR}(\Delta p_E-\Delta p_G).$$

Avec les conditions initiales nulles et $D_y=Y_h-Y_{\rm ROV}$, la chute de pression hydraulique est

$$\Delta P_E-\Delta P_G=\frac{A}{C_{qR}}pD_y.$$

Reportée dans (III.2), cette relation donne $p\Delta P_G=(rP_{G0}A/V_{G0})pD_y$. La variation de pression du gaz est donc proportionnelle au **déplacement**, tandis que la chute de pression entre vérin et accumulateur est proportionnelle à la **vitesse**. Leur somme vaut

$$\Delta P_E=\left(\frac{rP_{G0}A}{V_{G0}}+\frac{A}{C_{qR}}p\right)D_y.$$

En factorisant le terme constant, on obtient (III.4), avec

$$
\begin{aligned}
K_1&=\frac{rP_{G0}A}{V_{G0}},\\
\tau_1&=\frac{V_{G0}}{rP_{G0}C_{qR}}.
\end{aligned}
$$

> [!PIEGE]
> La mention de dérivée de pression nulle dans l’énoncé indique ici quel terme supprimer de (III.1). Imposer en plus $\Delta p_E(t)=0$ à tout instant supprimerait l’action même par laquelle le vérin compense la houle. Une pression peut varier dans une huile modélisée comme incompressible.

### Q14
> [!INDICATION]
> Regrouper les termes dus au déplacement relatif et à la vitesse relative. Pour identifier la forme canonique du second ordre, normaliser le dénominateur par son terme constant.

#### Solution

Dans (III.3) transformée, remplaçons $\Delta P_E$ par son expression de Q13. Le terme en $\beta p$ et celui en $\gamma K_1\tau_1p$ portent tous deux sur la vitesse relative. Avec $k_h=\gamma K_1$ et $b_h=\beta+k_h\tau_1$, on obtient

$$\alpha p^2Y_{\rm ROV}=(k_h+b_hp)(Y_h-Y_{\rm ROV}).$$

En réunissant les termes de sortie :

$$H(p)=\frac{1+(b_h/k_h)p}{1+(b_h/k_h)p+(\alpha/k_h)p^2}.$$

Le terme de degré deux donne la pulsation propre ; le coefficient de degré un du dénominateur vaut $2\zeta/\omega_n$, celui du numérateur vaut $\tau$. Ainsi

$$
\begin{aligned}
\omega_n&=\sqrt{\frac{\gamma K_1}{\alpha}},\\
\zeta&=\frac{\beta+\gamma K_1\tau_1}{2\sqrt{\alpha\gamma K_1}},\\
\tau&=\frac{\beta+\gamma K_1\tau_1}{\gamma K_1}.
\end{aligned}
$$

**Deux contrôles :** $H(0)=1$, donc le compensateur transmet les variations infiniment lentes ; et $\tau\omega_n=2\zeta$, car les coefficients de degré un sont égaux après normalisation.

### Q15
> [!INDICATION]
> Sur la figure 11 originale, la sortie du premier abaque est l’entrée du second. Si le premier trait est illisible, écrire le module du transfert en fonction de la pulsation réduite et chercher son maximum.

> [!INDICATION]
> Distinguer le pic de résonance du PHC et la pulsation de houle choisie pour le réglage. Le sujet ne dit pas qu’elles coïncident.

#### Solution

La construction demandée part de $3\ \mathrm{dB}$ sur l’axe vertical du premier abaque, rejoint la courbe et redescend sur l’axe de $\zeta$. On peut reconstituer ce premier résultat sans lecture graphique. Posons $u=(\omega/\omega_n)^2$ et $a=4\zeta^2$. La relation de Q14 donne le module au carré :

$$F(u)=\frac{1+au}{1+(a-2)u+u^2}.$$

Le numérateur de $F'(u)$ après réduction est $2-2u-au^2$. Il est positif à l’origine, puis négatif au-delà de son unique racine positive $u_*$. À ce maximum on a $a=2(1-u_*)/u_*^2$ ; en le substituant dans $F$, il reste $F(u_*)=1/(1-u_*^2)$.

Comme il s’agit du **module au carré**, le niveau $3\ \mathrm{dB}$ impose $F(u_*)=10^{3/10}$. On en déduit

$$
\begin{aligned}
u_*&=\sqrt{1-10^{-3/10}}\simeq0{,}706,\\
\zeta&=\sqrt{\frac{1-u_*}{2u_*^2}}\simeq0{,}543.
\end{aligned}
$$

Sur le second abaque, partir de **$\zeta\simeq0{,}54$ en abscisse**, monter jusqu’à la courbe et lire $\lambda_*$ en ordonnée. L’étape suivante est une multiplication, non une division :

$$\omega_n=\lambda_*\omega_c=0{,}7\lambda_*\ \mathrm{rad\,s^{-1}}.$$

Enfin, la formule fournie est $V_{G0}=rA(g+P_{\rm atm}A/M)/\omega_n^2$. Pour $A=0{,}015\ \mathrm{m^2}$ et $M=26\,000\ \mathrm{kg}$, son numérateur vaut environ $0{,}201\ \mathrm{m^3\,s^{-2}}$. Ainsi

$$\boxed{V_{G0}\simeq\frac{0{,}410}{\lambda_*^2}\ \mathrm{m^3}.}$$

Le facteur $\lambda_*$ est une donnée de dimensionnement de la seconde courbe, dont seules les graduations sont reproduites. À la différence de $\zeta$, **il ne se déduit pas du seul pic de $3\ \mathrm{dB}$**. Il manque donc une lecture pour achever l’application numérique.

### Q16
> [!INDICATION]
> Décomposer $H$ en un facteur de numérateur du premier ordre et un facteur de dénominateur du second ordre. Ordonner leurs pulsations de cassure avant d’additionner les pentes.

> [!INDICATION]
> Pour le gain réel, chercher un point au pic et un point de retour à gain unité ; ne pas faire passer systématiquement la courbe par les intersections des asymptotes.

#### Solution

La pulsation du zéro est $\omega_z=1/\tau=\omega_n/(2\zeta)$. À l’amortissement de Q15, on a $\omega_z\simeq0{,}92\,\omega_n$ : le zéro intervient donc **juste avant** la cassure des pôles.

**Construction en vert :**

| Intervalle | Pente nette | Construction |
|---|---:|---|
| $\omega<\omega_z$ | $0$ | Horizontale à $0\ \mathrm{dB}$, car le gain statique vaut 1 |
| $\omega_z<\omega<\omega_n$ | $+20\ \mathrm{dB/décade}$ | Court segment montant à partir de la première cassure |
| $\omega>\omega_n$ | $-20\ \mathrm{dB/décade}$ | Le dénominateur ajoute $-40\ \mathrm{dB/décade}$ à la pente précédente |

**Construction en bleu :** avec le $F$ de Q15, l’ordonnée exacte est $10\log_{10}F(u)$. Très près de l’origine en fréquence, elle est voisine de $0\ \mathrm{dB}$. Le sommet se situe à $\sqrt{u_*}\,\omega_n\simeq0{,}84\,\omega_n$ et vaut **$+3\ \mathrm{dB}$**. Pour trouver le nouveau passage à $0\ \mathrm{dB}$, résoudre $F(u)=1$ : le terme $au$ disparaît et il reste $(1-u)^2=1$. La solution non nulle est $u=2$, soit $\omega=\sqrt2\,\omega_n$. Ensuite la courbe reste sous $0\ \mathrm{dB}$ et tend vers l’asymptote à $-20\ \mathrm{dB/décade}$.

Ces points déterminent le tracé en fréquence réduite. Pour graduer en $\mathrm{rad\,s^{-1}}$ sur C, il faut multiplier leurs abscisses réduites par la valeur de $\omega_n$ issue du second abaque.

### Q17
> [!INDICATION]
> Écrire les deux rapports de déplacements avec leurs entrées et leurs sorties. Repérer la grandeur intermédiaire qui doit disparaître.

#### Solution

La houle agit sur le bateau selon $Y_h=B\,Y_{\rm vague}$ ; le bateau agit sur le ROV selon $Y_{\rm ROV}=H\,Y_h$. La cascade donne

$$\boxed{\frac{Y_{\rm ROV}}{Y_{\rm vague}}=BH.}$$

Un produit de modules devient une **somme d’ordonnées en décibels**. Pour tracer en rouge, prendre une même pulsation sur C, partir du point de la courbe du bateau et lui ajouter verticalement l’ordonnée de la courbe bleue. Répéter notamment aux pulsations caractéristiques :

- à très basse pulsation, le déplacement vertical à ajouter est pratiquement nul ;
- au pic du PHC, reporter $+3\ \mathrm{dB}$ au-dessus de la courbe du bateau ;
- à $\sqrt2\,\omega_n$, laisser le point rouge sur la courbe du bateau ;
- au-delà, placer les points rouges **plus bas** que ceux du bateau.

Le gain maximal du produit ne s’obtient pas en additionnant deux maxima pris à des pulsations différentes. La construction numérique complète suppose de disposer du trait de $B$ sur C.

### Q18
> [!INDICATION]
> Comparer les quatre courbes de l’ensemble complet sur la fenêtre d’utilisation. N’utiliser la table des volumes qu’après le test de gain.

#### Solution

Sur la figure 12, isoler la tranche verticale allant de $0{,}5$ à $1{,}7\ \mathrm{rad\,s^{-1}}$. Tracer dans cette tranche l’horizontale à $-14\ \mathrm{dB}$. Pour chaque réglage, rechercher **le point le plus haut de sa courbe dans la tranche**. Le réglage convient si même ce point est sous l’horizontale.

Le tableau seul indique des volumes de $96$, $1$, $52$ et $2\ \mathrm{m^3}$ respectivement pour PHC 1 à 4. Un grand volume réduit la pulsation propre, mais le gain de l’ensemble dépend aussi de l’amortissement et du bateau. On ne peut donc pas sélectionner le système en classant uniquement les volumes. **Si plusieurs courbes sont admissibles, le plus petit des volumes admissibles peut être préféré pour l’implantation** ; ce critère pratique ne remplace pas Id 1.1. Les traits absents de la figure 12 empêchent de justifier un numéro particulier.

## Partie IV — Étude du système actif de compensation de houle AHC (Active Heave Compensator)

Le treuil actif agit sur la longueur déroulée. Pour construire son modèle, on traduit d’abord toutes les énergies dans une même coordonnée moteur, puis on convertit les équations de couple et de débit en blocs. Dans cette partie, $c$ désigne la cylindrée du moteur lorsqu’il intervient dans les équations hydrauliques.

### Q19
> [!INDICATION]
> Employer les rayons du cylindre creux pour son inertie, mais le rayon effectif d’enroulement pour la vitesse du ROV. Ces deux rayons extérieurs ne sont pas égaux dans les données.

> [!INDICATION]
> Ramener les inerties en exprimant l’énergie cinétique de chaque élément en fonction de la vitesse de l’arbre moteur.

#### Solution

Pour le tambour modélisé, la masse d’une couche cylindrique de rayon $s$ et d’épaisseur $\mathrm ds$ vaut $\mathrm dm=2\pi\rho Ls\,\mathrm ds$. Son inertie élémentaire est $s^2\,\mathrm dm$. L’intégration donne

$$
\begin{aligned}
M_{\rm tamb}&=\rho\pi L(R_{\max}^2-R_{\min}^2),\\
I_{\rm tamb}&=\frac{\rho\pi L}{2}(R_{\max}^4-R_{\min}^4).
\end{aligned}
$$

La différence des quatrièmes puissances se factorise ; ainsi **$I_{\rm tamb}=\tfrac12 M_{\rm tamb}(R_{\max}^2+R_{\min}^2)$**. Avec $L=1{,}6\ \mathrm m$, la masse vaut environ $20{,}9\ \mathrm t$ et l’inertie environ $14\,865\ \mathrm{kg\,m^2}$. Un facteur $1/L$ au lieu de $L$ dans l’expression en fonction de $\rho$ serait dimensionnellement incorrect.

La vitesse de rotation du tambour est $k\dot\theta_m$ et, par hypothèse, celle de la poulie lui est égale. Sans glissement, le ROV se déplace à la vitesse en module $R_e k|\dot\theta_m|$ avec **$R_e=D_{\max}/2=0{,}90\ \mathrm m$**, et non $R_{\max}=1\ \mathrm m$. La somme des énergies cinétiques est

$$E_c=\frac12(I_{\rm tamb}+J_{\rm poulie})k^2\dot\theta_m^2+\frac12 M_{\rm ROV}R_e^2k^2\dot\theta_m^2.$$

En lisant le coefficient de $\dot\theta_m^2/2$, on trouve

$$\boxed{I_{\rm eq}=k^2(I_{\rm tamb}+J_{\rm poulie}+M_{\rm ROV}R_e^2).}$$

La quantité entre parenthèses vaut environ $14\,865+200+10\,530=25\,595\ \mathrm{kg\,m^2}$. Sur l’arbre moteur cela donne **$25\,595\,k^2\ \mathrm{kg\,m^2}$**, soit environ **$256\ \mathrm{kg\,m^2}$** avec le facteur $1/10$ de la figure 15.

> [!METHODE]
> Le facteur de réduction se retrouve au carré parce que l’énergie est quadratique en vitesse. Ici le moteur tourne plus vite que le tambour : l’inertie ramenée au moteur doit être plus petite que l’inertie équivalente côté tambour.

### Q20
> [!INDICATION]
> Fixer le sens positif avant de dresser le bilan des puissances. En montée uniforme, le moteur doit déjà fournir un couple, même si l’énergie cinétique ne varie pas.

#### Solution

On choisit $\dot\theta_m>0$ en montée. Pour un réducteur parfait, le couple transmis au tambour est $C_m/k$, tandis que sa vitesse est $k\dot\theta_m$. Leur produit, puissance motrice reçue par l’ensemble entraîné, vaut $C_m\dot\theta_m$.

Le poids du ROV est dirigé à l’opposé de sa vitesse : sa puissance est $-M_{\rm ROV}gkR_e\dot\theta_m$. Les centres du tambour et de la poulie sont fixes, donc leurs poids ne travaillent pas. Les réactions des paliers idéaux ont une puissance nulle. Les efforts transmis par le câble entre les éléments entraînés s’éliminent dans le bilan global : transmission sans pertes, câble déroulé de masse négligeable.

Le théorème de l’énergie cinétique à rayon d’enroulement fixé s’écrit alors

$$\frac{\mathrm d}{\mathrm dt}\left(\frac12 I_{\rm eq}\dot\theta_m^2\right)=C_m\dot\theta_m-M_{\rm ROV}gkR_e\dot\theta_m.$$

Après simplification, il reste un terme d’accélération et un terme de maintien :

$$\boxed{C_m=I_{\rm eq}\ddot\theta_m+kR_eM_{\rm ROV}g.}$$

À vitesse constante, seul subsiste le couple de pesanteur ramené à l’entrée. Son signe positif est conforme au choix « montée ».

### Q21
> [!INDICATION]
> Pour chaque bloc, nommer le signal en entrée et celui en sortie. En particulier, le signal mécanique de retour est un **angle**, pas une vitesse.

> [!INDICATION]
> À l’entrée du correcteur, la mesure et la consigne doivent être exprimées dans la même échelle de signal.

#### Solution

Les enceintes sont rigides : le débit de pompe qui ne traverse pas le moteur comprime le fluide. Sous conditions initiales nulles,

$$Q_p-Q_m=\frac{V}{\beta}pP_m.$$

Ainsi le bloc débit différentiel → pression est **$H_1(p)=\beta/(Vp)$**. La loi $C_m=cP_m$ donne directement **$H_2(p)=c$**.

À l’entrée de la dynamique mécanique, il faut le couple **net**, après soustraction du couple résistant $C_r$. L’équation de Q20 s’écrit à cette fin $I_{\rm eq}p^2\Theta_m=C_m-C_r$. Deux intégrations séparent donc le couple net de l’angle :

$$\boxed{H_3(p)=\frac{1}{I_{\rm eq}p^2}.}$$

Pour retourner de l’angle au débit, la loi de cylindrée fait au contraire intervenir la vitesse : $Q_m=cp\Theta_m$. D’où **$H_4(p)=cp$**.

Enfin le comparateur reçoit $\varepsilon=K_{\rm adapt}T_c-K_{\rm capt}T$. Avec **$K_{\rm adapt}=K_{\rm capt}$**, il délivre bien une image de $T_c-T$ ; en particulier, lorsque les deux tensions sont égales, le signal d’écart est nul.

### Q22
> [!INDICATION]
> Lire les légendes des deux figures comme deux expériences différentes : dans l’une, la houle perturbe la tension ; dans l’autre, on change la consigne de tension.

> [!INDICATION]
> Pour un temps de réponse à 5 %, rechercher la dernière entrée dans la bande de tolérance, en tenant compte d’un éventuel dépassement.

#### Solution

**Premier filtre : le rejet de la perturbation.** La figure 16 donne le gain en boucle fermée de $T/F_{\rm pert}$ pour une consigne constante. Une atténuation supérieure à $15\ \mathrm{dB}$ signifie un gain inférieur à $-15\ \mathrm{dB}$, soit un module inférieur à $10^{-15/20}\simeq0{,}178$. Tracer cette horizontale ainsi que les verticales aux deux bornes de la bande de houle. Éliminer toute courbe qui atteint ou dépasse le seuil, même sur une petite partie de la bande.

**Second filtre : la rapidité.** La figure 17 et son zoom D correspondent à $T/T_c$, perturbation constante. Pour une tension finale de $130\,000\ \mathrm N$, les limites à tracer sont

$$
\begin{aligned}
0{,}95\times130\,000&=123\,500\ \mathrm N,\\
1{,}05\times130\,000&=136\,500\ \mathrm N .
\end{aligned}
$$

Sur D, tracer ces deux horizontales et la verticale $t=3\ \mathrm s$. Pour chaque courbe, projeter sur l’axe des temps le dernier franchissement après lequel la réponse reste entre les deux horizontales. Garder les correcteurs pour lesquels cette abscisse est **strictement inférieure à $3\ \mathrm s$**.

Le choix demandé est celui qui passe **les deux** filtres. Les libellés « Correcteur 1, 2, 3 » ne fournissent ni les ordonnées dans la bande fréquentielle ni les instants de franchissement : **sans les courbes, le numéro ne peut pas être conclu**.

> [!PIEGE]
> La figure 16 n’est pas un diagramme de boucle ouverte : on n’y cherche pas une marge de phase. Et le seuil de $-15\ \mathrm{dB}$ porte sur la transmission d’un effort, pas directement sur le rapport de deux déplacements de Q1.

### Q23
> [!INDICATION]
> Isoler cette fois le ROV seul, dans le référentiel de l’étude. Orienter la projection suivant l’altitude croissante.

#### Solution

Dans l’essai considéré, les deux actions verticales sont la traction du câble, de valeur $T(t)$ vers le haut, et le poids $M_{\rm ROV}g$ vers le bas. L’altitude est écrite comme une constante d’équilibre plus $\Delta y(t)$ ; sa dérivée seconde est donc $\Delta\ddot y(t)$. Le théorème de la résultante dynamique donne

$$\boxed{\Delta\ddot y(t)=\frac{T(t)-M_{\rm ROV}g}{M_{\rm ROV}}.}$$

Une tension constante égale au poids ne provoque pas d’accélération : c’est l’écart au poids, et non la tension totale, qui traduit le mouvement perturbé.

### Q24
> [!INDICATION]
> Calculer d’abord la composante constante de la résultante. Pour la composante sinusoïdale, rechercher quelle fonction, dérivée deux fois, redonne l’accélération obtenue.

#### Solution

Avec la masse réelle $13\,000\ \mathrm{kg}$ et $g=10\ \mathrm{m\,s^{-2}}$, le poids vaut exactement $130\,000\ \mathrm N$ dans le modèle de l’essai. L’oscillation de tension de $5\,500\ \mathrm N$ constitue donc toute la résultante verticale. Les intégrations successives, avec les constantes demandées nulles, sont

$$
\begin{aligned}
\Delta\ddot y(t)&=\frac{5\,500}{M_{\rm ROV}}\sin(\omega t),\\
\Delta\dot y(t)&=-\frac{5\,500}{M_{\rm ROV}\omega}\cos(\omega t),\\
\Delta y(t)&=-\frac{5\,500}{M_{\rm ROV}\omega^2}\sin(\omega t).
\end{aligned}
$$

La période est $9{,}5\ \mathrm s$, d’où $\omega=2\pi/9{,}5\simeq0{,}6614\ \mathrm{rad\,s^{-1}}$. Le signe négatif indique une opposition de phase entre déplacement et accélération ; **l’amplitude** est positive :

$$\boxed{A_y=\frac{5\,500}{13\,000(2\pi/9{,}5)^2}\simeq0{,}97\ \mathrm m.}$$

La comparaison porte sur $0{,}97$ et $1\ \mathrm m$, pas sur le déplacement crête à crête de près de $1{,}94\ \mathrm m$. **L’essai à $5\ \mathrm m$ de houle satisfait Id 1.1 à cette pulsation.** On conserve assez de chiffres dans le calcul de $\omega$ car l’écart à la limite est faible.

## Partie V — Conclusion sur la problématique

Il reste à dire quelle conclusion de validation est permise par la mesure, et quelles vérifications manquent. Il ne s’agit plus de proposer un nouveau réglage du correcteur.

### Q25
> [!INDICATION]
> Comparer le nombre de conditions explorées expérimentalement et le domaine quantifié par Id 1.1. Quelle mesure permettrait de contrôler directement l’exigence plutôt qu’un indicateur intermédiaire ?

#### Solution

**La validation est insuffisante.** La période de $9{,}5\ \mathrm s$ place bien l’essai à l’intérieur de la bande demandée, mais une seule période ne renseigne pas sur les autres. Une résonance pourrait se trouver entre le point testé et une borne. De plus, l’amplitude calculée est inférieure au seuil de quelques centimètres seulement : sans estimation des incertitudes de mesure, la marge expérimentale est mal connue.

Une démarche de validation est la suivante :

1. Produire des houles sinusoïdales d’amplitude vérifiée $5\ \mathrm m$, en balayant $[0{,}5;1{,}7]\ \mathrm{rad\,s^{-1}}$ avec l’AHC en service et dans les configurations de charge et d’enroulement à qualifier.
2. En régime établi, mesurer la variation de niveau de la mer et le **déplacement absolu** du ROV. À défaut de mesure directe de ce dernier, exploiter la tension selon Q23. Pour une résultante sinusoïdale d’amplitude $T_{\rm dyn}$, l’amplitude de déplacement est $T_{\rm dyn}/(M_{\rm ROV}\omega^2)$ ; la conversion doit être refaite à chaque pulsation.
3. Recaler ou vérifier le modèle de l’ensemble sur ces essais. Rechercher son gain maximal sur toute la bande, densifier les essais autour des pics et confirmer expérimentalement les cas critiques.
4. Comparer la borne supérieure du déplacement, incertitudes incluses, à $1\ \mathrm m$. En termes de gain, le rapport d’amplitudes doit rester strictement inférieur à $0{,}2$.

Ce protocole vise Id 1.1. Une réponse à un échelon de consigne reste nécessaire pour vérifier le temps de mise en tension d’Id 1.2 ; un essai sinusoïdal en régime stabilisé ne le mesure pas.

## Bilan

Trois réflexes résument le sujet :

- **Changer d’isolement à bon escient.** Le vérin isolé donne la direction de son effort ; le bras isolé en donne la valeur ; le ROV seul permet de passer d’une tension mesurée à une accélération.
- **Conserver la grandeur physique derrière chaque bloc.** Une pression absolue n’est pas une différence de pressions, un angle n’est pas une vitesse, et le gain du PHC n’est pas celui du bateau équipé. Ces distinctions déterminent respectivement une surface, un facteur $p$ et un produit de transferts.
- **Conclure à l’échelle de l’exigence.** Une course et une pression suffisent pour le choix du vérin étudié. En revanche, un déplacement de $0{,}97\ \mathrm m$ mesuré indirectement à une pulsation ne prouve pas l’atténuation sur toute une bande.
