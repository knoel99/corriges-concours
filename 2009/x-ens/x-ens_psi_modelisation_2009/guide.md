# X-ENS PSI — Modélisation 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Dans cette épreuve de cinq heures, calculatrice autorisée, on cherche à régler la température en sortie d'une conduite de four industriel. Le four sert au traitement thermique des alliages destinés aux tubes du générateur de vapeur. La question introductive porte sur l'étanchéité de ces tubes. Le reste de l'épreuve suit la démarche de modélisation, de la mesure à la commande.

- **Q2 à Q11.** Le thermocouple fournit une tension. Les bilans d'énergie, d'entropie et de charge expliquent le lien entre cette tension et la température. La réponse enregistrée permet ensuite d'estimer la vitesse de l'air.
- **Q12 à Q29.** On identifie les paramètres de modèles entrée-sortie à partir d'une réponse à un échelon ou d'oscillations entretenues. Le passage de la transformée de Laplace à la réponse temporelle, puis l'exploitation de la tangente d'inflexion, occupent l'essentiel des calculs.
- **Q30 à Q35.** Le bilan de chaleur dans la conduite fournit une équation aux dérivées partielles. Après transformation en temps, il reste une équation différentielle en espace.
- **Q36 à Q50.** La consigne doit être suivie sans erreur statique avec une marge de phase de $45^\circ$. On exploite les diagrammes de Bode et de Black pour régler les correcteurs, puis les lois de l'électrocinétique pour lire le circuit du PID.

Q1, Q2, Q9 à Q14, Q30, Q34 et Q36 sont des points d'entrée rapides. Pour la partie 2, garder une ligne de calcul distincte pour chaque lecture graphique et réutiliser les notations de Q22 jusqu'à Q28. La partie 4 fournit ses propres diagrammes et un modèle de conduite prêt à l'emploi. Elle reste accessible même si l'identification des modèles a pris du temps.

Les courbes et les schémas sont lus sur le PDF du sujet. Pour la thermodynamique du capteur, employer des températures absolues dans les inverses. Pour la conduite et l'asservissement, les signaux de température représentent des écarts à un état de référence.

### Q1

> [!INDICATION]
> Suivre sur la figure 2 les fluides de part et d'autre de la paroi des tubes. Identifier le rôle de la paroi dans le fonctionnement du générateur.

#### Solution

La paroi des tubes transmet de la chaleur du circuit primaire au circuit secondaire. **L'étanchéité maintient les deux fluides séparés.** Une fuite pourrait entraîner du fluide primaire, potentiellement radioactif, vers le secondaire et contaminer ce circuit.

## Partie 1 — Essais expérimentaux et observation des phénomènes mis en jeux

On part du débit d'air imposé sur la maquette et du fonctionnement du capteur. Les questions sur le barreau sont stationnaires, bien que l'essai de chauffe fournisse ensuite un enregistrement variable dans le temps.

**Rappel de cours.** Pour une tranche fixe, le bilan de conservation compare ce qui entre et ce qui sort sur ses deux faces. Un courant de densité uniforme à travers une section $\Sigma$ donne un flux égal à la composante normale de la densité multipliée par $\Sigma$. Dans un bilan d'entropie, un transfert thermique reçu contribue par la chaleur reçue divisée par la température absolue de la face. La production d'entropie intérieure est non négative.

### Q2

> [!INDICATION]
> À vitesse de rotation fixée du ventilateur, examiner ce qui change dans l'écoulement quand on ouvre ou ferme le volet.

#### Solution

Le volet modifie la section de passage et la perte de charge de l'entrée. Il permet de **régler le débit et la vitesse moyenne de l'air dans la conduite** à vitesse de rotation du ventilateur fixée.

> [!METHODE]
> Pour interpréter un essai, repérer ce que l'opérateur tient fixe et ce qu'il peut modifier. Ici l'ouverture règle la perte de charge. À régime de ventilateur donné, la caractéristique du ventilateur et celle de la conduite déterminent ensemble le débit.

### Q3

> [!INDICATION]
> Isoler une tranche entre deux sections droites. Faire d'abord son bilan d'énergie en régime stationnaire.

> [!INDICATION]
> Pour le bilan d'entropie, attribuer à chaque chaleur reçue un signe et la température propre à la face qu'elle traverse.

#### Solution

En régime stationnaire, la tranche de section $\Sigma$ comprise entre $x$ et $x+\mathrm dx$ n'accumule pas d'énergie. En conduction pure, sans source ni échange latéral, la puissance entrante égale la puissance sortante.

$$J_q(x)\Sigma=J_q(x+\mathrm dx)\Sigma$$

La section étant constante, **$\vec J_q$ est uniforme**. La quantité de chaleur algébriquement reçue à l'entrée vaut $J_q\Sigma\,\mathrm dt$. À l'autre face, elle vaut $-J_q\Sigma\,\mathrm dt$. La somme de leurs quotients par les températures des faces donne

$$\boxed{\delta S_e=J_q\left(\frac{1}{\theta(x)}-\frac{1}{\theta(x+\mathrm dx)}\right)\Sigma\,\mathrm dt}$$

> [!METHODE]
> Orienter le courant une fois, dans le sens croissant de $x$. Son apport à la tranche est positif à la face d'abscisse $x$ et négatif à l'autre face pour un courant positif. Utiliser l'aire de la face dans le bilan de puissance, puis sa température dans celui d'entropie.

### Q4

> [!INDICATION]
> Appliquer le second principe à la tranche stationnaire. Ramener ensuite la production à une durée et à un volume unitaires.

> [!INDICATION]
> Dériver l'inverse de la température et remplacer le courant thermique grâce à Fourier. Identifier les facteurs dont le signe est imposé.

#### Solution

L'entropie de la tranche est constante en régime stationnaire. Son bilan donne $\delta S_c=-\delta S_e$. En divisant par $\Sigma\,\mathrm dx\,\mathrm dt$ et en passant à la limite, on obtient

$$\sigma=J_q\frac{\mathrm d}{\mathrm dx}\left(\frac{1}{\theta}\right)$$

$$\boxed{\sigma=\vec J_q\cdot\operatorname{grad}\left(\frac{1}{\theta}\right)}$$

Son unité est $\mathrm{J\,K^{-1}\,m^{-3}\,s^{-1}}$, soit $\mathrm{W\,m^{-3}\,K^{-1}}$. Sa dimension est $M L^{-1}\mathsf T^{-3}\mathsf\Theta^{-1}$, où $\mathsf T$ et $\mathsf\Theta$ sont les dimensions du temps et de la température. La loi de Fourier donne

$$\sigma=\frac{\lambda}{\theta^2}\bigl\|\operatorname{grad}\theta\bigr\|^2$$

Ainsi $\sigma\geq 0$. Elle mesure la production locale d'entropie par conduction irréversible et s'annule en l'absence de gradient de température.

> [!PIEGE]
> La stationnarité impose une variation d'entropie nulle pour la tranche. La production d'entropie peut être strictement positive, compensée alors par un échange net négatif avec l'extérieur. Les inverses de température s'évaluent en kelvins.

### Q5

> [!INDICATION]
> Établir la conservation de la charge dans une tranche. Pour la puissance, raisonner à partir du travail de la force électrique sur les porteurs.

> [!INDICATION]
> Relier la dissipation à une production d'entropie à la température locale. Utiliser la loi d'Ohm pour déterminer le signe.

#### Solution

La charge de la tranche est constante en régime stationnaire. Les courants traversant les deux sections sont donc égaux et, puisque $\Sigma$ est constante, **$\vec J_e$ est uniforme**. La puissance élémentaire fournie par le champ à la tranche vaut

$$\boxed{\mathrm d\mathcal P=(\vec J_e\cdot\vec E)\Sigma\,\mathrm dx}$$

Cette puissance est dissipée par effet Joule. La production d'entropie est la puissance dissipée divisée par la température, puis rapportée au volume.

$$\sigma=\frac{\vec J_e\cdot\vec E}{\theta}$$

D'après la loi d'Ohm locale $\vec J_e=\gamma\vec E$.

$$\boxed{\sigma=\frac{\gamma\|\vec E\|^2}{\theta}}$$

Elle est positive dès que le champ est non nul, puisque $\gamma>0$ et $\theta>0$.

> [!METHODE]
> La puissance volumique électrique se retrouve à partir de la puissance de la force de Lorentz électrique par unité de volume. Pour des porteurs de densité volumique de charge $\rho_e$ et de vitesse moyenne $\vec v_e$, on reconnaît le courant $\vec J_e=\rho_e\vec v_e$ dans le produit scalaire avec le champ.

### Q6

> [!INDICATION]
> Dans la formule donnée de la production d'entropie, examiner la situation où les deux forces thermodynamiques s'annulent.

#### Solution

L'expression de l'énoncé s'écrit

$$\sigma=\vec J_q\cdot\vec\varphi_q+\vec J_e\cdot\vec\varphi_e$$

Si les deux forces thermodynamiques sont nulles, cette expression donne $\sigma=0$. Un transport irréversible de chaleur ou de charges exige donc **qu'au moins une des deux forces soit non nulle**. Le couplage thermoélectrique permet à une force d'entraîner les deux types de transport.

### Q7

> [!INDICATION]
> Chercher deux expériences limites qui simplifient les lois couplées. Commencer par un barreau isotherme.

> [!INDICATION]
> En circuit ouvert, exprimer la force électrique en fonction de la force thermique par la loi de Seebeck. Appliquer ensuite Fourier à ce même cas.

#### Solution

Sur un barreau isotherme, $\vec\varphi_q=\vec 0$ et $\vec E=\theta\vec\varphi_e$. La loi d'Ohm donne alors

$$\boxed{L_3(\theta)=\gamma\theta}$$

En circuit ouvert, la définition du coefficient de Seebeck donne

$$\vec\varphi_e=-\epsilon\theta\,\vec\varphi_q$$

L'annulation de $\vec J_e$ pour un gradient thermique non nul impose $L_2=\epsilon\theta L_3$.

$$\boxed{L_2(\theta)=\gamma\epsilon\theta^2}$$

Dans cette même situation, Fourier donne $\vec J_q=\lambda\theta^2\vec\varphi_q$. La loi de couplage fournit $L_1-\epsilon\theta L_2=\lambda\theta^2$, d'où

$$\boxed{L_1(\theta)=\lambda\theta^2+\gamma\epsilon^2\theta^3}$$

> [!METHODE]
> Dans l'essai isotherme, le terme de gradient thermique disparaît de la loi électrique. En circuit ouvert, le courant électrique est nul alors que le champ électrique peut être mesurable. L'échelle de température dans les forces, une fois au carré pour la force thermique et une fois pour la force électrique, fixe les puissances de $\theta$ dans les coefficients.

### Q8

> [!INDICATION]
> Décomposer le chemin de N à M en tronçons homogènes en se servant du repérage des matériaux sur la figure 8.

> [!INDICATION]
> Intégrer la loi locale de Seebeck avec les températures de départ et d'arrivée propres à chaque tronçon. Regrouper les intégrales du même matériau.

#### Solution

Le circuit est ouvert. Sur un tronçon du conducteur $i$, la loi de Seebeck donne $\mathrm dV=-\epsilon_i(\theta)\,\mathrm d\theta$. Appelons $\theta_m$ la température commune des bornes.

Sur le trajet $N\to P_1\to P_2\to M$ de la figure 8, on traverse successivement le conducteur A, le conducteur B, puis le conducteur A.

$$V(M)-V(N)=-\int_{\theta_m}^{\theta_1}\epsilon_A(\theta)\,\mathrm d\theta-\int_{\theta_1}^{\theta_2}\epsilon_B(\theta)\,\mathrm d\theta-\int_{\theta_2}^{\theta_m}\epsilon_A(\theta)\,\mathrm d\theta$$

Les deux intégrales relatives à $A$ se regroupent en inversant les bornes.

$$\boxed{E_S=\int_{\theta_1}^{\theta_2}\left(\epsilon_A(\theta)-\epsilon_B(\theta)\right)\,\mathrm d\theta}$$

> [!PIEGE]
> Le signe de la f.é.m. dépend de l'ordre des bornes. En suivant le chemin de $N$ vers $M$, chaque terme du bilan est le potentiel en fin de tronçon diminué du potentiel au début. La température commune des bornes disparaît après réunion des intégrales du matériau $A$.

### Q9

> [!INDICATION]
> Pour une température de référence fixée, chercher quelle grandeur dans l'expression de Q8 fixe la pente de la tension mesurée.

#### Solution

La sensibilité en tension, pour une température de référence $\theta_2$ fixée, a pour module $|\epsilon_A(\theta_1)-\epsilon_B(\theta_1)|$. Un semiconducteur présente un coefficient d'ordre $1\,\mathrm{mV\,K^{-1}}$, environ cent fois celui d'un métal. **Associé à une référence de coefficient nettement différent, il donne une variation de tension plus facile à mesurer pour un même écart de température.**

> [!METHODE]
> La précision de mesure dépend de la différence des coefficients des deux conducteurs, ainsi que du bruit et de l'électronique de lecture. Un changement de matériau est favorable si le contraste augmente. La précision de l'ordre du degré est ici établie par l'étalonnage décrit dans le sujet.

### Q10

> [!INDICATION]
> Sur la figure 6, repérer ce qui se déplace entre la résistance et le capteur après la mise en marche.

#### Solution

Le retard traduit la **convection forcée**, plus précisément le transport de chaleur par l'écoulement d'air mis en mouvement par le ventilateur. Il faut un temps de parcours pour que l'air chauffé atteigne le capteur.

### Q11

> [!INDICATION]
> Lire le temps de décollement du signal à partir de la figure 9. Utiliser le zoom de la figure 11 pour le distinguer des fluctuations initiales.

> [!INDICATION]
> Relier le délai estimé à une distance parcourue par l'air. Convertir la distance en mètres.

#### Solution

On repère sur la figure 9 l'instant où la courbe quitte durablement son niveau initial. Le zoom de la figure 11 situe ce départ vers $3$ à $4\,\mathrm s$. En assimilant ce délai $t_d$ au temps de trajet sur la distance $d$ entre résistance et capteur,

$$v=\frac{d}{t_d}$$

$$\boxed{v\simeq 0{,}18\,\mathrm{m\,s^{-1}}}$$

La lecture centrale $t_d\simeq 3{,}4\,\mathrm s$ pour $d=0{,}60\,\mathrm m$ donne cet ordre de grandeur de la vitesse moyenne.

> [!PIEGE]
> Lire le départ dans la zone où la courbe s'écarte durablement de la ligne de base. Les petites excursions avant le départ font varier le seuil de détection. Un retard compris entre $3$ et $4\,\mathrm s$ donne ici une plage voisine de $0{,}15$ à $0{,}20\,\mathrm{m\,s^{-1}}$. Le retard de Broïda identifié sur des seuils plus hauts est un autre indicateur, propre à l'ajustement du modèle.

## Partie 2 — Modélisation du transfert thermique par modèle de comportement

L'entrée est ici un échelon de température à la résistance. On exploite d'abord deux seuils de la réponse, puis une limite de stabilité, et enfin la géométrie de la tangente au point d'inflexion.

**Rappel de cours.** Pour un système linéaire avec conditions initiales nulles, la transformée de la sortie est le produit du transfert et de la transformée de l'entrée. Un facteur $\mathrm e^{-\tau p}$ retarde toute la réponse de $\tau$. Pour un échelon d'amplitude donnée et un système stable, la valeur finale est l'amplitude multipliée par le gain statique.

**Rappel de cours.** Une oscillation entretenue de pulsation $\omega$ correspond à des pôles sur l'axe imaginaire. Dans une boucle à retour négatif, la boucle ouverte doit présenter au même point un module unité et une phase de $-\pi$ modulo $2\pi$.

### Q12

> [!INDICATION]
> Lire séparément l'effet temporel du facteur exponentiel en Laplace et celui du dénominateur du premier ordre.

#### Solution

**$\tau_B$ est le retard pur** entre la sollicitation à l'entrée et le début de la réponse du modèle. **$T_B$ est la constante de temps** de la montée exponentielle après ce retard. À l'instant $\tau_B+T_B$, la réponse atteint la fraction $1-\mathrm e^{-1}$ de sa valeur finale.

### Q13

> [!INDICATION]
> Examiner le voisinage de l'origine sur le zoom, puis vérifier la montée et le raccord au plateau sur la courbe complète.

#### Solution

La figure 11 fait apparaître un délai initial, puis la figure 9 montre une montée vers un plateau voisin de $40\,^\circ\mathrm C$. En dehors des petites fluctuations de mesure, la montée est monotone, sans dépassement ni régime oscillant. **Le modèle du premier ordre retardé reproduit ces caractéristiques**, avec une approximation de la forme du départ.

> [!METHODE]
> Le plateau renseigne sur le gain statique, le décollement sur le retard apparent et la forme de la montée sur l'ordre du modèle. Une courbe qui présente un départ arrondi peut être bien reproduite sur une grande partie du transitoire par un modèle qui démarre avec une pente finie.

### Q14

> [!INDICATION]
> Multiplier la transformée de la sortie par la variable de Laplace avant de déterminer ses pôles. Identifier la valeur à la limite en zéro.

> [!INDICATION]
> Sur la figure 9, utiliser la valeur du plateau pour distinguer l'amplitude de la sortie du gain du système.

#### Solution

Pour l'échelon d'amplitude $\theta_E$, la transformée de la sortie vérifie

$$p\Theta_S(p)=\theta_E K_B\frac{\mathrm e^{-\tau_B p}}{1+T_Bp}$$

Le retard est fini et l'unique pôle de $p\Theta_S(p)$, $-1/T_B$, est à partie réelle strictement négative. Le théorème de la valeur finale s'applique.

$$\boxed{\lim_{t\to\infty}\theta_S(t)=\theta_EK_B}$$

$$K_B=\frac{\theta_S(\infty)}{\theta_E}$$

Le plateau de la figure 9 est voisin de $40\,^\circ\mathrm C$, pour un échelon de $40\,^\circ\mathrm C$.

$$\boxed{K_B\simeq 1}$$

> [!PIEGE]
> La transformée $\Theta_S(p)$ comporte le pôle de l'échelon en zéro. Le théorème s'applique après multiplication par $p$, avec contrôle des pôles du produit. L'horizontale lue sur le graphe est exprimée en degrés d'écart et le gain $K_B$ est sans dimension.

### Q15

> [!INDICATION]
> Mettre provisoirement de côté le facteur de retard. Décomposer la transformée restante en éléments dont l'inverse figure dans l'annexe.

#### Solution

La décomposition de la réponse transformée est

$$\Theta_S(p)=\theta_E K_B\,\mathrm e^{-\tau_B p}\left(\frac{1}{p}-\frac{1}{p+1/T_B}\right)$$

On inverse les deux termes, puis on effectue la translation temporelle de durée $\tau_B$. Avec $Y$ l'échelon unité,

$$\boxed{\theta_S(t)=\theta_E K_B\left(1-\mathrm e^{-(t-\tau_B)/T_B}\right)Y(t-\tau_B)}$$

> [!METHODE]
> Le retard décale le temps dans l'exponentielle et décale aussi le début du signal. Le facteur $Y(t-\tau_B)$ garantit une sortie nulle sur tout l'intervalle précédant le retard.

### Q16

> [!INDICATION]
> Diviser la réponse par la valeur au plateau et écrire l'équation au franchissement d'une fraction quelconque.

> [!INDICATION]
> Prendre le logarithme de la fraction restante. Éliminer le retard entre les deux seuils avant de revenir à l'une des équations.

#### Solution

Pour une fraction $f$ de la valeur finale comprise strictement entre $0$ et $1$, l'expression précédente donne

$$t_f=\tau_B-T_B\ln(1-f)$$

Les deux fractions imposées entraînent

$$T_B=\frac{t_{40\,\%}-t_{28\,\%}}{\ln(0{,}72/0{,}60)}$$

$$\tau_B=t_{28\,\%}+T_B\ln(0{,}72)$$

On substitue l'expression de $T_B$ dans celle du retard et on arrondit les coefficients.

$$\boxed{T_B\simeq 5{,}5\,(t_{40\,\%}-t_{28\,\%})}$$

$$\boxed{\tau_B\simeq 2{,}8\,t_{28\,\%}-1{,}8\,t_{40\,\%}}$$

> [!METHODE]
> Sur un premier ordre retardé, la durée qui sépare deux niveaux fixés en proportion du plateau dépend seulement de la constante de temps. Après avoir obtenu cette durée sur le graphe, on retrouve le retard en comparant l'origine du premier ordre ajusté à l'instant de l'échelon.

### Q17

> [!INDICATION]
> Convertir les deux pourcentages en ordonnées à partir du plateau de la figure 9. Reporter ces niveaux sur le zoom de la figure 11.

> [!INDICATION]
> Lire les abscisses sur la tendance de la montée et calculer ensuite les paramètres de Q16.

#### Solution

Les niveaux à reporter sur la figure 11 sont $11{,}2\,^\circ\mathrm C$ et $16\,^\circ\mathrm C$ pour un plateau de $40\,^\circ\mathrm C$.

$$t_{28\,\%}\simeq 6{,}7\,\mathrm s$$

$$t_{40\,\%}\simeq 7{,}8\,\mathrm s$$

L'application des relations de Q16 donne

$$\boxed{T_B\simeq 6{,}0\,\mathrm s}$$

$$\boxed{\tau_B\simeq 4{,}7\,\mathrm s}$$

Ces paramètres sont sensibles à la lecture des deux abscisses sur la courbe bruitée.

> [!PIEGE]
> L'écart entre les seuils temporels vaut à peine plus d'une seconde. Une variation de $0{,}1\,\mathrm s$ sur cet écart se répercute en environ $0{,}55\,\mathrm s$ sur $T_B$. Les chiffres retenus décrivent donc une lecture possible du graphe.

### Q18

> [!INDICATION]
> Écrire l'équation caractéristique de la boucle à retour unitaire de la figure 12. Traduire l'oscillation entretenue par la position d'un pôle.

#### Solution

En retour négatif unitaire, l'équation caractéristique est $1+C_BH_B(p)=0$. À la limite observée par pompage, une paire de pôles se trouve sur l'axe imaginaire. Pour sa pulsation positive $\omega_B$, la condition est

$$\boxed{1+C_BK_B\,\frac{\mathrm e^{-\mathrm j\omega_B\tau_B}}{1+\mathrm j\omega_B T_B}=0}$$

> [!METHODE]
> La consigne nulle de l'essai laisse apparaître le mode propre au seuil de stabilité. On vérifie la condition sur le dénominateur en boucle fermée, indépendamment de la valeur choisie pour la consigne.

### Q19

> [!INDICATION]
> Écrire séparément la condition de module et celle de phase obtenues à partir de Q18.

> [!INDICATION]
> Pour sélectionner une phase déroulée parmi toutes les phases possibles, se rappeler que le gain est augmenté depuis une valeur stabilisante.

#### Solution

Le module de la boucle ouverte doit valoir $1$ à la pulsation de pompage.

$$C_BK_B=\sqrt{1+(\omega_BT_B)^2}$$

Au premier passage en limite de stabilité, la phase déroulée de la boucle ouverte vaut $-\pi$. La phase décroît avec la pulsation, tandis que le module hors gain $C_B$ décroît aussi. Les passages de phase suivants demanderaient donc un gain supérieur.

$$\omega_B\tau_B+\arctan(\omega_B T_B)=\pi$$

On en déduit les deux paramètres.

$$\boxed{T_B=\frac{\sqrt{(C_BK_B)^2-1}}{\omega_B}}$$

$$\boxed{\tau_B=\frac{\pi-\arctan\!\left(\sqrt{(C_BK_B)^2-1}\right)}{\omega_B}}$$

> [!PIEGE]
> Le retard pur conserve le module et ajoute une phase qui décroît linéairement avec la pulsation. Le premier ordre agit sur les deux diagrammes. Ici la phase totale est strictement décroissante, ce qui permet de retenir le premier franchissement lorsque le gain augmente.

### Q20

> [!INDICATION]
> Appliquer les relations de Q19 avec des angles en radians et vérifier l'unité des deux résultats.

#### Solution

Avec $C_BK_B=3{,}5$ et $\omega_B=0{,}5\,\mathrm{rad\,s^{-1}}$, les expressions de Q19 donnent

$$\boxed{T_B\simeq 6{,}7\,\mathrm s}$$

$$\boxed{\tau_B\simeq 3{,}7\,\mathrm s}$$

> [!METHODE]
> L'essai de pompage sollicite surtout le voisinage de la pulsation critique, tandis que l'essai indiciel met en avant deux passages dans le transitoire. Les paramètres légèrement différents reflètent ce que chaque essai privilégie dans le même modèle à deux échelles de temps.

### Q21

> [!INDICATION]
> Distribuer le dernier facteur à chaque terme de la somme. Comparer les exposants de deux termes voisins.

#### Solution

Pour $\alpha\ne 0$, chaque terme du produit se développe ainsi.

$$-\alpha^kX^{k-1}\left(X-\frac{1}{\alpha}\right)=(\alpha X)^{k-1}-(\alpha X)^k$$

En sommant de $1$ à $n$, les termes intermédiaires s'annulent.

$$\boxed{\left(-\sum_{k=1}^n\alpha^kX^{k-1}\right)\left(X-\frac{1}{\alpha}\right)=1-\alpha^n X^n}$$

### Q22

> [!INDICATION]
> Former la transformée de l'échelon filtré par le modèle de Strejc. Isoler le facteur de retard et prendre pour nouvelle variable le facteur du dénominateur répété.

> [!INDICATION]
> Faire apparaître la différence de puissances de Q21 avant de revenir à la variable de Laplace. Appliquer le retard après l'inversion.

#### Solution

On pose $A=\theta_E K_S$ et $X=1+T_Sp$. La transformée de la réponse est $A\,\mathrm e^{-\tau_S p}/(pX^n)$. Avec $\alpha=1$ dans Q21 et $X-1=T_Sp$, on obtient

$$\frac{1}{pX^n}-\frac1p=-T_S\sum_{k=1}^n X^{-k}$$

En revenant à $p$, la décomposition cherchée, avant application du retard, est

$$\frac{1}{p(1+T_Sp)^n}=\frac{1}{p}-\sum_{k=1}^n\frac{1}{T_S^{k-1}(p+1/T_S)^k}$$

La table de Laplace donne l'inverse des termes en $(p+1/T_S)^{-k}$. Avec $\xi=(t-\tau_S)/T_S$, le facteur exponentiel de retard conduit à

$$\boxed{\theta_S(t)=A\left(1-\mathrm e^{-\xi}\sum_{j=0}^{n-1}\frac{\xi^j}{j!}\right)Y(t-\tau_S)}$$

> [!METHODE]
> L'annexe donne l'inverse de $(p+a)^{-k}$ sous la forme d'une exponentielle multipliée par une puissance de $t$ et divisée par $(k-1)!$. Ici, avant décalage, la constante exponentielle est $1/T_S$. Le facteur $T_S^{-(k-1)}$ transforme la puissance de $t$ en puissance du temps réduit.

### Q23

> [!INDICATION]
> Pour les instants après le retard, dériver dans la variable sans dimension définie en Q22 en conservant le facteur de chaîne.

> [!INDICATION]
> Dans la première dérivée, comparer terme à terme le polynôme et sa dérivée. Traiter les instants avant et au raccord à partir de la réponse causale.

#### Solution

Après le retard, on dérive par rapport au temps réduit $\xi$. La dérivée du polynôme $\sum_{j=0}^{n-1}\xi^j/j!$ contient tous ses termes sauf celui de degré $n-1$. On dérive le produit avec $\mathrm e^{-\xi}$ puis on introduit le facteur de chaîne $1/T_S$.

$$\boxed{\dot\theta_S(t)=\frac{A}{T_S}\frac{\xi^{n-1}}{(n-1)!}\mathrm e^{-\xi}}$$

Pour $n\geq 2$, une seconde dérivation donne

$$\boxed{\ddot\theta_S(t)=\frac{A}{T_S^2}\frac{\xi^{n-2}}{(n-1)!}\,\mathrm e^{-\xi}(n-1-\xi)}$$

Pour $n=1$ et $t>\tau_S$, on obtient

$$\ddot\theta_S(t)=-\frac{A}{T_S^2}\mathrm e^{-\xi}$$

Les dérivées sont nulles avant $\tau_S$. Au raccord avec la réponse nulle, la dérivée première présente un saut pour $n=1$. Pour $n=2$, elle est continue et la dérivée seconde présente un saut. Pour $n\geq 3$, les deux dérivées se raccordent à zéro.

> [!PIEGE]
> Une dérivation par rapport à $t$ apporte le facteur $1/T_S$ à chaque étape. Le calcul sur $t>\tau_S$ donne les dérivées ordinaires sur la partie active. Leur continuité au raccord s'examine avec les limites à droite et les valeurs nulles à gauche.

### Q24

> [!INDICATION]
> Chercher un changement de signe de la dérivée seconde après le départ. Reprendre l'expression de celle-ci séparément dans le cas du premier ordre.

#### Solution

Pour $n\geq 2$, on étudie la courbure après le retard. L'amplitude finale $A$ de la réponse de chauffe est positive. Le signe de $\ddot\theta_S$ est celui de $n-1-\xi$, qui s'annule et change de signe en $\xi=n-1$.

$$\boxed{t_i=\tau_S+(n-1)T_S}$$

Pour $n=1$, la montée exponentielle est concave dès le départ. Il n'y a pas de point d'inflexion régulier et le raccord possède une tangente à droite en $t=\tau_S$. Cette tangente sert de cas limite pour l'identification de Q27.

> [!METHODE]
> Repérer la courbure en factorisant la dérivée seconde. Pour un ordre au moins égal à deux, la pente croît depuis zéro puis décroît après le changement de signe de la courbure. L'instant calculé est donc aussi celui de pente maximale.

### Q25

> [!INDICATION]
> Remplacer l'instant d'inflexion dans la réponse et sa première dérivée. Simplifier l'argument sans dimension avant d'évaluer les sommes.

#### Solution

On évalue la réponse et la pente au point d'inflexion en prenant $\xi=n-1$.

$$\boxed{\theta_S(t_i)=A\left(1-\mathrm e^{1-n}\sum_{j=0}^{n-1}\frac{(n-1)^j}{j!}\right)}$$

$$\boxed{\dot\theta_S(t_i)=\frac{A}{T_S}\frac{(n-1)^{n-1}}{(n-1)!}\,\mathrm e^{1-n}}$$

Ici $A=\theta_E K_S$. Pour $n=1$, les valeurs correspondantes au départ à droite sont $0$ pour la réponse et $A/T_S$ pour la pente.

> [!METHODE]
> L'ordonnée d'inflexion est proportionnelle à l'amplitude finale $A$. La pente d'inflexion est proportionnelle à $A/T_S$. Ces facteurs expliquent pourquoi les rapports de Q26 deviennent sans dimension et ne dépendent que de l'ordre.

### Q26

> [!INDICATION]
> Écrire la tangente avec son ordonnée et sa pente au point d'inflexion. Évaluer la droite aux deux intersections décrites dans l'énoncé.

> [!INDICATION]
> Soustraire les deux égalités pour isoler la durée entre les intersections. Dans le rapport restant, introduire la valeur du temps d'inflexion donnée en Q24.

#### Solution

Soient $\theta_i=\theta_S(t_i)$ et $m_i=\dot\theta_S(t_i)$. La tangente a pour équation

$$\ell(t)=\theta_i+m_i(t-t_i)$$

Elle franchit le niveau $0$ en $t_U$ et le niveau $A$ en $t_U+t_A$. On en déduit

$$t_U=t_i-\frac{\theta_i}{m_i}$$

$$t_A=\frac{A}{m_i}$$

L'expression de $m_i$ de Q25 donne

$$\boxed{\frac{T_S}{t_A}=\frac{(n-1)^{n-1}}{(n-1)!}\,\mathrm e^{1-n}}$$

Avec $t_i-\tau_S=(n-1)T_S$, le second rapport s'obtient sous la forme

$$\frac{t_U-\tau_S}{t_A}=(n-1)\frac{T_S}{t_A}-\frac{\theta_i}{A}$$

$$\boxed{\frac{t_U-\tau_S}{t_A}=-1+\mathrm e^{1-n}\left(\frac{(n-1)^n}{(n-1)!}+\sum_{j=0}^{n-1}\frac{(n-1)^j}{j!}\right)}$$

> [!PIEGE]
> $t_A$ est l'écart horizontal entre les deux intersections de la droite avec les asymptotes. L'intersection avec le plateau est à l'instant $t_U+t_A$. Les deux réponses qu'il faut égaler sont celles de la tangente, y compris sur les portions où elle s'écarte de la mesure.

### Q27

> [!INDICATION]
> Calculer les petites sommes pour les deux ordres qui admettent une inflexion. Pour le premier ordre, utiliser la tangente au départ à droite.

#### Solution

Pour $n=1$, la tangente à droite au départ passe par $(\tau_S,0)$ et atteint le plateau une durée $T_S$ plus tard. Pour $n=2$ et $n=3$, on applique les résultats de Q26.

| $n$ | $(t_U-\tau_S)/t_A$ | $T_S/t_A$ |
| ---: | ---: | ---: |
| 1 | $0$ | $1$ |
| 2 | $3/\mathrm e-1$ ($0{,}104$) | $1/\mathrm e$ ($0{,}368$) |
| 3 | $9/\mathrm e^2-1$ ($0{,}218$) | $2/\mathrm e^2$ ($0{,}271$) |

### Q28

> [!INDICATION]
> Comparer le rapport expérimental aux entrées de la colonne qui contient le retard retranché. Choisir la ligne qui permet de compléter la valeur tabulée par un retard positif.

> [!INDICATION]
> Pour vérifier l'ordre choisi, reconstruire le retard et la constante de temps et comparer les deux.

#### Solution

$$\frac{t_U}{t_A}=\frac{3{,}4}{10{,}8}$$

Ce rapport vaut environ $0{,}315$. Parmi les ordres proposés, le rapport immédiatement inférieur est $0{,}218$, d'où **$n=3$**.

$$T_S=2\,\mathrm e^{-2}t_A$$

$$\tau_S=t_U-\bigl(9\,\mathrm e^{-2}-1\bigr)t_A$$

$$\boxed{T_S\simeq 2{,}92\,\mathrm s}$$

$$\boxed{\tau_S\simeq 1{,}05\,\mathrm s}$$

Le retard obtenu est positif et inférieur à $T_S$, conformément à l'hypothèse.

> [!METHODE]
> L'ordre choisi fixe la forme du transitoire, avec une table calculée sans décalage temporel. Le retard translate ensuite la tangente et ses deux intersections de la même durée. Il agit sur $t_U$ tout en conservant l'écart $t_A$.

### Q29

> [!INDICATION]
> Comparer successivement le plateau, la montée globale et le voisinage du départ. Sur le zoom, observer la forme et l'instant de décollement de chaque modèle.

#### Solution

Sur la figure 14, les trois courbes simulées reproduisent la montée et le plateau expérimental d'environ $40\,^\circ\mathrm C$. Les écarts sont surtout visibles au départ et au cours du transitoire. Les modèles de Broïda démarrent avec une rupture de pente, le modèle identifié par pompage démarrant plus tôt que celui identifié par l'échelon. Le modèle de Strejc démarre avec une pente nulle et présente une inflexion, comme l'allure lissée de la mesure. Sa montée débute plus tôt que celle de la réponse expérimentale visible. **L'accord sur le plateau laisse subsister des différences de temps de départ et de pente.**

> [!METHODE]
> Pour comparer des modèles, choisir d'abord des critères observables. Ici le plateau est un critère statique, la pente et le départ sont des critères transitoires. Vérifier ces critères sur les deux échelles de la figure évite de prendre un écart de quelques secondes au départ pour une erreur du gain statique.

## Partie 3 — Modélisation du transfert thermique par modèle de connaissance

La loi locale de Fourier et la conservation de l'énergie doivent fournir à elles deux l'évolution de la température. L'entrée fixe une température au bord amont, tandis que la condition aval porte sur une dérivée spatiale.

**Rappel de cours.** Un produit capacité thermique volumique × volume × variation de température a la dimension d'une énergie. Le terme diffusif est proportionnel à une dérivée seconde en espace. En transformant seulement le temps, une dérivée spatiale reste une dérivée dans le problème transformé, tandis qu'une dérivée temporelle devient une multiplication par $p$, avec un terme de condition initiale.

### Q30

> [!INDICATION]
> Traduire par un gradient la variation locale de température. Choisir le signe du flux en repérant le sens naturel du transfert.

#### Solution

La loi de Fourier est

$$\vec J_q=-\lambda\operatorname{grad}\theta$$

Dans le modèle unidimensionnel, on obtient

$$\boxed{\vec J_q(x,t)=-\lambda\frac{\partial\theta}{\partial x}(x,t)\,\vec x}$$

Le flux diffusif est dirigé vers les zones de plus basse température. Son module est proportionnel au module du gradient local.

### Q31

> [!INDICATION]
> Écrire l'énergie stockée dans une tranche à partir de son volume. Compter le courant thermique aux faces d'entrée et de sortie.

> [!INDICATION]
> Développer la différence entre les deux flux au premier ordre spatial. Vérifier ensuite quelle capacité thermique donnerait à la diffusivité son unité attendue.

#### Solution

Dans le modèle diffusif demandé, prenons une tranche de volume $\Sigma\,\mathrm dx$ et notons $c_{\mathrm{vol}}$ la capacité thermique par unité de volume. Sans source ni perte latérale, la variation d'énergie de la tranche pendant $\mathrm dt$ est égale au flux entrant moins le flux sortant, intégrés sur cette durée.

$$c_{\mathrm{vol}}\Sigma\,\mathrm dx\,\frac{\partial\theta}{\partial t}\,\mathrm dt=\left(J_q(x,t)-J_q(x+\mathrm dx,t)\right)\Sigma\,\mathrm dt$$

Au premier ordre en $\mathrm dx$, puis avec la loi de Fourier à $\lambda$ constant,

$$c_{\mathrm{vol}}\frac{\partial\theta}{\partial t}=-\frac{\partial J_q}{\partial x}$$

$$\boxed{\frac{\partial\theta}{\partial t}=a\frac{\partial^2\theta}{\partial x^2}}$$

$$\boxed{a=\frac{\lambda}{c_{\mathrm{vol}}}}$$

L'unité de $a$ est $\mathrm{m^2\,s^{-1}}$. Avec la définition volumique écrite dans l'énoncé, $c_{\mathrm{vol}}=c_v$.

$$\boxed{a=\frac{\lambda}{c_v}}$$

Si $c_v$ désigne une capacité massique en $\mathrm{J\,kg^{-1}\,K^{-1}}$, la capacité volumique vaut $\rho c_v$. Dans cette convention,

$$\boxed{a=\frac{\lambda}{\rho c_v}}$$

> [!PIEGE]
> Le mot « volumique » indique une capacité en $\mathrm{J\,m^{-3}\,K^{-1}}$. Le facteur $\rho$ sert uniquement à passer de la capacité par kilogramme à la capacité par mètre cube. La présence du ventilateur explique la convection à Q10. Dans cette partie, l'équation imposée conserve la diffusion et écarte le transport moyen par l'écoulement. Un modèle unidimensionnel à vitesse uniforme qui conserverait ce transport ferait intervenir le terme $v\,\partial_x\theta$ dans la dérivée suivant le mouvement.

### Q32

> [!INDICATION]
> Transformer par rapport au temps seulement. Repérer la valeur de la température qui intervient dans la transformée d'une dérivée temporelle.

> [!INDICATION]
> Appliquer le même changement de domaine à la température amont et à la dérivée spatiale en sortie.

#### Solution

La transformée de $\partial_t\theta$ vaut $p\Theta(x,p)-\theta(x,0)$. L'écart de température initial est nul. En transformant aussi les conditions aux limites, on trouve

$$\boxed{a\frac{\partial^2\Theta}{\partial x^2}(x,p)=p\,\Theta(x,p)}$$

$$\boxed{\Theta(0,p)=E(p)}$$

$$\boxed{\frac{\partial\Theta}{\partial x}(L,p)=0}$$

> [!METHODE]
> Les températures ont été recentrées autour de la valeur initiale. C'est le recentrage qui annule le terme initial dans la transformée de la dérivée. Une température absolue non nulle donnerait un terme supplémentaire au second membre de l'équation en espace.

### Q33

> [!INDICATION]
> Factoriser la racine qui intervient au numérateur et au dénominateur en lui donnant un nom. Dériver deux fois par rapport à la coordonnée spatiale.

> [!INDICATION]
> Remplacer ensuite séparément l'abscisse par chacune des deux valeurs au bord.

#### Solution

Posons $k=\sqrt{p/a}$. Pour la fonction proposée,

$$\Theta(x,p)=E(p)\frac{\cosh(k(L-x))}{\cosh(kL)}$$

$$\frac{\partial\Theta}{\partial x}(x,p)=-kE(p)\frac{\sinh(k(L-x))}{\cosh(kL)}$$

$$\frac{\partial^2\Theta}{\partial x^2}(x,p)=k^2\Theta(x,p)$$

La dernière égalité vérifie l'équation différentielle puisque $ak^2=p$. En $x=0$ les deux cosinus hyperboliques se simplifient. En $x=L$, le sinus hyperbolique s'annule. **Les deux conditions aux limites sont vérifiées.**

> [!METHODE]
> Pour retrouver la solution donnée, on peut écrire la solution générale dans la base formée par $\cosh(k(L-x))$ et $\sinh(k(L-x))$. La condition de dérivée nulle à l'extrémité élimine le sinus hyperbolique. La température imposée en amont fixe le coefficient restant.

### Q34

> [!INDICATION]
> Se placer à la section où la température est définie comme sortie, puis isoler son rapport à l'entrée.

#### Solution

La sortie a pour transformée $S(p)=\Theta(L,p)$. Le numérateur de la solution spatiale se réduit alors à $E(p)$.

$$\boxed{\frac{S(p)}{E(p)}=\frac{1}{\cosh\left(L\sqrt{p/a}\right)}}$$

> [!METHODE]
> En faisant tendre $p$ vers zéro, le cosinus hyperbolique tend vers un. Le gain statique unitaire correspond à une température d'équilibre uniforme imposée par l'entrée quand le flux diffusif de sortie est nul.

### Q35

> [!INDICATION]
> Comparer les coefficients de la variable de Laplace dans les facteurs du produit imposé par l'énoncé.

> [!INDICATION]
> Les pôles qui affectent le plus la réponse à faible pulsation sont ceux dont les constantes de temps sont les plus grandes. Identifier les deux indices correspondants.

#### Solution

Dans le produit infini fourni, on prend $\beta=L/\sqrt a$. Les constantes de temps des facteurs du dénominateur sont

$$\mathcal T_k=\frac{4L^2}{a\pi^2(2k+1)^2}$$

Elles décroissent avec $k$. À basse pulsation, les facteurs les plus éloignés de $1$ sont ceux de $k=0$ et $k=1$. En conservant les deux pôles les plus proches de l'origine, on obtient

$$\boxed{H_2(p)=\frac{1}{\left(1+\dfrac{4L^2}{\pi^2 a}p\right)\left(1+\dfrac{4L^2}{9\pi^2 a}p\right)}}$$

> [!METHODE]
> La troncature demandée à partir du produit conserve exactement les deux premiers pôles. L'accord des coefficients de Taylor définirait un autre critère d'approximation. Pour faire coïncider les termes jusqu'à l'ordre deux au voisinage de $p=0$, le développement de $\cosh$ donnerait pour le dénominateur $1+(L^2/(2a))p+(L^4/(24a^2))p^2$.

## Partie 4 — Asservissement des transferts thermiques au sein du four

La boucle compare deux tensions, une tension de consigne et une tension de mesure issue de la température. Le gain statique de la boucle ouverte fixe la précision et la phase au recoupement en gain fixe la marge.

**Rappel de cours.** Les gains en décibels et les phases s'additionnent pour des blocs en série. Dans une boucle à retour négatif, à la pulsation où le module de la boucle ouverte vaut $1$, la marge de phase est la distance à $-180^\circ$. Un intégrateur rend le gain statique de la boucle ouverte infini et permet l'annulation de l'erreur sur un échelon quand la boucle fermée est stable.

**Rappel de cours.** En régime linéaire idéal, les deux entrées d'un amplificateur opérationnel muni d'une contre-réaction négative sont au même potentiel et ne consomment pas de courant. On peut donc écrire la loi des nœuds à l'entrée inverseuse en exprimant les courants à l'aide des impédances.

### Q36

> [!INDICATION]
> Lire la nature du signal avant et après le bloc G sur la figure 18. Multiplier ensuite tous les blocs rencontrés en parcourant une fois la boucle.

#### Solution

Le bloc $G$ convertit une tension en écart de température. **Son unité est $\mathrm{K\,V^{-1}}$**. Le capteur applique le gain inverse dans la chaîne de retour. Dans le produit autour de la boucle, ces deux gains se compensent.

$$B(p)=C(p)H(p)$$

L'équation caractéristique $1+B(p)=0$ est donc indépendante de $G$.

> [!PIEGE]
> La fonction de boucle ouverte inclut le capteur. Le transfert de la consigne en tension vers la température de sortie inclut, lui, un gain $G$ au numérateur. Déterminer la stabilité à partir du circuit parcouru tout entier.

### Q37

> [!INDICATION]
> Partir de la marge demandée pour trouver la phase de recoupement. Examiner l'effet d'un gain réel positif sur le diagramme de phase.

> [!INDICATION]
> À la pulsation choisie sur le diagramme du bas, lire le gain du diagramme du haut. Déterminer la translation verticale nécessaire pour atteindre le recoupement.

#### Solution

Le correcteur proportionnel positif conserve la phase du procédé. Pour une marge de $45^\circ$, le recoupement à $0\,\mathrm{dB}$ se place à la pulsation où $\arg H(\mathrm j\omega_c)=-135^\circ$.

La figure 19 donne $\omega_c\simeq 0{,}63\,\mathrm{rad\,s^{-1}}$, avec un gain non corrigé $g_H$ voisin de $-17\,\mathrm{dB}$.

$$C_0=\frac{1}{|H(\mathrm j\omega_c)|}$$

$$C_0=10^{-g_H/20}$$

$$\boxed{C_0\simeq 7}$$

> [!METHODE]
> Une correction proportionnelle de gain positif se lit sur Bode comme un déplacement vertical du module en décibels. Pour dimensionner le gain, partir d'abord de la phase, lire ensuite le gain à la même abscisse logarithmique, enfin convertir en facteur multiplicatif avec $20\log_{10}$.

### Q38

> [!INDICATION]
> Écrire le transfert de la consigne à l'écart au comparateur. Appliquer le théorème de la valeur finale pour une consigne constante et une boucle stable.

#### Solution

Notons $\varepsilon(t)$ l'écart au comparateur, exprimé en volts. Sa transformée s'écrit

$$\mathcal E(p)=\frac{U(p)}{1+C_0H(p)}$$

Pour un échelon de consigne d'amplitude $u_0$ et un réglage stable, le théorème de la valeur finale, avec $H(0)=1$, donne

$$\varepsilon(\infty)=\frac{u_0}{1+C_0}$$

L'erreur statique en température est $G\,\varepsilon(\infty)$. **Aucun gain proportionnel fini ne l'annule pour une consigne non nulle.** Le correcteur P ne satisfait donc pas le cahier des charges.

> [!METHODE]
> Si l'erreur est calculée en volts au comparateur, multiplier par $G$ donne l'écart en température. Le zéro de l'une est celui de l'autre. Le gain statique de la boucle ouverte permet de conclure sur les deux critères de précision équivalents.

### Q39

> [!INDICATION]
> Reprendre le transfert vers l'écart. Examiner sa limite à basse fréquence quand on introduit le pôle à l'origine.

#### Solution

Avec $C(p)=1/(T_Ip)$, la boucle est de classe 1. Pour un échelon de consigne d'amplitude $u_0$,

$$p\mathcal E(p)=\frac{u_0}{1+H(p)/(T_Ip)}$$

Comme $H(0)=1$, la limite en $p=0$ est nulle. **Si la boucle fermée est stable, l'erreur statique est nulle** et le critère de précision est satisfait.

> [!PIEGE]
> Appliquer la valeur finale seulement après avoir établi la stabilité de la boucle fermée. Le pôle à l'origine appartient au correcteur en boucle ouverte. Sa présence y est compatible avec une boucle fermée stable.

### Q40

> [!INDICATION]
> Ajouter à la phase du procédé celle, constante, de l'intégrateur. Partir de la marge visée pour remonter à la phase du procédé seul.

> [!INDICATION]
> Lire le module à la pulsation obtenue et imposer que le produit des modules vaille un.

#### Solution

L'intégrateur apporte une phase de $-90^\circ$. On cherche donc la pulsation où le procédé retarde de $45^\circ$, pour que la phase totale soit $-135^\circ$.

La figure 19 indique $\omega_c\simeq 0{,}11\,\mathrm{rad\,s^{-1}}$ et $g_H\simeq-1{,}5\,\mathrm{dB}$ à cette pulsation. La condition de module unité donne

$$T_I=\frac{|H(\mathrm j\omega_c)|}{\omega_c}$$

$$T_I=\frac{10^{g_H/20}}{\omega_c}$$

$$\boxed{T_I\simeq 8\,\mathrm s}$$

> [!METHODE]
> À la pulsation retenue, le module du procédé est proche de $0{,}84$. Le module de l'intégrateur doit être le réciproque. Multiplier $T_I$ par un facteur positif divise le module de l'intégrateur par ce facteur à toutes les pulsations, avec une phase toujours égale à $-90^\circ$.

### Q41

> [!INDICATION]
> Chercher le montage inverseur dont l'impédance de retour contient le facteur inverse de la variable de Laplace.

> [!INDICATION]
> Examiner la réponse à un écart constant si l'asservissement cesse de ramener cet écart vers zéro. Tenir compte des limites de la tension de sortie.

#### Solution

On utilise un **amplificateur opérationnel**, avec une résistance $R$ à l'entrée inverseuse, un condensateur $C$ dans la contre-réaction locale et l'entrée non inverseuse à la masse. En régime linéaire, le transfert est $-1/(RCp)$.

Si le retour de l'asservissement s'ouvre, une consigne ou un décalage constant à l'entrée de l'intégrateur produit une rampe et l'amplificateur finit par saturer. Si c'est sa propre contre-réaction qui s'ouvre, le très grand gain en boucle ouverte provoque directement la saturation pour une tension différentielle non nulle.

### Q42

> [!INDICATION]
> Factoriser le PI en un intégrateur et un premier ordre au numérateur. Repérer la pulsation de la cassure entre les deux contributions.

> [!INDICATION]
> Comparer la phase ajoutée par le PI lorsque le recoupement est près de cette cassure et lorsqu'il est très au-dessus.

#### Solution

Pour $C(p)=K_P(1+1/(T_Ip))$ et $K_P>0$, le module et la phase en fréquence donnent

$$g_C(\omega)=20\log_{10}K_P+10\log_{10}\left(1+\frac{1}{(T_I\omega)^2}\right)$$

$$\arg C(\mathrm j\omega)=-\arctan\left(\frac{1}{T_I\omega}\right)$$

Les asymptotes en gain se rejoignent à $\omega_I=1/T_I$. Le gain réel est alors $3{,}01\,\mathrm{dB}$ au-dessus du palier et la phase vaut $-45^\circ$.

```text
Gain (dB), asymptotes                 Phase (°), allure
  ↑                                   0  ┤                  ╭────
  │╲                                     │               ╭──╯
  │ ╲  -20 dB/décade                 -45 ┤            ╭──╯
  │  ╲                                   │         ╭──╯
  │   ╲──────────── 20 log₁₀ K_P     -90 ┤─────────╯
  └───┴───────────→ log ω                └────────────┴──────────→ log ω
      ω_I                                             ω_I
```

L'intégration annule l'erreur sur un échelon si la boucle est stable. Le terme PI ajoute un retard de phase à pulsation fixée. En plaçant la cassure nettement sous la pulsation de recoupement, on limite ce retard au recoupement et on préserve la marge de phase.

> [!METHODE]
> L'écriture $C(p)=K_P(1+T_Ip)/(T_Ip)$ fait apparaître un pôle à l'origine et un zéro. En fréquence, les pentes des deux termes se compensent après la cassure, et la phase du zéro compense progressivement celle de l'intégrateur. En plaçant la pulsation de recoupement une décade au-dessus de la cassure, la phase du PI au recoupement est voisine de $-5{,}7^\circ$.

### Q43

> [!INDICATION]
> Exprimer le carré du module de la fonction de transfert et appliquer la condition de demi-puissance.

> [!INDICATION]
> La pulsation apparaît à travers son carré. Introduire cette variable pour obtenir une équation algébrique et choisir la racine physique.

#### Solution

La coupure à $-3\,\mathrm{dB}$ correspond, à l'arrondi usuel, à un module $1/\sqrt 2$ puisque le gain statique vaut $1$. Avec $x=\omega_{-3\,\mathrm{dB}}^2$, le module de $H$ conduit à

$$T_1^2T_2^2x^2+(T_1^2+T_2^2)x-1=0$$

Le terme constant est négatif et le coefficient dominant est positif, donc l'équation admet une seule racine positive. En rationalisant son expression,

$$\boxed{\omega_{-3\,\mathrm{dB}}=\sqrt{\frac{2}{T_1^2+T_2^2+\sqrt{(T_1^2+T_2^2)^2+4T_1^2T_2^2}}}}$$

La figure 19 situe cette coupure vers $0{,}17\,\mathrm{rad\,s^{-1}}$.

> [!METHODE]
> Deux premiers ordres en série ont un module égal au produit des modules. La coupure du produit est inférieure à la plus basse des coupures de chacun. Dans le cas particulier $T_1=T_2=T$, on retrouve $\omega_{-3\,\mathrm{dB}}=\sqrt{\sqrt{2}-1}/T$.

### Q44

> [!INDICATION]
> À la pulsation de coupure de H, calculer le module de la parenthèse du correcteur. Écrire ensuite le produit des modules en décibels ou en unités linéaires.

#### Solution

À la coupure, $T_I\omega_{-3\,\mathrm{dB}}=10$ d'après le choix de l'énoncé. Le module du correcteur à cette pulsation vaut donc $K_P\sqrt{1+1/100}$. Un gain en décibels nul pour la boucle corrigée signifie un module unité, d'où

$$K_P=\frac{\sqrt 2}{\sqrt{1+1/100}}$$

$$\boxed{K_P\simeq 1{,}41}$$

> [!PIEGE]
> La coupure à $-3\,\mathrm{dB}$ concerne le procédé seul. Le recoupement à $0\,\mathrm{dB}$ concerne le produit du procédé par le correcteur. Le gain légèrement supérieur à l'unité du terme entre parenthèses du PI entre lui aussi dans le calcul.

### Q45

> [!INDICATION]
> Repérer la traversée de l'horizontale à gain nul sur la figure 20 et comparer la phase à celle du point critique.

> [!INDICATION]
> Pour le critère de précision, réutiliser le raisonnement sur le gain statique de la boucle avec intégration.

#### Solution

L'intersection de la figure 20 avec l'horizontale $0\,\mathrm{dB}$ est voisine de $-60^\circ$. La marge de phase vaut donc environ $120^\circ$ et dépasse les $45^\circ$ demandés. La boucle est stable pour ce réglage. L'intégrateur annule l'erreur statique sur un échelon. **Le PI satisfait les deux critères du cahier des charges.**

> [!METHODE]
> Le modèle permet aussi de vérifier le critère de marge. À la coupure, chaque facteur du procédé satisfait $T_i\omega_{-3\,\mathrm{dB}}<1$. Chacun retarde donc de moins de $45^\circ$ à cette pulsation, et le PI ajoute environ $5{,}7^\circ$ de retard. Le recoupement est unique, puisque les modules du procédé et du PI décroissent.
>
> Le réglage donne $T_I>T_1$ et $T_I>T_2$. L'avance du zéro du PI compense plus que le retard de l'un des deux pôles du procédé à toute pulsation positive. Avec l'intégrateur et le pôle restant, la phase de boucle reste strictement au-dessus de $-180^\circ$ à pulsation finie. La conclusion du diagramme est ainsi confirmée.

### Q46

> [!INDICATION]
> Les trois termes de la parenthèse agissent sur le même signal d'écart. Représenter leurs actions élémentaires, puis appliquer le gain commun.

#### Solution

Le même écart $\varepsilon$ alimente en parallèle un gain unité, un intégrateur de transfert $1/(T_Ip)$ et un dérivateur de transfert $T_Dp$. Un sommateur à trois entrées positives additionne leurs sorties, puis le gain $K_P$ s'applique à la somme.

```text
         ┌─ [1] ──────────┐
Écart ───┼─ [1/(T_I p)] ──┼─ (+,+,+) ── [K_P] ── Commande
         └─ [T_D p] ──────┘
```

> [!METHODE]
> Une somme de transferts représente des branches en parallèle qui partagent la même entrée. On peut déplacer le gain commun en amont du partage ou en aval du sommateur. La figure 21 réalise ce second choix avec des étages inverseurs.

### Q47

> [!INDICATION]
> Comparer l'argument du PI et celui du PID à la même pulsation avant de raisonner sur le déplacement possible du recoupement.

#### Solution

À pulsation donnée, le terme dérivé augmente la partie imaginaire du correcteur.

$$C(\mathrm j\omega)=K_P\left[1+\mathrm j\left(T_D\omega-\frac{1}{T_I\omega}\right)\right]$$

Il apporte donc une avance de phase par rapport au PI. Cette avance permet, avec un réglage adapté, de conserver la marge de phase à une pulsation de recoupement plus haute. **L'augmentation de bande passante peut rendre la réponse en boucle fermée plus rapide.**

> [!PIEGE]
> Une avance de phase à pulsation fixée permet de viser une bande passante plus grande sous contrainte de marge. Le recoupement réel dépend aussi du module du correcteur et son déplacement se vérifie après réglage. Pour juger le temps de réponse, tenir compte également de l'amortissement.

### Q48

> [!INDICATION]
> Observer le module du dérivateur aux grandes pulsations et considérer son action sur le bruit de mesure.

> [!INDICATION]
> Repérer la pulsation du pôle ajouté par le filtre. La comparer à l'échelle fixée par le temps de dérivation.

#### Solution

Le dérivateur parfait a pour module $T_D\omega$, qui croît sans borne, et amplifie fortement le bruit à haute fréquence. Son transfert n'est pas propre. Le remplacement par $T_Dp/(1+aT_Dp)$ borne son gain en haute fréquence à $1/a$.

$$\omega_f=\frac{1}{aT_D}$$

On choisit **$0<a<1$** pour placer le pôle de filtrage au-dessus de $1/T_D$ et conserver le comportement dérivateur dans la bande utile. Une valeur de $a$ nettement inférieure à $1$ augmente la séparation des deux échelles de pulsation.

> [!METHODE]
> À une pulsation très inférieure à celle du filtre, le dénominateur ajouté est voisin de l'unité et le terme se comporte comme une dérivée. Très au-dessus, la croissance du numérateur est compensée par celle du dénominateur. Le choix de $a$ règle le compromis entre la bande de dérivation et le gain appliqué au bruit.

### Q49

> [!INDICATION]
> Pour chaque étage, suivre l'impédance qui amène le signal à l'entrée inverseuse et celle qui la relie à la sortie.

> [!INDICATION]
> Dans AO4, repérer le nombre de courants qui arrivent au même nœud. Déterminer si les branches ont des poids identiques.

#### Solution

| Montage | Fonction dans la figure 21 |
| --- | --- |
| AO1 | Inverseur de gain $-1$, avec deux résistances égales $R_1$. |
| AO2 | Intégrateur inverseur, avec une résistance à l'entrée et un condensateur en contre-réaction. |
| AO3 | Dérivateur inverseur filtré, avec le condensateur en série avec la résistance d'entrée. |
| AO4 | Amplificateur sommateur inverseur. Les trois entrées ont le même poids grâce aux trois résistances $R_5$. |

> [!PIEGE]
> L'entrée inverseuse d'AO4 reçoit trois courants affectés du même signe. L'étage fait la somme algébrique des trois tensions, puis inverse le signe de l'ensemble. Cette inversion remet au signe voulu les contributions déjà inversées par AO1 à AO3.

### Q50

> [!INDICATION]
> Nommer les deux condensateurs par l'étage auquel ils appartiennent. Écrire les trois transferts inverseurs séparément, en tenant compte des impédances en série.

> [!INDICATION]
> Faire le bilan des courants au nœud d'AO4. Identifier ensuite chaque terme du transfert total au terme correspondant du PID filtré.

#### Solution

Sur la figure 21, on note $C_{\mathrm I}$ le condensateur d'AO2, repéré $C_2$. On note $C_{\mathrm D}$ celui d'AO3, repéré $C_3$. La question cite les indices $C_1$ et $C_2$. Les notations par étage suivent le câblage du schéma.

Pour les trois premiers montages inverseurs idéaux en régime linéaire, le transfert vaut l'opposé du rapport de l'impédance de retour sur l'impédance d'entrée.

$$\frac{V_1}{V_e}=-1$$

$$\frac{V_2}{V_e}=-\frac{1}{R_2C_{\mathrm I}p}$$

$$\frac{V_3}{V_e}=-\frac{R_4C_{\mathrm D}p}{1+R_3C_{\mathrm D}p}$$

Au nœud inverseur d'AO4, la loi des nœuds donne

$$V_s=-\frac{R_6}{R_5}\left(V_1+V_2+V_3\right)$$

$$\frac{V_s}{V_e}=\frac{R_6}{R_5}\left(1+\frac{1}{R_2C_{\mathrm I}p}+\frac{R_4C_{\mathrm D}p}{1+R_3C_{\mathrm D}p}\right)$$

Par identification au PID dont la dérivée est filtrée,

$$\boxed{K_P=\frac{R_6}{R_5}}$$

$$\boxed{T_I=R_2C_{\mathrm I}}$$

$$\boxed{T_D=R_4C_{\mathrm D}}$$

$$\boxed{a=\frac{R_3}{R_4}}$$

La condition de Q48 se traduit par $R_3<R_4$. Le gain d'AO1 est fixé par l'égalité des deux résistances $R_1$.

> [!METHODE]
> Les produits résistance × capacité ont la dimension d'un temps. Les rapports de résistances sont sans dimension. Le réglage de gain du sujet impose un rapport $R_6/R_5$ de $3{,}8$.
>
> Pour les constantes de temps, on fixe le produit $R_2C_{\mathrm I}$ à $6{,}8\,\mathrm s$ et le produit $R_4C_{\mathrm D}$ à $1{,}7\,\mathrm s$. Le rapport $R_3/R_4$ règle ensuite le filtrage.

## Bilan

Dans les bilans locaux, tracer d'abord le volume de contrôle et orienter les flux. Q3 à Q5 utilisent les bilans d'énergie, d'entropie et de charge sur le même volume. Q8 demande en plus de respecter le sens du chemin d'intégration. Revoir le second principe, la loi d'Ohm locale et les conventions de signe aux interfaces.

Pour identifier un modèle sur une réponse indicielle, relever le plateau, choisir les seuils en pourcentage de celui-ci et conserver la précision des lectures jusqu'à la fin des calculs. À l'essai de pompage de Q18 à Q20, retrouver les conditions de module et de phase au seuil. À Q26 à Q28, refaire la construction de la tangente en repérant les deux intersections et la durée qui les sépare. Ces méthodes s'appliquent à d'autres procédés dont les réponses montent sans oscillation.

Pour construire le modèle de connaissance de Q30 à Q35, contrôler les dimensions du coefficient de diffusion et la nature de chaque condition au bord. Revoir la transformée de Laplace d'une dérivée, le rôle des conditions initiales et la signification des pôles dominants.

Pour régler un correcteur, suivre séparément l'erreur à fréquence nulle et la phase au recoupement. Q37 et Q40 s'entraînent ensemble sur le même diagramme. Le schéma parallèle de Q46 et le montage de Q50 donnent deux manières de retrouver les trois contributions du PID. Sur un autre circuit, refaire le bilan des courants avant d'identifier les constantes de temps.
