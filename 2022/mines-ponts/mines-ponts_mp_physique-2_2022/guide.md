# Mines-Ponts MP — Physique 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II, filière MP, session 2022 du concours commun Mines-Ponts (durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 8 pages + formulaire). Le problème, « À propos des araignées », comporte **trois parties indépendantes et 20 questions**, sur un thème faussement ludique mais très classique dans les notions exigées :

- **Partie I — Des araignées volantes** (Q1 à Q8) : électrostatique de l'atmosphère et des systèmes de charges. Notions mobilisées : ordre de grandeur et analyse dimensionnelle, théorème de Gauss à la surface d'un conducteur, potentiel et énergie d'interaction d'une distribution discrète de charges, équilibre et stabilité d'un système à un degré de liberté (lagrangien, petites oscillations), équation de Laplace en coordonnées polaires et effet de pointe ;
- **Partie II — Propriétés mécaniques des fils d'araignée** (Q9 à Q14) : statique et dynamique du fil élastique. Notions mobilisées : loi de Hooke et module de Young (dimension, ressort équivalent), équilibre d'un fil en V et loi de puissance, énergie élastique et conservation de l'énergie, pendule simple et tension maximale, association de ressorts en parallèle ;
- **Partie III — Produire de la musique avec des fils d'araignée** (Q15 à Q20) : ondes transverses sur une corde. Notions mobilisées : théorème de la résultante cinétique sur un élément de fil, équation de d'Alembert et célérité, ondes progressives et stationnaires, conditions aux limites, relation de dispersion d'une corde raide et inharmonicité.

**Difficulté et gestion du temps** : 3 h pour 20 questions, soit environ 9 minutes par question. Les questions de cours pures (Q2, Q9, Q15, Q16, Q17) et les applications numériques directes (Q1, Q5, Q6, Q12, Q13, Q19) rapportent vite des points : les faire en priorité. Les questions plus lourdes sont Q3 (sommation discrète), Q4 (lagrangien), Q7–Q8 (Laplace en polaires), Q10 (loi de puissance), Q20 (dispersion). **Questions à ne pas manquer** : Q2 (Gauss au sol), Q9 (dimension de E), Q13 (T = 3mg), Q16 (c = √(T/µ)), Q18 (ondes stationnaires), Q19 (T ≈ 30 N > 10 N).

**Limite de la source** : l'énoncé a été extrait en texte sans OCR des figures ; la figure 5 (mesures $h(m)$) et la figure 9 du formulaire (graphe de $\ln x$ sur [0,36 ; 0,42]) sont des images sans données textuelles. La Q11 est donc traitée par la méthode (pente 1/3 en log-log) avec la formule donnant $E$ ; la limite est signalée dans la revue.

## Partie I — Des araignées volantes

Cette partie enchaîne un modèle d'électrostatique atmosphérique (Q1–Q2), l'étude d'un éventail de fils chargés (Q3–Q6) et l'effet de pointe (Q7–Q8). **Rappel de cours** : théorème de Gauss sur une pillbox à la surface d'un conducteur ($E = \sigma/\varepsilon_0$) ; potentiel créé par une charge ponctuelle $V = q/(4\pi\varepsilon_0 r)$ et énergie d'interaction $U = \frac{1}{2}\sum q_iV_i$ ; lagrangien $\mathcal{L} = E_c - E_p$ et équation d'Euler-Lagrange ; Laplace $\Delta V = 0$ en coordonnées polaires : $\frac{1}{r}\partial_r(r\partial_rV) + \frac{1}{r^2}\partial^2_{\theta\theta}V = 0$.

### Q1
> [!INDICATION]
> Modéliser l'araignée par une boule de diamètre de l'ordre de quelques mm et de masse volumique proche de celle de l'eau (donnée dans le formulaire).

> [!INDICATION]
> Prendre un diamètre moyen (par exemple 4 mm), calculer le volume $\frac{4}{3}\pi r^3$ puis $m = \rho V$ et $mg$ avec $g = 10$ m/s². Conclure par un ordre de grandeur.

#### Solution
Schématisation sphérique : diamètre $d \approx 4$ mm (taille annoncée 2–7 mm), rayon $r \approx 2$ mm, masse volumique $\rho \approx \rho_e = 1{,}0\times10^3$ kg/m³ :

$$m \approx \rho\,\frac{4}{3}\pi r^3$$

$$m \approx 1{,}0\times10^3 \times \frac{4}{3}\pi \times (2\times10^{-3})^3 \approx 3\times10^{-5}\ \text{kg}$$

$$\boxed{mg \approx 3\times10^{-4}\ \text{N},\ \text{soit } mg \sim 10^{-4}\ \text{N}}$$

Sur toute la gamme 2–7 mm, $mg$ varie de $\approx 4\times10^{-5}$ N à $\approx 2\times10^{-3}$ N.

> [!METHODE]
> Ordre de grandeur de masse : toujours modéliser l'animal par une boule de rayon sa demi-taille et $\rho \approx 10^3$ kg/m³, puis ne garder que la puissance de 10 de $mg$.

### Q2
> [!INDICATION]
> Relier le champ juste au-dessus du sol à la densité surfacique de charge du sol par le théorème de Gauss (pillbox à cheval sur la surface du conducteur).

> [!INDICATION]
> Dans le modèle condensateur plan à champ uniforme, la tension entre le sol et l'ionosphère vaut $U = E_0 z_0$ ; comparer à la valeur mesurée de 360 kV.

#### Solution
À la surface d'un conducteur, le théorème de Gauss donne $E = \sigma/\varepsilon_0$, d'où :

$$\sigma = \varepsilon_0 E_0$$

$$\sigma \approx 8{,}9\times10^{-12} \times 120 \approx 1{,}1\times10^{-9}\ \text{C}\cdot\text{m}^{-2}$$

Le champ étant dirigé vers le sol, le sol est chargé négativement :

$$\boxed{\sigma \approx -1\ \text{nC}\cdot\text{m}^{-2}}$$

Tension prédite par le modèle plan : $U_{\text{modèle}} = E_0z_0 = 120 \times 60\times10^3 = 7{,}2$ MV, contre 360 kV mesurés (facteur 20). **Conclusion** : le modèle à champ uniforme est quantitativement faux ; en réalité le champ décroît fortement avec l'altitude (le champ moyen n'est que $360\ \text{kV}/60\ \text{km} = 6$ V/m, contre 120 V/m au sol).

> [!PIEGE]
> Ne pas confondre le champ au sol ($E_0 = 120$ V/m) et le champ moyen sur l'épaisseur de l'atmosphère ; c'est précisément ce que la mesure de 360 kV révèle.

### Q3
> [!INDICATION]
> Les $2n$ charges sont sur un cercle de rayon $L\sin\alpha$ ; écrire la distance entre deux charges quelconques (corde du cercle) en fonction de leur écart d'indice.

> [!INDICATION]
> Pour sommer le potentiel en une charge, regrouper les points symétriques par rapport au diamètre passant par cette charge (ils sont à même distance), et isoler le point diamétralement opposé.

> [!INDICATION]
> L'énergie du système total s'obtient par $U = \frac{1}{2}\sum_i q_iV_i$ (chaque paire comptée deux fois sinon). L'équilibre sans champ extérieur minimise $U(\alpha)$.

#### Solution
Les charges $A_k$ sont aux angles $\theta_k = \pi k/n$ sur le cercle de rayon $R = L\sin\alpha$. Distance entre deux charges :

$$d_{kl} = 2L\sin\alpha\,\sin\frac{\pi|k-l|}{2n}$$

Potentiel en $A_1$ (regroupement des couples symétriques et du point opposé $A_{1+n}$ à distance $2R$) :

$$V = \frac{q}{4\pi\varepsilon_0}\sum_{j=1}^{2n-1}\frac{1}{2L\sin\alpha\,\sin\frac{\pi j}{2n}} = \frac{q}{8\pi\varepsilon_0 L\sin\alpha}\left[1 + 2\sum_{k=1}^{n-1}\frac{1}{\sin\frac{\pi k}{2n}}\right]$$

Par identification :

$$\boxed{p = 8}$$

$$\boxed{G(n) = 1 + 2\sum_{k=1}^{n-1}\frac{1}{\sin\frac{\pi k}{2n}}}$$

Vérification : $G(3) = 5 + 4/\sqrt{3} \approx 7{,}31 \approx 38/(3\sqrt{3})$, valeur donnée par l'énoncé. Énergie du système :

$$U = \frac{1}{2}(2n)qV$$

$$\boxed{U(\alpha) = \frac{nq^2G(n)}{8\pi\varepsilon_0 L\sin\alpha}}$$

Sans champ extérieur, l'équilibre minimise $U \propto 1/\sin\alpha$ : $\alpha_{\text{eq}} = \pi/2$, **éventail plat et horizontal**.

> [!METHODE]
> Sommation discrète de potentiels : exploiter systématiquement les symétries de la distribution (ici le cercle régulier) avant de sommer.

> [!PIEGE]
> Le facteur $\frac{1}{2}$ dans $U = \frac{1}{2}\sum q_iV_i$ évite de compter chaque paire deux fois.

### Q4
> [!INDICATION]
> Une seule coordonnée $\alpha(t)$ décrit le mouvement : écrire l'énergie cinétique des $2n$ masses ponctuelles (au milieu de chaque fil, à la distance $\frac{L}{2}\sin\alpha$ de l'axe) puis appliquer l'équation d'Euler-Lagrange avec $U(\alpha)$ de Q3.

> [!INDICATION]
> L'équilibre annule $\ddot\alpha$ ; linéariser autour de $\alpha = \pi/2$ (poser $\alpha = \pi/2 + \varepsilon$) pour obtenir un oscillateur harmonique et sa période.

#### Solution
Énergie cinétique : $E_c = 2n \times \frac{1}{2}m\left(\frac{L}{2}\sin\alpha\,\dot\alpha\right)^2 = \frac{nmL^2}{4}\sin^2\alpha\,\dot\alpha^2$. L'équation d'Euler-Lagrange avec $U(\alpha) = nq^2G(n)/(8\pi\varepsilon_0L\sin\alpha)$ donne :

$$\boxed{\ddot\alpha + \cot\alpha\,\dot\alpha^{\,2} = \frac{q^2G(n)\cos\alpha}{4\pi\varepsilon_0mL^3\sin^4\alpha}}$$

Équilibre : $\cos\alpha = 0 \Rightarrow \alpha_{\text{eq}} = \pi/2$. Linéarisation ($\alpha = \pi/2+\varepsilon$, $\sin\alpha\approx1$, $\cos\alpha\approx-\varepsilon$, terme $\varepsilon\dot\alpha^2$ négligeable) :

$$\ddot\varepsilon = -\frac{q^2G(n)}{4\pi\varepsilon_0mL^3}\varepsilon$$

avec $\omega^2 = \dfrac{q^2G(n)}{4\pi\varepsilon_0mL^3}$. L'équilibre est **stable** ; période :

$$\boxed{T = 2\pi\sqrt{\frac{4\pi\varepsilon_0mL^3}{q^2G(n)}}}$$

> [!METHODE]
> Système à un degré de liberté : $E_c$ en fonction de $\alpha,\dot\alpha$, $E_p$ en fonction de $\alpha$, puis Euler-Lagrange ; la stabilité se lit sur le signe de la dérivée seconde de $E_p$ à l'équilibre (ici $U''(\pi/2) > 0$).

### Q5
> [!INDICATION]
> Ajouter à $U(\alpha)$ l'énergie des $2n$ charges dans le champ extérieur uniforme $\vec E = -E_0\vec e_z$ : chaque charge à la cote $L\cos\alpha$ a pour énergie $qE_0L\cos\alpha$. Écrire la condition $dU_{\text{tot}}/d\alpha = 0$.

> [!INDICATION]
> Pour la lévitation, la force sur les charges est ascendante, donc $q < 0$ ; discuter le sens de variation de $\alpha$ en fonction de $|q|$, $n$, $L$, $E_0$ à partir de la condition d'équilibre.

> [!INDICATION]
> Application numérique : isoler $|q|$ dans la condition d'équilibre avec $\alpha = 30°$, $n = 3$, $G(3) \approx 38/(3\sqrt{3})$, $L = 1$ m, $E_0 = 120$ V/m.

#### Solution
$$U_{\text{tot}}(\alpha) = \frac{nq^2G(n)}{8\pi\varepsilon_0L\sin\alpha} + 2nqE_0L\cos\alpha$$

Condition d'équilibre $dU_{\text{tot}}/d\alpha = 0$ :

$$\frac{q^2G(n)\cos\alpha}{8\pi\varepsilon_0L\sin^2\alpha} = -2qE_0L\sin\alpha$$

soit, pour $q = -|q|$ :

$$\boxed{\tan\alpha\,\sin^2\alpha = \frac{|q|G(n)}{16\pi\varepsilon_0E_0L^2}}$$

Variations : $|q|\uparrow$ ou $n\uparrow$ $\Rightarrow$ $\alpha\uparrow$ (ouverture) ; $L\uparrow$ ou $E_0\uparrow$ $\Rightarrow$ $\alpha\downarrow$ (le champ plaque l'éventail vers la verticale). Numériquement :

$$|q| = \frac{16\pi\varepsilon_0E_0L^2\sin^3\alpha}{G(n)\cos\alpha} \approx \frac{16\pi\times8{,}9\times10^{-12}\times120\times(0{,}5)^3}{7{,}3\times0{,}866} \approx 1{,}1\times10^{-9}\ \text{C}$$

$$\boxed{q \approx -1\ \text{nC}}$$

> [!PIEGE]
> Le signe de $q$ compte : pour soulever l'araignée, la force $q\vec E$ sur les charges doit être ascendante, donc $q < 0$ (le champ est descendant).

### Q6
> [!INDICATION]
> La force totale transmise à l'araignée est la somme des forces $q\vec E$ sur les $2n$ charges : $F = 2n|q|E_0$. Évaluer d'abord la force par fil pour $|q| \sim 1$ nC.

> [!INDICATION]
> Comparer au poids des plus petites araignées (Q1, diamètre 2 mm) et conclure sur le nombre de fils, puis sur l'insuffisance du champ normal.

#### Solution
Par fil : $f = |q|E_0 \approx 10^{-9}\times120 \approx 1{,}2\times10^{-7}$ N. Pour $mg \approx 4\times10^{-5}$ N (plus petites araignées) :

$$N_{\min} = \frac{mg}{|q|E_0} \approx \frac{4\times10^{-5}}{1{,}2\times10^{-7}}$$

$$\boxed{N_{\min} \approx 3\times10^{2}\ \text{fils}}$$

**Commentaire** : quelques dizaines de fils seulement donnent $F \approx 3{,}6\times10^{-6}$ N, dix fois trop peu : à $E_0 = 120$ V/m, la force électrique seule ne soulève pas l'araignée. Le décollage exige un champ très supérieur localement (effet de pointe, Q7–Q8) et/ou les courants ascendants.

### Q7
> [!INDICATION]
> Écrire l'équation de Laplace $\Delta V = 0$ en coordonnées polaires dans le coin d'air $0 < \theta < \varphi$, puis séparer les variables $V = f(r)g(\theta)$.

> [!INDICATION]
> Les conditions aux limites constantes $V(r,0) = V(r,\varphi) = V_0$ se ramènent à $g(0) = g(\varphi) = 0$ sur la partie non constante : en déduire les $\omega_n$ quantifiés. L'équation radiale est une équation d'Euler, dont la solution régulière est $r^{\omega_n}$.

#### Solution
$$\Delta V = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial V}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2V}{\partial\theta^2} = 0$$

Séparation $V = f(r)g(\theta)$ :

$$\frac{r^2f''+rf'}{f} = -\frac{g''}{g} = \omega^2$$

$$g'' + \omega^2g = 0, \qquad r^2f'' + rf' - \omega^2f = 0$$

Avec $g(0) = g(\varphi) = 0$ : $g = \sin(\omega\theta)$, $\sin(\omega\varphi) = 0$, d'où $\omega_n = n\pi/\varphi$ et $f_n = r^{\omega_n}$ :

$$\boxed{V(r,\theta) = \tilde V + \sum_{n=1}^{+\infty}a_n r^{n\pi/\varphi}\sin\frac{n\pi\theta}{\varphi}, \qquad \omega_n = \frac{n\pi}{\varphi}}$$

> [!METHODE]
> Laplace en polaires + séparation : les conditions aux limites homogènes quantifient la constante de séparation ; l'équation d'Euler $r^2f''+rf'-\omega^2f=0$ a pour solutions $r^{\pm\omega}$.

### Q8
> [!INDICATION]
> Ne garder que le terme $n=1$, calculer $\vec E = -\overrightarrow{\mathrm{grad}}\,V$ en polaires (composantes $E_r = -\partial_rV$, $E_\theta = -\frac{1}{r}\partial_\theta V$) et son module.

> [!INDICATION]
> Le champ diverge en $r \to 0$ si l'exposant de $r$ dans le module est négatif : traduire en condition sur $\varphi$ et interpréter (pointe aiguë).

#### Solution
$V \approx \tilde V + a\,r^{\pi/\varphi}\sin\frac{\pi\theta}{\varphi}$ :

$$E_r = -a\frac{\pi}{\varphi}r^{\pi/\varphi-1}\sin\frac{\pi\theta}{\varphi}, \qquad E_\theta = -a\frac{\pi}{\varphi}r^{\pi/\varphi-1}\cos\frac{\pi\theta}{\varphi}$$

$$\boxed{|\vec E(M)| = \frac{\pi|a|}{\varphi}r^{\pi/\varphi-1}}$$

Divergence en $r\to0$ si $\frac{\pi}{\varphi}-1 < 0$ :

$$\boxed{\varphi > \pi}$$

Le coin d'air obtus correspond à une **pointe aiguë** du conducteur : c'est l'effet de pointe.

> [!PIEGE]
> C'est l'angle du coin d'air $\varphi$ qui compte, pas celui du conducteur ($2\pi - \varphi$) : la divergence a lieu quand l'air occupe un coin obtus, c'est-à-dire quand le métal forme une pointe.

#### Compléments de cours — Partie I (électrostatique atmosphérique, éventail de charges, effet de pointe)

**Champ atmosphérique et modèle plan.** Au sol, par temps clair, $\vec E = -E_0\vec e_z$ avec $E_0 \approx 120$ V/m. La relation de passage à la surface du sol (Gauss) donne $\sigma = \varepsilon_0E_0 \approx -1$ nC/m². Le modèle « condensateur plan » (champ uniforme jusqu'à l'ionosphère à $z_0 = 60$ km) prédit $U = E_0z_0 = 7{,}2$ MV, alors que la mesure donne 360 kV : le champ réel décroît très vite avec l'altitude (il n'y a pas de champ uniforme dans l'atmosphère réelle, à cause des charges d'espace et de la conductivité de l'air).

**Distribution discrète de charges sur un cercle.** Pour $2n$ charges $q$ régulièrement réparties sur un cercle de rayon $R = L\sin\alpha$, la distance entre les charges d'indices $k,l$ est la corde $d_{kl} = 2R\sin(\pi|k-l|/2n)$. Le potentiel en une charge se somme en regroupant les paires symétriques par rapport au diamètre passant par cette charge. L'énergie totale vaut $U = \frac{1}{2}\sum_i q_iV_i = nqV$ (facteur $\frac{1}{2}$ anti-double-comptage). Ici $U(\alpha) = nq^2G(n)/(8\pi\varepsilon_0L\sin\alpha)$ avec $G(n) = 1 + 2\sum_{k=1}^{n-1}1/\sin(\pi k/2n)$ ; sans champ extérieur, l'équilibre est l'éventail plat $\alpha = \pi/2$. Avec le champ terrestre, l'équilibre est donné par $\tan\alpha\sin^2\alpha = |q|G(n)/(16\pi\varepsilon_0E_0L^2)$ : la répulsion ouvre l'éventail, le champ le referme.

**Petites oscillations d'un système à un degré de liberté.** Si $\mathcal{L}(\alpha,\dot\alpha) = E_c - U(\alpha)$, l'équation d'Euler-Lagrange fournit l'équation du mouvement ; au voisinage d'un équilibre stable $\alpha_{\text{eq}}$ ($U'(\alpha_{\text{eq}})=0$, $U''>0$), $\alpha = \alpha_{\text{eq}}+\varepsilon$ oscille à la pulsation $\omega^2 = U''(\alpha_{\text{eq}})/\left.\frac{\partial^2E_c}{\partial\dot\alpha^2}\right|_{\dot\alpha=0}$. Ici : $\omega^2 = q^2G(n)/(4\pi\varepsilon_0mL^3)$, $T = 2\pi/\omega$.

**Effet de pointe.** Dans un coin d'air d'angle $\varphi$, $V = \tilde V + \sum a_n r^{n\pi/\varphi}\sin(n\pi\theta/\varphi)$. Le terme $n=1$ domine près du sommet et $|\vec E| \propto r^{\pi/\varphi-1}$ diverge quand $\varphi > \pi$ : le champ est très intense au voisinage d'une pointe conductrice — c'est pourquoi les araignées décollent de préférence depuis le sommet des arbres ou un mât.

## Partie II — Propriétés mécaniques des fils d'araignée

Cette partie passe de la loi de Hooke du fil (Q9–Q11) aux applications : araignée catapulte (Q12) et pendule de Spiderman (Q13–Q14). **Rappel de cours** : loi de Hooke $\Delta\ell/\ell_0 = F/(ES_0)$, dimension d'une contrainte $[E] = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ (Pa) ; ressort équivalent $k = ES_0/\ell_0$ ; équilibre d'un point soumis à deux tensions et un poids ; conservation de l'énergie mécanique du pendule ($T = 3mg$ au plus bas) ; ressorts en parallèle $k_{\text{eq}} = \sum k_i$.

### Q9
> [!INDICATION]
> Partir de la loi de Hooke écrite sous la forme $F = \dfrac{ES_0}{\ell_0}\Delta\ell$ et identifier à la loi du ressort $F = k\Delta\ell$. Pour la dimension de $E$, passer par $[F]/[S]$ à partir de la forme $\Delta\ell/\ell_0 = F/(ES_0)$.

#### Solution
$$[E] = \frac{[F]}{[S]} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$$

$$\boxed{[E] = \text{Pa} = \text{N}\cdot\text{m}^{-2}}$$

$$\boxed{k = \frac{ES_0}{\ell_0}}$$

### Q10
> [!INDICATION]
> Exprimer la longueur $\ell$ de chaque moitié du fil en V en fonction de $\ell_0/2$ et $h$ (Pythagore), puis l'allongement $\Delta\ell = 2\ell - \ell_0$ et $\sin\beta = h/\ell$. Écrire l'équilibre du point $C$ : $2T\sin\beta = mg$ avec $T = ES_0\Delta\ell/\ell_0$.

> [!INDICATION]
> Masse faible $\Rightarrow$ $h \ll \ell_0$ : développer $\ell$ à l'ordre 2 en $h/\ell_0$. Combiner les équations pour éliminer $T$ et obtenir une loi de puissance entre $h$ et $m$.

#### Solution
$\ell = \sqrt{(\ell_0/2)^2 + h^2} \approx \dfrac{\ell_0}{2} + \dfrac{h^2}{\ell_0}$, donc $\Delta\ell \approx \dfrac{2h^2}{\ell_0}$ et $\sin\beta \approx \dfrac{2h}{\ell_0}$. Tension : $T \approx \dfrac{2ES_0h^2}{\ell_0^2}$. Équilibre : $2T\cdot\dfrac{2h}{\ell_0} = mg$, d'où :

$$8ES_0\frac{h^3}{\ell_0^3} = mg$$

$$\boxed{h = \left(\frac{mg\ell_0^3}{8ES_0}\right)^{1/3}\quad\Longrightarrow\quad h \propto m^{1/3}}$$

> [!METHODE]
> Fil en V chargé en son milieu : poser la géométrie exacte, développer au premier ordre non trivial en $h$ (ici l'ordre 2), puis éliminer la tension entre Hooke et l'équilibre statique. La loi de puissance naît de l'exposant 3.

> [!PIEGE]
> Ne pas écrire $T = mg/2$ : la tension dépend de $h$ via la géométrie, c'est tout le problème.

### Q11
> [!INDICATION]
> Prendre le logarithme de la loi de Q10 : quelle figure obtient-on en coordonnées $(\ln m, \ln h)$ ? Quelle pente doit-on lire sur la figure 5 ? (Le graphe de $\ln$ du formulaire, figure 9, sert à lire les logarithmes.)

> [!INDICATION]
> La raideur du ressort équivalent au fil est $k = ES_0/\ell_0$. Pour évaluer $E$, exploiter un point $(m,h)$ de la courbe : exprimer $T$ et $\Delta\ell$ en fonction de $m$ et $h$ (Q10), puis $E = T\ell_0/(S_0\Delta\ell)$ avec $S_0 = \pi a^2$.

#### Solution
$$\ln h = \frac{1}{3}\ln m + \ln C, \qquad C = \left(\frac{g\ell_0^3}{8ES_0}\right)^{1/3}$$

En échelles logarithmiques, la figure 5 doit montrer une **droite de pente $1/3$** : c'est le critère de compatibilité avec la loi de Q10. Avec $k = ES_0/\ell_0$, $T = mg\ell_0/(4h)$ et $\Delta\ell = 2h^2/\ell_0$ :

$$k = \frac{T}{\Delta\ell} = \frac{mg\ell_0^2}{8h^3}$$

$$\boxed{E = \frac{mg\ell_0^3}{8\pi a^2h^3}}$$

avec $\ell_0 = 5$ cm, $a = 5\ \mu$m ($S_0 \approx 7{,}9\times10^{-11}$ m²). **Limite** : la figure 5 étant une image non OCRisée, la valeur numérique de $E$ se déduit du point $(m,h)$ lu sur la courbe ; c'est un module de l'ordre du GPa (cohérent avec la partie III, $E = 6$ GPa).

> [!PIEGE]
> La figure 5 est en log-log : la pente se lit comme un rapport de $\ln$, pas comme un rapport de valeurs brutes.

### Q12
> [!INDICATION]
> L'araignée tend le fil comme un arc : énergie élastique $\frac{1}{2}k\ell^2$ convertie en énergie cinétique $\frac{1}{2}mv_{\max}^2$ ; la force maximale vaut $k\ell = ma_{\max}$. Combiner pour exprimer $\ell$ et $k$ en fonction de $m$, $v_{\max}$, $a_{\max}$.

> [!INDICATION]
> La puissance mécanique instantanée $P = Fv$ est maximale quand la vitesse est maximale (la force a alors sa valeur maximale) : $P_{\max} = ma_{\max}v_{\max}$. La masse de muscle se déduit de la puissance massique $P = 326$ W/kg, puis se compare à la masse de l'araignée (7 mg).

#### Solution
$$\ell = \frac{v_{\max}^2}{a_{\max}} \approx \frac{9}{800} \approx 1{,}1\times10^{-2}\ \text{m} \approx 1\ \text{cm}$$

$$\boxed{k = \frac{ma_{\max}^2}{v_{\max}^2} \approx \frac{7\times10^{-6}\times800^2}{9} \approx 0{,}50\ \text{N/m}}$$

$$\boxed{P_{\max} = ma_{\max}v_{\max} \approx 1{,}7\times10^{-2}\ \text{W} \approx 17\ \text{mW}}$$

$$m_{\text{muscle}} = \frac{P_{\max}}{326} \approx 5\times10^{-5}\ \text{kg} \approx 50\ \mu\text{g} \ll 7\ \text{mg}$$

**Conclusion** : moins de 1 % de la masse de l'araignée en muscle suffit — la capture est réalisable sans aide extérieure.

> [!METHODE]
> "Ressort qui accélère une masse" : deux équations (énergie, force maximale) et deux inconnues ($\ell$, $k$) ; éliminer par $\ell = v_{\max}^2/a_{\max}$.

### Q13
> [!INDICATION]
> Pendule simple : écrire le TRC sur la masse en projection tangente et normale, avec $\theta$ angle depuis la verticale descendante et $\theta(0) = \pi/2$, $\dot\theta(0) = 0$.

> [!INDICATION]
> La tension maximale est atteinte au passage au plus bas ; utiliser la conservation de l'énergie pour relier $\dot\theta$ à $\theta$ (pas besoin de résoudre l'équation du mouvement).

#### Solution
Tangente : $m\ell\ddot\theta = -mg\sin\theta$ ; normale : $T - mg\cos\theta = m\ell\dot\theta^2$. Énergie : $\frac{1}{2}m\ell^2\dot\theta^2 - mg\ell\cos\theta = 0$, donc $\dot\theta^2 = \frac{2g}{\ell}\cos\theta$ et :

$$T = 3mg\cos\theta \ \Rightarrow\ T_{\max} = 3mg$$

$$\boxed{T_{\max} = 3\times75\times10 = 2250\ \text{N} \approx 2{,}3\times10^{3}\ \text{N}}$$

> [!METHODE]
> Tension maximale d'un pendule largué à l'horizontale : $T_{\max} = 3mg$ (résultat classique, à savoir retrouver par l'énergie : $v^2 = 2g\ell$ au plus bas, $T = mg + mv^2/\ell$).

### Q14
> [!INDICATION]
> $N$ ressorts identiques en parallèle ont même allongement et des forces qui s'ajoutent : $k_{\text{eq}} = Nk$.

> [!INDICATION]
> La déformation relative d'un filament vaut $T_{\text{fil}}/ (ES)$ ; imposer qu'elle reste inférieure à 1 % quand le faisceau soutient $T_{\max}$ : $N \geq T_{\max}/(0{,}01E\pi a^2)$. Le diamètre du faisceau s'obtient par $S_{\text{tot}} = N\pi a^2$ et $d = \sqrt{4S_{\text{tot}}/\pi} = 2a\sqrt{N}$.

#### Solution
$$\boxed{k_{\text{eq}} = Nk}$$

Avec $E = 10$ GPa et $a = 5\ \mu$m (module de la soie, cf. partie III ; l'extraction de l'énoncé indique « 10 MPa », incohérent avec la soie — voir revue) :

$$N \geq \frac{2250}{0{,}01\times10^{10}\times\pi\times(5\times10^{-6})^2} \approx 2{,}9\times10^{5}$$

$$d = 2a\sqrt{N} \approx 5\times10^{-3}\ \text{m} \approx 5\ \text{mm}$$

$$\boxed{N \approx 3\times10^{5}}$$

$$\boxed{d \sim 5\ \text{mm} \sim \text{le centimètre}}$$

**Cohérence** : oui, à l'ordre de grandeur, avec le diamètre de l'ordre du centimètre des fils des films.

> [!PIEGE]
> La section totale du faisceau croît comme $N$ (pas comme $\sqrt{N}$) ; le diamètre, lui, croît comme $\sqrt{N}$ : d'où $d = 2a\sqrt{N}$.

#### Compléments de cours — Partie II (loi de Hooke, fil en V, pendule, faisceaux de filaments)

**Loi de Hooke d'un fil.** $\Delta\ell/\ell_0 = F/(ES_0)$ : $E$ est une contrainte (Pa), homogène à une pression ; le fil équivaut à un ressort $k = ES_0/\ell_0$. Un faisceau de $N$ filaments identiques en parallèle a pour raideur $Nk$ et pour section $N\pi a^2$.

**Fil en V chargé en son milieu.** Géométrie : $\ell = \sqrt{(\ell_0/2)^2+h^2}$. Pour $h \ll \ell_0$, $\Delta\ell \approx 2h^2/\ell_0$ et $\sin\beta \approx 2h/\ell_0$ ; avec $T = ES_0\Delta\ell/\ell_0$ et $2T\sin\beta = mg$, on obtient $h^3 = mg\ell_0^3/(8ES_0)$ : **loi de puissance $h \propto m^{1/3}$**, lisible comme une pente 1/3 en log-log.

**Araignée catapulte.** Énergie élastique $\frac{1}{2}k\ell^2 = \frac{1}{2}mv_{\max}^2$ et force max $k\ell = ma_{\max}$ donnent $\ell = v_{\max}^2/a_{\max}$ et $k = ma_{\max}^2/v_{\max}^2$. Puissance max $P_{\max} = F_{\max}v_{\max} = ma_{\max}v_{\max}$ ; la masse de muscle vaut $P_{\max}/P$ (puissance massique).

**Pendule de Spiderman.** Lancé de l'horizontale sans vitesse, il atteint le bas avec $v^2 = 2g\ell$ ; la tension y vaut $T = mg + mv^2/\ell = 3mg$ : c'est le maximum. Application : $T_{\max} = 2250$ N pour $m = 75$ kg.

## Partie III — Produire de la musique avec des fils d'araignée

Cette partie établit l'équation des ondes transverses sur un fil tendu (Q15–Q18), en déduit les modes propres et la tension nécessaire (Q19), puis affine avec la raideur (Q20). **Rappel de cours** : TRC sur un élément de fil de masse $\mu\,dx$ ; pour les faibles pentes, $\sin\alpha \approx \partial z/\partial x$ et la norme de la tension est uniforme ; équation de d'Alembert $\partial^2_t z = c^2\partial^2_x z$ avec $c = \sqrt{T/\mu}$, solutions $f(x-ct)+g(x+ct)$ ; extrémités fixes $\Rightarrow$ ondes stationnaires $k_p = p\pi/\ell$ ; corde raide : terme de flexion $\propto EI\,\partial^4_x z$ avec $I = \pi a^4/4$.

### Q15
> [!INDICATION]
> Exprimer $ds$, $\cos\alpha$, $\sin\alpha$ géométriquement en fonction de $dx$ et $\partial z/\partial x$, puis linéariser à l'ordre 1 (faible pente).

> [!INDICATION]
> Appliquer le TRC à la portion $[x, x+dx]$ en projection sur $\vec e_x$ : quelles forces ont une composante selon $x$ ? Conclure sur $T_x$. En déduire la norme $T$ (à l'ordre 1, $T_z$ est négligeable devant $T_x$).

#### Solution
$$ds = dx\sqrt{1+(\partial z/\partial x)^2}, \quad \cos\alpha = \frac{1}{\sqrt{1+(\partial z/\partial x)^2}}, \quad \sin\alpha = \frac{\partial z/\partial x}{\sqrt{1+(\partial z/\partial x)^2}}$$

À l'ordre 1 : $ds \approx dx$, $\cos\alpha \approx 1$, $\sin\alpha \approx \partial z/\partial x$. TRC sur $[x,x+dx]$ selon $\vec e_x$ : $T_x(x+dx) - T_x(x) = 0$, donc :

$$\boxed{\frac{\partial T_x}{\partial x} = 0}$$

et, à l'ordre 1, $T \approx T_x$ : **la norme de la tension est uniforme** le long du fil, $T = \text{constante}$.

> [!METHODE]
> Corde vibrante : toujours commencer par le TRC sur un élément $dx$ en projection sur les deux axes ; l'axe de la corde donne l'uniformité de $T_x$, l'axe transverse donne l'équation du mouvement.

### Q16
> [!INDICATION]
> Projection du TRC sur $\vec e_z$ avec $T_z \approx T\partial z/\partial x$ et $T$ uniforme : faire apparaître $\partial^2 z/\partial x^2$ et $\partial^2 z/\partial t^2$. Identifier $c^2$.

#### Solution
$$\frac{\partial}{\partial x}\left(T\frac{\partial z}{\partial x}\right) = \mu\frac{\partial^2z}{\partial t^2}$$

$$\boxed{\frac{\partial^2z}{\partial t^2} = c^2\frac{\partial^2z}{\partial x^2}, \qquad c = \sqrt{\frac{T}{\mu}}}$$

$c$ est la **célérité des ondes transverses** sur le fil.

### Q17
> [!INDICATION]
> Dériver deux fois $f(x-ct)$ et $g(x+ct)$ par rapport à $t$ et à $x$ (dérivées de fonctions composées) et vérifier l'équation de d'Alembert. Interpréter le signe de $ct$.

#### Solution
$$\frac{\partial^2z}{\partial t^2} = c^2f''(u) + c^2g''(v), \qquad \frac{\partial^2z}{\partial x^2} = f''(u) + g''(v)$$

avec $u = x-ct$, $v = x+ct$ : l'équation est vérifiée. $f(x-ct)$ se propage vers les $x$ croissants à la vitesse $c$ ; $g(x+ct)$ vers les $x$ décroissants.

### Q18
> [!INDICATION]
> Conditions aux limites : extrémités fixes $z(0,t) = z(\ell,t) = 0$. Les imposer à la forme complexe $Ae^{j(\omega t-kx)} + Be^{j(\omega t+kx)}$.

> [!INDICATION]
> En $x=0$ on trouve la relation entre $A$ et $B$ ; en $x=\ell$ la quantification de $k$, donc de $\omega = ck$. Nommer le type d'onde obtenu et justifier.

#### Solution
En $x=0$ : $A+B=0$, donc $B = -A$. En $x=\ell$ : $A(e^{-jk\ell}-e^{jk\ell}) = -2jA\sin(k\ell) = 0$ :

$$\boxed{k_p = \frac{p\pi}{\ell},\ p\in\mathbb{N}^*}$$

$$\boxed{\omega_p = \frac{p\pi c}{\ell}}$$

Ce sont des **ondes stationnaires** (deux ondes progressives opposées, nœuds fixes aux extrémités).

> [!PIEGE]
> Ne pas oublier que $\omega = ck$ relie pulsation et nombre d'onde : les $\omega$ permis sont quantifiés par les $k$ permis.

### Q19
> [!INDICATION]
> La note fondamentale est le mode $p=1$ : $f_1 = c/(2\ell) = \frac{1}{2\ell}\sqrt{T/\mu}$. Isoler $T$ et appliquer numériquement ($f = 300$ Hz, $\ell = 13$ m, $\mu = 0{,}5$ mg/m $= 5\times10^{-7}$ kg/m).

> [!INDICATION]
> Comparer la tension trouvée à la limite du régime élastique $T_e \approx 10$ N et conclure.

#### Solution
$$T = 4\ell^2f^2\mu = 4\times169\times9\times10^4\times5\times10^{-7} \approx 30\ \text{N}$$

$$\boxed{T \approx 30\ \text{N} > T_e \approx 10\ \text{N}}$$

**Conclusion** : à 300 Hz, la corde de 13 m devrait être tendue à $\approx 30$ N, au-delà de sa limite élastique : la note n'est pas jouable dans le régime élastique avec ces valeurs.

> [!PIEGE]
> $\mu = 0{,}5$ mg/m $= 5\times10^{-7}$ kg/m : piège d'unité classique (mg, pas g).

### Q20
> [!INDICATION]
> Injecter $z = e^{j(\omega t-kx)}$ dans l'équation (2) de la corde raide $\mu\partial^2_tz - T\partial^2_xz + \frac{E\pi a^4}{4}\partial^4_xz = 0$ pour obtenir la relation de dispersion $\omega(k)$.

> [!INDICATION]
> Poser $k_n = n\pi/\ell$ (modes de Q18) et factoriser pour retrouver $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$ ; identifier $B$ en fonction de $E$, $T$, $\ell$, $a$.

> [!INDICATION]
> $B \propto Ea^4$ : comparer soie d'araignée ($E = 6{,}0$ GPa, $a = 350\ \mu$m) et corde classique ($E = 2{,}5$ GPa, $a = 400\ \mu$m) à $T$ et $\ell$ fixés, et interpréter pour le spectre sonore.

#### Solution
$$-\mu\omega^2 + Tk^2 + \frac{E\pi a^4}{4}k^4 = 0$$

$$\boxed{\omega^2 = \frac{T}{\mu}k^2 + \frac{E\pi a^4}{4\mu}k^4}$$

Avec $k_n = n\pi/\ell$, $\omega_n = 2\pi f_n$ :

$$(2\pi f_n)^2 = \frac{T}{\mu}\frac{n^2\pi^2}{\ell^2}\left(1 + \frac{E\pi a^4}{4T}\frac{n^2\pi^2}{\ell^2}\right)$$

$$\boxed{f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}}$$

$$\boxed{B = \frac{\pi^3Ea^4}{4T\ell^2}}$$

Le facteur $Bn^2$ croît avec $n$ : les hautes fréquences sont décalées vers l'aigu (inharmonicité). Rapport des $B$ à $T,\ell$ fixés :

$$\frac{B_{\text{araignée}}}{B_{\text{classique}}} = \frac{6{,}0}{2{,}5}\times\left(\frac{350}{400}\right)^4 \approx 1{,}4$$

**Conclusion** : la corde en soie d'araignée est plus raide, donc plus inharmonique ; son spectre présente de nombreux pics intenses à hautes fréquences — timbre brillant et riche, « exceptionnel ».

> [!METHODE]
> Corde raide : la dispersion $\omega^2 = c^2k^2 + \frac{EI}{\mu}k^4$ ($I = \pi a^4/4$) décale chaque harmonique vers le haut d'autant plus que $n$ est grand ; c'est l'inharmonicité, mesurée par $B \propto EI/T \propto Ea^4/T$.

#### Compléments de cours — Partie III (ondes sur une corde, corde raide)

**Corde vibrante idéale.** Pour un fil de masse linéique $\mu$ sous tension $T$, le TRC sur un élément $dx$ donne, à l'ordre 1 en pente : $T$ uniforme et $\mu\partial^2_tz = T\partial^2_xz$, soit $\partial^2_tz = c^2\partial^2_xz$ avec $c = \sqrt{T/\mu}$. Solutions de d'Alembert $z = f(x-ct) + g(x+ct)$. Extrémités fixes $z(0,t)=z(\ell,t)=0$ $\Rightarrow$ ondes stationnaires : $k_p = p\pi/\ell$, $\omega_p = p\pi c/\ell$, $f_p = pc/(2\ell)$ ; la fondamentale $f_1 = c/(2\ell)$ sert de base au calcul de la tension (Q19 : $T = 4\ell^2f^2\mu$).

**Corde raide (flexion).** Le terme de flexion ajoute le terme $\frac{E\pi a^4}{4}\partial^4_xz$ dans l'équation, d'où la dispersion $\omega^2 = \frac{T}{\mu}k^2 + \frac{E\pi a^4}{4\mu}k^4$. Les fréquences propres deviennent $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$ avec $B = \pi^3Ea^4/(4T\ell^2)$ : l'inharmonicité (décalage des harmoniques vers l'aigu, croissant avec $n$) enrichit le spectre en hautes fréquences. C'est pourquoi une corde en soie d'araignée ($E$ élevé, $a$ faible mais $Ea^4$ supérieur ici d'un facteur $\approx 1{,}4$) sonne avec un timbre riche en harmoniques aiguës.

## Bilan

**Méthodes à retenir**

- Électrostatique : Gauss à la surface d'un conducteur ($\sigma = \varepsilon_0E$) ; potentiel/énergie d'une distribution discrète avec regroupement par symétrie ($U = \frac{1}{2}\sum q_iV_i$) ; équilibre et stabilité par $U(\alpha)$, petites oscillations par Euler-Lagrange ; Laplace en polaires et effet de pointe ($|\vec E| \propto r^{\pi/\varphi-1}$ diverge si $\varphi > \pi$) — Q1–Q8.
- Mécanique du fil : Hooke ($[E]$ = Pa, $k = ES_0/\ell_0$), fil en V et loi de puissance $h \propto m^{1/3}$ (pente 1/3 en log-log), ressort qui accélère une masse ($\ell = v_{\max}^2/a_{\max}$, $P_{\max} = ma_{\max}v_{\max}$), pendule ($T_{\max} = 3mg$), ressorts en parallèle ($k_{\text{eq}} = Nk$, $d = 2a\sqrt{N}$) — Q9–Q14.
- Ondes : TRC sur un élément de fil ($T$ uniforme, d'Alembert, $c = \sqrt{T/\mu}$), ondes stationnaires ($k_p = p\pi/\ell$), corde raide (dispersion, $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$, $B = \pi^3Ea^4/(4T\ell^2)$) — Q15–Q20.

**Pré-requis à revoir** : théorème de Gauss et relation de passage ; énergie d'interaction de charges discrètes ; lagrangien et petites oscillations ; équation de Laplace en coordonnées curvilignes ; loi de Hooke et ressorts ; pendule simple et conservation de l'énergie ; équation de d'Alembert, ondes stationnaires, dispersion.

**Questions classiques transposables à d'autres sujets** : Q2 (modèle condensateur plan de l'atmosphère), Q3–Q4 (distribution circulaire de charges et oscillations), Q7–Q8 (Laplace en polaires, effet de pointe — même méthode pour une sphère, un cylindre...), Q10 (loi de puissance d'un fil en V), Q13 (tension max $3mg$), Q16–Q18 (corde vibrante, ondes stationnaires), Q19 (tension d'une corde de musique $T = 4\ell^2f^2\mu$), Q20 (inharmonicité d'une corde raide).

**Résultats numériques de référence** : $mg \sim 10^{-4}$ N ; $\sigma \approx -1$ nC/m², $U_{\text{modèle}} = 7{,}2$ MV vs 360 kV ; $p = 8$, $G(3) \approx 7{,}3$ ; $T_{\text{osc}} = 2\pi\sqrt{4\pi\varepsilon_0mL^3/(q^2G(n))}$ ; $q \approx -1$ nC ; $f_{\text{fil}} \approx 1{,}2\times10^{-7}$ N, $N_{\min} \approx 300$ ; $|\vec E| \propto r^{\pi/\varphi-1}$, divergence si $\varphi > \pi$ ; $h \propto m^{1/3}$ ; $\ell \approx 1{,}1$ cm, $k \approx 0{,}50$ N/m, $P_{\max} \approx 17$ mW, $m_{\text{muscle}} \approx 50\ \mu$g ; $T_{\max} = 2250$ N, $N \approx 3\times10^5$, $d \approx 5$ mm ; $c = \sqrt{T/\mu}$, $T(300\ \text{Hz}) \approx 30$ N $> 10$ N ; $B_{\text{araignée}}/B_{\text{classique}} \approx 1{,}4$.

**Limites de la source** : figure 5 (mesures $h(m)$) et figure 9 du formulaire non OCRisées → Q11 traitée par la méthode (pente 1/3 en log-log, $E = mg\ell_0^3/(8\pi a^2h^3)$), valeur numérique de $E$ non extractible ; extraction « 10 MPa » en Q14 ramenée à 10 GPa (cohérent avec la soie et la question) ; détails dans la revue.
