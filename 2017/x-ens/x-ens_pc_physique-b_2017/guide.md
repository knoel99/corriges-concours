# X-ENS PC — Physique B 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures sans calculatrice porte sur la transparence électromagnétiquement induite dans un plasma froid magnétisé. Comment une pompe permet-elle à une sonde de se propager à une pulsation pour laquelle le plasma seul joue le rôle d'une barrière ?

- **Q1 à Q6.** Les ordres de grandeur fixent les hypothèses du modèle. Les énergies et vitesses thermiques servent à discuter les ions, les collisions, le cadre classique et la pression.
- **Q7 à Q22.** Les équations de Maxwell et de Lorentz relient la polarisation, la résonance cyclotron et la bande interdite. Les calculs de Q13 et de Q18 sont les étapes principales.
- **Q23 à Q35.** Le battement entre pompe et sonde excite une réponse longitudinale, dont le couplage avec le mouvement transverse modifie la dispersion. La dernière sous-partie demande d'interpréter la branche positive et sa pente.

Les estimations du début, la réponse de la pompe seule et l'identification de l'oscillateur longitudinal offrent des points d'entrée courts. Réserver du temps pour l'étude des signes et le tracé des vitesses. Les courbes sont reconstruites à partir des équations. Les repères de fréquence des tracés gardent les décimales nécessaires, tandis que les applications numériques sont arrondies à un chiffre significatif.

## 1 — Propagation d’une onde électromagnétique dans un plasma froid magnétisé

**1.1 — Hypothèses du modèle**

**Rappel de cours.** L'équipartition donne une énergie $\tfrac12 k_BT$ par degré de liberté quadratique. La mécanique classique se vérifie ici en comparant une longueur d'onde à un espacement. Le caractère froid se vérifie par une comparaison de vitesses, même lorsque la température est loin de zéro.

### Q1

> [!INDICATION]
> Comparer les accélérations de deux charges de même module soumises au même champ électrique. Utiliser ensuite l'équipartition pour comparer leur agitation.

#### Solution

Sous une même force électrique en norme, le rapport des accélérations ionique et électronique vaut $m/M \simeq 10^{-5}$. À température égale, le rapport des vitesses quadratiques moyennes vaut $\sqrt{m/M}\simeq 4\times 10^{-3}$. **Sur l'échelle rapide du mouvement électronique, les ions constituent un fond de charge pratiquement immobile.**

### Q2

> [!INDICATION]
> Prendre la valeur absolue de l'énergie coulombienne. Quelle énergie thermique moyenne attribue-t-on aux trois degrés de liberté de translation ?

#### Solution

L'énergie coulombienne en valeur absolue à la distance $r_L$ est comparée à l'énergie cinétique moyenne $\tfrac32 k_BT$. On obtient

$$\boxed{r_L=\frac{2}{3}\frac{e^2}{4\pi\varepsilon_0 k_BT}}$$

Avec $k_BT\simeq 10^{-19}\,\mathrm{J}$ et la valeur fournie de $e^2/(4\pi\varepsilon_0)$,

$$r_L\simeq 10^{-9}\,\mathrm{m}$$

### Q3

> [!INDICATION]
> Attribuer un volume à chaque charge à partir de la densité, puis comparer sa taille à la distance de forte interaction de Q2.

#### Solution

Une charge occupe en moyenne un volume de l'ordre de $1/(2n_0)$ si l'on compte les deux espèces.

$$l\sim (2n_0)^{-1/3}$$

$$l\simeq 4\times10^{-6}\,\mathrm{m}$$

Comme $r_L\ll l$, l'énergie d'interaction avec une charge à distance typique est très inférieure à l'énergie d'agitation. Les passages à distance de l'ordre de $r_L$, susceptibles de produire une forte déviation, sont rares. **À l'échelle des oscillations considérées, on néglige les collisions et on conserve l'action collective des champs.**

> [!METHODE]
> On peut aussi compter les charges d'une seule espèce. On trouve alors $n_0^{-1/3}\simeq 5\times10^{-6}\,\mathrm m$ et la même hiérarchie de longueurs. L'ionisation complète exclut les collisions avec des atomes neutres.

### Q4

> [!INDICATION]
> Relier l'énergie cinétique moyenne à la moyenne du carré de la vitesse, puis comparer la vitesse typique à $c$.

#### Solution

L'équipartition donne $\tfrac12 m u^2=\tfrac32 k_BT$.

$$u=\sqrt{\frac{3k_BT}{m}}$$

$$u\simeq 6\times10^5\,\mathrm{m\,s^{-1}}$$

Le rapport $u/c\simeq 2\times10^{-3}$ justifie la mécanique non relativiste pour l'agitation thermique.

### Q5

> [!INDICATION]
> Utiliser une impulsion thermique typique. Quelle autre longueur microscopique permet de savoir si les électrons se recouvrent à l'échelle du gaz ?

#### Solution

En prenant $mu$ pour quantité de mouvement typique,

$$\lambda_{\mathrm{dB}}=\frac{h}{mu}$$

$$\lambda_{\mathrm{dB}}\simeq 10^{-9}\,\mathrm{m}$$

Comme $\lambda_{\mathrm{dB}}\ll l$, les électrons sont séparés à une échelle très supérieure à leur longueur d'onde thermique. **Le gaz électronique est non dégénéré et sa réponse collective peut être décrite classiquement.**

> [!PIEGE]
> L'espacement moyen sert à tester le recouvrement quantique. La longueur de Landau a un autre rôle : elle mesure la distance à partir de laquelle une interaction coulombienne peut fortement dévier une particule.

### Q6

> [!INDICATION]
> Choisir la masse de l'espèce qui porte l'onde acoustique. Former ensuite le rapport $c_s/u$ pour éliminer la température.

#### Solution

Pour le gaz d'électrons,

$$c_s=\sqrt{\frac{\gamma k_BT}{m}}$$

$$c_s\simeq 3\times10^5\,\mathrm{m\,s^{-1}}$$

Le rapport $c_s/u=\sqrt{\gamma/3}\simeq 0{,}6$ donne $c_s\lesssim u$. En plasma froid, $v_\phi\gg u$, donc le son parcourt une fraction faible d'une longueur d'onde du champ pendant une période de ce champ. **L'effet de la pression et les ondes acoustiques associées sont négligeables à cette échelle.**

> [!METHODE]
> Pour une excitation de nombre d'onde $k$, la pulsation acoustique du modèle vaut $|k|c_s$. La pulsation d'excitation vaut $|k|\,|v_\phi|$. Comparer ces deux pulsations permet de décider si la pression a le temps de modifier la réponse.

**1.2 — Réponse d’un plasma froid magnétisé à une onde électromagnétique**

**Rappel de cours.** Avec la convention de phase de l'énoncé, $\partial_t$ agit sur un champ harmonique comme une multiplication par $i\omega$. Le champ statique $\vec B_1$ fixe une fréquence de rotation intrinsèque. Il se conserve dans la dynamique linéaire, car son amplitude est indépendante du champ électrique de l'onde.

### Q7

> [!INDICATION]
> Écrire Maxwell-Faraday pour les amplitudes complexes. Repérer le vecteur qui représente une dérivation spatiale avec la convention de phase de l'énoncé.

#### Solution

Posons $\theta=\omega t-kz$. L'équation de Maxwell-Faraday appliquée à l'onde donne $i\omega\vec B_{\mathrm c}=ik\vec e_z\times\vec E_{\mathrm c}$ pour les champs complexes. En prenant la partie réelle,

$$\boxed{\vec B(z,t)=\frac{k E_0}{\omega}\big[-\sin\theta\,\vec e_x+\cos\theta\,\vec e_y\big]}$$

### Q8

> [!INDICATION]
> À $z$ fixé, suivre le champ quand sa phase augmente d'un quart de tour. Indiquer le côté du plan transverse d'où l'on observe.

#### Solution

Le champ réel vaut

$$\vec E(z,t)=E_0\big[\cos\theta\,\vec e_x+\sin\theta\,\vec e_y\big]$$

La norme est constante et, à $z$ fixé, le champ tourne de $\vec e_x$ vers $\vec e_y$ quand $t$ augmente. La polarisation est **circulaire**, de sens antihoraire vue depuis $+z$ en regardant vers l'origine. Le schéma indique quatre phases séparées d'un quart de période, avec $\vec e_z$ dirigé vers l'observateur.

~~~text
                         +y
                          ↑  θ = π/2
                          |
             θ = π  ←──── ⊙ ────→  θ = 0, +x
                          |
                          ↓  θ = 3π/2
~~~

> [!METHODE]
> Les deux composantes en quadrature ont la même amplitude. Pour le sens, revenir au champ réel. La partie réelle de $-i\exp(i\theta)$ est $\sin\theta$. Une observation depuis l'autre côté du plan transverse inverse le sens apparent.

### Q9

> [!INDICATION]
> Chercher une réflexion qui conserve la direction de propagation et transforme une polarisation en l'autre.

#### Solution

**La propagation est la même.** La réflexion dans le plan $(Oxz)$ conserve la direction de propagation et le plasma non magnétisé. Elle inverse la composante selon $y$ et échange les deux polarisations. Les propriétés de dispersion et d'absorption doivent donc être identiques.

### Q10

> [!INDICATION]
> Tester la même réflexion avec un champ magnétique axial. Pour trouver la polarisation résonante, déterminer de quel côté est dévié un électron de vitesse selon $+\vec e_x$.

#### Solution

**Les deux polarisations peuvent désormais se propager différemment.** La même réflexion inverse le champ axial $\vec B_1$, qui est un pseudovecteur. À champ fixé, cette symétrie est perdue. Dans $\vec B_1$, un électron de vitesse initiale selon $+\vec e_x$ est dévié vers $+\vec e_y$. La polarisation (1) tourne dans le même sens que le mouvement cyclotron libre et peut entrer en résonance avec lui. L'autre tourne en sens inverse.

### Q11

> [!INDICATION]
> Suivre un volume de fluide et calculer la dérivée de sa vitesse. Pour estimer le rôle de la pression, relier la compression à la vitesse longitudinale par la continuité.

#### Solution

La longueur d'onde macroscopique permet de moyenner sur des volumes petits à son échelle et grands devant le volume interparticulaire. On décrit ainsi le gaz par un champ de vitesse et une densité. La faible dispersion thermique dans le modèle froid permet de négliger le terme de pression $-\nabla p/(mn)$. En effet, la continuité donne, en ordre de grandeur pour une compression, $|\delta n|/n_0\sim |v_z|/|v_\phi|$. Le rapport entre le terme de pression et l'inertie longitudinale est alors de l'ordre de $(c_s/v_\phi)^2\ll 1$.

La dérivée de la vitesse suivant un élément de fluide est la dérivée matérielle. La force par électron est la force de Lorentz, de charge $-e$. Ainsi,

$$\boxed{\partial_t\vec v+(\vec v\cdot\nabla)\vec v=-\frac{e}{m}\big[\vec E+\vec v\times(\vec B+\vec B_1)\big]}$$

> [!METHODE]
> La dérivée totale le long d'une trajectoire s'obtient par la règle de la chaîne. La moyenne locale du champ de vitesse reste possible dans un plasma sans collisions si la cellule de moyenne contient beaucoup de particules et si le mouvement thermique reste secondaire.

### Q12

> [!INDICATION]
> Comparer les termes convectif et magnétique aux termes linéaires correspondants. Exprimer $|k|/\omega$ en fonction de la vitesse de phase.

#### Solution

En ordre de grandeur, l'accélération convective est au plus de l'ordre de $|k|\,\|\vec V\|^2$, tandis que l'accélération locale est de l'ordre de $\omega\|\vec V\|$. D'après Q7, le rapport entre la force magnétique d'onde et la force électrique est également de l'ordre de $\|\vec V\|/|v_\phi|$. Une condition suffisante pour négliger les deux termes est donc

$$\boxed{\|\vec V\|\ll |v_\phi|}$$

Le terme magnétique associé au champ statique $\vec B_1$ est conservé.

> [!PIEGE]
> La condition sur $\|\vec V\|$ porte sur la comparaison aux effets de propagation. La comparaison à $c$ contrôle séparément le non-relativisme. La convection et le terme magnétique d'onde s'annulent par géométrie pour la réponse circulaire monochromatique idéale. Le critère d'ordre de grandeur reste utile pour une perturbation générale.

### Q13

> [!INDICATION]
> Projeter $\vec v\times\vec e_z$ en gardant la charge négative dans $\Omega$. Utiliser la relation de quadrature entre les composantes du champ imposé.

#### Solution

Les projections de l'équation linéarisée sont

$$i\omega V_x=-a+\Omega V_y$$

$$i\omega V_y=ia-\Omega V_x$$

Pour la réponse forcée circulaire, la résolution donne

$$\boxed{V_x=\frac{ia}{\omega+\Omega}}$$

$$\boxed{V_y=\frac{a}{\omega+\Omega}}$$

Ces amplitudes décrivent la réponse particulière excitée par (1). En cas de dégénérescence avec un mouvement libre, ce dernier est écarté par le choix de la réponse forcée.

La structure circulaire se vérifie en substituant $V_y=-iV_x$ dans la première projection. On obtient $i(\omega+\Omega)V_x=-a$. La seconde projection est alors satisfaite par la même amplitude.

> [!PIEGE]
> La pulsation cyclotron $\Omega$ est signée. Le pôle est à la pulsation positive $-\Omega$.

### Q14

> [!INDICATION]
> Exprimer l'intensité incidente à partir de la puissance et de la section. Calculer le module du champ circulaire avant de moyenner le vecteur de Poynting.

#### Solution

La pulsation cyclotron signée est

$$\Omega=-\frac{eB_1}{m}$$

$$\Omega\simeq -2\times10^{11}\,\mathrm{rad\,s^{-1}}$$

Pour l'onde circulaire incidente, le module du champ est constant et le flux incident vaut $\varepsilon_0 c E_0^2$. Avec la puissance $P$ sur la section $S$,

$$a=\frac{e}{m}\sqrt{\frac{P}{S\varepsilon_0 c}}$$

Ici $S=10^{-4}\,\mathrm{m^2}$, ce qui donne $E_0\simeq 10^5\,\mathrm{V\,m^{-1}}$ et

$$\boxed{a\simeq 2\times10^{16}\,\mathrm{m\,s^{-2}}}$$

> [!PIEGE]
> En polarisation rectiligne, le carré du champ de crête est multiplié par $1/2$ lors de la moyenne temporelle. En polarisation circulaire, les carrés des deux composantes en quadrature s'additionnent à chaque instant et le facteur $1/2$ disparaît.

### Q15

> [!INDICATION]
> Projeter l'équation sur $z$. Dans la continuité, repérer la seule composante qui peut produire une divergence du flux.

#### Solution

L'équation longitudinale linéarisée est $\partial_t v_z=0$. La réponse forcée à fréquence non nulle a donc $v_z=0$. Comme les variables ne dépendent que de $z$ et $t$, l'équation de continuité se réduit à

$$\partial_t n+\partial_z(nv_z)=0$$

La densité garde sa valeur initiale uniforme. **Le mouvement est transverse et $n=n_0$.**

### Q16

> [!INDICATION]
> Exprimer la norme de la vitesse forcée en fonction du désaccord cyclotron. Comparer cette norme successivement à $c$ et à la vitesse de phase.

> [!INDICATION]
> Pour estimer la vitesse de phase près du pôle, revenir à la relation de dispersion de Q18 sur le côté propagatif.

#### Solution

À l'approche de la résonance cyclotron $\omega=|\Omega|$, le module de la vitesse forcée diverge dans le modèle linéaire.

$$\|\vec v\|=\frac{a}{|\omega+\Omega|}$$

Pour que la mécanique non relativiste reste valable, il faut

$$|\omega+\Omega|\gg\frac{a}{c}$$

L'échelle $a/c\simeq 8\times10^7\,\mathrm{rad\,s^{-1}}$ place la limite d'ordre de grandeur à **$10^8\,\mathrm{rad\,s^{-1}}$**. Le traitement perturbatif général de Q12 exige aussi $|\omega+\Omega|\gg a/|v_\phi|$. Sur la branche propagative en dessous de la résonance, Q18 donne, en posant $d=|\omega+\Omega|$, le seuil indicatif de croisement $\|\vec v\|=v_\phi$ sous la forme

$$d^3=\left(\frac{a}{c}\right)^2\left(d+\frac{\omega_{\mathrm{pe}}^2}{\omega}\right)$$

Comme $\omega_{\mathrm{pe}}^2/\omega$ est de l'ordre de $10^8\,\mathrm{rad\,s^{-1}}$ près du pôle, ce croisement est du même ordre. La validité demande de rester nettement au-delà de cette échelle. À la résonance exacte, la force linéaire excite une croissance séculaire et le régime harmonique forcé disparaît.

> [!METHODE]
> Un seuil d'ordre de grandeur marque la perte de séparation entre les échelles. L'égalité de deux échelles indique que l'approximation est déjà en défaut. Il faut garder un désaccord grand devant le seuil pour que les inégalités soient vérifiées.

**1.3 — Relation de dispersion et bande interdite**

**Rappel de cours.** Pour fermer le calcul de la dispersion, les équations de Maxwell lient le champ au courant tandis que la dynamique électronique donne le courant en fonction du champ. Dans un plasma sans pertes, le signe de $k^2$ distingue les solutions propagatives des solutions évanescentes.

### Q17

> [!INDICATION]
> Prendre le rotationnel de Maxwell-Faraday. Utiliser Maxwell-Ampère, puis déterminer la divergence du champ à partir de la densité de charge.

#### Solution

La neutralité donne $\nabla\cdot\vec E=0$ et le courant est $\vec j=-n_0e\vec v$. On applique le rotationnel à Maxwell-Faraday, puis on remplace le rotationnel de $\vec B$ par l'expression de Maxwell-Ampère. L'identité du double rotationnel donne

$$-\Delta\vec E=-\mu_0\partial_t\vec j-\frac{1}{c^2}\partial_t^2\vec E$$

On en déduit

$$\boxed{\Delta\vec E=-n_0e\mu_0\partial_t\vec v+\frac{1}{c^2}\partial_t^2\vec E}$$

> [!METHODE]
> Contrôler le signe du courant en deux étapes. Le double rotationnel donne $-\Delta\vec E$ dans un milieu neutre. La charge électronique $-e$ fixe ensuite le signe du courant avant substitution.

### Q18

> [!INDICATION]
> Substituer la réponse de Q13 dans l'équation de Q17. Vérifier le signe du produit des deux facteurs imaginaires.

> [!INDICATION]
> Après avoir obtenu l'équation en $k^2c^2$, la diviser par le carré de la pulsation plasma pour identifier les variables réduites.

#### Solution

En complexe, Q13 donne $\vec V=ie\vec E_{\mathrm c,0}/[m(\omega+\Omega)]$, avec $\vec E_{\mathrm c,0}=E_0(\vec e_x-i\vec e_y)$. Dans Q17, les opérateurs $\partial_t$ et $\Delta$ deviennent $i\omega$ et $-k^2$. Avec $\mu_0c^2=1/\varepsilon_0$, il vient

$$k^2c^2=\omega^2-\frac{\omega\omega_{\mathrm{pe}}^2}{\omega+\Omega}$$

On définit les grandeurs réduites par

$$\bar\omega=\frac{\omega}{\omega_{\mathrm{pe}}}$$

$$\bar k=\frac{kc}{\omega_{\mathrm{pe}}}$$

$$\alpha=-\frac{\Omega}{2\omega_{\mathrm{pe}}}$$

La relation demandée est

$$\boxed{\bar k^2=\bar\omega^2-\frac{\bar\omega}{\bar\omega-2\alpha}}$$

### Q19

> [!INDICATION]
> Évaluer le carré de la pulsation plasma à partir de la densité et de la charge. Utiliser les expressions littérales pour $\alpha$ avant d'arrondir.

#### Solution

$$\omega_{\mathrm{pe}}=\sqrt{\frac{n_0e^2}{m\varepsilon_0}}$$

$$\omega_{\mathrm{pe}}\simeq 7\times10^{9}\,\mathrm{rad\,s^{-1}}$$

Le quotient $|\Omega|/\omega_{\mathrm{pe}}\simeq 3\times 10^1$ place la pulsation cyclotron nettement au-dessus de la pulsation plasma.

$$\alpha=\frac{B_1}{2}\sqrt{\frac{\varepsilon_0}{mn_0}}$$

$$\alpha\simeq 2\times10^1$$

Avant l'arrondi à un chiffre significatif, on trouve environ $16$, la valeur retenue dans les figures.

### Q20

> [!INDICATION]
> Réduire $g(x)$ au même dénominateur et placer, pour $x>0$, son pôle et son zéro sur le même axe. Traiter la limite de champ statique nul dans la relation de dispersion.

#### Solution

Le signe du carré du nombre d'onde se déduit de

$$g(x)=\frac{x(x^2-2\alpha x-1)}{x-2\alpha}$$

Pour $x>0$, le numérateur change de signe à la seule racine positive $\alpha+\sqrt{\alpha^2+1}$, située au-dessus du pôle. Le quotient est positif en dessous de $2\alpha$, négatif entre le pôle et cette racine, puis positif au-delà. Ce signe négatif interdit un $k$ réel.

$$\boxed{\bar\omega_{\mathrm{inf}}=2\alpha}$$

$$\boxed{\bar\omega_{\mathrm{sup}}=\alpha+\sqrt{\alpha^2+1}}$$

La borne inférieure est un pôle. À la borne supérieure, $k=0$. Quand $B_1\to 0$, la dispersion tend, pour $\omega>0$, vers

$$\boxed{\omega^2=\omega_{\mathrm{pe}}^2+c^2k^2}$$

On retrouve la coupure usuelle du plasma froid non magnétisé à la pulsation $\omega_{\mathrm{pe}}$.

> [!METHODE]
> Le zéro de $g$ signifie que la longueur d'onde diverge. Au pôle de $g$, cette longueur tend vers zéro du côté propagatif dans le modèle froid. Dans la partie intermédiaire, distinguer l'absence de propagation de l'existence d'un champ évanescent.

### Q21

> [!INDICATION]
> Dans la région où $k^2<0$, choisir le signe de $\operatorname{Im}k$ qui empêche le champ de diverger à grande profondeur. En déduire la distance caractéristique de décroissance.

#### Solution

Pour un plasma sans pertes occupant un demi-espace, l'onde est totalement réfléchie. L'onde incidente et l'onde réfléchie interfèrent dans le vide. Dans le plasma, l'onde est évanescente, sans flux moyen normal, et son amplitude décroît comme $\exp(-\kappa z)$ avec $\kappa=|\operatorname{Im} k|$. Son épaisseur de pénétration en amplitude est

$\ell_{\mathrm{ev}}=\frac{1}{\kappa}$

$\boxed{\ell_{\mathrm{ev}}=\frac{c}{\sqrt{\omega\omega_{\mathrm{pe}}^2/(\omega+\Omega)-\omega^2}}}$

Le même phénomène se produit dans un guide d'ondes sous la fréquence de coupure. Si la cellule est d'épaisseur comparable à $\ell_{\mathrm{ev}}$, la seconde interface peut permettre une transmission évanescente à travers la couche.

Avec la convention $\exp[i(\omega t-kz)]$, on prend $k=-i\kappa$ dans le plasma du côté $z>0$. Dans la relation de Q7, le flux normal du vecteur de Poynting moyen est proportionnel à la partie réelle de $k$. Il est donc nul pour le champ évanescent seul.

> [!PIEGE]
> L'épaisseur demandée décrit la décroissance de l'amplitude. Le carré de cette amplitude décroît deux fois plus vite dans l'exponentielle.

### Q22

> [!INDICATION]
> Suivre le terme dominant de $g$ à gauche du pôle. Examiner les inégalités de vitesse qui contrôlent le plasma froid et la faible perturbation.

#### Solution

En approchant le pôle par la gauche, $\bar k^2$ diverge comme $2\alpha/(2\alpha-\bar\omega)$. Sur la branche $k>0$,

$$\boxed{v_\phi=\frac{\omega}{k}\longrightarrow 0}$$

La condition de plasma froid $v_\phi\gg u$ échoue. À champ d'amplitude fixée, la réponse de Q16 diverge, ce qui compromet également le non-relativisme et le critère général $\|\vec V\|\ll v_\phi$ de Q12. Très près du pôle, la longueur d'onde formelle devient aussi trop courte pour la description continue.

En gardant le terme dominant de $g$ à gauche du pôle, on trouve l'équivalent

$$v_\phi\sim c\sqrt{2\alpha(2\alpha-\bar\omega)}$$

Cette limite porte sur la vitesse de phase. Simultanément, la vitesse des électrons, qui intervient dans le critère non relativiste, croît quand le désaccord tend vers zéro.

## 2 — Transparence électromagnétiquement induite

**2.1 — Réponse du plasma**

**Rappel de cours.** Une linéarisation conserve les termes qui contiennent une seule perturbation. Un produit pompe–sonde est du premier ordre en sonde, car le champ pompe est présent dans l'état de référence. Un produit entre deux perturbations de sonde est d'ordre deux.

### Q23

> [!INDICATION]
> Reprendre la solution forcée de Q13 avec le désaccord de la pompe. Calculer les parties réelles avant de conclure sur la densité.

#### Solution

Posons $\phi_P=\omega_Pt-k_Pz$. Comme $\omega_P+\Omega=-\omega_{\mathrm{pe}}$, les amplitudes de Q13 deviennent $V_{P,x}=-ia_P/\omega_{\mathrm{pe}}$ et $V_{P,y}=-a_P/\omega_{\mathrm{pe}}$. En prenant la partie réelle,

$$\boxed{\vec v_P=\frac{a_P}{\omega_{\mathrm{pe}}}\begin{pmatrix}\sin\phi_P\\-\cos\phi_P\\0\end{pmatrix}}$$

Le mouvement reste transverse. La continuité, comme en Q15, donne **$n_P=n_0$**.

> [!METHODE]
> La pompe se trouve à une pulsation plasma sous le pôle cyclotron, sur la branche propagative inférieure de Q20. Le signe négatif du désaccord fixe les signes des deux composantes de la vitesse réelle.

### Q24

> [!INDICATION]
> Écrire le flux électronique total selon $z$. Compter l'ordre de chaque facteur et garder le premier ordre en sonde.

#### Solution

Dans $\partial_t n+\partial_z(nv_z)=0$, le flux longitudinal vaut $n_0v_{S,z}$ au premier ordre, puisque $v_{P,z}=0$.

$$\boxed{\partial_t n_S=-n_0\partial_z v_{S,z}}$$

Un gradient longitudinal comprime ou raréfie le fluide électronique. Une translation longitudinale spatialement uniforme laisse la densité inchangée.

> [!PIEGE]
> Le produit $n_S v_{S,z}$ est du deuxième ordre. Au premier ordre, le flux vient du mouvement du fond électronique. Dans une région de convergence, $\partial_z v_{S,z}<0$, et la densité électronique croît.

### Q25

> [!INDICATION]
> Tenir compte de la charge du fond ionique fixe. Dans Maxwell-Gauss, examiner quelles dérivées des champs transverses subsistent en géométrie unidimensionnelle.

#### Solution

Le fond ionique reste à $n_0$, de sorte que la densité de charge perturbée vaut $-en_S$. Les champs transverses ont une divergence nulle en géométrie unidimensionnelle. La correction de divergence provient ainsi du champ longitudinal $E_L\vec e_z$ et Maxwell-Gauss donne

$$\boxed{\partial_z E_L=-\frac{e}{\varepsilon_0}n_S}$$

### Q26

> [!INDICATION]
> Dériver Maxwell-Gauss par rapport au temps, puis appliquer la continuité. Quelle dépendance peut garder une quantité dont la dérivée en $z$ s'annule ?

> [!INDICATION]
> Projeter Maxwell-Ampère sur l'axe de propagation pour déterminer la contribution uniforme en $z$.

#### Solution

En dérivant Q25 par rapport au temps et en appliquant Q24,

$$\partial_z\left(\partial_t E_L-\frac{n_0e}{\varepsilon_0}v_{S,z}\right)=0$$

Le terme uniforme en $z$ est fixé par Maxwell-Ampère. En géométrie unidimensionnelle, $(\nabla\times\vec B)_z=0$, et le courant longitudinal linéarisé vaut $-en_0v_{S,z}$. On obtient

$$\boxed{\partial_t E_L=\frac{n_0e}{\varepsilon_0}v_{S,z}}$$

> [!METHODE]
> Dans un bilan issu de deux équations locales, l'intégration spatiale peut laisser une fonction du temps. Ici la composante longitudinale de Maxwell-Ampère fournit l'équation locale qui fixe cette fonction.

### Q27

> [!INDICATION]
> À $z$ fixé, regarder l'équation vérifiée lorsque le second membre est supprimé. Identifier la variable oscillante et la pulsation du mouvement libre.

#### Solution

À $z$ fixé, (6) est l'équation d'un **oscillateur harmonique sans amortissement**, forcé par le battement et couplé au mouvement transverse. La pulsation propre du mouvement longitudinal libre est $\omega_{\mathrm{pe}}$.

### Q28

> [!INDICATION]
> Déplacer une tranche d'électrons par rapport aux ions immobiles. En déduire le sens du champ créé et celui de la force électrique sur les électrons.

#### Solution

Un déplacement longitudinal $\xi$ fait apparaître des compressions et des raréfactions électroniques sur le fond d'ions fixes. La séparation de charge crée le champ $E_L$. Par Q26, avec le champ et le déplacement nuls au départ,

$$E_L=\frac{n_0e}{\varepsilon_0}\xi$$

La force électrique s'oppose au déplacement puisque la charge électronique est négative.

$$-\frac{e}{m}E_L=-\omega_{\mathrm{pe}}^2\xi$$

Dans l'équation obtenue en dérivant l'accélération par rapport au temps, cette force par unité de masse produit le terme de rappel $\omega_{\mathrm{pe}}^2 v_{S,z}$ au membre de gauche.

Pour un déplacement faible $\xi(z,t)$, la continuité linéarisée donne aussi, à perturbation initiale nulle,

$$n_S=-n_0\partial_z\xi$$

Une région où le déplacement décroît dans le sens de $z$ concentre les électrons. En combinant cette relation à Gauss, on retrouve le lien entre champ et déplacement, à un champ spatialement uniforme fixé comme en Q26.

### Q29

> [!INDICATION]
> Dans (6), repérer la contribution qui subsisterait si les vitesses transverses de sonde étaient nulles. Remonter aux produits de l'équation de Lorentz.

> [!INDICATION]
> Utiliser le rapport des puissances pour comparer les amplitudes incidentes de la pompe et de la sonde.

#### Solution

Le terme en $\cos(\Delta\omega t-\Delta kz)$ est le **forçage de battement**. Il vient du produit magnétique $\vec v_P\times\vec B_S$, qui mélange les phases pompe et sonde. Le battement a pour pulsation $\Delta\omega=\omega_{\mathrm{pe}}+\delta\omega$, voisine de la pulsation propre. Le terme contenant $v_+$ et $v_-$ vient de $\vec v_S\times\vec B_P$ et **couple le mouvement longitudinal au mouvement transverse**.

Pour la puissance incidente de la sonde $P_S$ et la section $S$,

$$a_S=\frac{e}{m}\sqrt{\frac{P_S}{S\varepsilon_0 c}}$$

$$\boxed{a_S\simeq 2\times10^{14}\,\mathrm{m\,s^{-2}}}$$

> [!METHODE]
> Deux phases voisines peuvent donner une composante lente dans un produit. Le passage du sinus de la différence de phase au cosinus et le facteur $\Delta\omega$ de (6) viennent de la dérivation temporelle. À sections égales, $P_S/P_P=10^{-4}$ et $a_S/a_P=10^{-2}$.

### Q30

> [!INDICATION]
> Repérer la phase de chaque terme de (7). Dans le terme de couplage, examiner la somme de la phase de pompe et de celle du battement longitudinal.

#### Solution

Le terme $-a_S\exp[i(\omega_St-k_Sz)]$ est le **forçage électrique direct de la sonde** dans le plan transverse. Le terme proportionnel à $v_{S,z}\exp(i\phi_P)$ est le **couplage inverse**, dû à l'advection de la vitesse de pompe et à l'action du champ magnétique de pompe sur le mouvement longitudinal. Le produit du battement longitudinal et du facteur de phase pompe contient une contribution à la phase sonde, puisque la somme de la phase de battement et de $\phi_P$ vaut $\omega_St-k_Sz$.

> [!METHODE]
> La sonde excite directement le mouvement transverse. Le battement excite le mouvement longitudinal, et la pompe reconvertit cette réponse en une force à la fréquence de la sonde. La réponse transverse à cette fréquence résulte de ces deux contributions.

**2.2 — Relation de dispersion et transparence électromagnétiquement induite**

**Rappel de cours.** Les surfaces de phase constante d'une composante avancent à la vitesse $\omega/k$. La dérivée $\mathrm{d}\omega/\mathrm{d}k$ gouverne le déplacement de l'enveloppe d'un paquet étroit. Sur une courbe qui porte $k$ en ordonnée, cette dérivée est l'inverse de la pente de la tangente.

### Q31

> [!INDICATION]
> À désaccord fixé et non nul, faire tendre $a_P$ vers zéro dans chacune des corrections de (8).

#### Solution

Quand l'intensité de la pompe tend vers zéro, $a_P$, $\Omega_R$ et $\delta\omega_0$ tendent vers zéro pour $k_S$ fixé. À $\delta\omega\ne 0$ fixé, (8) devient

$$\boxed{k_S^2c^2=\omega_S^2-\frac{\omega_S\omega_{\mathrm{pe}}^2}{\omega_S+\Omega}}$$

C'est la relation de Q18 pour la sonde seule. La limite est singulière à la résonance nue $\omega_S=|\Omega|$.

> [!PIEGE]
> Pour comparer les dispersions dans la limite de couplage nul, fixer la fréquence à distance non nulle du pôle. Faire varier simultanément le désaccord et la pompe peut modifier la limite du quotient.

### Q32

> [!INDICATION]
> Chercher un nombre d'onde réel positif entre les bornes de la bande nue. Le nombre d'onde apparaît aussi au numérateur de la correction dans (8).

> [!INDICATION]
> Mettre l'équation sous la forme d'un trinôme en $\bar k_S$ et comparer la position de son pôle à la largeur de la bande nue.

#### Solution

La méthode graphique est de chercher, entre les deux verticales de la figure 2 a), une portion du trait gras à $\bar k_S$ réel positif. On peut la retrouver à partir de (8). Notons $A=2\alpha$ et $d=x-A$. Les variables réduites de la sonde sont $x=\bar\omega_S$ et $y=\bar k_S$. La largeur réduite de la bande nue vaut $D=1/(\alpha+\sqrt{\alpha^2+1})$. Posons

$$\rho=\frac{\Omega_R}{\omega_{\mathrm{pe}}}$$

$$b=\frac{2\rho^2}{A}\frac{\bar\omega_P}{\bar k_P}$$

En écrivant $\delta\omega_0/\omega_{\mathrm{pe}}=by-\rho^2/A$ et $s=\rho^2-d^2$, (8) devient, pour $s\ne 0$,

$$y^2-H(x)y-J(x)=0$$

$$H(x)=\frac{xb}{s}$$

$$J(x)=x^2+\frac{x(d-\rho^2/A)}{s}$$

Dans (8), la pulsation de couplage est

$\Omega_R=\frac{a_Pk_P}{2\omega_P}\sqrt{\frac{|\Omega|}{\omega_{\mathrm{pe}}}}$

Pour la pompe seule, Q18 donne $\bar\omega_P=A-1$ et $\bar k_P=\sqrt{A(A-1)}$. On en déduit

$$\rho=\frac{a_P}{\omega_{\mathrm{pe}}c}\frac{A}{2\sqrt{A-1}}$$

Pour $\alpha=16$ et $a_P/(\omega_{\mathrm{pe}}c)=10^{-2}$, on a $\rho\simeq 0{,}029$ et $D\simeq 0{,}031$. À $d=0$, $J=A^2-1>0$. Pour $0\le d<\rho$, $J$ reste positif. En effet, lorsque $d<\rho^2/A$, on a $(d-\rho^2/A)/s\ge -1/A$. Au-delà de $\rho^2/A$, ce quotient est positif. La racine avant est donc réelle et positive.

$$\boxed{y=\frac{H+\sqrt{H^2+4J}}{2}}$$

**La pompe ouvre une sous-bande propagative pour $0<d<\rho$ dans la bande interdite nue.** Au-delà du pôle $d=\rho$ et jusqu'à $D$, $H<0$ et $J<0$ pour le réglage de la figure 2 a), donc aucune racine positive ne prolonge cette branche. La description très près du pôle est limitée par les hypothèses de (8).

Le signe de $J$ au-dessus du pôle se lit sur le numérateur suivant.

$$(d^2-\rho^2)\frac{J}{x}=d(xd-1)+\rho^2(1/A-x)$$

Dans la bande nue, $xd<1$, et le second terme est également négatif. Ainsi, si $d>\rho$, le polynôme $y^2-Hy-J$ est strictement positif pour tout $y\ge 0$. À l'approche du pôle par valeurs inférieures, le coefficient $H$ devient positif et très grand, ce qui entraîne la divergence formelle de la racine positive.

> [!METHODE]
> Un point à nombre d'onde réel positif dans la bande nue suffit pour conclure à la transparence induite. La comparaison des deux largeurs indique ensuite quelle partie de la bande en bénéficie.

### Q33

> [!INDICATION]
> Sur la courbe donnée sous la forme $\bar k_S(\bar\omega_S)$, examiner les pentes de la droite issue de l'origine et de la tangente au graphe.

> [!INDICATION]
> Pour étudier le voisinage du bord cyclotron, dériver l'équation du trinôme. Arrêter le tracé là où la branche positive cesse d'exister.

#### Solution

Sur le graphe de $y$ en fonction de $x$, on lit la pente de la sécante issue de l'origine pour la vitesse de phase et celle de la tangente pour la vitesse de groupe. Il faut prendre leurs inverses dans les unités réduites.

$$\boxed{\frac{v_{\phi,S}}{c}=\frac{x}{y}}$$

$$\boxed{\frac{v_{g,S}}{c}=\frac{1}{y'}}$$

En dérivant la relation de Q32,

$$y'=\frac{H'y+J'}{2y-H}$$

Sur la branche avant de la figure 2 a), $y/x$ augmente et $v_{\phi,S}$ décroît. L'inversion de la pente donne une vitesse de groupe très inférieure à $c$. Elle passe par un maximum très peu marqué vers $d\simeq 0{,}002$, puis décroît fortement. Ainsi, l'allure calculée est la suivante, avec des échelles verticales différentes.

~~~text
v_phase/c
  1 |●──╮
    |   ╰────╮
    |        ╰────╮
  0 |             ╰─→  limite formelle
    +----------------┆------→ x
   32              32+ρ   32+D

v_groupe/c
    | ╭╮
    |●╯╰──╮
    |     ╰───╮
  0 |         ╰─────→  limite formelle
    +----------------┆------→ x
   32              32+ρ   32+D
~~~

À gauche, $v_{\phi,S}$ est de l'ordre de $c$ et $v_{g,S}\simeq 2\times10^{-3}c$. Les deux tendent formellement vers zéro au pôle, où $y$ et $y'$ divergent. Les courbes s'arrêtent à ce pôle. Il n'y a pas de vitesse réelle à tracer pour la branche avant entre $A+\rho$ et $A+D$ avec cette pompe. Au voisinage immédiat du pôle, le grand $k_S$ invalide l'approximation de (8).

Pour justifier le sens de variation de $v_{\phi,S}$, posons $n=y/x$. L'équation de Q32 donne

$$s(n^2-1)=bn+\frac{d-\rho^2/A}{x}$$

La branche positive a $n>1$. À $n$ fixé, quand $d$ croît, le membre gauche décroît tandis que le membre droit croît. Comme le polynôme en $n$ a une dérivée positive sur sa grande racine, celle-ci augmente. Le rapport $x/y=1/n$ décroît.

Le maximum de $v_{g,S}$ correspond à un minimum de $y'$, que l'on situe à l'aide de

$$y''=\frac{H''y+2H'y'+J''-2(y')^2}{2y-H}$$

Les repères ci-dessous sont obtenus avec les paramètres de la figure 2 a). Le maximum de $v_{g,S}$ dépasse sa valeur au bord d'environ $1\,\%$.

| Désaccord réduit $d$ | $v_{\phi,S}/c$ | $v_{g,S}/c$ |
|---:|---:|---:|
| $0$ | $1$ | $2\times10^{-3}$ |
| $0{,}002$ | $0{,}9$ | $2\times10^{-3}$ |
| $0{,}010$ | $0{,}8$ | $1\times10^{-3}$ |
| $0{,}020$ | $0{,}6$ | $4\times10^{-4}$ |
| $0{,}027$ | $0{,}3$ | $3\times10^{-5}$ |

> [!PIEGE]
> L'ordonnée de la figure est le nombre d'onde réduit. Une courbe très raide sur ces axes signale une faible vitesse de groupe. La pente mesurée sur un dessin doit tenir compte des échelles de ses deux axes.

### Q34

> [!INDICATION]
> Décomposer le paquet en composantes monochromatiques et regarder la phase acquise à une profondeur donnée. Que produit une pente de $k_S(\omega_S)$ qui varie à l'intérieur du spectre ?

#### Solution

Sur la partie propagative, la phase accumulée après une distance $L$ dépend de $k_S(\omega)$ et le retard de groupe vaut

$$\tau_g(\omega)=L\frac{\mathrm{d}k_S}{\mathrm{d}\omega}$$

Un spectre qui explore des vitesses de groupe différentes fait arriver ses composantes à des instants différents. **Le paquet est ralenti et se déforme.** Il s'étale typiquement si son enveloppe incidente ne possède pas de modulation de phase initiale compensatrice. Sur le tronçon où $v_{g,S}$ décroît, les composantes de fréquence plus élevée arrivent plus tard. Sur un spectre assez étroit pour que $k_S$ soit presque affine, on retrouve essentiellement une translation de l'enveloppe. Si une partie du spectre tombe hors de la fenêtre propagative ouverte par la pompe, elle ne bénéficie pas du mode transmis vers $+z$. Les composantes évanescentes sont filtrées en profondeur.

Si le spectre est concentré autour de $\omega_c$, le développement du nombre d'onde explique la déformation.

$$k_S(\omega_c+\nu)\simeq k_S(\omega_c)+k_S'(\omega_c)\nu+\tfrac12 k_S''(\omega_c)\nu^2$$

Le terme linéaire impose un délai commun à l'enveloppe. Le terme quadratique crée un déphasage spectral qui croît avec la distance. Le sens du retard relatif s'inverse autour du petit maximum de vitesse de groupe de Q33.

> [!PIEGE]
> Une bande interdite sans pompe et une fenêtre de transmission avec pompe sont deux intervalles distincts. Pour transmettre l'ensemble du spectre, il faut placer toutes ses composantes dans la fenêtre avec pompe.

### Q35

> [!INDICATION]
> Relier l'intensité à $a_P$ et repérer où intervient $\Omega_R$ dans (8). Comparer à abscisse fixée les racines positives associées à deux intensités.

> [!INDICATION]
> Essayer le cas $\delta\omega=0$ dans la relation réduite. Comparer le désaccord du pôle à la largeur de la bande nue.

#### Solution

À section fixée, augmenter l'intensité de pompe augmente $a_P$ comme la racine carrée de l'intensité. L'écart réduit $\rho$ au pôle croît dans la même proportion, donc **la portion de bande rendue propagative s'élargit**. La branche traverse toute la bande nue dès que $\rho>D$, ce qui correspond, pour $\alpha=16$, à un rapport $a_P/(\omega_{\mathrm{pe}}c)$ d'environ $0{,}011$ au seuil, entre les deux premiers réglages donnés.

À fréquence fixée et sur la branche commune, réécrivons (8) avec $B=b/\rho^2$ indépendant de la pompe.

$$y^2-x^2=x\,\frac{d+\rho^2(By-1/A)}{\rho^2-d^2}$$

Sur la branche avant, $y>x$, car le polynôme de Q32 est négatif en $y=x$. On a donc $By>1/A$. Pour $d>0$, le membre de droite décroît quand $\rho^2$ augmente à $y$ fixé. La racine positive $y$ décroît donc lorsque la pompe augmente. À $d=0$, le quotient est indépendant de la pompe et les courbes se rejoignent. **Sur la zone commune, la branche s'aplatit lorsque la pompe est intensifiée**, ce qui augmente la vitesse de groupe pour les réglages de la figure 2 b). La vitesse de phase se rapproche aussi de $c$.

À $d>0$ fixé, $H$ diminue quand $\rho^2$ augmente. Il en va de même de $J$, puisque

$$\frac{\partial J}{\partial(\rho^2)}=\frac{x(d^2/A-d)}{(\rho^2-d^2)^2}$$

Cette diminution simultanée des deux coefficients donne directement le déplacement de la racine. Avec les réglages à partir de $1{,}2\times10^{-2}$ représentés en figure 2 b), le pôle est au-delà du bord supérieur de la bande nue, que la branche peut alors atteindre avec une pente finie.

## Bilan

- **Établir le modèle.** Les critères de faible collision, de faible agitation thermique et de non-relativisme portent sur des échelles différentes. Tester de nouveau ces critères lorsqu'une réponse calculée diverge.
- **Suivre la polarisation en complexe.** Écrire d'abord le champ réel pour vérifier le sens de rotation, puis utiliser les amplitudes complexes pour trouver le désaccord cyclotron.
- **Étudier une relation de dispersion.** Placer les pôles et les zéros sur le même axe, puis examiner le signe de $k^2$. Pour un paquet, distinguer la pente de la sécante à l'origine, la pente de la tangente et la variation de cette dernière sur le spectre.
- **Linéariser autour d'une pompe.** Garder les produits entre pompe et sonde et suivre la phase de battement. L'oscillation longitudinale près de $\omega_{\mathrm{pe}}$ fournit une voie de couplage qui modifie la réponse à la fréquence de la sonde.

Pour reprendre le sujet, refaire d'abord Q13, Q18 et Q26 sans regarder les indications. Revenir ensuite à Q32 et Q33 en plaçant sur le même axe le bord cyclotron, le pôle induit et la coupure nue.
