# Centrale-Supélec PC — Physique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f92d8c1fd0585d0678c8a98a8d8510f2e13c4ee2#diff-1a406657c8ba3c90999bb586db8a537511d102684cc82a78304868127402f6e9) |

## Présentation du sujet

Comment mesurer quelques dizaines de watts de traînée en moins, puis expliquer leur origine ? L'épreuve (4 h, calculatrice autorisée, 48 questions) aborde ces deux problèmes séparément.

- **Q1–Q13 : mesurer.** En roue libre, le poids joue le rôle d'une force motrice connue. La vitesse limite renseigne sur la surface de traînée. Il faut décider à partir de quand la vitesse est pratiquement constante, puis distinguer la dispersion d'un essai de l'incertitude sur une moyenne.
- **Q14–Q26 : contrôler la mesure.** Le GPS date l'arrivée d'un paquet d'ondes. Une relation de dispersion permet de passer du mouvement des électrons de l'ionosphère à une erreur de position, puis à une erreur de vitesse sur un tronçon.
- **Q27–Q48 : expliquer.** L'écoulement parfait donne la pression autour du cycliste, mais pas sa traînée réelle. Cette pression est ensuite imposée à une couche visqueuse. On cherche où celle-ci se sépare du dos et pourquoi une injection d'air peut déplacer ce point.

**Gestion du temps.** Une répartition possible est d'accorder environ une heure à chacune des deux sous-parties de I, puis deux heures à II, relecture comprise. Les projections de forces, les vitesses de phase et de groupe, le gradient en polaires et les échelles de diffusion sont des questions de cours à ne pas laisser de côté. Le bilan sur la tranche de couche limite (Q44) est plus long ; l'équation intégrale et les relations empiriques sont fournies pour pouvoir poursuivre.

## Partie I — Une première évolution de la forme du casque : du casque classique vers le casque profilé en goutte d’eau

On cherche d'abord l'observable sensible au casque dans une descente. On examinera ensuite si l'instrument mesure cette observable assez précisément pour distinguer deux configurations.

### I.A — Évaluation du gain en puissance par une approche empirique

**I.A.1) Étude de la phase de démarrage**

### Q1
> [!INDICATION]
> Comparer les ordres de grandeur de l'accélération convective et du terme visqueux dans Navier-Stokes. Choisir et annoncer une longueur de l'obstacle.

#### Solution

Si la vitesse varie de l'ordre de $U$ sur une distance $L$, les termes d'inertie et de viscosité, par unité de volume, sont de l'ordre de $\rho U^2/L$ et $\eta U/L^2$. Leur rapport est le nombre de Reynolds :

$$\boxed{Re=\frac{\rho U L}{\eta}.}$$

L'air est supposé immobile par rapport à la route. On convertit $40\,\mathrm{km\,h^{-1}}$ en $11{,}1\,\mathrm{m\,s^{-1}}$ et on prend une longueur de l'ordre du mètre pour le cycliste. Avec la viscosité dynamique fournie, $Re\simeq7{,}6\times10^5$. L'inertie domine à l'échelle du corps. **Selon le critère donné, une force de norme proportionnelle à $v^2$ convient à cette vitesse.**

> [!METHODE]
> Un Reynolds se rapporte à une longueur et à une vitesse relative. Le mètre est ici un choix d'ordre de grandeur, non une dimension mesurée dans le sujet.

### Q2
> [!INDICATION]
> Projeter d'abord normalement à la route : la résistance au roulement dépend de la charge normale et non directement du poids.

> [!INDICATION]
> Dans la projection tangentielle, repérer le seul terme qui augmente avec la vitesse.

#### Solution

Dans le référentiel terrestre supposé galiléen, l'accélération est tangentielle à la route rectiligne. Normalement à celle-ci, $N-mg\cos\alpha=0$. Vers le bas de la pente, le poids est moteur, le roulement et la traînée sont résistants :

$$m\dot v=mg\sin\alpha-\mu_r N-\tfrac12\rho SC_xv^2.$$

D'où $\dot v+av^2=b$, avec

$$\begin{aligned}
a&=\frac{\rho SC_x}{2m}\simeq2{,}30\times10^{-3}\,\mathrm{m^{-1}},\\
b&=g(\sin\alpha-\mu_r\cos\alpha)\simeq0{,}916\,\mathrm{m\,s^{-2}}.
\end{aligned}$$

Au départ $v=0$ et $\dot v=b>0$. L'accélération diminue ensuite parce que la traînée augmente.

### Q3
> [!INDICATION]
> Un régime permanent de vitesse n'est pas un arrêt. Quelle grandeur s'annule dans l'équation différentielle ?

#### Solution

Au plateau, $\dot v=0$, mais la traînée reste non nulle. L'équilibre tangentiel impose $av_{\rm lim}^2=b$. Comme la pente est suffisante pour vaincre le roulement, $b>0$, et l'on garde la vitesse positive. En isolant le paramètre que l'expérience cherche à mesurer :

$$\boxed{v_{\rm lim}=\sqrt{\frac{K}{SC_x}}}$$

$$K=\frac{2mg(\sin\alpha-\mu_r\cos\alpha)}{\rho}.$$

C'est un équilibre stable : en dessous de la vitesse limite le système accélère ; au-dessus il ralentit. À pente, masse et pneus identiques, le cycliste ayant le plus petit $SC_x$ atteint la plus grande vitesse limite.

### Q4
> [!INDICATION]
> Utiliser les unités SI dans la racine, puis convertir le résultat dans l'unité d'un compteur de vélo.

#### Solution

On trouve $K\simeq119{,}6\,\mathrm{m^4\,s^{-2}}$. En divisant par $0{,}30\,\mathrm{m^2}$, on obtient bien le carré d'une vitesse. Ainsi

$$\boxed{v_{\rm lim}\simeq20\,\mathrm{m\,s^{-1}},\quad\text{soit environ }72\,\mathrm{km\,h^{-1}}.}$$

Cette valeur, supérieure aux vitesses usuelles sur le plat, est cohérente avec une pente de 10 % assez longue. C'est une prévision du modèle en air calme, non la vitesse moyenne de toute la phase de descente.

### Q5
> [!INDICATION]
> Lire la ligne 6 comme une approximation de la dérivée sur un petit intervalle de temps. À quelle extrémité la pente est-elle évaluée ?

#### Solution

Les lignes 8 et 9 définissent la pente de la solution au point de vitesse $u$, soit $g(u)=0{,}92-0{,}0023u^2$. La ligne 10 prépare les instants successifs, bien que le tableau s'appelle `x`. La ligne 11 transmet ce tableau, la fonction et la vitesse initiale à `r`.

Dans `r`, la ligne 4 met la condition initiale dans la liste. Les lignes 5–6 utilisent, pour chaque intervalle, la tangente calculée **au début** du pas :

$$V_{i+1}=V_i+(t_{i+1}-t_i)g(V_i).$$

C'est **Euler explicite**, qui ne demande pas de résoudre une équation pour $V_{i+1}$. La ligne 7 retourne toute la liste. Les lignes 12–13 représentent les vitesses ainsi calculées en fonction du temps.

### Q6
> [!INDICATION]
> Distinguer deux choix indépendants : la durée totale observée et l'écart entre deux instants consécutifs.

> [!INDICATION]
> Pour juger les oscillations, examiner ce que devient un petit écart au plateau après une itération.

#### Solution

`linspace(0, T, n)` fournit $n$ instants de 0 à $T$ secondes, séparés par **$n-1$ intervalles**. La physique impose une approche monotone du plateau pour un départ au repos. Pour tester le schéma près du plateau, on pose $V_i=v_{\rm lim}+e_i$ ; au premier ordre,

$$e_{i+1}\simeq(1-2av_{\rm lim}h)e_i.$$

- **Courbe 1 :** $h=120/999\simeq0{,}120\,\mathrm s$. Le pas est fin et la durée suffisante : on résout à la fois la montée et le plateau.
- **Courbe 2 :** $h=120/9\simeq13{,}3\,\mathrm s$. Le transitoire est représenté par très peu de segments. Le facteur d'erreur vaut environ $-0{,}23$ : près du plateau, un petit écart change de signe mais s'amortit.
- **Courbe 3 :** $h=12/999\simeq0{,}0120\,\mathrm s$. Ce n'est pas le pas qui pose problème ; à $12\,\mathrm s$, la vitesse n'est encore que d'environ $10\,\mathrm{m\,s^{-1}}$.
- **Courbe 4 :** $h=300/9\simeq33{,}3\,\mathrm s$. Le facteur vaut environ $-2{,}1$. Le plateau est instable pour l'itération ; même le signe des vitesses calculées peut devenir non physique.

> [!PIEGE]
> Allonger la durée à nombre de points fixé dégrade aussi le pas. Une courbe calculée plus longtemps n'est donc pas nécessairement plus fidèle.

### Q7
> [!INDICATION]
> Décider à quelle précision on peut dire que la vitesse ne varie plus. Une égalité exacte à la valeur limite ne convient pas.

> [!INDICATION]
> Sur un graphique de vitesse en fonction du temps, quelle construction a la dimension d'une longueur ?

#### Solution

Choisissons un seuil à 99 % du plateau : ce choix fixe le sens de « régime permanent atteint ». On exploite la courbe 1, seule à être à la fois suffisamment longue et bien résolue. Sur la figure 5, on lit environ $14{,}5\,\mathrm{m\,s^{-1}}$ à $20\,\mathrm s$ et $19\,\mathrm{m\,s^{-1}}$ à $40\,\mathrm s$. Le seuil de $19{,}8\,\mathrm{m\,s^{-1}}$ est franchi vers $58\,\mathrm s$.

La distance est $\int_0^{t_{\rm seuil}}v(t)\,\mathrm dt$. En découpant aux trois temps précédents, les aires des trapèzes donnent déjà environ $0{,}83\,\mathrm{km}$. Le calcul sur le maillage fin donne environ **$0{,}85\,\mathrm{km}$, soit une distance de l'ordre du kilomètre**.

On peut contrôler l'estimation sans choisir de maillage : pour $v>0$, $\dot v=v\,\mathrm dv/\mathrm dx$. L'intégration de $v\,\mathrm dv/(b-av^2)=\mathrm dx$ jusqu'à $qv_{\rm lim}$ donne

$$x(q)=-\frac{\ln(1-q^2)}{2a}.$$

Avec $q=0{,}99$, on retrouve la valeur précédente. La divergence quand $q\to1$ explique pourquoi il fallait préciser un seuil.

### Q8
> [!INDICATION]
> Parcourir le tableau des temps dans l'ordre. Ajouter une aire à chaque pas et prévoir le cas où la fin du tableau précède le seuil.

#### Solution

La méthode des trapèzes remplace la vitesse par sa moyenne aux extrémités du pas. On peut même ne compter qu'une fraction du dernier trapèze en interpolant le temps de franchissement :

```python
def distance_rp(t, v, vlim, fraction=0.99):
    seuil = fraction * vlim
    distance = 0.0
    if v[0] >= seuil:
        return distance
    for i in range(len(t) - 1):
        dt = t[i+1] - t[i]
        if v[i+1] >= seuil:
            f = (seuil - v[i]) / (v[i+1] - v[i])
            return distance + f * dt * (v[i] + seuil) / 2
        distance += dt * (v[i] + v[i+1]) / 2
    raise ValueError("Prolonger la simulation : seuil non atteint")
```

Avec la ligne 10 de la courbe 1, `distance_rp(x, y, 20.0)` donne une distance en mètres. La valeur `20.0` vient du point fixe avec les coefficients arrondis du programme.

> [!PIEGE]
> Ne pas remplacer systématiquement `vlim` par `v[-1]`. Sur la courbe 3, cela reviendrait à déclarer le transitoire terminé simplement parce que la simulation s'arrête.

**I.A.2) Étude du régime permanent dans la descente de Laffrey**

**a) Résultats expérimentaux**

### Q9
> [!INDICATION]
> Construire la série des dix grandeurs demandées avant d'en calculer les statistiques. Distinguer un nouvel essai de la moyenne des essais.

#### Solution

Le tronçon est parcouru à vitesse constante à chaque essai, mais pas nécessairement à la même vitesse d'un essai à l'autre. On forme donc $v_i=5000/t_i$ et on calcule

$$\begin{aligned}
\bar v_c&=\frac{1}{10}\sum_{i=1}^{10}v_i,\\
s_c^2&=\frac{1}{9}\sum_{i=1}^{10}(v_i-\bar v_c)^2,\\
u^2(\bar v_c)&=\frac{s_c^2}{10}.
\end{aligned}$$

La moyenne est $18{,}526\,\mathrm{m\,s^{-1}}$ et l'écart-type expérimental d'un essai vaut $0{,}114\,\mathrm{m\,s^{-1}}$. Le résultat sur la moyenne est donc

$$\boxed{\bar v_c=(18{,}526\pm0{,}036)\,\mathrm{m\,s^{-1}}\quad\text{(type A)}.}$$

> [!METHODE]
> Pour reproduire le calcul avec NumPy, appliquer `np.std(v, ddof=1)` aux dix vitesses, puis diviser par `np.sqrt(10)` pour l'incertitude sur la moyenne. La moyenne des inverses des temps n'est pas exactement l'inverse du temps moyen.

### Q10
> [!INDICATION]
> Comparer l'écart entre les centres des distributions à leur largeur. Identifier si la figure 6 simule un essai ou une moyenne de dix essais.

#### Solution

Le changement de moyenne est d'environ $19{,}25-18{,}526=0{,}72\,\mathrm{m\,s^{-1}}$. La simulation emploie des largeurs de $0{,}11$ et $0{,}13\,\mathrm{m\,s^{-1}}$ : ce sont les dispersions **d'essais**, pas celles des moyennes. Il faudrait s'éloigner de plusieurs écarts-types des centres pour observer un recouvrement appréciable. Les histogrammes séparés sont donc cohérents avec les données.

Pour les deux **moyennes**, prises indépendantes, l'incertitude-type sur leur différence vaut environ $\sqrt{0{,}036^2+0{,}041^2}=0{,}055\,\mathrm{m\,s^{-1}}$. Le signal mesuré lui est très supérieur. **Le protocole distingue bien les casques du point de vue de la répétabilité.** Les tirages ne testent en revanche ni une modification du vent entre séries ni un biais de localisation.

### Q11
> [!INDICATION]
> Faire passer chaque vitesse tirée à travers la relation physique de Q3, au lieu de supposer une loi normale directement sur la surface.

> [!INDICATION]
> Se demander si augmenter le nombre de simulations réduit l'incertitude physique ou seulement le bruit du calcul de cette incertitude.

#### Solution

La vitesse limite étant modélisée par une variable aléatoire, $A=SC_x=K/v^2$ varie aussi. On simule cette transformation dans le régime de faibles dispersions de l'expérience :

```python
import numpy as np

def MonteCarlo2(vitesseMoyenne, incertitudeType, N, K):
    generateur = np.random.default_rng()
    vitesses = generateur.normal(vitesseMoyenne, incertitudeType, N)
    surfaces = K / vitesses**2
    estimation = np.mean(surfaces)
    incertitude = np.std(surfaces, ddof=1)
    return estimation, incertitude
```

La largeur de la loi d'entrée doit correspondre à la grandeur qu'on propage : dispersion individuelle pour un essai, incertitude sur la moyenne si l'entrée est une vitesse moyenne estimée. On ne divise pas l'écart-type de sortie par $\sqrt N$ : simuler dix mille fois ne revient pas à descendre la route dix mille fois.

**Contrôle de cohérence.** Ici $K\simeq119{,}6\,\mathrm{m^4\,s^{-2}}$. Pour des dispersions aussi faibles, la moyenne des surfaces est voisine de $K/\bar v^2$, soit environ $0{,}349\,\mathrm{m^2}$ pour le casque classique et $0{,}323\,\mathrm{m^2}$ pour le profilé. Le tableau 2 ne se reproduit pas avec ces entrées. Cela ne change ni l'algorithme ni la consigne de Q13, qui demande d'exploiter **les valeurs du tableau**.

**b) Exploitation des résultats de l’expérience**

### Q12
> [!INDICATION]
> Faire le produit scalaire de chaque force avec la vitesse du système, en gardant le signe du travail.

#### Solution

La vitesse est parallèle à la route, dirigée vers le bas. La même projection que pour la dynamique donne les puissances suivantes :

| Action | Puissance reçue par le système |
|---|---:|
| Poids | $mgv\sin\alpha$ |
| Réaction normale | $0$ |
| Résistance au roulement | $-\mu_r mgv\cos\alpha$ |
| Traînée de l'air | $-\rho SC_x v^3/2$ |

La puissance de la route est la somme des lignes « réaction normale » et « résistance au roulement ». La dérivée de l'énergie cinétique est la somme des quatre lignes ; elle s'annule au plateau, sans puissance de pédalage. Pour la suite, c'est **la valeur absolue** de la puissance aérodynamique qui mesure le coût à compenser.

### Q13
> [!INDICATION]
> Comparer les deux configurations à la vitesse imposée, non à leurs deux vitesses limites différentes dans la descente d'essai.

> [!INDICATION]
> Dans une différence d'estimations indépendantes, ce sont les variances qui s'ajoutent.

#### Solution

Posons $A_c=(SC_x)_c$ et $A_p=(SC_x)_p$. À même vitesse, les contributions du roulement et du poids ne changent pas. La puissance économisée est donc

$$\Delta\mathcal P=\tfrac12\rho v^3(A_c-A_p).$$

On convertit $54{,}5\,\mathrm{km\,h^{-1}}$ en $15{,}14\,\mathrm{m\,s^{-1}}$. Le facteur qui multiplie la différence de surfaces vaut alors environ $2{,}13\times10^3\,\mathrm{W\,m^{-2}}$. D'après le tableau 2 :

$$\begin{aligned}
A_c-A_p&=0{,}0114\,\mathrm{m^2},\\
u(A_c-A_p)&=\sqrt{0{,}0036^2+0{,}0037^2}\,\mathrm{m^2}\simeq0{,}0052\,\mathrm{m^2}.
\end{aligned}$$

En négligeant toute incertitude sur la vitesse imposée et la masse volumique, on multiplie la différence et son incertitude par le même facteur :

$$\boxed{\Delta\mathcal P=(24\pm11)\,\mathrm W.}$$

La réduction est d'environ $0{,}0114/0{,}3051$, soit 3,7 % de la puissance **aérodynamique** de départ. Le gain est intéressant mais sa valeur précise est mal contrainte : elle n'est qu'à un peu plus de deux incertitudes-types de zéro sous ces hypothèses.

### I.B — Détermination de la précision du repérage par GPS

Le calcul suit le signal : courant des électrons, propagation dans le plasma, durée du trajet, distance déduite par le récepteur. On utilise la convention temporelle $e^{i\omega t}$ du sujet.

### Q14
> [!INDICATION]
> Partir du mouvement d'un seul électron. Passer ensuite de sa vitesse à la densité de courant en tenant compte du signe de sa charge.

#### Solution

On néglige provisoirement la force magnétique devant la force électrique. Sans collisions, pour le mouvement oscillant à la pulsation de l'onde, l'équation de Newton se réduit à $i\omega m_e\underline{\vec V}=-e\underline{\vec E}$. Les ions ne transportent pas de courant puisqu'ils sont considérés fixes. Ainsi

$$\begin{aligned}
\underline{\vec j}&=-ne\underline{\vec V},\\
\underline{\vec j}&=\frac{ne^2}{i\omega m_e}\underline{\vec E}.
\end{aligned}$$

Le coefficient de proportionnalité est la conductivité complexe. En identifiant,

$$\boxed{\sigma=-i\varepsilon_0\frac{\omega_p^2}{\omega}}$$

où $\omega_p=\sqrt{ne^2/(m_e\varepsilon_0)}$. Cette conductivité est imaginaire pure : le courant est en quadrature avec le champ, sans puissance moyenne dissipée dans ce modèle.

### Q15
> [!INDICATION]
> Prendre un rotationnel pour éliminer le champ magnétique des équations de Maxwell.

> [!INDICATION]
> Le terme de courant qui intervient est une dérivée temporelle. La loi du mouvement de l'électron donne cette dérivée directement en notation réelle.

#### Solution

La neutralité locale, ou simplement la forme transverse du champ, donne $\nabla\cdot\vec E=0$. Dans le rotationnel de Maxwell-Faraday, $\nabla\times(\nabla\times\vec E)$ se réduit donc à $-\Delta\vec E$. En utilisant Maxwell-Ampère dans le membre magnétique :

$$\Delta\vec E=\mu_0\partial_t\vec j+\mu_0\varepsilon_0\partial_t^2\vec E.$$

La relation $m_e\partial_t\vec V=-e\vec E$ donne $\partial_t\vec j=(ne^2/m_e)\vec E$. Le champ électrique n'a qu'une composante $x$, qui ne varie spatialement que suivant $z$. En utilisant $\mu_0\varepsilon_0=1/c^2$ :

$$\boxed{\partial_t^2 E_x-c^2\partial_z^2 E_x+\omega_p^2 E_x=0.}$$

> [!METHODE]
> Le terme supplémentaire par rapport à l'équation dans le vide vient de l'accélération des charges, non d'une conductivité ohmique réelle supposée constante.

### Q16
> [!INDICATION]
> Appliquer les dérivées secondes à l'exponentielle proposée. Examiner ensuite la nature du nombre d'onde.

#### Solution

Les opérateurs $\partial_t^2$ et $\partial_z^2$ multiplient respectivement le champ complexe par $-\omega^2$ et $-k^2$. L'équation précédente admet un champ non nul si

$$\boxed{c^2 k^2=\omega^2-\omega_p^2.}$$

Au-dessus de $\omega_p$, $k$ peut être choisi réel : l'exponentielle spatiale change la phase sans changer l'amplitude. Le plasma est **transparent** dans le modèle sans collisions. Au-dessous de $\omega_p$, le nombre d'onde est imaginaire pur ; la solution physiquement décroissante dans le milieu est évanescente. À la coupure elle-même, $k=0$.

### Q17
> [!INDICATION]
> Comparer des fréquences à une fréquence, ou des pulsations à une pulsation.

#### Solution

Les données donnent $\omega_p^2\simeq3{,}2\times10^{15}\,\mathrm{s^{-2}}$, donc $\omega_p\simeq5{,}6\times10^7\,\mathrm{rad\,s^{-1}}$. La fréquence correspondante est

$$\nu_p=\frac{\omega_p}{2\pi}\simeq8{,}9\,\mathrm{MHz}.$$

Même la plus basse des deux fréquences GPS, $1227{,}6\,\mathrm{MHz}$, est plus de cent fois supérieure à cette valeur. **Les deux bandes étroites sont bien dans le domaine de transparence.**

### Q18
> [!INDICATION]
> Suivre une phase constante dans le plan $(z,t)$. Distinguer le sens de déplacement de la valeur positive de la vitesse.

#### Solution

Avec $k>0$ et $\omega t+kz$ constant, $\mathrm dz/\mathrm dt=-\omega/k$. C'est bien un mouvement du satellite vers le capteur. En prenant la norme puis en remplaçant $k$ par sa valeur :

$$\boxed{V_\varphi=\frac{\omega}{k}=\frac{c}{\sqrt{1-\omega_p^2/\omega^2}}.}$$

Cette vitesse dépasse $c$, mais une crête d'une sinusoïde monochromatique ne marque pas l'arrivée du message GPS.

### Q19
> [!INDICATION]
> Un paquet étroit en fréquence résulte de la superposition de composantes voisines. Quelle pente de la courbe de dispersion commande le déplacement de leur enveloppe ?

#### Solution

Près de la pulsation porteuse, le développement au premier ordre de la relation de dispersion détermine la vitesse de l'enveloppe. En norme, c'est $\mathrm d\omega/\mathrm dk$. On dérive $\omega^2=\omega_p^2+c^2k^2$ sur la branche propagative :

$$\boxed{V_g=\frac{c^2k}{\omega}=c\sqrt{1-\frac{\omega_p^2}{\omega^2}}.}$$

L'enveloppe se déplace vers $-z$ et sa vitesse est inférieure à $c$. C'est cette vitesse qui intervient pour dater le paquet.

### Q20
> [!INDICATION]
> Placer d'abord la coupure et l'asymptote à haute fréquence, puis déterminer de quel côté de l'asymptote passe chaque courbe.

#### Solution

Voici l'allure des deux courbes en coordonnées réduites, avec $\omega/\omega_p$ en abscisse et $V/c$ en ordonnée.

```text
V/c
  ^
  |       :\  V_phi/c
  |       : \
  |       :  \____
  |       :       \___________________
1 | - - - : - - - - - - - - - - - - - -
  |       :      _____________________
  |       :   __/  V_g/c
  |       : _/
  |       :/
0 +-------o-----------------------------> omega/omega_p
  0       1
```

Au seuil de propagation, $V_\varphi/c$ diverge et $V_g/c$ tend vers 0. À l'abscisse 2, leurs ordonnées valent respectivement $2/\sqrt3$ et $\sqrt3/2$. La droite horizontale en pointillés représente leur asymptote commune.

Il n'y a pas de branche propagative à gauche de la coupure. À droite, le produit des deux ordonnées réduites vaut 1. Pour le GPS, l'abscisse est très grande : $1-V_g/c\simeq(\omega_p/\omega)^2/2$, de l'ordre de $1{,}6\times10^{-5}$ à $\nu_1$ et de $2{,}7\times10^{-5}$ à $\nu_2$. **Presque indiscernable sur le tracé, l'écart à $c$ n'est pas nécessairement négligeable sur un trajet de plusieurs centaines de kilomètres.**

### Q21
> [!INDICATION]
> Utiliser Maxwell-Faraday avec le signe de la phase effectivement donnée. Comparer ensuite les deux forces, non les seuls champs.

#### Solution

Pour ce champ plan, $\nabla\times\underline{\vec E}=ik\vec e_z\times\underline{\vec E}$. Maxwell-Faraday relie ce rotationnel à $-i\omega\underline{\vec B}$ :

$$\boxed{\underline{\vec B}=-\frac{k}{\omega}E_0e^{i(\omega t+kz)}\vec e_y.}$$

Le vecteur $\vec E\times\vec B$ est dirigé vers $-z$, conformément au sens de propagation.

Pour un électron de vitesse de norme $V$, la partie magnétique de la force de Lorentz est bornée par $eVB$. Le rapport à l'échelle $eE$ de la force électrique est au plus de l'ordre de $V/V_\varphi$. Puisque $V\ll c$ et que $V_\varphi\geq c$, **l'approximation faite en Q14 est justifiée**.

### Q22
> [!INDICATION]
> Comparer deux temps de parcours pour la même épaisseur. Identifier le petit paramètre grâce à Q17.

#### Solution

Au zénith, la longueur traversée est l'épaisseur radiale $d=800-80=720\,\mathrm{km}$. La différence entre le temps du paquet et celui de la lumière dans le vide est

$$\tau=\frac{d}{c}\left[\left(1-\frac{\omega_p^2}{\omega^2}\right)^{-1/2}-1\right].$$

Le rapport des pulsations est petit. En utilisant $(1-x)^{-1/2}=1+x/2+O(x^2)$ :

$$\boxed{\tau_{\text{zénith}}\simeq\frac{d}{2c}\frac{\omega_p^2}{\omega^2}.}$$

Le signe est positif. La dépendance en $1/\omega^2$ signifie que deux paquets de fréquences différentes ne subissent pas le même retard.

### Q23
> [!INDICATION]
> Dans une coupe passant par le centre de la Terre, tracer le rayon lumineux horizontal au capteur. Où se trouve l'angle droit ?

> [!INDICATION]
> Une fois la longueur obtenue, choisir parmi les deux fréquences celle qui maximise le retard.

#### Solution

Dans la géométrie demandée, la base de la couche est ramenée au rayon $R_T$ et son sommet est au rayon $R_T+d$. La visée sans réfraction est tangente au sol. Le centre de la Terre, le capteur et le point de sortie au sommet de la couche forment un triangle rectangle **au capteur**. Son hypoténuse vaut $R_T+d$. D'où la longueur traversée :

$$\ell=\sqrt{(R_T+d)^2-R_T^2}\simeq3{,}12\times10^6\,\mathrm m.$$

On conserve le calcul de Q22 en remplaçant $d$ par $\ell$. La longueur oblique est maximale à l'horizon ; pour cette longueur, le facteur dispersif est le plus grand à la fréquence la plus basse. Ainsi

$$\boxed{\tau_{\max}\simeq\frac{\ell}{2c}\left(\frac{\omega_p}{2\pi\nu_2}\right)^2\simeq2{,}8\times10^{-7}\,\mathrm s.}$$

> [!PIEGE]
> La couche n'est ni traversée sur son diamètre, ni sur une distance infinie comme le prédirait un modèle plan à incidence rasante. La courbure terrestre fixe la longueur oblique.

### Q24
> [!INDICATION]
> Écrire ce que ferait le récepteur du temps de vol mesuré si sa règle de conversion était celle du vide.

#### Solution

Dans le modèle où le seul excès de temps est ionosphérique, une distance géométrique $R$ conduit au temps $R/c+\tau$. En multipliant ce temps par $c$, le récepteur déduit une distance apparente trop grande de

$$\boxed{\Delta R=c\tau.}$$

Il se localise à partir de sphères dont les rayons sont donc erronés. Le facteur DOP représente la manière dont la géométrie des visées traduit l'erreur de distance en erreur de position au sol. Le biais sur la distance au satellite est positif ; cela ne fixe pas le signe de l'erreur **le long de la route**.

### Q25
> [!INDICATION]
> Faire séparément la conversion temps–distance et la conversion distance satellite–déplacement au sol.

> [!INDICATION]
> Avant d'utiliser la formule d'une loi uniforme, décider si la variable désigne une distance positive ou une erreur de coordonnée signée.

#### Solution

L'excès de distance maximal du modèle vaut environ $c\tau_{\max}=83\,\mathrm m$. Le plus grand DOP, lu sur la figure 8 vers 11 h, vaut $G\simeq1{,}10$. On obtient le décalage maximal au sol

$$B=Gc\tau_{\max}\simeq91\,\mathrm m.$$

Pour exploiter un tronçon orienté, on peut adopter le modèle de type B dans lequel l'erreur de coordonnée est uniforme sur $[-B,B]$. La largeur de l'intervalle est $2B$ ; l'incertitude-type vaut

$$\boxed{u_x=\frac{B}{\sqrt3}\simeq53\,\mathrm m.}$$

Si l'on modélise le **module** du décalage par une loi uniforme sur $[0,B]$, sa moyenne vaut $B/2$. Son incertitude-type vaut $B/(2\sqrt3)$, soit environ $26\,\mathrm m$.

### Q26
> [!INDICATION]
> Une erreur de position peut faire déclencher le chronométrage trop tôt ou trop tard. Considérer le début **et** la fin du tronçon.

> [!INDICATION]
> Vérifier ce qui se passerait si les deux positions étaient décalées exactement de la même quantité.

#### Solution

Notons $e_1,e_2$ les erreurs de position signées aux deux passages. À vitesse constante, le décalage de la durée est, au signe près, $(e_2-e_1)/v$. Si les erreurs sont indépendantes et d'incertitude $u_x$, cette durée a pour incertitude-type $\sqrt2\,u_x/v$. Le calcul $v=L'/T$ transmet au premier ordre la même incertitude **relative** que celle de $T$ :

$$\boxed{\frac{u(v)}{v}\simeq\frac{\sqrt2\,u_x}{L'}.}$$

Avec le modèle signé et la valeur de Q25, on trouve environ $1{,}5\,\%$, soit près de $0{,}28\,\mathrm{m\,s^{-1}}$ sur un essai classique. Si les deux erreurs longitudinales indépendantes étaient uniformes sur $[0,B]$, l'incertitude sur leur différence serait deux fois plus petite, soit environ $0{,}74\,\%$ en relatif. Ces estimations restent de l'ordre du pour cent.

Pour comparer des grandeurs de même nature, la répétabilité **d'un essai** vaut $0{,}114/18{,}526\simeq0{,}62\,\%$. On ne peut donc pas écarter par principe le défaut de localisation. Il s'agit toutefois d'un scénario haut : le satellite n'est pas toujours à l'horizon et les erreurs de début et de fin peuvent être corrélées. En particulier, une translation commune s'annule dans la différence. Le calcul ne démontre pas que les deux séries de casques, séparées d'environ 4 %, sont indiscernables.

## Partie II — Du casque goutte d’eau au casque flux d’air

On change de référentiel de description : l'obstacle est fixe, l'air arrive à la vitesse $v_0\vec e_x$. La pression se calcule d'abord dans l'écoulement **extérieur**. La vitesse au contact du solide sera différente selon que l'on néglige ou non la viscosité.

### II.A — Modélisation du flux d’air autour du cycliste

### Q27
> [!INDICATION]
> Associer à chacune des propriétés « irrotationnel » et « incompressible » l'opérateur vectoriel qui s'annule.

#### Solution

L'irrotationnalité signifie $\nabla\times\vec v_e=\vec0$. Elle permet de chercher localement $\vec v_e$ comme le gradient d'un potentiel scalaire $\varphi$. Pour un potentiel univoque sur tout l'extérieur du cylindre, il faut aussi que la circulation autour de l'obstacle soit nulle : on considère ici l'écoulement sans circulation décrit par le potentiel admis.

Par incompressibilité, $\nabla\cdot\vec v_e=0$. En remplaçant la vitesse par son gradient potentiel :

$$\boxed{\nabla\cdot(\nabla\varphi)=\Delta\varphi=0.}$$

> [!METHODE]
> Les deux hypothèses n'ont pas le même rôle : l'une introduit la fonction inconnue ; l'autre fournit l'équation qui la détermine.

### Q28
> [!INDICATION]
> Chercher une fonction dont la dérivée par rapport à $x$ est constante et dont les deux autres dérivées sont nulles.

#### Solution

À grande distance en amont, les composantes de vitesse sont $(v_0,0,0)$. On peut donc intégrer $\nabla\varphi=v_0\vec e_x$ en $\varphi=v_0x+C$. Le choix de la constante n'influence pas le champ. Avec $C=0$, les équipotentielles sont les plans $x=\mathrm{constante}$.

Une ligne de courant est partout tangente à la vitesse : ici elle a $y$ et $z$ constants et s'oriente vers $+x$. **Les lignes de courant rectilignes coupent orthogonalement les plans équipotentiels.**

### Q29
> [!INDICATION]
> Ne pas chercher la constante à la paroi. Regarder quel terme du potentiel subsiste à grande distance.

#### Solution

Le potentiel donné est la somme de $\gamma r\cos\theta$ et de $\gamma a^2\cos\theta/r$. Le second terme disparaît à grande distance, tandis que le premier est $\gamma x$. Le champ de vitesse tend donc vers $\gamma\vec e_x$. La condition amont de Q28 impose

$$\boxed{\gamma=v_0.}$$

La dimension de $\gamma$ est bien celle d'une vitesse : le potentiel des vitesses a pour unité $\mathrm{m^2\,s^{-1}}$.

### Q30
> [!INDICATION]
> Pour la composante tangentielle, dériver par rapport à une distance d'arc, pas seulement par rapport à un angle.

#### Solution

En coordonnées polaires, la composante radiale est $\partial_r\varphi$ et la composante orthoradiale est $\partial_\theta\varphi/r$. Avec le potentiel $v_0(r+a^2/r)\cos\theta$ :

$$\begin{aligned}
v_{er}&=v_0\left(1-\frac{a^2}{r^2}\right)\cos\theta,\\
v_{e\theta}&=-v_0\left(1+\frac{a^2}{r^2}\right)\sin\theta.
\end{aligned}$$

À l'infini, on retrouve les composantes $v_0\cos\theta$ et $-v_0\sin\theta$ du même vecteur uniforme. C'est un contrôle à la fois du signe et du facteur $1/r$.

### Q31
> [!INDICATION]
> Distinguer la traversée d'une paroi et le glissement le long de cette paroi.

#### Solution

En $r=a$, le facteur $1-a^2/r^2$ s'annule ; il n'y a donc aucun débit à travers la surface solide. La vitesse tangentielle y vaut $-2v_0\sin\theta$. Elle ne s'annule qu'aux points d'arrêt amont et aval.

**L'imperméabilité est respectée.** La vitesse tangentielle non nulle ailleurs ne viole aucune condition du modèle parfait. C'est précisément pour raccorder ce champ à un air visqueux adhérant à la paroi qu'il faudra introduire une couche limite.

### Q32
> [!INDICATION]
> Partir de Navier-Stokes, enlever les termes exclus par les hypothèses et réécrire l'accélération convective.

> [!INDICATION]
> Pour obtenir une constante commune à toutes les lignes de courant, établir qu'un gradient est nul.

#### Solution

La stationnarité supprime l'accélération locale, le modèle parfait supprime le terme visqueux et la pesanteur est négligée. Il reste l'équation d'Euler :

$$\rho(\vec v_e\cdot\nabla)\vec v_e=-\nabla p_e.$$

L'identité du formulaire décompose le membre convectif en un gradient d'énergie cinétique massique et un terme contenant le rotationnel. Ce dernier est nul. Avec $\rho$ uniforme, il vient

$$\nabla\left(\frac{v_e^2}{2}+\frac{p_e}{\rho}\right)=\vec0.$$

L'écoulement extérieur étant d'un seul tenant, la valeur est partout la même et s'évalue en amont :

$$\boxed{\frac{p_e}{\rho}+\frac{v_e^2}{2}=\frac{p_0}{\rho}+\frac{v_0^2}{2}.}$$

> [!PIEGE]
> La forme usuelle de Bernoulli le long d'une ligne de courant ne suffit pas, à elle seule, à affirmer l'uniformité de la constante. L'irrotationnalité apporte ici cette information.

### Q33
> [!INDICATION]
> Suivre un tube de courant qui contourne l'obstacle. Vérifier l'interprétation du resserrement des lignes à l'aide de la vitesse calculée sur le cylindre.

#### Solution

Sur la figure 12, les tubes de courant proches de la paroi se resserrent de l'amont au maître-couple, puis s'élargissent en aval. Par conservation du débit, la vitesse augmente donc, puis diminue. Sur la surface, sa norme est $2v_0|\sin\theta|$. Elle passe de 0 à $2v_0$ du point d'arrêt amont au sommet, puis revient à 0 au point d'arrêt aval. Bernoulli donne le profil de pression :

$$p_e(a,\theta)=p_0+\frac{\rho v_0^2}{2}(1-4\sin^2\theta).$$

Dans le sens de l'écoulement le long de la paroi, **la pression diminue pour $x<0$ et remonte pour $x>0$**. On retrouve cette évolution sur les deux côtés du cylindre. La symétrie amont–aval de cette pression explique aussi pourquoi ce modèle extérieur seul ne rend pas compte d'une traînée de pression nette.

### II.B — Comportement de la couche limite

**II.B.1) Couche limite le long de la paroi**

On note $u=v_{x'}$ la vitesse tangentielle et $w=v_{y'}$ la vitesse normale. Les questions Q34–Q37 comparent deux distances de transport de quantité de mouvement ; elles ne supposent pas que la diffusion est rapide à l'échelle de tout le cycliste.

### Q34
> [!INDICATION]
> Dans le modèle unidirectionnel proposé, développer $(\vec v\cdot\nabla)\vec v$ avant de décider si le terme doit être estimé ou s'il est nul.

#### Solution

On a $\vec v=u(y',t)\vec e_{x'}$. Ainsi $u\partial_{x'}u=0$ par indépendance en $x'$, et $w\partial_{y'}u=0$ puisque $w=0$. Il n'y a ni force volumique ni gradient de pression. En revanche, $u$ peut varier avec le temps et avec la distance à la paroi. La projection longitudinale de Navier-Stokes donne

$$\rho\,\partial_tu=\eta\,\partial_{y'}^2u.$$

Les opérateurs demandés sont donc $F=\partial_t$ et $G=\partial_{y'}^2$. Le coefficient de diffusion est

$$\boxed{D=\nu=\frac{\eta}{\rho}\simeq1{,}47\times10^{-5}\,\mathrm{m^2\,s^{-1}}.}$$

C'est la **viscosité cinématique**. La viscosité dynamique $\eta$, elle, n'a pas les dimensions d'une diffusivité.

### Q35
> [!INDICATION]
> Faire d'abord la comparaison sur une même distance $\ell$. Pour la diffusion, utiliser les dimensions de la diffusivité.

#### Solution

Dans l'équation de Q34, une variation de vitesse d'échelle $U$ en un temps $\tau$ donne un terme $U/\tau$. Si la distance de diffusion est $\ell$, le terme de droite est d'ordre $\nu U/\ell^2$. On en déduit $\tau_{\rm diff}(\ell)\sim\ell^2/\nu$.

Le transport par convection à la vitesse $U$ sur la même distance demande $\tau_{\rm conv}(\ell)\sim\ell/U$. Par conséquent,

$$\boxed{\frac{\tau_{\rm diff}(\ell)}{\tau_{\rm conv}(\ell)}\sim Re_\ell.}$$

Un grand Reynolds indique que le fluide est transporté sur $\ell$ avant que la diffusion visqueuse ait uniformisé la vitesse sur cette même longueur. Cela n'empêche pas la diffusion de modifier fortement la vitesse **sur une distance plus courte** à partir de la paroi.

### Q36
> [!INDICATION]
> Cette fois, attribuer à chaque mécanisme sa propre distance : combien de temps un élément de fluide reste-t-il au voisinage de l'obstacle ?

#### Solution

Pendant le parcours longitudinal de longueur $L$, de durée caractéristique $L/U$, la viscosité propage transversalement l'effet du freinage pariétal. Si la profondeur atteinte est $\delta$, son temps de diffusion est $\delta^2/\nu$. L'égalité en ordre de grandeur donne

$$\delta^2\sim\frac{\nu L}{U}.$$

En divisant par $L^2$ et en utilisant le nombre de Reynolds fondé sur la vitesse extérieure :

$$\boxed{\frac{\delta}{L}\sim\frac{1}{\sqrt{Re}}.}$$

La coexistence d'un écoulement presque parfait à grande échelle et d'une région dominée par les gradients visqueux devient ainsi possible à grand $Re$.

### Q37
> [!INDICATION]
> Réutiliser la même longueur caractéristique qu'en Q1 ; il s'agit d'un ordre de grandeur, pas d'une épaisseur mesurée à une abscisse précise.

#### Solution

Pour $L\sim1\,\mathrm m$ et $Re\simeq7{,}6\times10^5$, le rapport $1/\sqrt{Re}$ vaut environ $1{,}1\times10^{-3}$. On en déduit

$$\boxed{\delta\sim10^{-3}\,\mathrm m.}$$

Il s'agit d'une épaisseur **millimétrique**, à un facteur numérique près. Le raisonnement ne fournit ni une constante universelle ni une loi d'épaisseur pour une couche turbulente.

### Q38
> [!INDICATION]
> Une dérivée fait intervenir l'inverse de la longueur caractéristique de variation. Utiliser aussi l'incompressibilité pour comparer les deux composantes de vitesse.

#### Solution

Avec $\epsilon=\delta/L\sim10^{-3}$, la couche est bien mince : c'est l'hypothèse (1).

Pour (2), la continuité donne $\partial_{y'}w=-\partial_{x'}u$. En ordre de grandeur, $w$ varie donc entre la paroi et le bord d'une quantité de l'ordre de $\delta U/L$. Comme $w=0$ au mur, sa valeur caractéristique est de l'ordre de $\epsilon U$, bien plus petite que $U$.

Pour (3), $u$ varie de l'ordre de $U$ entre la paroi et le bord. Ses échelles de dérivées vérifient

$$\begin{aligned}
\frac{U/L}{U/\delta}&=\epsilon,\\
\frac{U/L^2}{U/\delta^2}&=\epsilon^2.
\end{aligned}$$

Les gradients transversaux dominent donc nettement. **Ce sont des comparaisons d'échelles**, non des inégalités strictes en chaque point où une dérivée pourrait s'annuler. Il ne faut pas les prolonger à la zone de recirculation.

**II.B.2) Décollement de la couche limite**

### Q39
> [!INDICATION]
> Écrire l'équation longitudinale au point particulier $y'=0$. Quelles quantités y sont identiquement nulles, même si leurs dérivées normales ne le sont pas ?

#### Solution

Dans le repère local, l'équation stationnaire projetée est

$$\rho(u\partial_{x'}u+w\partial_{y'}u)=-\partial_{x'}p+\eta(\partial_{x'}^2u+\partial_{y'}^2u).$$

L'adhérence et l'imperméabilité sur la paroi fixe donnent $u=w=0$ à $y'=0$ ; tout le membre de gauche s'y annule. De plus, la fonction $x'\mapsto u(x',0)$ est identiquement nulle. Sa dérivée seconde longitudinale est donc nulle à la paroi, indépendamment même de l'approximation de couche mince. Il reste

$$\boxed{\partial_{x'}p(x',0)=\eta\,\partial_{y'}^2u(x',0).}$$

> [!PIEGE]
> L'adhérence impose la **valeur** de $u$, non sa dérivée normale. La dérivée première normale gouverne le frottement ; la dérivée seconde normale intervient ici dans le gradient de pression.

### Q40
> [!INDICATION]
> Sur un profil, comparer les accroissements de vitesse entre trois hauteurs voisines également espacées à partir du mur. Ne pas confondre la pente et sa variation.

> [!INDICATION]
> Au seuil de reflux, considérer la forme d'un profil dont la pente au mur vient de s'annuler mais dont la vitesse est encore positive au-dessus.

#### Solution

Pour chaque station $i=A,B,C$, la quantité à lire est la courbure **au mur** du graphe de $u_i(y')$. Par exemple, pour une petite hauteur $h$, le signe est donné en première approximation par celui de $u_i(2h)-2u_i(h)$, car $u_i(0)=0$. On compare ainsi les gains de vitesse entre deux hauteurs successives. Sur la figure 13, la lecture et le résultat de Q39 donnent :

- En $A$, les accroissements diminuent dès le mur. La courbure et le gradient de pression sont **négatifs**.
- En $B$, le profil est approximativement rectiligne près du mur. Le gradient est **nul à la précision du schéma**.
- En $C$, les accroissements augmentent près du mur. La courbure et le gradient de pression sont **positifs**.

Avec un gradient positif, la force de pression freine le fluide dans le sens longitudinal. Le fluide proche de la paroi, déjà lent, est le premier susceptible de refluer. Au point de décollement $C$, la pente $\partial_{y'}u|_0$ s'annule. Le profil repart vers les vitesses positives au-dessus avec une courbure positive dans le cas non dégénéré. **Le mécanisme de décollement étudié nécessite un gradient adverse.** Un profil peut déjà subir un tel gradient alors que sa pente au mur reste positive et qu'il est encore attaché.

### Q41
> [!INDICATION]
> Parcourir le demi-cylindre des épaules vers l'aval. Combiner l'information sur la pression extérieure avec la condition nécessaire, et non suffisante, de Q40.

#### Solution

De $M$ à $N$, on va du point d'arrêt amont à la section où la vitesse extérieure est maximale. La pression diminue dans le sens de $x'$ : la force de pression est motrice et le gradient ne répond pas à la condition de décollement. De $N$ à $P$, la vitesse extérieure diminue et la pression remonte. Tant que la couche est attachée, ce gradient extérieur est aussi celui que subit le fluide près du mur.

**Seule la portion $NP$ présente le gradient adverse permettant le décollement.** Cela ne place pas le point de séparation en $N$ : il faut encore que la contrainte de frottement atteigne zéro.

### Q42
> [!INDICATION]
> Calculer sur une même section le débit réel et le débit qu'il y aurait si la vitesse était uniforme jusqu'au mur.

#### Solution

À $x'$ fixé, une bande de hauteur $\mathrm dy'$ et de largeur $L_t$ transporte le débit $\rho uL_t\,\mathrm dy'$. Dans l'écoulement de comparaison, elle transporterait $\rho v_eL_t\,\mathrm dy'$. Le débit manquant est donc

$$\Delta D_m=\rho L_t\int_0^{\delta}(v_e-u)\,\mathrm dy'.$$

Par définition, c'est aussi le débit qui passerait à vitesse $v_e$ dans une bande de hauteur $\delta^*$. Comme $v_e$ ne varie pas avec $y'$ dans cette comparaison, on peut diviser par $\rho L_t v_e$ :

$$\boxed{\delta^*(x')=\int_0^{\delta(x')}\left(1-\frac{u(x',y')}{v_e(x')}\right)\mathrm dy'.}$$

L'intégrande est sans dimension, ce qui donne bien une longueur. C'est la composante **longitudinale** qui intervient dans un débit à travers la section droite.

### Q43
> [!INDICATION]
> Partir du débit sans ralentissement, puis retrancher le débit perdu, et non la totalité de la couche limite.

#### Solution

Sans ralentissement, le débit sur la section physique serait $\rho L_t v_e\delta$. La perte calculée en Q42 est $\rho L_t v_e\delta^*$. On en déduit

$$\boxed{D_m=\rho L_t v_e(\delta-\delta^*).}$$

On pourrait obtenir ce même débit en faisant circuler l'air à $v_e$ entre $y'=\delta^*$ et $y'=\delta$. D'où l'image de la paroi **déplacée** vers le fluide.

Pour un profil compris entre $0$ et $v_e$, l'épaisseur de déplacement est comprise entre $0$ et $\delta$ ; ce n'est pas l'épaisseur totale de la zone ralentie.

### Q44
> [!INDICATION]
> Commencer par le bilan de masse. La différence entre le débit aval et le débit amont indique quelle masse est entrée par le dessus.

> [!INDICATION]
> Pour la quantité de mouvement, cette entrée supérieure transporte la vitesse du bord. Pour les pressions, ne pas oublier que le bord supérieur est incliné.

#### Solution

Notons $s=x'$, $U(s)=v_e(s)$, $h=\delta-\delta^*$ et utilisons une prime pour $\mathrm d/\mathrm ds$. Définissons deux **flux par unité de largeur** :

$$\begin{aligned}
q(s)&=\rho U h,\\
j(s)&=\rho U^2(h-\theta).
\end{aligned}$$

Le premier est le résultat de Q43 ; le second provient de la quantité de mouvement entrante donnée dans le sujet, divisée par $L_t\,\mathrm dt$.

**1. Masse.** Le contenu du volume de contrôle est stationnaire. Les masses entrées par $AB$ et $BC$ doivent donc totaliser celle qui sort par $CD$. Au premier ordre :

$$\mathrm dm_{e,\rm sup}=L_t\,[q(s+\mathrm ds)-q(s)]\,\mathrm dt\simeq L_t q'\,\mathrm ds\,\mathrm dt.$$

**2. Quantité de mouvement.** Le contenu commun du volume de contrôle ne contribue pas à la variation entre les deux instants. Il reste la quantité de mouvement sortante, moins les **deux** contributions entrantes. Sur le dessus, la vitesse longitudinale vaut $U$ à l'ordre utile. Après division par $\mathrm dt$ :

$$\frac{\mathrm dP_{\text{fermé}}}{\mathrm dt}=L_t(j'-Uq')\,\mathrm ds.$$

**3. Forces.** La pression agit vers l'aval sur $AB$ et vers l'amont sur $CD$. Leur résultante est $-L_t(p\delta)'\,\mathrm ds$. Sur $BC$, la composante donnée dans l'énoncé vaut $+L_t p\delta'\,\mathrm ds$. Elle annule exactement la partie due au changement de hauteur des sections droites.

Il reste la force de pression $-L_t\delta p'\,\mathrm ds$ et le frottement pariétal $-L_t\tau_w\,\mathrm ds$.

Le théorème de la quantité de mouvement appliqué au système fermé, puis la division par $L_t\,\mathrm ds$, donnent

$$\boxed{\big[\rho U^2(\delta-\delta^*-\theta)\big]'-U\big[\rho U(\delta-\delta^*)\big]'=-\delta p'-\tau_w.}$$

> [!METHODE]
> Quand la frontière d'une couche s'élargit, ce n'est pas nécessairement une ligne de courant. Écrire le bilan de masse avant celui de quantité de mouvement évite de perdre le terme d'entrée latérale.

### Q45
> [!INDICATION]
> Développer les deux dérivées de Q44 en gardant groupée la hauteur utile $h$. Utiliser Bernoulli seulement là où il est applicable.

#### Solution

Puisque $p$ est uniforme en $y'$ et se raccorde à $p_e$, le gradient qui, en Q39, imposait la courbure du profil au mur est $p'=p_e'$. On peut calculer **dans le fluide extérieur** sa valeur par Bernoulli : $p'=-\rho UU'$. On n'applique pas Bernoulli le long d'une ligne de courant visqueuse près du mur.

Développons maintenant le membre des flux pour $\rho$ constante :

$$\begin{aligned}
j'&=\rho\big[2UU'(h-\theta)+U^2(h'-\theta')\big],\\
Uq'&=\rho\big[UU'h+U^2h'\big],\\
j'-Uq'&=\rho UU'(h-2\theta)-\rho U^2\theta'.
\end{aligned}$$

D'après Q44, cette différence vaut $\rho\delta UU'-\tau_w$. En isolant $\tau_w$ apparaît $\delta-h=\delta^*$. Finalement :

$$\boxed{\frac{\tau_w}{\rho U^2}=\theta'+\frac{U'}{U}(\delta^*+2\theta).}$$

À vitesse extérieure constante, on obtiendrait $\tau_w=\rho U^2\theta'$ : un frottement positif va alors de pair avec une croissance de l'épaisseur de quantité de mouvement. C'est un contrôle du signe.

**Résolution de l'équation de Von Karman**

### Q46
> [!INDICATION]
> Traduire d'abord le critère physique de décollement en une lecture du tableau 3. Il n'est pas nécessaire de reconstruire les fonctions empiriques.

> [!INDICATION]
> Calculer la dérivée de la vitesse extérieure réduite séparément sur chacun des deux intervalles.

#### Solution

Notons $X=x'/L$. Pour $U$ et $\theta$ non nuls, l'annulation de $\tau_w$ entraîne celle de $S=\tau_w\theta/(\eta U)$. Le tableau donne **$\lambda_{\text{déc}}=-0{,}0820$**. On utilise alors directement la définition

$$\lambda=Re\left(\frac{\theta}{L}\right)^2\frac{\mathrm d(U/v_0)}{\mathrm dX}.$$

Sur la première portion, la dérivée est $19$ ; ainsi $\lambda=0{,}0039\times19=0{,}0741$. Ce n'est pas la branche de séparation : la vitesse extérieure y augmente. Sur la seconde, la dérivée est $-1$. Le facteur $Re$ se simplifie avec celui de la loi de $\theta^2$ et l'équation à résoudre est

$$0{,}075\left(\frac{49{,}522}{(2-X)^6}-1\right)=0{,}0820.$$

Comme $2-X$ est positif dans le domaine, on prend la racine sixième positive :

$$\boxed{X_{\text{déc}}=2-\left(\frac{49{,}522}{1+0{,}0820/0{,}075}\right)^{1/6}\simeq0{,}306.}$$

La valeur est bien comprise entre $0{,}1$ et $1$, ce qui vérifie après coup l'usage de la seconde loi. Le point se situe à environ **31 % de la longueur du dos à partir des épaules**, donc avant la fin du premier tiers.

### Q47
> [!INDICATION]
> Quel fluide est sur le point de refluer : celui du courant extérieur ou celui qui a été ralenti au contact du dos ? Examiner ce que lui apporte le jet.

#### Solution

Le fluide près du dos a perdu de la quantité de mouvement par frottement. Si la pression augmente vers l'aval, il peut s'immobiliser puis repartir en sens inverse, alors que l'écoulement extérieur continue d'avancer. C'est ce qui alimente la zone de recirculation.

Le casque prélève de l'air en amont et l'injecte à vitesse élevée **dans le sens de l'écoulement le long du dos**. Par entraînement, le jet augmente la quantité de mouvement tangentielle de la couche ralentie. Celle-ci résiste plus longtemps à la montée de pression : **le décollement est repoussé vers l'aval**. La réduction du sillage et des pertes mécaniques qui lui sont associées peut alors diminuer la traînée de pression. Le casque ne crée pas d'énergie ; l'intérêt est d'utiliser une partie du flux incident pour éviter un sillage large.

### Q48
> [!INDICATION]
> Fixer le matériel à celui de 2016 dans les deux termes de la comparaison. La seule variable que l'on change dans ce calcul fictif est la vitesse exigée.

> [!INDICATION]
> Convertir les deux chronos en secondes. La puissance aérodynamique dépend du cube de la vitesse, et non du carré comme la force.

#### Solution

À défaut de profils de vitesse et de vent, on remplace chaque parcours par un trajet uniforme en air calme. Pour $D=180000\,\mathrm m$ :

| Année | Durée (s) | Vitesse $D/t$ ($\mathrm{m\,s^{-1}}$) |
|---|---:|---:|
| 2016 | 16669 | 10,80 |
| 2017 | 16133 | 11,16 |

Avec la même surface de traînée $A_{16}=0{,}25\,\mathrm{m^2}$, la puissance aérodynamique à fournir est $\rho A_{16}U^3/2$. Aux deux vitesses, elle vaut environ $193$ et $213\,\mathrm W$. La différence est

$$\boxed{\Delta\mathcal P_{\text{aéro}}=\frac{\rho A_{16}}{2}(U_{17}^3-U_{16}^3)\simeq20\,\mathrm W.}$$

Si l'on compte aussi le roulement avec les paramètres du formulaire sur du plat, la force correspondante reste constante mais sa puissance change. Le supplément est $\mu_r mg(U_{17}-U_{16})\simeq1{,}8\,\mathrm W$, portant le total à environ $22\,\mathrm W$ dans cette variante.

**Comparaison :** on retrouve une vingtaine de watts, du même ordre que les $24\pm11\,\mathrm W$ de Q13, mais pas pour la même vitesse ni le même changement de casque. Les deux temps de course donnent une estimation sous hypothèse d'effort et de conditions comparables ; ils n'isolent pas expérimentalement l'effet du casque. En particulier, si la vitesse varie beaucoup sur le parcours, le cube de sa moyenne n'est pas la moyenne de son cube.

## Bilan

Trois distinctions permettent de refaire l'essentiel de cette épreuve :

1. **Plateau, moyenne, incertitude.** Un plateau asymptotique demande une tolérance ; la distance d'établissement est une intégrale. L'écart-type d'un essai, celui d'une moyenne et la précision d'un calcul Monte-Carlo répondent à trois questions différentes.
2. **Phase, paquet, position.** La dispersion du plasma détermine la vitesse de groupe du signal. Le retard devient une erreur de distance par multiplication par $c$, puis une erreur de position par la géométrie. Pour chronométrer un tronçon, c'est la *différence* entre deux erreurs de position qui importe.
3. **Courant extérieur, couche visqueuse, sillage.** Bernoulli extérieur fournit le gradient de pression ; la viscosité règle le profil intérieur. Un gradient adverse rend le décollement possible, mais c'est l'annulation du frottement pariétal qui le localise. Un jet tangent peut retarder cette séparation sans supprimer la viscosité.

Le résultat commun aux deux comparaisons est un **ordre de grandeur de quelques dizaines de watts**, non une attribution certaine d'une victoire au choix d'un casque.
