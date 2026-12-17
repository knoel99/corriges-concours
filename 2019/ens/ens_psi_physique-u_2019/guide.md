# ENS PSI — Physique U 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure six heures et comporte 70 questions, sans calculatrice. Elle cherche un même effet par trois voies. Les pendules comparent des périodes. La télémétrie lunaire recherche une modulation de la distance Terre–Lune. MICROSCOPE compare les accélérations nécessaires pour maintenir deux masses de compositions différentes sur une trajectoire commune.

| Questions | Outils à mobiliser |
|---|---|
| Q1–Q3 | Pendule simple, approximation des petits angles, accumulation d’un déphasage. |
| Q4–Q22 | PFD, champ gravitationnel sphérique, moment cinétique, oscillateur forcé. |
| Q23–Q38 | Gradient du champ, mouvement orbital, harmoniques et changements d’axe. |
| Q39–Q56 | Condensateurs, bilan d’énergie à tension imposée, transformateur, filtres actifs et détection synchrone. |
| Q57–Q70 | Densités spectrales, oscillateur amorti, équipartition et incertitudes de mesure. |

Le passage du mouvement orbital à l’analyse en fréquence et les circuits de mesure sont les étapes les plus calculatoires. Réserver du temps à la dernière partie, qui fournit ses résultats intermédiaires et se traite indépendamment. Les Q1–Q2, Q9–Q12, Q23–Q25, Q39–Q47 et Q57–Q59 donnent des points d’entrée classiques. Chercher chaque question avant d’ouvrir son indication, puis reprendre le calcul avant de consulter la solution. Donner les applications numériques à deux chiffres significatifs après avoir écrit leur expression littérale.

## Préliminaire — Tester le principe d’équivalence avec des pendules

**Rappel de cours.** Le poids fait intervenir la masse grave, tandis que le terme d’accélération fait intervenir la masse inertielle. Aux petits angles, l’équation du pendule prend la forme d’un oscillateur harmonique de pulsation égale à la racine carrée du coefficient de rappel.

### Q1

> [!INDICATION]
> Projeter le poids et la tension sur la tangente à la trajectoire. Identifier ensuite la pulsation de l’équation obtenue après linéarisation.

#### Solution

La tension du fil est radiale. Pour un angle $\theta_k$ compté depuis la verticale descendante, la projection tangentielle du poids vaut $-m_G^{(k)}g\sin\theta_k$. À l’ordre linéaire en angle, le principe fondamental de la dynamique donne

$$\ddot\theta_k+\frac{g}{l}(1+\eta_k)\theta_k=0$$

$$\boxed{T_k=2\pi\sqrt{\frac{l}{g(1+\eta_k)}}}$$

### Q2

> [!INDICATION]
> Développer la période au premier ordre en $\eta_k$. Examiner séparément l’ordre utile dans le numérateur et dans le dénominateur.

#### Solution

Avec $T_*=2\pi\sqrt{l/g}$, le développement donne $T_k=T_*(1-\eta_k/2)+O(\eta_k^2)$. Le numérateur est du premier ordre et le dénominateur vaut $2T_*$ à l’ordre zéro. Par définition $E_{1,2}=\eta_1-\eta_2$, d’où

$$\boxed{\frac{T_1-T_2}{T_1+T_2}\simeq-\frac{E_{1,2}}{4}}$$

> [!METHODE]
> Dans un quotient dont le numérateur s’annule à l’ordre zéro, la correction du dénominateur multiplie un terme déjà petit. Avec des longueurs légèrement différentes, le même calcul ajoute au quotient le terme $(l_1-l_2)/(4l)$ au premier ordre, pour une longueur commune de référence $l$.

### Q3

> [!INDICATION]
> Comparer les phases au même instant, après $N$ oscillations. Introduire une résolution de lecture exprimée en fraction de cycle.

#### Solution

Après $N$ périodes environ, le décalage accumulé en nombre de cycles vaut

$$\frac{N|T_1-T_2|}{T_*}\simeq\frac{N|E_{1,2}|}{2}$$

Si l’on repère un décalage d’un cycle, il faut **$N\simeq 2{,}0\times10^{15}$ périodes** pour $|E_{1,2}|=10^{-15}$. À raison d’une seconde par période, cela représente environ $6{,}3\times10^7$ ans. Pour une résolution de phase de $q$ cycle, la précision d’ordre de grandeur est $2q/N$. À titre d’estimation, un dixième de cycle discernable sur une centaine de périodes donne **une précision de l’ordre de $2\times10^{-3}$**. Elle suppose que le mouvement reste mesurable et que les longueurs effectives sont égales avec une précision au moins comparable. L’énoncé ne fixe ni la résolution de phase ni la durée exploitable.

## Partie I — Un test du principe d’équivalence : la mesure de la distance Terre-Lune

**Rappel de cours.** La première étape sépare le mouvement central, la marée solaire et le terme de violation. Le champ et le potentiel d’une boule se déduisent de la symétrie sphérique et du théorème de Gauss. Pour l’orbite perturbée, le moment cinétique par unité de masse donne accès à la vitesse angulaire et permet d’isoler un oscillateur radial forcé.

### Q4

> [!INDICATION]
> Distinguer la masse grave de l’astre source et la masse grave de l’astre qui subit la force. Déterminer le sens de chaque attraction avant d’appliquer le PFD.

#### Solution

La Terre subit l’attraction du Soleil et de la Lune. La Lune subit celle du Soleil et de la Terre. Chaque force est le produit du champ de l’astre source et de la masse grave de l’astre accéléré. En divisant par la masse inertielle de l’astre accéléré, on trouve

$$\boxed{\vec a_T=(1+\eta_T)\left(-\mu_S\frac{\vec r_T}{r_T^3}+\mu_L\frac{\vec r}{r^3}\right)}$$

$$\boxed{\vec a_L=(1+\eta_L)\left(-\mu_S\frac{\vec r_L}{r_L^3}-\mu_T\frac{\vec r}{r^3}\right)}$$

La masse grave du Soleil est déjà comprise dans $\mu_S$.

### Q5

> [!INDICATION]
> Soustraire les accélérations dans l’ordre donné par la définition de $\vec r$. Regrouper les interactions mutuelles dans un seul coefficient.

#### Solution

La soustraction $\vec a_L-\vec a_T$ regroupe les interactions mutuelles dans le coefficient

$$\boxed{\mu^*=\mu_T(1+\eta_L)+\mu_L(1+\eta_T)}$$

$$\boxed{\ddot{\vec r}=-\mu^*\frac{\vec r}{r^3}+\mu_S\left(\frac{\vec r_T}{r_T^3}-\frac{\vec r_L}{r_L^3}\right)+\mu_S\left(\eta_T\frac{\vec r_T}{r_T^3}-\eta_L\frac{\vec r_L}{r_L^3}\right)}$$

> [!PIEGE]
> La Lune est attirée vers la Terre selon $-\vec r$, tandis que la Terre est attirée vers la Lune selon $+\vec r$. La soustraction des deux accélérations fait donc s’additionner les intensités des attractions mutuelles.

### Q6

> [!INDICATION]
> Identifier l’accélération d’un mouvement circulaire uniforme et la comparer à l’accélération centrale obtenue en supprimant les termes solaires.

#### Solution

En omettant les termes solaires, il reste

$$\ddot{\vec r}=-\mu^*\frac{\vec r}{r^3}$$

Sur le cercle, l’accélération est $-\omega_0^2\vec r$. On identifie

$$\boxed{\omega_0=\sqrt{\frac{\mu^*}{r_0^3}}}$$

### Q7

> [!INDICATION]
> Remplacer les masses graves et inertielles par leur valeur commune. Examiner l’effet d’un changement constant d’intensité de l’attraction centrale sur une solution circulaire.

#### Solution

Si le principe d’équivalence est vérifié, les masses graves et inertielles coïncident et

$$\boxed{\mu_0=G\left(M^{(T)}+M^{(L)}\right)}$$

La correction $\mu^*-\mu_0$ est constante. Elle change la pulsation du mouvement circulaire de rayon fixé, ou la relation entre le rayon et le moment cinétique. Elle **n’introduit aucun forçage périodique** autour de l’orbite circulaire réajustée.

### Q8

> [!INDICATION]
> Développer le champ solaire entre la Terre et la Lune autour de la position terrestre. Projeter les deux contributions sur la direction Terre–Lune et repérer les angles qui varient au cours du temps.

> [!INDICATION]
> Pour la marée, passer de la projection du champ différentiel à une expression quadratique en cosinus. Pour la violation, commencer par la contribution qui subsiste lorsque les deux distances au Soleil sont prises égales.

#### Solution

Posons $\vec n=\vec r_T/r_T$ et utilisons $\vec r_L=\vec r_T+\vec r$. Au premier ordre en $r/r_T$, le terme de marée est

$$\mu_S\left(\frac{\vec r_T}{r_T^3}-\frac{\vec r_L}{r_L^3}\right)\simeq\frac{\mu_S}{r_T^3}\left[3(\vec n\cdot\vec r)\vec n-\vec r\right]$$

Sa projection radiale est proportionnelle à $r(3\cos^2\Phi-1)$, qui comporte une partie constante et une modulation en $\cos 2\Phi$.

À l’ordre zéro en $r/r_T$, le terme de violation vaut $\mu_S(\eta_T-\eta_L)\vec n/r_T^2$, de projection radiale proportionnelle à $\cos\Phi$. Les termes tangentiels sont eux aussi périodiques. Dans le modèle d’orbites circulaires, $\Phi$ évolue à la pulsation synodique $|\omega_0-\omega_T|$. **Les deux termes donnent génériquement des variations périodiques du rayon.**

> [!METHODE]
> Un champ uniforme accélère les deux astres de la même façon si leurs rapports masse grave sur masse inertielle sont égaux. Le terme de marée provient de la dérivée spatiale du champ, tandis que la contribution principale de violation peut déjà exister dans un champ uniforme.

### Q9

> [!INDICATION]
> Reconnaître l’intégrale d’une masse volumique sur le corps entier. Identifier ensuite la grandeur obtenue quand on multiplie cette masse par $c^2$.

#### Solution

Comme $\int_V\rho_k\,\mathrm d^3r=M_k$, le dénominateur vaut **$M_kc^2$**, énergie de masse au repos. Sa dimension est $\mathsf{M}\mathsf{L}^2\mathsf{T}^{-2}$.

### Q10

> [!INDICATION]
> Exprimer le numérateur avec le potentiel créé par le corps sur lui-même. Compter combien de fois une paire d’éléments de volume intervient dans l’intégrale.

#### Solution

Le numérateur somme l’attraction gravitationnelle interne en comptant deux fois chaque paire d’éléments de masse. Avec un potentiel nul à l’infini, l’énergie potentielle propre est $U_k=\tfrac12\int_V\rho_k I_k\,\mathrm d^3r$. Le numérateur est donc **$-2U_k$**, soit deux fois l’énergie positive de liaison gravitationnelle.

> [!PIEGE]
> Pour le potentiel gravitationnel nul à l’infini, l’énergie potentielle propre est négative. Regrouper les termes par paires non ordonnées pour justifier à la fois le signe et le facteur deux.

### Q11

> [!INDICATION]
> Choisir une surface de Gauss sphérique centrée sur l’astre. Calculer la masse enfermée des deux côtés de la surface et raccorder les potentiels en utilisant la référence à l’infini.

#### Solution

Le flux gravitationnel à travers une sphère vaut $-4\pi G$ fois la masse enfermée, par analogie avec le théorème de Gauss. En régime sphérique, à l’intérieur,

$$\boxed{\vec g_k(r)=-\frac{4\pi G\rho_k}{3}\vec r}$$

À l’extérieur, $\vec g_k=-GM_k\vec r/r^3$. La continuité en $R_k$ impose $I_k(R_k)=-GM_k/R_k$. On intègre $I_k'(r)=-g_{k,r}(r)$ vers l’intérieur.

$$\boxed{I_k(r)=-2\pi G\rho_k\left(R_k^2-\frac{r^2}{3}\right)}$$

### Q12

> [!INDICATION]
> Utiliser le résultat de Q10 pour remplacer l’intégrale double par une intégrale de $I_k$. Calculer le moment volumique de $r^2$ dans une sphère.

#### Solution

Le numérateur de (I.3) est $-\int_V\rho_k I_k\,\mathrm d^3r$. Dans la boule uniforme, la moyenne volumique de $r^2$ est $3R_k^2/5$. Il vient

$$-\int_V\rho_k I_k\,\mathrm d^3r=\frac{8\pi}{5}G\rho_k M_k R_k^2$$

En remplaçant $\rho_k$ par $3M_k/(4\pi R_k^3)$ puis en divisant par $M_kc^2$, on obtient

$$\boxed{\eta_k=\eta\frac{6GM_k}{5c^2R_k}}$$

### Q13

> [!INDICATION]
> Mettre les longueurs en mètres pour les deux applications numériques. Comparer ensuite les distances au Soleil à l’échelle de la séparation Terre–Lune.

#### Solution

On évalue le rapport $6GM_k/(5c^2R_k)$ avec les masses en kilogrammes et les rayons en mètres.

$$\boxed{\frac{\eta_T}{\eta}\simeq 8{,}0\times10^{-10}}$$

$$\boxed{\frac{\eta_L}{\eta}\simeq 4{,}3\times10^{-11}}$$

Comme $r_L\simeq r_T$ pour les deux distances au Soleil, le rapport des normes des deux termes de violation est voisin de $|\eta_L/\eta_T|\simeq5{,}4\times10^{-2}$. Le terme lunaire peut être omis à la précision du modèle simplifié.

### Q14

> [!INDICATION]
> Former le produit vectoriel de la position avec l’accélération. Dessiner les directions de $\vec r$ et de $\vec r_T$ pour fixer l’orientation de ce produit.

#### Solution

Le moment réduit vaut $\vec\ell=\vec r\times\dot{\vec r}$. La force centrale est de moment nul et le terme perturbateur est porté par $\vec r_T$. Avec l’angle orienté $\Phi=(\vec r_T,\vec r)$,

$$\delta a=\frac{\mu_S\eta_T}{r_T^2}$$

$$\boxed{\dot{\vec\ell}=-\delta a\,r\sin\Phi\,\vec u_z}$$

$\delta a$ a la dimension d’une accélération. Si $\eta_T=0$, $\vec\ell$ est constant. Sur le cercle de référence, $\vec\ell=\ell_0\vec u_z$ avec $\ell_0=\omega_0r_0^2$.

### Q15

> [!INDICATION]
> Écrire la projection radiale de l’accélération en coordonnées polaires. Exprimer la vitesse angulaire en fonction du moment cinétique réduit.

#### Solution

En notant $\theta$ l’angle polaire inertiel, la composante radiale de l’accélération est $\ddot r-r\dot\theta^2$. Or $\ell=r^2\dot\theta$ et le terme perturbateur se projette en $\delta a\cos\Phi$.

$$\boxed{\ddot r=\frac{\ell^2}{r^3}-\frac{\mu_0}{r^2}+\delta a\cos\Phi}$$

> [!PIEGE]
> La dérivée seconde de la distance $r$ diffère de la composante radiale de l’accélération dès que la direction de $\vec r$ tourne. Le terme centripète doit apparaître même si le rayon est constant.

### Q16

> [!INDICATION]
> Écrire l’angle polaire inertiel de chacun des deux rayons. Choisir une origine des temps compatible avec le cosinus demandé ensuite.

#### Solution

L’angle polaire de la Lune croît à $\omega_0$, celui de $\vec r_T$ à $\omega_T$. Leur différence donne $\Phi_0(t)=\Phi_0(0)+\Omega t$. En choisissant l’origine des temps avec $\Phi_0(0)=0$ comme en Q17,

$$\boxed{\Phi_0(t)=\Omega t}$$

### Q17

> [!INDICATION]
> Dans le couple perturbateur, évaluer à l’ordre zéro les facteurs qui multiplient déjà $\delta a$. Utiliser la condition de moyenne nulle après l’intégration.

> [!INDICATION]
> Dans l’équation radiale, développer séparément le terme en moment cinétique et l’attraction centrale. Utiliser l’équilibre des termes constants sur le cercle.

#### Solution

Le facteur $\delta a$ étant déjà du premier ordre, l’équation tangentielle donne $\delta\dot\ell=-\delta a r_0\sin\Omega t$. La moyenne nulle fixe la constante d’intégration.

$$\boxed{\delta\ell(t)=\frac{\delta a r_0}{\Omega}\cos\Omega t}$$

En développant Q15, les termes constants se compensent car $\mu_0=\omega_0^2r_0^3$. Le coefficient de $\delta r$ vaut $-3\ell_0^2/r_0^4+2\mu_0/r_0^3$, soit $-\omega_0^2$. Le terme de moment cinétique vaut $2\ell_0\delta\ell/r_0^3$. En le substituant, il vient

$$\boxed{\delta\ddot r+\omega_0^2\delta r=\delta a\left(1+\frac{2\omega_0}{\Omega}\right)\cos\Omega t}$$

### Q18

> [!INDICATION]
> Séparer solution homogène et réponse particulière. Associer une pulsation à chacune et identifier celle qui dépend du forçage solaire.

#### Solution

C’est un **oscillateur harmonique forcé sans amortissement**. La solution comprend une oscillation libre à $\omega_0$ fixée par les conditions initiales et une oscillation particulière à $\Omega$. La violation du principe d’équivalence ajoute cette dernière au rayon orbital. Elle est en phase ou en opposition avec la direction de référence solaire selon le signe de $\eta_T$.

> [!METHODE]
> La moyenne nulle de $\delta r$ permet d’identifier le rayon de référence, mais elle admet aussi une oscillation libre de moyenne nulle. La mesure de la composante à la fréquence synodique isole la réponse forcée responsable de (I.5).

### Q19

> [!INDICATION]
> Chercher une réponse particulière en cosinus. Factoriser la différence des carrés avant de développer dans le petit rapport $\omega_T/\omega_0$.

#### Solution

Le coefficient signé du cosinus dans la solution forcée est

$$\delta r_0=\frac{\delta a(1+2\omega_0/\Omega)}{\omega_0^2-\Omega^2}$$

Le rapport $\omega_T/\omega_0$ vaut environ $30/365\simeq0{,}082$. Comme $\omega_0^2-\Omega^2=\omega_T(2\omega_0-\omega_T)$, le coefficient forcé vaut approximativement $3\delta a/(2\omega_0\omega_T)$.

On utilise Q12 et on néglige $M^{(L)}$ devant $M^{(T)}$ dans $\mu_0=\omega_0^2r_0^3$. Il vient

$$\boxed{\delta r_0\simeq\eta\frac{9}{5}\frac{GM_G^{(S)}}{c^2}\frac{r_0^3}{r_T^2R_T}\frac{\omega_0}{\omega_T}}$$

L’amplitude géométrique est $|\delta r_0|$.

### Q20

> [!INDICATION]
> Chercher un signal qui puisse être émis et reçu depuis la Terre. Identifier le dispositif lunaire qui permet de renvoyer le signal et compter les trajets parcourus.

#### Solution

On envoie une impulsion laser vers un rétroréflecteur lunaire et on mesure son délai aller-retour $\Delta t$. La distance instrumentale vaut $c\Delta t/2$. Deux centimètres correspondent à une résolution temporelle de **$1{,}3\times10^{-10}\ \mathrm s$**. Le passage à la distance entre centres demande la correction des positions de la station et du réflecteur, ainsi que des effets sur la propagation.

### Q21

> [!INDICATION]
> Dans (I.5), distinguer le facteur ayant la dimension d’une longueur des rapports géométrique et temporel. Utiliser des unités cohérentes avant de calculer.

#### Solution

Dans (I.5), $GM_G^{(S)}/c^2\simeq 1{,}4\times10^3\ \mathrm m$, $r_0^3/(r_T^2R_T)\simeq 4{,}4\times10^{-4}$ et $\omega_0/\omega_T\simeq12$. En calculant sans arrondir les valeurs intermédiaires,

$$\boxed{\frac{\delta r_0}{\eta}\simeq14\ \mathrm m}$$

> [!METHODE]
> Pour calculer sans calculatrice, on peut regrouper $\omega_0/\omega_T$ avec le facteur $9/5$ puis ne travailler qu’avec les mantisses. Les valeurs de l’énoncé étant approchées, garder des chiffres intermédiaires évite un second arrondi dans la borne de Q22.

### Q22

> [!INDICATION]
> Convertir la précision spatiale en une résolution sur $\eta$ à l’aide de la sensibilité de Q21. Passer ensuite du coefficient universel au coefficient terrestre.

#### Solution

Q21 donne une résolution d’environ $1{,}4\times10^{-3}$ sur $\eta$. La résolution sur $\eta_T$ s’obtient avec les valeurs intermédiaires avant arrondi.

$$\sigma(\eta_T)=\frac{6GM^{(T)}}{5c^2R_T}\frac{\sigma(\delta r_0)}{|\delta r_0/\eta|}$$

$$\boxed{\sigma(\eta_T)\simeq1{,}2\times10^{-12}}$$

Dans le modèle I.3, $E_{T,L}=\eta_T-\eta_L$ et $|\eta_L|\ll|\eta_T|$. La précision du test est donc de **l’ordre de $10^{-12}$**.

## Partie II — Fonctionnement de la mission MICROSCOPE

**Rappel de cours.** Le gradient de gravité mesure l’écart de champ entre deux points proches. Son tenseur contient des produits de composantes du rayon unitaire. Comparer leur fréquence à celle du champ projeté aide à séparer une violation du principe d’équivalence d’un défaut de centrage.

### Q23

> [!INDICATION]
> Écrire la force de gravitation exercée sur un élément de volume. Pour l’action électrostatique, identifier le corps sur lequel s’exerce la réaction.

#### Solution

La force gravitationnelle d’un élément de volume est $\rho_G\vec g\,\mathrm d^3r$. L’action électrostatique sur la masse de test a pour réaction la force opposée sur le satellite.

$$\boxed{\vec F_k=\int_{V_k}\rho_G^{(k)}\vec g\,\mathrm d^3r+\vec f_{\mathrm{el},k}}$$

$$\boxed{\vec F_s=\int_{V_s}\rho_G^{(s)}\vec g\,\mathrm d^3r-\sum_{j=1}^2\vec f_{\mathrm{el},j}}$$

### Q24

> [!INDICATION]
> Exprimer le vecteur relatif à l’aide des deux positions géocentriques. Appliquer séparément le PFD aux deux corps pour calculer sa dérivée seconde.

#### Solution

Le repère du satellite est en translation. La dérivée seconde du vecteur $\overrightarrow{O_sO_k}$ est l’accélération du centre de la masse $k$ moins celle du centre du satellite.

$$\boxed{\frac{\mathrm d^2\overrightarrow{O_sO_k}}{\mathrm dt^2}=\frac{\vec F_k}{m_I^{(k)}}-\frac{\vec F_s}{m_I^{(s)}}}$$

En substituant les résultantes,

$$\frac{\mathrm d^2\overrightarrow{O_sO_k}}{\mathrm dt^2}=\frac{1}{m_I^{(k)}}\int_{V_k}\rho_G^{(k)}\vec g\,\mathrm d^3r-\frac{1}{m_I^{(s)}}\int_{V_s}\rho_G^{(s)}\vec g\,\mathrm d^3r+\vec\Gamma_{\mathrm{el},k}+\frac{1}{m_I^{(s)}}\sum_{j=1}^2\vec f_{\mathrm{el},j}$$

> [!METHODE]
> Le repère du satellite est en translation accélérée. Retirer l’accélération de son origine revient à introduire l’accélération d’inertie d’entraînement dans ce repère. Les deux écritures conduisent au même signe pour ce terme.

### Q25

> [!INDICATION]
> Dériver le produit de la coordonnée $x_i$ par $r^{-3}$. La dérivée de $r$ fait intervenir la projection sur l’axe de dérivation.

#### Solution

En dérivant $g_i=-\mu_T x_i r^{-3}$, on utilise $\partial x_i/\partial x_j=\delta_{ij}$ et $\partial r^{-3}/\partial x_j=-3x_jr^{-5}$.

$$\boxed{T_{ij}(\vec r)=-\frac{\mu_T}{r^3}\left(\delta_{ij}-3\frac{x_i x_j}{r^2}\right)}$$

### Q26

> [!INDICATION]
> Décomposer $\overrightarrow{O_sP}$ en passant par $O_k$. Reconnaître dans l’intégrale du second vecteur la définition du centre de masse.

#### Solution

Le développement affine de $\vec g$ autour de $O_s$ se moyenne sur le cylindre. On utilise

$$\int_{V_k}\rho_G^{(k)}\overrightarrow{O_sP}\,\mathrm d^3r=m_G^{(k)}\overrightarrow{O_sO_k}$$

Ici, les barycentres grave et inertiel sont confondus par la symétrie des cylindres homogènes. On obtient

$$\boxed{\int_{V_k}\rho_G^{(k)}\vec g\,\mathrm d^3r=m_G^{(k)}\left(\vec g(O_s)+[T(O_s)]\overrightarrow{O_sO_k}\right)}$$

### Q27

> [!INDICATION]
> Dans les intégrales gravitationnelles de Q24, séparer le champ au point de référence et le terme de gradient. Appliquer le calcul barycentrique au satellite aussi.

#### Solution

Le même calcul dans le satellite donne $m_G^{(s)}\vec g(O_s)$, en supposant son barycentre grave confondu avec $O_s$. Dans Q24, les accélérations de chute évaluées au même point s’écartent de $E_{k,s}\vec g(O_s)$.

$$\boxed{\frac{\mathrm d^2\overrightarrow{O_sO_k}}{\mathrm dt^2}=E_{k,s}\vec g(O_s)+(1+\eta_k)[T(O_s)]\overrightarrow{O_sO_k}+\frac{\vec f_{\mathrm{el},k}}{m_I^{(k)}}+\frac{1}{m_I^{(s)}}\sum_{j=1}^2\vec f_{\mathrm{el},j}}$$

> [!METHODE]
> La relation barycentrique peut s’écrire en séparant l’écart $O_sO_k$ et les écarts locaux $O_kP$. Seul le premier reste après intégration. À l’ordre suivant en taille du corps, la courbure du champ pourrait faire intervenir la répartition spatiale de la masse.

### Q28

> [!INDICATION]
> Écrire une équation d’asservissement pour chaque masse puis soustraire. Vérifier quels termes sont communs et transformer la différence des vecteurs de position en vecteur entre centres.

#### Solution

On annule les deux accélérations relatives et on soustrait la relation pour $k=2$ de celle pour $k=1$. Le terme de réaction est commun. En omettant les produits $\eta_k[T]\overrightarrow{O_sO_k}$, on trouve

$$\boxed{\delta\vec\Gamma=E_{2,1}\vec g(O_s)+[T(O_s)]\vec\Delta}$$

Ici $\vec\Delta=\overrightarrow{O_1O_2}$ et $\delta\vec\Gamma=\vec\Gamma_{\mathrm{el},1}-\vec\Gamma_{\mathrm{el},2}$.

### Q29

> [!INDICATION]
> Projeter le champ radial attractif sur l’axe fixe. À l’instant initial, vérifier le sens du champ par rapport à cet axe.

#### Solution

Suivant l’orientation du plan orbital dans la figure 2.2, le rayon unitaire se projette en $\cos\theta_s$ sur l’axe horizontal et en $-\sin\theta_s$ sur l’axe vertical. En mode inertiel sur un cercle, $\theta_s=\Omega_s t$. Avec $g_s=\mu_T/r_s^2>0$,

$$\boxed{\delta\Gamma_{x,\mathrm{PE}}=-E_{2,1}g_s\cos(\Omega_s t)}$$

La pulsation est $\Omega_s$ et la fréquence $f_{\mathrm{PE}}=\Omega_s/(2\pi)$. Le signe est donné par le caractère attractif de $\vec g$ et le choix $x_s(0)=r_s$.

### Q30

> [!INDICATION]
> Insérer les coordonnées du cercle dans la ligne $x$ du tenseur. Transformer le carré et le produit de fonctions trigonométriques en harmoniques simples.

#### Solution

En posant $A=\mu_T/r_s^3$ et en substituant les coordonnées circulaires dans Q25,

$$\boxed{T_{xx}=\frac{A}{2}\left[1+3\cos(2\Omega_s t)\right]}$$

$$\boxed{T_{xy}=0}$$

$$\boxed{T_{xz}=-\frac{3A}{2}\sin(2\Omega_s t)}$$

Le défaut d’alignement constant produit une composante continue et une oscillation à **$2f_{\mathrm{PE}}$**. Sur une orbite circulaire, cette oscillation est séparée du signal recherché.

> [!METHODE]
> Le champ vectoriel est radial et change de signe au bout d’un demi-tour. Le gradient, quadratique en direction orbitale, retrouve sa valeur après ce demi-tour sur un cercle. Cette symétrie permet de prévoir les harmoniques avant le calcul.

### Q31

> [!INDICATION]
> Calculer les distances au foyer aux deux apsides. En déduire le demi-grand axe et la demi-distance entre foyers avant le développement en excentricité.

#### Solution

Pour $e\ge0$ avec l’origine angulaire au périastre, les distances extrêmes au foyer valent $p/(1+e)$ et $p/(1-e)$. Le demi-grand axe est donc $a=p/(1-e^2)$ et la demi-distance focale vaut $ae$.

Le cas $e<0$ revient à changer l’origine de l’angle de $\pi$. Comme $r_s^{(0)}=p$ et $2a|e|\ll p$, le développement au premier ordre autour du foyer occupé par la Terre donne

$$\boxed{r_s(\theta_s)=r_s^{(0)}(1-e\cos\theta_s)+O(e^2 r_s^{(0)})}$$

Le petit écart des foyers ne dispense pas de conserver l’origine au foyer terrestre dans un calcul du premier ordre.

> [!PIEGE]
> Un changement d’origine du centre de l’ellipse vers le foyer a une taille d’ordre $ea$. Cette taille est petite devant $a$, mais du même ordre que la correction recherchée. Le calcul utilise donc directement le foyer terrestre.

### Q32

> [!INDICATION]
> Développer le facteur radial du tenseur. Décomposer ses produits avec les termes quadratiques de l’orbite circulaire.

> [!INDICATION]
> Une correction de l’angle vrai à l’ordre un perturbe également les harmoniques du cercle. Retrouver cette correction par la conservation de la vitesse aréolaire.

#### Solution

Posons $A_0=\mu_T/(r_s^{(0)})^3$. Le facteur $\mu_T/r_s^3$ de Q30 devient $A_0(1+3e\cos\theta_s)$ au premier ordre. En décomposant les produits trigonométriques, on obtient en fonction de l’angle vrai

$$T_{xx}=A_0\left(\frac12+\frac32\cos 2\theta_s+\frac{15}{4}e\cos\theta_s+\frac94 e\cos3\theta_s\right)+O(e^2 A_0)$$

$$T_{xz}=-A_0\left(\frac32\sin2\theta_s+\frac94 e\sin\theta_s+\frac94 e\sin3\theta_s\right)+O(e^2 A_0)$$

$$T_{xy}=0$$

Avec $\theta_s\simeq\Omega_s t$, le fondamental de $T_{xx}$ a une amplitude de **$15|e|A_0/4$**. Celle de $T_{xz}$ vaut **$9|e|A_0/4$**.

Sur une orbite képlérienne, la vitesse aréolaire est constante. En posant $M=\Omega_s t$, il vient

$$\dot\theta_s=\Omega_s(1+2e\cos\theta_s)+O(e^2\Omega_s)$$

$$\theta_s=M+2e\sin M+O(e^2)$$

Il faut aussi développer les harmoniques d’ordre deux. Les termes à $f_{\mathrm{PE}}$ deviennent

$$\boxed{(T_{xx})_{f_{\mathrm{PE}}}=\frac34 e A_0\cos M}$$

$$\boxed{(T_{xz})_{f_{\mathrm{PE}}}=\frac34 e A_0\sin M}$$

Le signe du second terme est lié à l’orientation de $z$.

Pour suivre l’origine des coefficients, la loi des aires impose que $r_s^2\dot\theta_s$ soit constant. Au premier ordre, la moyenne de la vitesse angulaire fixe cette constante à $(r_s^{(0)})^2\Omega_s$. L’écart entre l’angle vrai et l’angle moyen modifie donc déjà les termes d’ordre zéro du tenseur.

$$\cos(2\theta_s)=\cos(2M)-4e\sin M\sin(2M)+O(e^2)$$

$$\sin(2\theta_s)=\sin(2M)+4e\sin M\cos(2M)+O(e^2)$$

Le produit $\sin M\sin(2M)$ contient $\cos M/2$. Le produit $\sin M\cos(2M)$ contient $-\sin M/2$. On corrige ainsi la fondamentale de $T_{xx}$ de $-3eA_0\cos M$.

Pour $T_{xz}$, la correction vaut $+3eA_0\sin M$.

### Q33

> [!INDICATION]
> Projeter (II.5) sur $x$ et conserver seulement les termes à la fréquence de l’orbite. Comparer leur phase et leurs coefficients à la formule demandée.

#### Solution

Avec l’origine temporelle de Q29, la projection du champ à la fréquence orbitale est $-g_0\cos M$ au premier ordre en $e$, où $g_0=\mu_T/(r_s^{(0)})^2$. Les corrections orbitales d’ordre $e$ à $g_x$ se trouvent à la fréquence double dans le modèle képlérien. En combinant (II.5) et les termes képlériens de Q32, on obtient

$$\boxed{\delta\Gamma_{x,f_{\mathrm{PE}}}=g_0\left(-E_{2,1}+\frac{3e\Delta_x}{4r_s^{(0)}}\right)\cos M+\frac{3e g_0\Delta_z}{4r_s^{(0)}}\sin M}$$

Si l’on conserve la loi angulaire uniforme de l’orbite circulaire, le coefficient du terme en $\Delta_x$ vaut $15/4$. Celui du terme en $\Delta_z$ vaut $-9/4$. **La formule imprimée en Q33 est incompatible avec ces deux développements.** Son terme en $E_{2,1}$ a le signe opposé à celui imposé par le champ attractif en Q29. Elle sert de donnée en Q35.

> [!METHODE]
> Vérifier d’abord la formule demandée pour $e=0$ et $\vec\Delta=\vec0$. Le signal se réduit alors au champ projeté multiplié par le paramètre d’Eötvös. Son signe est fixé par le sens du champ en $t=0$, indépendamment du modèle de l’ellipse.

### Q34

> [!INDICATION]
> Chercher deux signatures de phase distinctes à la fréquence du gradient sur le cercle. Identifier ce qui distingue les conditions mécaniques au sol et en vol.

#### Solution

On mesure les deux quadratures de $\delta\Gamma_x$ à $2f_{\mathrm{PE}}$ dans le mode inertiel quasi circulaire. D’après Q30, l’amplitude signée du cosinus est $3A\Delta_x/2$ et celle du sinus est $-3A\Delta_z/2$. Le repérage de phase de l’orbite et la valeur de $A$ permettent d’en déduire les deux décentrements en vol. Au sol, le satellite ne parcourt pas l’orbite qui module le gradient et les masses se trouvent dans des conditions différentes de maintien sous leur poids. L’étalonnage par modulation orbitale requiert la chute libre asservie.

> [!METHODE]
> Pour séparer le cosinus et le sinus dans une acquisition, projeter le signal sur chacun d’eux sur des périodes entières avec une phase orbitale connue. Les deux projections sont indépendantes même si les termes ont la même fréquence.

### Q35

> [!INDICATION]
> Convertir l’erreur liée à $\Delta_x$ en erreur équivalente sur $E_{2,1}$. Imposer à cette erreur la précision cible du sujet.

#### Solution

Avec $\Delta_z=0$ et la formule donnée en Q33, l’incertitude équivalente sur le paramètre d’Eötvos est $(9/2)|e|\sigma(\Delta_x)/r_s^{(0)}$. On prend $r_s^{(0)}=R_T+d_s=7{,}2\times10^6\ \mathrm m$ et $\sigma(\Delta_x)=1{,}0\times10^{-7}\ \mathrm m$.

$$\boxed{|e|\lesssim\frac{2r_s^{(0)}10^{-15}}{9\sigma(\Delta_x)}}$$

$$\boxed{|e|\lesssim1{,}6\times10^{-2}}$$

Avec le coefficient képlérien du premier ordre en Q33, le seuil formel est $|e|\lesssim 9{,}6\times10^{-2}$. Ces seuils traduisent le seul effet de l’incertitude sur $\Delta_x$.

### Q36

> [!INDICATION]
> Exprimer l’angle entre le rayon orbital et l’axe de mesure. Distinguer le cas de rotations de même sens de celui de rotations de sens contraires.

#### Solution

Le signal gravitationnel est projeté sur un axe mobile. Avec les axes initialement alignés et les sens opposés de la figure 2.2, $\vec u_X=\cos(\omega_rt)\vec u_x+\sin(\omega_rt)\vec u_z$. Le produit scalaire avec le rayon unitaire de Q29 est $\cos(\theta_s+\omega_rt)$. Dans ce mode contrarotatif,

$$\boxed{f_{\mathrm{PE}}=\frac{\Omega_s+\omega_r}{2\pi}}$$

Si la rotation est prise dans le même sens que le mouvement orbital, la fréquence devient $|\Omega_s-\omega_r|/(2\pi)$ pour une vitesse de rotation de module $\omega_r$.

### Q37

> [!INDICATION]
> Repérer les produits de cosinus directeurs dans le tenseur pour le cercle. Puis examiner les fréquences créées quand l’ellipse module ces produits.

#### Solution

Dans le repère de mesure, $\vec\Delta$ est fixe. Sur orbite circulaire, le terme de gradient est quadratique en les cosinus directeurs du rayon. **Il comprend une composante continue et une raie à $2f_{\mathrm{PE}}$.** Avec la faible excentricité, les coefficients sont aussi modulés à la fréquence orbitale $f_s=\Omega_s/(2\pi)$. Au premier ordre en $e$, il apparaît alors des raies aux fréquences

$$\boxed{f\in\left\{f_s,\ |2f_{\mathrm{PE}}-f_s|,\ 2f_{\mathrm{PE}}+f_s\right\}}$$

Le terme à $f_s$ vient de la modulation de la partie constante du gradient, et les deux bandes latérales des produits de cette modulation ou de la modulation de phase par l’harmonique double.

### Q38

> [!INDICATION]
> Comparer la fréquence du signal recherché à celles des termes de décentrage. Tenir compte de la résolution finie d’un spectre expérimental.

#### Solution

La rotation déplace le signal recherché loin de la raie orbitale et des bandes latérales du défaut d’alignement. La fréquence $f_{\mathrm{PE}}$ doit être distincte de $f_s$ et de $2f_{\mathrm{PE}}$. Il faut aussi la séparer des bandes latérales $|2f_{\mathrm{PE}}\pm f_s|$. Tous les écarts doivent dépasser la résolution fréquentielle. Une rotation en sens inverse du mouvement orbital d’une pulsation **de plusieurs fois $\Omega_s$** assure la séparation au premier ordre et éloigne la mesure de la région des très basses fréquences.

> [!PIEGE]
> Dans un sens de rotation qui rend l’axe presque solidaire du rayon orbital, la fréquence apparente s’approche de zéro. La différence des pulsations signées fixe le signal mesuré.

## Partie III — Les mesures électriques dans la mission MICROSCOPE

**Rappel de cours.** On calcule d’abord comment les capacités dépendent de la position, puis on en déduit les forces et la chaîne de lecture. À tension imposée, les sources échangent de l’énergie avec le condensateur. En régime sinusoïdal, utiliser les impédances complexes et la masse virtuelle des amplificateurs idéaux en régime linéaire.

### Q39

> [!INDICATION]
> Suivre le recouvrement d’un manchon et l’écartement de ses armatures lorsque le cylindre coulisse le long de son axe.

#### Solution

Une translation selon l’axe $X$ des cylindres augmente le recouvrement axial avec un manchon et diminue le recouvrement avec l’autre. Les rayons et l’entrefer radial sont inchangés par cette translation. **La variation de capacité provient du changement d’aire en regard.**

### Q40

> [!INDICATION]
> Comparer l’entrefer au rayon de courbure et aux dimensions des électrodes. Examiner quand la normale locale peut être assimilée à l’axe de déplacement.

#### Solution

Un déplacement transversal modifie l’entrefer en sens opposés pour deux électrodes diamétralement opposées. On peut assimiler localement les armatures à des plans **si l’entrefer est petit devant le rayon de courbure et les dimensions latérales des électrodes**. Une électrode de faible ouverture angulaire permet en plus d’assimiler la projection du déplacement sur la normale locale à celle sur l’axe de mesure. Pour un grand secteur, le modèle plan reste une estimation à une aire effective près.

### Q41

> [!INDICATION]
> Déterminer si la masse s’éloigne ou se rapproche de chaque électrode lorsque $x$ augmente. Appliquer ensuite la formule du condensateur plan.

#### Solution

Dans le schéma de gauche, le déplacement $x>0$ éloigne la masse de l’électrode 1 et la rapproche de l’électrode 2. Le modèle du condensateur plan donne

$$\boxed{C_1=\frac{\varepsilon_0S}{e+x}}$$

$$\boxed{C_2=\frac{\varepsilon_0S}{e-x}}$$

### Q42

> [!INDICATION]
> Former la différence et la moyenne des capacités. Développer en $x/e$ et examiner à quel ordre la moyenne varie.

#### Solution

En posant $C_0=\varepsilon_0S/e$ à l’ordre un, on développe $C_1=C_0(1-x/e)+O(C_0x^2/e^2)$ et $C_2=C_0(1+x/e)+O(C_0x^2/e^2)$. La moyenne des capacités est donc constante à cet ordre.

$$\boxed{\Delta C\simeq-2C_0\frac{x}{e}}$$

> [!METHODE]
> La moyenne des deux capacités est une fonction paire de $x$ et leur différence est impaire. Cette symétrie explique l’absence de correction linéaire dans la moyenne, ainsi que le fait que la première correction à la différence linéaire est cubique.

### Q43

> [!INDICATION]
> Choisir un cylindre de Gauss dans l’entrefer coaxial. Intégrer le champ radial pour obtenir la tension entre les deux rayons.

#### Solution

Soit $\lambda$ la charge par unité de longueur du cylindre de test. Une surface de Gauss coaxiale donne $E_r(r)=\lambda/(2\pi\varepsilon_0r)$ entre les deux armatures. La tension de l’armature interne relativement à l’armature externe est

$$U=\int_{R_t}^{R_e}E_r(r)\,\mathrm dr$$

La charge en regard de l’électrode est $\lambda e_i$. Le rapport de la charge et de la tension donne

$$\boxed{C_i=\frac{2\pi\varepsilon_0e_i}{\ln(R_e/R_t)}}$$

> [!METHODE]
> Le cylindre de Gauss de rayon intermédiaire et de longueur $L$ porte un flux $2\pi rL E_r$. Sa charge enfermée vaut $\lambda L$. L’annulation de $L$ explique pourquoi l’intégrale du champ donne une tension indépendante du recouvrement, alors que la capacité croît avec lui.

### Q44

> [!INDICATION]
> Étudier la variation des deux longueurs de recouvrement pour un petit déplacement. Comparer l’orientation imposée par (III.2) à celle du dessin.

#### Solution

On prend $x$ croissant vers le recouvrement croissant avec l’électrode 1 pour suivre (III.2). On a $e_1=e+x$ et $e_2=e-x$. Avec $C'_0=2\pi\varepsilon_0e/\ln(R_e/R_t)$, Q43 donne

$$\boxed{\Delta C=2C'_0\frac{x}{e}}$$

La moyenne des capacités vaut $C'_0$. Sur le dessin de droite, l’électrode 1 est à gauche et l’axe est fléché vers la droite. Avec cet axe, le recouvrement $e_1$ diminue quand $x$ augmente et le signe de $\Delta C$ est inversé.

### Q45

> [!INDICATION]
> Écrire l’énergie d’un condensateur en fonction de sa capacité et de sa tension. Identifier la quantité maintenue constante lors du déplacement.

#### Solution

Avec $U_i=V_i-V_p$, l’énergie du champ vaut

$$\boxed{E_{p,i}=\tfrac12 C_i U_i^2}$$

La tension étant maintenue constante,

$$\boxed{\mathrm d E_{p,i}=\tfrac12 U_i^2\,\mathrm dC_i}$$

### Q46

> [!INDICATION]
> Associer à chaque borne du générateur le produit de son potentiel par la charge transférée. Tenir compte des charges opposées sur les deux armatures.

#### Solution

La charge signée de l’électrode est $Q_i=C_iU_i$ et celle de la masse en regard vaut $-Q_i$. Les générateurs fournissent $V_i\,\mathrm dQ_i+V_p\,\mathrm d(-Q_i)$.

$$\boxed{\delta W_{\mathrm{gén},i}=U_i^2\,\mathrm dC_i}$$

### Q47

> [!INDICATION]
> Identifier les deux destinations de l’énergie fournie par les sources. Relier la variation de capacité au déplacement élémentaire.

#### Solution

L’énergie fournie alimente l’augmentation d’énergie du champ et le travail $\vec F_i\cdot\mathrm d\vec u$. Par Q45 et Q46, ce travail vaut $U_i^2\,\mathrm dC_i/2$. Or $\mathrm dC_i=\nabla C_i\cdot\mathrm d\vec u$. Pour tout déplacement élémentaire,

$$\boxed{\vec F_i=\tfrac12 U_i^2\nabla C_i}$$

> [!PIEGE]
> À tension constante, le générateur fournit deux fois la variation d’énergie du champ. Un calcul de la force qui dérive seulement cette énergie avec le signe d’un potentiel mécanique donnerait un sens d’action erroné.

### Q48

> [!INDICATION]
> Calculer les deux dérivées de capacité suivant l’axe de mesure. Examiner la différence des carrés des tensions appliquées.

#### Solution

Ici $\partial_x C_1=C'_0/e$ et $\partial_x C_2=-C'_0/e$. La différence des carrés des tensions vaut $(V_e-V_p)^2-(-V_e-V_p)^2=-4V_eV_p$. Après division de la force par $m_I^{(k)}$,

$$\boxed{\vec\Gamma_{\mathrm{el},k}=-G_a V_e\vec u_x}$$

$$\boxed{G_a=\frac{2C'_0 V_p}{m_I^{(k)}e}}$$

### Q49

> [!INDICATION]
> Dériver les capacités exactes avant de développer les dérivées. Regrouper les termes constants et les termes proportionnels au déplacement.

#### Solution

Les deux dérivées des capacités planes s’écrivent au premier ordre

$$\partial_x C_1\simeq-\frac{C_0}{e}\left(1-\frac{2x}{e}\right)$$

$$\partial_x C_2\simeq\frac{C_0}{e}\left(1+\frac{2x}{e}\right)$$

Q47 donne, pour $V_p\ne0$,

$$\boxed{\vec\Gamma_{\mathrm{el},k}\simeq\left[-G_gV_e+\omega_p^2\left(1+\frac{V_e^2}{V_p^2}\right)x\right]\vec u_x}$$

$$\boxed{G_g=-\frac{2C_0 V_p}{m_I^{(k)}e}}$$

$$\boxed{\omega_p^2=\frac{2C_0V_p^2}{m_I^{(k)}e^2}}$$

Le signe de $G_g$ provient des conventions conjointes de Q41 et (III.4). Le terme en $x$ est une raideur électrostatique déstabilisante. Il amplifie un écart au milieu et convertit les fluctuations de position en accélération parasite.

> [!METHODE]
> Près du milieu, la plaque la plus proche attire davantage qu’à la position symétrique. Même avec $V_e=0$, une polarisation non nulle peut donc produire un terme linéaire qui éloigne la masse de l’équilibre. La raideur mécanique équivalente, définie par une force $-kx$, a alors un signe négatif.

### Q50

> [!INDICATION]
> Estimer l’aire en regard d’une électrode en répartissant la surface latérale du cylindre entre les secteurs de contrôle. Vérifier l’unité du gain par unité de tension.

#### Solution

Dans le modèle plan de Q49, on estime l’aire d’une électrode par un quart de la surface latérale du cylindre intérieur, pour deux paires transverses réparties en quatre secteurs égaux. On prend $S\simeq\pi R_2^{(1)}h^{(1)}/2$. Avec $C_0=\varepsilon_0 S/e$,

$$\frac{G_g}{V_p}\simeq-\frac{\pi\varepsilon_0 R_2^{(1)}h^{(1)}}{m_c^{(1)}e^2}$$

$$\boxed{\frac{G_g}{V_p}\simeq-1{,}4\times10^{-8}\ \mathrm{m\,s^{-2}\,V^{-2}}}$$

L’ouverture des secteurs n’étant pas cotée, cette valeur est une estimation du modèle à quatre quarts.

### Q51

> [!INDICATION]
> Suivre sur le dessin les sens des tensions et des courants pour les deux demi-primaires. Utiliser le flux commun pour les tensions et la compensation des ampères-tours pour les courants.

> [!INDICATION]
> Prendre le point milieu des primaires comme référence et distinguer une tension fléchée du potentiel d’une borne. Le sens de parcours des enroulements fixe les signes dans le bilan magnétique.

#### Solution

Dans les sens fléchés de la figure 3.3, les deux tensions des demi-primaires par spire sont égales à celle du secondaire. Le point milieu est à la masse. Les potentiels signés des deux électrodes côté transformateur sont donc $V_1$ et $-V_2$.

$$\frac{V_1}{n_p}=\frac{V_s}{n_s}$$

$$\frac{V_2}{n_p}=\frac{V_s}{n_s}$$

Les ampères-tours se compensent dans le transformateur idéal. Avec les orientations de la figure, les courants primaires contribuent en sens opposés.

$$\boxed{n_p(i_1-i_2)+n_s I_s=0}$$

> [!PIEGE]
> Dans le schéma, $V_2$ est une différence orientée dont la borne supérieure est au point milieu. La tension signée de l’électrode 2 par rapport à ce point est donc $-V_2$. Ce détail permet la soustraction des contributions capacitives.

### Q52

> [!INDICATION]
> Regarder le produit qui définit $V_x$. Se demander ce que produit une oscillation mécanique du rapport de capacités lorsqu’elle multiplie une porteuse sinusoïdale.

#### Solution

Une variation temporelle de $\Delta C/C_0$, due au mouvement de la masse ou à des vibrations du dispositif, module la porteuse $V_d$. On note $f_d=\omega_d/(2\pi)$ la fréquence de cette porteuse. Par exemple, une oscillation mécanique à $f_m$ crée des composantes à $f_d+f_m$ et $|f_d-f_m|$. Les bruits du circuit, les parasites électriques et une porteuse imparfaite peuvent ajouter d’autres composantes au spectre mesuré.

### Q53

> [!INDICATION]
> Exprimer les charges côté masse à l’aide des potentiels des deux électrodes. Former la différence et utiliser la relation entre les courants des enroulements.

#### Solution

Pour $n_p=n_s$, les potentiels des électrodes côté transformateur sont $V_s$ et $-V_s$. On isole la réponse à la voie de mesure $V_d$.

La différence des charges des armatures côté masse provenant de cette voie est $\Delta C V_d-2C_0 V_s$. Sa dérivée donne la différence des courants entrants dans le primaire. Au premier ordre $C_0$ est constant et, à la pulsation $\omega$,

$$i_1-i_2=j\omega C_0(V_x-2V_s)$$

Avec $I_s=-(i_1-i_2)$,

$$\boxed{V_x=2V_s-\frac{I_s}{j\omega C_0}}$$

### Q54

> [!INDICATION]
> Identifier la masse virtuelle et le courant dans le condensateur de rétroaction. Écrire une loi des nœuds dans le sens indiqué pour $I_s$.

#### Solution

L’entrée inverseuse de l’amplificateur est à la masse virtuelle et n’absorbe pas de courant. Ainsi $V_s=0$ et la loi des nœuds donne $I_s=j\omega C_f V_f$ pour le sens de la figure. En reportant dans Q53,

$$\boxed{V_f=-\frac{C_0}{C_f}V_x}$$

> [!METHODE]
> La masse virtuelle impose le potentiel de l’entrée inverseuse. L’entrée de l’amplificateur idéal n’absorbe pas de courant et le courant incident se ferme par la contre-réaction. Cette dernière fixe le signe et le rapport des capacités dans le gain.

### Q55

> [!INDICATION]
> Poser $p=j\omega$. Appliquer la loi des nœuds au point entre les deux résistances $R$ puis à l’entrée inverseuse.

> [!INDICATION]
> Après avoir éliminé le potentiel intermédiaire, diviser par le terme linéaire en $p$. Repérer la pulsation qui annule la partie imaginaire du dénominateur.

#### Solution

Posons $p=j\omega$ et notons $u$ la tension du nœud entre les deux résistances $R$ du premier montage. La loi des nœuds en $u$ puis à l’entrée inverseuse, au potentiel nul, donne successivement

$$(2+\eta RCp)u=V_a$$

$$pC V_a+\frac{u}{R}+\frac{V_f}{\eta R/2+1/(pC)}=0$$

En éliminant $u$,

$$\frac{V_a}{V_f}=-\frac{2RCp}{1+2RCp+\eta(RCp)^2}$$

$$\boxed{\omega_0=\frac{1}{RC\sqrt\eta}}$$

$$\boxed{\frac{V_a}{V_f}=-\frac{1}{1-j\dfrac{\sqrt\eta}{2}\left(\dfrac{\omega_0}{\omega}-\dfrac{\omega}{\omega_0}\right)}}$$

C’est un **passe-bande** de facteur de qualité $Q=\sqrt\eta/2$. Les pulsations de coupure à mi-puissance vérifient $|\omega/\omega_0-\omega_0/\omega|=1/Q$. Leur différence vaut $\omega_0/Q$, soit $2/(\eta RC)$. On impose $RC\sqrt\eta=1/\omega_d$ et on choisit $\eta$ pour transmettre les bandes latérales utiles de la modulation de position tout en rejetant le continu et les parasites éloignés.

### Q56

> [!INDICATION]
> Identifier les deux impédances du dernier amplificateur. Étudier les termes du produit avec la référence et placer la coupure en fonction des bandes à conserver.

#### Solution

En notant $V_m^*$ la sortie du multiplicateur, le second amplificateur est un montage inverseur, dont l’impédance de contre-réaction est le parallèle de $R_2$ et de $1/(pC')$.

$$\boxed{\frac{V_e}{V_m^*}=-\frac{R_2}{R_1}\frac{1}{1+j\omega R_2 C'}}$$

Au voisinage de $\omega_d$, $V_a(t)\simeq\Delta C(t)V_d(t)/C_f$. Le produit par $V_d(t)$ ramène l’information de position en bande de base et crée une composante autour de $2\omega_d$. Si $\omega_{m,\max}$ désigne la pulsation mécanique maximale à transmettre, on choisit

$$\omega_{m,\max}\ll\frac{1}{R_2 C'}$$

$$\frac{1}{R_2 C'}\ll2\omega_d$$

Le rapport $R_2/R_1$ règle le gain. Avec un multiplicateur de coefficient $K_\times$ et $V_d(t)=V_d^{(0)}\cos\omega_d t$, la valeur moyenne du cosinus carré donne

$$\boxed{V_e(t)\simeq-\frac{R_2}{R_1}\frac{K_\times(V_d^{(0)})^2}{2C_f}\Delta C(t)}$$

La contribution $V_p\Delta C(t)$ à la différence des charges occupe la bande mécanique car $V_p$ est constant. La contribution $V_d(t)\Delta C(t)$ occupe les bandes latérales autour de la porteuse. Le passe-bande et la détection synchrone donnent ainsi $\Delta C$ par mesure de $V_e$ indépendamment de la connaissance de $V_p$.

> [!METHODE]
> Multiplier la porteuse modulée par une référence à la même pulsation revient à projeter sur la quadrature en phase. Une référence déphasée affaiblit la réponse selon le cosinus du déphasage. Le centrage du passe-bande et la référence commune stabilisent cette conversion.

## Partie IV — Les premiers résultats de la mission MICROSCOPE

**Rappel de cours.** La densité spectrale de puissance s’intègre en une variance. Sa racine s’exprime en amplitude par racine de hertz. Une dérivation multiplie l’amplitude d’une composante par sa pulsation, et une moyenne réduit le bruit statistique selon le nombre de réalisations indépendantes.

### Q57

> [!INDICATION]
> Évaluer la relation (IV.2) pour $\tau=0$. Déduire les unités de la variance d’une position et de celle d’une accélération.

#### Solution

Comme $R_x(0)=\int_{-\infty}^{+\infty}S_x(f)\,\mathrm df$ est une variance de position, $S_x$ s’exprime en $\mathrm{m^2\,Hz^{-1}}$. Pour l’accélération, l’unité de la densité de puissance est $\mathrm{m^2\,s^{-4}\,Hz^{-1}}$. Les unités des densités d’amplitude sont

$$\boxed{[\sqrt{S_{\mathrm{mes}}}]=\mathrm{m\,Hz^{-1/2}}}$$

$$\boxed{[\sqrt{S_{\mathrm{pos}}}]=\mathrm{m\,s^{-2}\,Hz^{-1/2}}}$$

> [!PIEGE]
> Une courbe en $\mathrm{m\,s^{-2}\,Hz^{-1/2}}$ représente la racine de la densité spectrale. L’intégration donnant une variance porte sur la densité de puissance, avec l’unité par hertz.

### Q58

> [!INDICATION]
> Passer en notation complexe pour la dérivée seconde. Distinguer le gain d’amplitude du facteur appliqué à la densité de puissance.

#### Solution

La dérivée seconde multiplie une composante complexe par $-(2\pi f)^2$. La densité spectrale de puissance est multipliée par le carré du module de ce gain, puis on en prend la racine.

$$\boxed{\sqrt{S_{\mathrm{pos}}(f)}=(2\pi f)^2\sqrt{S_{\mathrm{mes}}(f)}}$$

### Q59

> [!INDICATION]
> Écrire la loi de Hooke en accélération par unité de déplacement. Appliquer la règle des densités spectrales à ce gain.

#### Solution

La fluctuation $x$ donne une accélération $-\kappa_f x/m_c$ par la loi de Hooke. Le gain d’amplitude est $\kappa_f/m_c$.

$$\boxed{\sqrt{S_{\mathrm{fil}}(f)}=\frac{\kappa_f}{m_c}\sqrt{S_{\mathrm{mes}}(f)}}$$

> [!METHODE]
> Le même fil intervient dans deux mécanismes. Le déplacement mesuré converti par la raideur donne le terme de cette question. Les fluctuations de la force interne dissipative donnent le terme thermique traité ensuite.

### Q60

> [!INDICATION]
> Faire le bilan des trois forces sur le cylindre. En notation complexe, isoler le déplacement et calculer le module carré du transfert.

#### Solution

En posant $\omega_f^2=\kappa_f/m_c$, le bilan des forces donne

$$m_c\ddot x+m_c\beta\dot x+\kappa_f x=F$$

À la pulsation $\omega=2\pi f$, le rapport du déplacement à la force vaut $1/[m_c(\omega_f^2-\omega^2+j\beta\omega)]$. Comme $S_F=G_0$,

$$\boxed{S_x(f)=\frac{G_0}{m_c^2\left[(\omega_f^2-(2\pi f)^2)^2+\beta^2(2\pi f)^2\right]}}$$

### Q61

> [!INDICATION]
> Évaluer la variance à l’aide de l’équipartition et l’exprimer aussi par l’intégrale de la densité spectrale. Utiliser l’intégrale fournie après un changement de variable.

> [!INDICATION]
> La densité de l’énoncé est bilatérale et donnée par hertz. Convertir explicitement $\mathrm df$ en une différentielle de pulsation avant d’appliquer le formulaire.

#### Solution

La position étant centrée, $R_x(0)=\langle x^2\rangle$. L’équipartition impose

$$\boxed{R_x(0)=\frac{k_BT}{\kappa_f}}$$

En utilisant (IV.2), on intègre Q60 sur toutes les fréquences. Le changement de variable $\omega=2\pi f$ introduit le facteur $1/(2\pi)$. L’intégrale du formulaire donne

$$R_x(0)=\frac{G_0}{2m_c^2\beta\omega_f^2}$$

En identifiant les deux expressions,

$$\boxed{G_0=2\beta k_BT m_c}$$

### Q62

> [!INDICATION]
> Prendre le rapport de la force excitatrice à la vitesse complexe. Identifier le terme de force en phase avec la vitesse.

#### Solution

Pour $\omega=2\pi f\ne0$, Q60 et la convention $F=Zj\omega x$ donnent

$$Z=m_c\beta+j\left(m_c\omega-\frac{\kappa_f}{\omega}\right)$$

Seul le frottement visqueux contribue à la partie réelle, $\Re Z=m_c\beta$. Q61 donne

$$\boxed{S_F(f)=2k_BT\Re Z(f)}$$

### Q63

> [!INDICATION]
> Remplacer le terme dissipatif par la raideur complexe. Prendre la partie réelle de l’impédance et ramener la force fluctuante à une accélération.

#### Solution

Pour $f>0$, la raideur complexe remplace le frottement visqueux.

$$\boxed{Z=\frac{\kappa_f\psi}{\omega}+j\left(m_c\omega-\frac{\kappa_f}{\omega}\right)}$$

La relation (IV.3) donne la densité de la force fluctuante. Son accélération équivalente est $F/m_c$.

$$\boxed{\sqrt{S_{\mathrm{relax}}(f)}=\frac1{m_c}\sqrt{\frac{k_BT\kappa_f\psi}{\pi f}}}$$

La densité bilatérale correspondante est paire en fréquence, avec $|f|$ pour la branche négative.

> [!METHODE]
> Les termes inertiel et élastique réel stockent ou restituent de l’énergie. Dans le rapport force sur vitesse, ils sont en quadrature. La partie de raideur hors phase avec le déplacement produit la partie réelle de l’impédance qui intervient dans le bruit.

### Q64

> [!INDICATION]
> Évaluer le bruit dû au rappel élastique pour les masses données. Comparer sa valeur au fond spectral au voisinage de la fréquence recherchée.

#### Solution

On utilise $\kappa_f\sim10^{-5}\ \mathrm{N\,m^{-1}}$ et $\sqrt{S_{\mathrm{mes}}}\sim10^{-11}\ \mathrm{m\,Hz^{-1/2}}$ dans Q59. Pour le cylindre de $0{,}40\ \mathrm{kg}$, l’amplitude spectrale vaut **$2{,}5\times10^{-16}\ \mathrm{m\,s^{-2}\,Hz^{-1/2}}$**. Elle vaut **$1{,}0\times10^{-16}\ \mathrm{m\,s^{-2}\,Hz^{-1/2}}$** pour celui de $1\ \mathrm{kg}$.

Au voisinage de $f_{\mathrm{PE}}$, le fond de la figure 4.1 est de l’ordre de quelques $10^{-11}\ \mathrm{m\,s^{-2}\,Hz^{-1/2}}$. Même additionnées, les deux amplitudes de bruit par rappel élastique sont environ cinq ordres de grandeur plus faibles.

### Q65

> [!INDICATION]
> À l’aide des ajustements, mesurer des pentes en coordonnées logarithmiques. Les comparer aux exposants prédits pour les bruits de Q58, Q59 et Q63.

#### Solution

Dans les bandes couvertes par les ajustements de la figure 4.1, le bruit décroissant sous $4\times10^{-2}\ \mathrm{Hz}$ suit $f^{-1/2}$, ce qui correspond à **la relaxation du fil d’or** (Q63). Le bruit croissant au-dessus suit $f^2$, ce qui correspond au **bruit de mesure de position converti en accélération** (Q58). La conversion par la raideur seule donnerait un bruit blanc, très inférieur à ces deux contributions.

> [!PIEGE]
> En axes logarithmiques, une pente se lit comme un rapport de deux variations de logarithmes. Il faut suivre les segments ajustés du fond. Une raie étroite mesure une composante cohérente, tandis que le fond répartit la puissance sur une bande.

### Q66

> [!INDICATION]
> Calculer la fréquence orbitale à partir de l’altitude. Comparer à la fréquence indiquée par la flèche et reprendre les harmoniques de Q37.

#### Solution

Pour l’orbite de rayon $r_s=R_T+d_s$, le modèle circulaire donne

$$f_s=\frac{1}{2\pi}\sqrt{\frac{GM^{(T)}}{r_s^3}}$$

$$f_s\simeq1{,}6\times10^{-4}\ \mathrm{Hz}$$

La flèche de la figure 4.1 place $f_{\mathrm{PE}}$ autour de $3\times10^{-3}\ \mathrm{Hz}$. Le spectre a donc été mesuré **en mode rotation**. La raie près de $2f_{\mathrm{PE}}$ est attribuée à la projection du gradient de gravitation sur le défaut d’alignement des masses, conformément à Q37.

### Q67

> [!INDICATION]
> Écrire la variance d’une moyenne de $N$ erreurs. Repérer le rôle des termes de covariance entre orbites.

#### Solution

Pour des fluctuations centrées, indépendantes d’une orbite à l’autre et de même variance $\sigma^2$, la moyenne sur $N$ orbites a pour variance $\sigma^2/N$. Son écart-type décroît donc comme **$1/\sqrt N$**. C’est le comportement d’un bruit statistique de corrélation suffisamment courte.

### Q68

> [!INDICATION]
> Comparer la décroissance observée à l’ajustement et au niveau pointillé de la figure. Examiner ce que devient un biais cohérent quand on moyenne davantage.

#### Solution

Sur la figure 4.2, l’amplitude moyenne diminue comme l’ajustement en $1/\sqrt N$ et s’approche du niveau systématique indiqué en pointillé. Un biais cohérent garderait la même contribution en moyennant. **La décroissance observée indique une contribution statistique dominante** sur la série considérée. Un biais résiduel du niveau systématique ou inférieur reste compatible avec la mesure.

> [!METHODE]
> Une dérive de moyenne ou un biais constant empêche de prolonger indéfiniment une loi statistique. L’approche du niveau pointillé donne l’échelle à laquelle le gain procuré par davantage d’orbites devient limité par les effets systématiques.

### Q69

> [!INDICATION]
> Revenir à la différence des rapports masse grave sur masse inertielle. Identifier la propriété que les deux cylindres de référence ont en commun.

#### Solution

Les deux cylindres de référence sont de même composition. Le modèle leur attribue le même rapport $m_G/m_I$, d’où

$$\boxed{E(\mathrm{Pt},\mathrm{Pt})=0}$$

### Q70

> [!INDICATION]
> Comparer l’écart à zéro à l’échelle des incertitudes. Indiquer la précision qui ressort du couple de compositions différentes.

#### Solution

Pour Pt/Pt, le résultat $+4\times10^{-15}$ s’écarte de zéro d’une incertitude statistique. Pour Pt/Ti, la valeur centrale $-1\times10^{-15}$ est bien inférieure en module à chacune des deux incertitudes. Les deux mesures sont compatibles avec zéro. En quadrature, si les deux incertitudes Pt/Ti sont indépendantes,

$$\boxed{\sigma_{\mathrm{Pt,Ti}}\simeq1{,}3\times10^{-14}}$$

Même avec une addition conservative, l’incertitude est $1{,}8\times10^{-14}$. **Les premiers résultats sont compatibles avec le principe d’équivalence, testé à l’ordre de $10^{-14}$.** L’objectif de $10^{-15}$ reste en deçà des incertitudes de ce premier jeu de mesures.

> [!METHODE]
> Le couple Pt/Pt sert de voie de référence à composition identique. Le couple Pt/Ti teste une différence de comportement selon la composition. Une valeur centrale compatible avec zéro se rapporte toujours à la résolution de la mesure.

## Bilan

- Dans un test différentiel de la chute libre, écrire séparément le champ commun, le gradient dû à la séparation des masses et le terme de violation. En Q5 et Q28, c’est la soustraction des équations qui fait apparaître la différence des rapports masse grave sur masse inertielle.
- Pour une petite perturbation orbitale, choisir une solution de référence et conserver tous les termes à l’ordre demandé. Q17–Q19 illustrent la réponse d’un oscillateur hors de sa résonance. Q30–Q37 montrent comment le gradient quadratique et les perturbations de l’orbite déplacent l’information entre raies.
- Pour une force électrostatique, identifier la variable imposée et tenir compte du travail des sources. Dans la lecture capacitive, la modulation, le passe-bande et la détection synchrone isolent le déplacement porté par le signal à $100\ \mathrm{kHz}$.
- Dans un bilan de bruit, distinguer la variance intégrée, la densité spectrale de puissance et sa racine. Relier les pentes du fond à des lois physiques, puis distinguer la réduction du bruit par moyennage et le niveau résiduel des erreurs systématiques.
- Les premiers résultats Pt/Ti contraignent le paramètre d’Eötvös à l’ordre de $10^{-14}$. Le couple Pt/Pt vérifie la cohérence de la mesure à composition identique.
