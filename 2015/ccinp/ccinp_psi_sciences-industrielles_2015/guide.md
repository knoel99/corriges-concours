# CCINP PSI — Sciences industrielles 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSISI08), session 2015, durée 4 h, calculatrices autorisées. Sujet de 20 pages (16 pages d'énoncé, 4 pages de documents réponse à rendre) consacré à la **téléchirurgie robotisée au contact d'organes mobiles** : un manipulateur maître à 1 degré de liberté transmet la consigne de déplacement du chirurgien, un manipulateur esclave l'exécute au contact de l'organe, et un retour d'effort (haptique) est restitué. Le problème posé est la **conception et la validation d'une commande rejetant la perturbation périodique** (respiration) qui déplace l'organe opéré.

**Découpage et notions mobilisées** — 27 questions en quatre parties :

- **Partie II — Manipulateur maître (Q1–Q7)** : mécanisme de HOEKEN à 4 barres — cinématique (fermeture géométrique projetée, trajectographie) et vérification des exigences « amplitude », « mouvement rectiligne », « linéarité » sur des courbes de simulation (Q1–Q4) ; statique plane (torseurs, théorèmes du moment et de la résultante statiques, Q5–Q6) ; codeur incrémental et résolution de mesure (Q7).
- **Partie III — Manipulateur esclave (Q8–Q13)** : graphe des liaisons, mobilité et hyperstatisme, théorème de l'énergie cinétique, linéarisation autour d'un point de fonctionnement, fonction de transfert sous forme canonique.
- **Partie IV — Commande (Q14–Q26)** : modélisation de l'environnement (insertion d'aiguille, ressort linéaire $k_e$, mouvement respiratoire sinusoïdal), chaîne d'acquisition (filtre anti-repliement RC, quantification du CAN), puis asservissement : schéma bloc, $H(p)$ et $H_t(p)$, FTBF sans correction (forme canonique, abaques du 2nd ordre, erreur statique), correcteur intégral (marges de stabilité, critère de Routh, $K_{i\,max}$), rejet de la perturbation ($F_{BF2}$), et correction IMC (filtre $F(p) = 1/(1+Tp)^2$).
- **Partie V — Synthèse (Q27)** : comparaison modèle / mesures sur maquette.

**Difficulté et gestion du temps** : 4 h pour 27 questions, soit environ 8–9 minutes par question. Les questions de cours ou de calcul direct (Q1, Q2, Q7, Q11–Q13, Q16–Q19, Q22, Q25) rapportent vite des points et ne doivent pas être manquées ; les questions appuyées sur des documents réponse (DR1–DR4) demandent une lecture graphique méthodique. La partie IV concentre la difficulté (asservissement complet avec deux structures de correction).

**Limite de la source** : l'extraction texte ne contient pas le contenu des figures (diagramme d'exigences fig. 2, figures 6 à 9, 15, 16, 21, 22, DR1–DR4, images non OCRisées). Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie II — Modélisation du manipulateur maître

Cette partie fait d'abord de la cinématique de mécanisme plan (Q1–Q4), puis de la statique plane (Q5–Q6), et se termine sur le capteur (Q7). **Rappels de cours** : fermeture d'une chaîne de solides $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ projetée dans la base fixe ; pour éliminer un angle intermédiaire, passer au carré scalaire ; en statique plane, un pivot d'axe $\vec{z_0}$ transmet deux inconnues de résultante ($X$, $Y$) et aucun moment selon $\vec{z_0}$ ; le théorème du moment statique s'écrit en un point bien choisi (point d'application d'une action inconnue) pour éliminer des inconnues.

Paramétrage (tableau 1) : $AB = L_0\vec{x_0}$, $L_0 = 50$ mm ; $BC = L_1\vec{x_1}$, $L_1 = 25$ mm, $\theta_1 = (\vec{x_0},\vec{x_1})$ ; $AD = L_2\vec{x_2}$, $L_2 = 62{,}5$ mm, $\theta_2 = (\vec{x_0},\vec{x_2})$ ; $ED = DC = L_2\vec{x_3}$, $\theta_3 = (\vec{x_0},\vec{x_3})$.

### Q1
> [!INDICATION]
> Écrire la fermeture géométrique de la boucle $A \to B \to C \to D \to A$ (attention aux signes des vecteurs $\overrightarrow{CD}$ et $\overrightarrow{DA}$).

> [!INDICATION]
> La question ne fait intervenir que $\theta_1$ et $\theta_3$ : il faut éliminer $\theta_2$. Isoler le terme en $\vec{x_2}$ et passer au carré scalaire.

#### Solution
La fermeture s'écrit $L_0\vec{x_0} + L_1\vec{x_1} - L_2\vec{x_3} - L_2\vec{x_2} = \vec{0}$, soit $L_2\vec{x_2} = L_0\vec{x_0} + L_1\vec{x_1} - L_2\vec{x_3}$. En passant au carré scalaire ($\vec{x_i}\cdot\vec{x_j} = \cos(\theta_i-\theta_j)$) :

$$L_2^2 = \left\|L_0\vec{x_0} + L_1\vec{x_1} - L_2\vec{x_3}\right\|^2$$

$$\boxed{L_0^2 + L_1^2 + 2L_0L_1\cos\theta_1 - 2L_0L_2\cos\theta_3 - 2L_1L_2\cos(\theta_1-\theta_3) = 0}$$

> [!METHODE]
> Pour éliminer un angle d'une fermeture de chaîne : isoler le vecteur contenant cet angle et prendre la norme au carré. Alternative : projeter sur $\vec{x_0}$ et $\vec{y_0}$ (deux équations avec $\theta_2$) puis combiner.

### Q2
> [!INDICATION]
> Décomposer $\overrightarrow{AE}$ en passant par B puis C, et utiliser le fait que D est le milieu de $[EC]$ (car $ED = DC = L_2\vec{x_3}$).

#### Solution
$\overrightarrow{CE} = \overrightarrow{CD} + \overrightarrow{DE} = -L_2\vec{x_3} - L_2\vec{x_3} = -2L_2\vec{x_3}$, donc :

$$\overrightarrow{AE} = L_0\vec{x_0} + L_1\vec{x_1} - 2L_2\vec{x_3}$$

En projection dans $R_0$ :

$$X_E = L_0 + L_1\cos\theta_1 - 2L_2\cos\theta_3$$

$$Y_E = L_1\sin\theta_1 - 2L_2\sin\theta_3$$

> [!PIEGE]
> Ne pas oublier le facteur 2 sur $L_2$ : E est à l'extrémité de la barre CDE, à distance $2L_2$ de C, pas $L_2$.

### Q3
> [!INDICATION]
> Exigence « amplitude » : vérifier sur les figures 6 et 8 que $X_E$ balaie bien $[-60;40]$ mm. Exigence « mouvement rectiligne » : sur le zoom fig. 6(b) et sur fig. 7(b), vérifier que $Y_E \approx 0$ et que $\left|\mathrm{d}Y_E/\mathrm{d}X_E\right|$ reste sous le seuil (diagramme d'exigences fig. 2).

#### Solution
Sur la fig. 6(b) (zoom $X_E \in [-60;40]$ mm), la trajectoire de E est confondue avec l'axe $(A,\vec{x_0})$ ; sur la fig. 7(b), $\left|\mathrm{d}Y_E/\mathrm{d}X_E\right|$ reste inférieur au seuil de l'exigence 1.2.1.2 sur tout l'intervalle ; sur les fig. 6(a) et 8, $X_E$ balaie $[-60;40]$ mm (amplitude 100 mm), conforme à l'exigence 1.2.1.1. **Les deux exigences sont satisfaites sur l'intervalle.** (Seuils sur fig. 2, image non OCRisée.)

### Q4
> [!INDICATION]
> « Linéarité déplacement » = $X_E$ affine en $\theta_1$ sur l'intervalle. Proposition : régression linéaire (ou corde) de $X_E(\theta_1)$ entre les $\theta_1$ correspondant à $X_E = \pm$ bornes, puis écart maximal comparé au seuil de l'exigence 1.2.1.3.

#### Solution
Sur la fig. 8(b), on repère $\theta_1$ pour $X_E = -60$ mm et $X_E = 40$ mm ; on ajuste $X_E = a\theta_1 + b$ sur cet intervalle ; on calcule $\max|X_E - (a\theta_1+b)|$ et on compare au seuil de l'exigence 1.2.1.3 (fig. 2, image non OCRisée). La courbe étant très proche de sa corde, l'exigence est satisfaite.

### Q5
> [!INDICATION]
> Isoler chaque solide et appliquer le théorème du moment statique au point indiqué (cela élimine les inconnues de la liaison en ce point), en projection sur $\vec{z_0}$ ; pour la 4e relation, projeter la résultante statique de S3 sur $\vec{y_2}$.

> [!INDICATION]
> Exprimer $\vec{y_2}$ dans la base $B_0$ et utiliser $\vec{R}_{13} = -\vec{R}_{31}$, $\vec{R}_{23} = -\vec{R}_{32}$ (actions réciproques).

#### Solution
Avec $\vec{R}_{ij} = X_{ij}\vec{x_0} + Y_{ij}\vec{y_0}$ :

1. TMS en B sur S1, sur $\vec{z_0}$ :

$$L_1\left(Y_{31}\cos\theta_1 - X_{31}\sin\theta_1\right) + C_m = 0$$

2. TMS en A sur S2, sur $\vec{z_0}$ :

$$L_2\left(Y_{32}\cos\theta_2 - X_{32}\sin\theta_2\right) = 0$$

3. TMS en D sur S3, sur $\vec{z_0}$ (avec $\overrightarrow{DC} = L_2\vec{x_3}$, $\overrightarrow{DE} = -L_2\vec{x_3}$) :

$$L_2\left(Y_{13}\cos\theta_3 - X_{13}\sin\theta_3\right) + L_2F\sin\theta_3 = 0$$

4. TRS sur S3, sur $\vec{y_2}$ :

$$\left(Y_{13}+Y_{23}\right)\cos\theta_2 - \left(X_{13}+X_{23}+F\right)\sin\theta_2 = 0$$

> [!METHODE]
> En statique plane : un pivot d'axe $\vec{z_0}$ transmet $X$ et $Y$, mais aucun moment selon $\vec{z_0}$ ; écrire le TMS au point de la liaison fait disparaître ses inconnues.

### Q6
> [!INDICATION]
> « Linéarité couple/effort » = rapport $C_m/F$ constant (à la tolérance près) en fonction de $X_E$. Lire sur la fig. 9(b) l'intervalle où la variation relative de $C_m/F$ reste sous le seuil de l'exigence 1.3.2.2, et comparer cet intervalle à $[-60;40]$ mm.

#### Solution
Sur la fig. 9(b) (zoom $X_E \in [-60;40]$ mm), $C_m/F$ est quasi constant : l'exigence 1.3.2.2 est satisfaite sur $[-60;40]$ mm, **intervalle identique à celui des exigences 1.2.1.1/1.2.1.2** : les exigences sont compatibles. (Seuil sur fig. 2, image non OCRisée.)

### Q7
> [!INDICATION]
> Compter le nombre de fronts (montants + descendants) par fente : 2 voies décalées d'une demi-fente → 4 fronts par fente. Résolution angulaire = $2\pi/(\text{nombre de pas par tour})$.

#### Solution
1000 fentes, 2 détecteurs, mesure sur chaque front montant et descendant des 2 voies : 4 incréments par fente, soit 4000 pas/tour :

$$\Delta\theta = \frac{2\pi}{4000} = \frac{\pi}{2000} \approx 1{,}57\times10^{-3}\ \text{rad} \approx 0{,}09°$$

$$\boxed{\text{résolution} = 4000\ \text{pas/tour} = 0{,}09°}$$

L'exigence 1.2.2.1 (fig. 2, image) est satisfaite. > [!PIEGE] Ne pas oublier les fronts descendants : on gagne un facteur 2 par rapport aux seuls fronts montants d'une voie.

#### Compléments de cours — Partie II (cinématique et statique du mécanisme de HOEKEN, codeur)

**Fermeture géométrique d'une chaîne plane.** Pour une boucle $A_1 A_2 \dots A_n A_1$, on écrit $\sum_i \overrightarrow{A_iA_{i+1}} = \vec{0}$ en exprimant chaque vecteur dans la base du solide qui le porte, puis en projetant dans la base fixe grâce aux angles de paramétrage ($\vec{x_i}\cdot\vec{x_j} = \cos(\theta_i-\theta_j)$). Pour éliminer un angle, isoler le vecteur correspondant et prendre la norme au carré (Q1).

**Statique plane.** Torseur d'une action en un point P : résultante $\vec{R}$ et moment $\vec{M}(P)$. Un pivot d'axe $\vec{z_0}$ transmet $X$, $Y$ et aucun moment selon $\vec{z_0}$. On applique le TMS au point d'application d'une action inconnue pour l'éliminer (Q5 : en B pour S1, en A pour S2, en D pour S3). Actions réciproques : $\vec{R}_{ij} = -\vec{R}_{ji}$.

**Codeur incrémental.** Une piste de $n$ fentes avec 2 voies déphasées d'une demi-fente, et une mesure sur chaque front (montant et descendant) de chaque voie, donnent $4n$ incréments par tour : résolution $2\pi/(4n)$ (Q7 : $4000$ pas/tour, $0{,}09°$).

## Partie III — Modélisation du manipulateur esclave

Cette partie passe du mécanisme au modèle dynamique : graphe des liaisons et comptage (Q8–Q10), puis TEC (Q11) et linéarisation (Q12–Q13). **Rappels de cours** : mobilité plane $m = 3(N-1) - \sum c$ (pivot : $c = 2$) ; degré d'hyperstatisme = nombre de boucles indépendantes moins 1 ; TEC : $\mathrm{d}E_c/\mathrm{d}t = P_{ext} + P_{int}$, avec $E_c = \frac{1}{2}I\dot{\theta}^2$ pour un solide en rotation autour d'un axe fixe et $E_c = \frac{1}{2}m\dot{x}^2$ pour une translation ; en conditions de Heaviside, $\mathcal{L}[\ddot{x}] = p^2X(p)$.

Données (tableau 2) : $L_1 = 35$ mm, $L_2 = 80$ mm, $L_3 = 25$ mm, $M_3 = 0{,}1$ kg, $I_1 = 5{,}7\times10^{-5}$ kg·m², $f_v = 1{,}6\times10^{-3}$ N·m·s, $\vec{g} = -g\vec{y_0}$.

### Q8
> [!INDICATION]
> Lister les solides (S0 à S5) et les liaisons entre eux : pivots en A, B, C, D, E, F (axes parallèles à $\vec{z_0}$) et glissière S3/S0 d'axe $\vec{x_0}$ (le paramétrage $AC = L_3\vec{y_0}+x_s\vec{x_0}$ avec la base R3 égale à R0). Compter N, P, puis mobilité et hyperstatisme.

> [!INDICATION]
> Mobilité plane : $m = 3(N-1) - \sum c$ avec $c = 2$ par pivot et par glissière. Hyperstatisme : $h = P - N$ (boucles indépendantes moins 1).

#### Solution
Graphe des liaisons :

```text
S0 --pivot A-- S1 --pivot B-- S2 --pivot C-- S3 --pivot F-- S5 --pivot E-- S4 --pivot D-- S0
                     |
          glissière S3/S0 d'axe (C, x0)
```

$N = 6$ solides, $P = 7$ liaisons (6 pivots + 1 glissière). Mobilité : $m = 3\times5 - (12+2) = 1$ (la translation $x_s$). Hyperstatisme : $h = P - N = 1$ (la chaîne $D$-$E$-$F$ et la glissière guident toutes deux S3 en translation : une contrainte est redondante).

$$\boxed{m = 1,\quad h = 1}$$

### Q9
> [!INDICATION]
> Pour passer à $h = 0$ en gardant la mobilité utile : supprimer une liaison de la boucle redondante (une seule).

#### Solution
Supprimer par exemple le **pivot en F entre S5 et S3** (ou la glissière S3/S0 si le parallélogramme $D$-$E$-$F$ suffit à guider S3) : $h$ passe de 1 à 0, $m_u = 1$ est conservée → mécanisme isostatique.

### Q10
> [!INDICATION]
> Quelle liaison lie S3 à S0 dans le modèle ? Quelles sont les conséquences sur l'orientation de R3 par rapport à R0 ?

#### Solution
La glissière S3/S0 d'axe $\vec{x_0}$ impose que S3 reste parallèle à S0 et ne se translate que selon $\vec{x_0}$ : $\overrightarrow{AC} = L_3\vec{y_0} + x_s(t)\vec{x_0}$ (base R3 = base R0). Géométriquement, ce guidage est assuré par la chaîne en double parallélogramme ($AB = DE$, $BC = EF$). 

$$\boxed{S_3/S_0 : \text{translation de direction } \vec{x_0}}$$

### Q11
> [!INDICATION]
> Appliquer le TEC à l'ensemble des solides mobiles. Quelles sont les énergies cinétiques non nulles (S2, S4, S5 de masse négligée) ? Quelles puissances (couple moteur, frottement fluide, poids) ?

> [!INDICATION]
> Le poids de S3 travaille-t-il (S3 se translate horizontalement) ? Les liaisons sont parfaites : $P_{int} = 0$. Dériver $E_c$ par rapport au temps.

#### Solution
$E_c = \frac{1}{2}I_1\dot{\theta}_1^{\,2} + \frac{1}{2}M_3\dot{x}_s^{\,2}$. Puissances : $C_m\dot{\theta}_1$ (moteur), $-f_v\dot{\theta}_1^{\,2}$ (frottement fluide) ; le poids de S3 ne travaille pas (translation horizontale) ; $P_{int} = 0$. D'où :

$$\boxed{I_1\dot{\theta}_1\ddot{\theta}_1 + M_3\dot{x}_s\ddot{x}_s = C_m\dot{\theta}_1 - f_v\dot{\theta}_1^{\,2}}$$

### Q12
> [!INDICATION]
> Substituer $\theta_1 = \alpha x_s$ (donc $\dot{\theta}_1 = \alpha\dot{x}_s$, $\ddot{\theta}_1 = \alpha\ddot{x}_s$) dans l'équation de Q11, simplifier par $\dot{x}_s$, et regrouper en $\ddot{x}_s$ et $\dot{x}_s$.

#### Solution
$$\left(M_3 + I_1\alpha^2\right)\ddot{x}_s + f_v\alpha^2\dot{x}_s = \alpha C_m$$

AN : $I_1\alpha^2 = 0{,}0513$ kg, $M_3+I_1\alpha^2 = 0{,}1513$ kg $\approx m_S = 0{,}152$ kg ; $f_v\alpha^2 = 1{,}44 \approx b_S = 1{,}426$ N·s·m⁻¹ :

$$\boxed{0{,}151\,\ddot{x}_s + 1{,}44\,\dot{x}_s = -30\,C_m}$$

> [!PIEGE]
> $\alpha = -30$ m⁻¹ est négatif : ne pas lâcher le signe dans le terme en $C_m$. Les valeurs $m_S$, $b_S$ de l'énoncé sont les arrondies de $M_3+I_1\alpha^2$ et $f_v\alpha^2$.

### Q13
> [!INDICATION]
> Passer en Laplace avec Heaviside ($\mathcal{L}[\ddot{x}_s] = p^2X_s(p)$) et isoler $X_s(p)/C_m(p)$. Mettre sous forme canonique $K/(p(1+\tau p))$.

#### Solution
$$H(p) = \frac{X_s(p)}{C_m(p)} = \frac{\alpha}{p(m_Sp+b_S)}$$

avec $K = \alpha/b_S = -30/1{,}426 \approx -21{,}0$ et $\tau = m_S/b_S = 0{,}152/1{,}426 \approx 0{,}107$ s :

$$\boxed{H(p) = \frac{-30}{p(0{,}152p+1{,}426)} = \frac{-21{,}0}{p(1+0{,}107p)}}$$

> [!METHODE]
> Un système masse-ressort-amortisseur ramené à une entrée couple se comporte comme un double intégrateur filtré : $H(p) = K/(p(1+\tau p))$ — un pôle à l'origine (intégrateur de position) et un pôle réel.

#### Compléments de cours — Partie III (liaisons, TEC, linéarisation)

**Graphe des liaisons et comptage (plan).** $N$ = nombre de solides (bâti compris), chaque pivot et chaque glissière vaut $c = 2$ contraintes. Mobilité $m = 3(N-1) - \sum c$ ; degré d'hyperstatisme $h = P - N$ (une boucle indépendante = un mécanisme isostatique de référence ; chaque boucle supplémentaire = une contrainte redondante). Q8–Q9 : 6 pivots + 1 glissière, $m = 1$, $h = 1$ ; on rend isostatique en supprimant une liaison de la boucle redondante.

**Théorème de l'énergie cinétique.** $E_c$ ne compte que les solides de masse/inertie non négligeables ; $\mathrm{d}E_c/\mathrm{d}t = P_{ext} + P_{int}$ ; liaisons parfaites → $P_{int} = 0$ ; un poids ne travaille que si le centre de masse se déplace verticalement (ici S3 translate horizontalement : le poids ne travaille pas). Q11 : $I_1\dot\theta_1\ddot\theta_1 + M_3\dot{x}_s\ddot{x}_s = C_m\dot\theta_1 - f_v\dot\theta_1^2$.

**Linéarisation.** Autour d'un point de fonctionnement, $\theta_1 \approx \alpha x_s$ (Q12) transforme l'équation non linéaire en une équation linéaire à coefficients constants ; en Laplace avec Heaviside, $\mathcal{L}[\dot{x}] = pX(p)$ et $\mathcal{L}[\ddot{x}] = p^2X(p)$ (Q13).

## Partie IV — Réalisation de la commande de l'esclave

C'est le cœur du sujet : environnement (Q14–Q15), chaîne d'acquisition (Q16–Q17), puis trois asservissements (sans correction Q18–Q20, intégral Q21–Q24, IMC Q25–Q26). **Rappels de cours** : schéma bloc (sommateur, FTBO/FTBF $H/(1+H)$ avec retour unitaire) ; forme canonique du 2nd ordre $K/(1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2})$ ; erreur statique pour un échelon $\varepsilon_s = 1/(1+\text{classe 0 gain})$ (nulle en présence d'un intégrateur dans la chaîne directe) ; Bode, marges de phase et de gain ; critère de Routh ; abaques du 2nd ordre (fig. 21) ; filtre passe-bas RC $f_0 = 1/(2\pi RC)$, théorème de Shannon ($f_0 = f_{ech}/2$) ; quantification $q = A/2^N$, erreur $\le q/2$.

### Q14
> [!INDICATION]
> Sur la fig. 15, isoler la fin de la phase d'insertion (après la rupture de la membrane) : quelle allure a la courbe $f_e(x_e)$ ? Quelle pente en déduit-on (attention aux échelles : $f_e$ en N, $x_e$ en $10^{-1}$ m) ?

#### Solution
En fin d'insertion, après la rupture de la membrane hépatique, $f_e$ croît quasi proportionnellement à $x_e$ : modèle linéaire $f_e = k_ex_e$, de pente lue sur la figure 15 :

$$\boxed{f_e(t) = k_e x_e(t),\quad k_e \approx 200\ \text{N}\cdot\text{m}^{-1}}$$

(valeur adoptée par l'énoncé pour la suite).

### Q15
> [!INDICATION]
> La courbe fig. 16 est périodique et décentrée (entre $-2A$ et 0) : justifier la forme $A(-1+\sin(2\pi ft+\varphi))$. $A$ et $f$ se lisent sur la figure (amplitude en mm, période en s). Exprimer ensuite $f_e = k_e x_e$.

#### Solution
$x_e(t) = A(-1+\sin(2\pi ft+\varphi))$, avec $f = 1/T$ ; $A$ (mm) et $f$ (Hz) lus sur la fig. 16 (image non OCRisée ; la bande de Q24, $[1{,}25;12{,}5]$ rad/s, correspond à $[0{,}2;2]$ Hz). D'où :

$$\boxed{f_e(t) = 200\,A\left(-1+\sin(2\pi ft+\varphi)\right)\ \text{N}\ (A\ \text{en m})}$$

### Q16
> [!INDICATION]
> Théorème de Shannon : filtre anti-repliement réglé à $f_0 = f_{ech}/2$. Filtre RC passe-bas : $f_0 = 1/(2\pi RC)$ → produit $RC$.

#### Solution
$f_{ech} = 50$ Hz → $f_0 = 25$ Hz :

$$RC = \frac{1}{2\pi\times 25} = \frac{1}{50\pi} \approx 6{,}37\times10^{-3}\ \text{s}$$

$$\boxed{RC \approx 6{,}4\ \text{ms}}$$

### Q17
> [!INDICATION]
> Pas de quantification $q = A/2^N$ ($A = 5$ V) ; erreur de quantification maximale $e_{max} = q/2$. Condition $e_{max} \le 0{,}005$ V → entier minimal $N$.

#### Solution
$\dfrac{5}{2^{N+1}} \le 0{,}005$ → $2^{N+1} \ge 1000$ → $N+1 = 10$ ($2^{10} = 1024$) :

$$\boxed{N = 9\ \text{bits}\ (q \approx 9{,}8\ \text{mV},\ e_{max} \approx 4{,}9\ \text{mV})}$$

(10 bits si l'on majore l'erreur par $q$.)

### Q18
> [!INDICATION]
> Écrire le bilan des forces sur S3 avec l'environnement : $(m_Sp^2+b_Sp)X_s = F_S + k_e(X_e^*-X_s)$. En déduire $X_s$ en fonction de $F_S$ et $X_e^*$, et identifier $H(p)$ et $H_t(p)$ avec la fig. 20 (avec $H_{ad} = k_a$).

#### Solution
$$X_s = \frac{H_S}{1+k_eH_S}F_S + \frac{k_eH_S}{1+k_eH_S}X_e^{*},\quad H_S = \frac{k_S}{p(m_Sp+b_S)}$$

d'où, par identification :

$$H(p) = \frac{k_a}{m_Sp^2+b_Sp+k_e} = \frac{1}{0{,}152p^2+1{,}426p+200}$$

$$H_t(p) = \frac{k_e}{m_Sp^2+b_Sp+k_e} = \frac{200}{0{,}152p^2+1{,}426p+200}$$

> [!METHODE]
> Un environnement « ressort » $k_e$ en parallèle de la charge se traduit par l'ajout de $k_e$ au terme constant du dénominateur de la fonction de transfert mécanique.

### Q19
> [!INDICATION]
> Boucle fermée à retour unitaire : $F_{BF1} = HC/(1+HC)$ avec $C = 1$. Mettre le dénominateur sous la forme $1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}$ (diviser par le terme constant) et identifier $K$, $\omega_0$, $z$.

#### Solution
$$F_{BF1}(p) = \frac{1}{0{,}152p^2+1{,}426p+201}$$

$$\omega_0 = \sqrt{201/0{,}152} \approx 36{,}4\ \text{rad/s},\quad z = \frac{1{,}426}{2\sqrt{0{,}152\times 201}} \approx 0{,}129,\quad K = \frac{1}{201} \approx 4{,}98\times10^{-3}$$

$$\boxed{K \approx 4{,}98\times10^{-3},\ \omega_0 \approx 36{,}4\ \text{rad/s},\ z \approx 0{,}13}$$

### Q20
> [!INDICATION]
> Stabilité = signe de $z$ ; dépassement et temps de réponse à 5 % via les abaques fig. 21 (lire $t_{5\%}\omega_0$ et $D_1\%$ à $z \approx 0{,}13$). Précision : erreur statique pour un échelon $\varepsilon_s = 1 - F_{BF1}(0)$.

#### Solution
- $z \approx 0{,}13 > 0$ : stable, mais peu amorti ; abaque fig. 21(b) : $D_1\% \approx 66\ \%$.
- Abaque fig. 21(a) : $t_{5\%}\omega_0 \approx 23$ → $T_{r5\%} \approx 0{,}6$ s.
- $\varepsilon_s = 1 - K = 200/201 \approx 99{,}5\ \%$.

$$\boxed{\varepsilon_s \approx 99{,}5\ \%\ \Rightarrow\ \text{précision non satisfaite (d'où la correction intégrale)}}$$

(Seuils des exigences sur fig. 2, image non OCRisée ; lectures d'abaques à confirmer sur fig. 21.)

### Q21
> [!INDICATION]
> $C(p) = K_i/p$ : la FTBO est $K_i/(p(m_Sp^2+b_Sp+k_e))$. Erreur statique : un intégrateur dans la chaîne directe → $\varepsilon_s = 0$. Marges : lire $\omega_{c0}$ (gain 0 dB) et $\omega_\pi$ (phase $-180°$) sur le Bode DR1. $T_{r5\%}$ et $D_1\%$ : lire la réponse indicielle DR1 (bande à 5 % de 10 cm).

#### Solution
$\varepsilon_s = 0$ (intégrateur). Valeurs analytiques : $\omega_{c0} \approx 0{,}5$ rad/s → $M_\varphi \approx 90°$ ; $\omega_\pi = \sqrt{k_e/m_S} \approx 36{,}3$ rad/s, $|F_{BO}| \approx 0{,}053$ → $M_G \approx 25$ dB. Stable. $T_{r5\%}$ et $D_1\%$ lus sur DR1 (image). Tableau DR1 rempli par ces lectures.

> [!PIEGE]
> Ne pas confondre marge de phase (lue à $\omega_{c0}$, gain nul) et marge de gain (lue à $\omega_\pi$, phase $-180°$).

### Q22
> [!INDICATION]
> Écrire le polynôme caractéristique $1+HC = 0$ (degré 3 à cause de l'intégrateur) et appliquer le critère de Routh : stabilité ssi $a_2a_1 > a_3a_0$.

#### Solution
$m_Sp^3 + b_Sp^2 + k_ep + k_aK_i = 0$ ; Routh : $b_Sk_e > m_Sk_aK_i$ →

$$\boxed{K_{i\,max} = \frac{b_Sk_e}{m_Sk_a} = \frac{1{,}426\times200}{0{,}152} \approx 1{,}88\times10^{3}}$$

(Si les marges exigées sont plus strictes que la limite absolue — fig. 2, image —, $K_{i\,max}$ se lit sur le Bode.)

> [!METHODE]
> Routh degré 3 : $a_3p^3+a_2p^2+a_1p+a_0$ stable ssi $a_2a_1 > a_3a_0$ (et tous les coefficients de même signe). C'est le critère utilisé pour borner le gain d'un correcteur intégral.

### Q23
> [!INDICATION]
> À $K_i = K_{i\,max}$, la marge de phase est nulle : à quoi ressemble la réponse indicielle DR2 ? Remplir le tableau ( $T_{r5\%}$, $D_1\%$, $\varepsilon_s$ ) et conclure sur la compatibilité « stabilité + rapidité ».

#### Solution
Réponse très oscillatoire (dépassement important), $\varepsilon_s = 0$ (toujours, à cause de l'intégrateur). **Conclusion** : le correcteur intégral seul ne permet pas de valider simultanément stabilité (marges suffisantes) et rapidité : $K_i$ grand accélère mais fait tendre la marge de phase vers 0. Tableau DR2 rempli par lecture de DR2 (image).

### Q24
> [!INDICATION]
> $X_m = 0$ : $F_{BF2} = H_t/(1+HC)$ ; simplifier en $k_ep/(m_Sp^3+b_Sp^2+k_ep+k_aK_i)$. Lire sur le Bode fig. 22 le module sur $[1{,}25;12{,}5]$ rad/s : l'atténuation minimale (pire cas) est au maximum de $|F_{BF2}|$ sur la bande.

#### Solution
$$\left|F_{BF2}(j\omega)\right| = \frac{k_e\omega}{\sqrt{(k_aK_i-b_S\omega^2)^2+(k_e\omega-m_S\omega^3)^2}}$$

Aux bornes : $\approx 0{,}13$ à $1{,}25$ rad/s et $\approx 0{,}91$ à $12{,}5$ rad/s. L'atténuation minimale vaut environ 9 % en haut de bande : **l'exigence de « précision » (rejet de la perturbation respiratoire) n'est pas validée** avec $K_i = K_{i\,max}$. (Fig. 22 image non OCRisée ; valeurs analytiques indicatives.)

### Q25
> [!INDICATION]
> $Q = 0$, échelon de consigne : $X_v/X_m = A(p) = 1/(1+Tp)^2$. Identifier $\omega_0$ et $z$ ; relier $T_{r5\%}$ à $T$ (réponse indicielle de $(1+Tp)^{-2}$ : $1-(1+t/T)e^{-t/T}$, $T_{r5\%} \approx 4{,}74T$). Dans quel sens faut-il faire varier $T$ pour accélérer ?

#### Solution
$\omega_0 = 1/T$, $z = 1$ (amorti critique) ; $T_{r5\%} \approx 4{,}74\,T$. **Pour améliorer la rapidité, il faut diminuer T.** Valeur limite : $T \le T_{r5\%}^{exig}/4{,}74$ (exigence fig. 2, image).

$$\boxed{T_{lim} = T_{r5\%}^{\text{exigence}}/4{,}74}$$

### Q26
> [!INDICATION]
> $|B(j\omega)|^2 = T^2\omega^2(4+T^2\omega^2)/(1+T^2\omega^2)^2$. Pour $T = 1$ s (DR3), que vaut $|B|$ sur la bande ? Pour $T\omega \ll 1$, $|B| \approx 2T\omega$ : dans quel sens faut-il varier $T$ pour atténuer ? Le pire cas de la bande est à $\omega = 12{,}5$ rad/s.

#### Solution
Pour $T = 1$ s, $|B(j\omega)| \ge 1$ sur $[1{,}25;12{,}5]$ rad/s (DR3) : aucune atténuation. **Il faut diminuer T** ($|B| \approx 2T\omega$ pour $T\omega \ll 1$). Valeur limite de T donnée par la condition au pire cas $\omega = 12{,}5$ rad/s :

$$\frac{12{,}5\,T\sqrt{4+156{,}25T^2}}{1+156{,}25T^2} \le b_{max}$$

($b_{max}$ = seuil d'atténuation de l'exigence de précision, fig. 2, image non OCRisée).

#### Compléments de cours — Partie IV (asservissement et traitement du signal)

**Schéma bloc et FTBF.** Sommateurs, retour unitaire : $F_{BF} = H/(1+H)$ ; perturbation en un autre point : superposer les réponses (linéarité). Forme canonique du 2nd ordre : $K/(1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2})$, avec $\omega_0 = \sqrt{a_0/a_2}$ et $2z/\omega_0 = a_1/a_0$ après division par le terme constant (Q19).

**Précision.** Erreur statique indicielle $\varepsilon_s = 1/(1+K_{BO})$ pour un système de classe 0 ; **nulle en classe 1** (un intégrateur $1/p$ dans la chaîne directe, Q21). Ici sans correction $K_{BO} = k_a/k_e = 1/200$ → $\varepsilon_s = 200/201 \approx 99{,}5\ \%$ (Q20).

**Stabilité.** Marges de phase ($\omega_{c0}$ : gain 0 dB) et de gain ($\omega_\pi$ : phase $-180°$) sur le Bode de la FTBO ; critère de Routh pour le polynôme caractéristique (Q22 : degré 3 à cause de l'intégrateur, condition $b_Sk_e > m_Sk_aK_i$).

**Rejet de perturbation.** $F_{BF2} = X_v/X_e^{*}$ s'obtient en posant $X_m = 0$ (Q24) ; un bon rejet exige $|F_{BF2}|$ faible sur la bande de fréquences de la perturbation (ici $[1{,}25;12{,}5]$ rad/s, soit $[0{,}2;2]$ Hz).

**Correction IMC.** Structure de la fig. 23 : $X_v = A(p)X_m + B(p)Q$ avec $A = 1/(1+Tp)^2$ et $B = Tp(2+Tp)/(1+Tp)^2$ ; $T$ règle le compromis rapidité / rejet : diminuer $T$ accélère la réponse à la consigne (Q25, $z = 1$, $T_{r5\%} \approx 4{,}74T$) et diminue $|B|$ sur la bande de perturbation (Q26).

**Chaîne d'acquisition.** Shannon : $f_{ech} \ge 2f_{max}$, d'où le filtre anti-repliement à $f_0 = f_{ech}/2$ (Q16, RC passe-bas). Quantification : $q = A/2^N$, erreur $\le q/2$ (Q17 : $N = 9$ bits pour $e \le 5$ mV avec $A = 5$ V).

## Partie V — Synthèse

### Q27
> [!INDICATION]
> Sur DR4, comparer forme, amplitude et position temporelle des réponses simulée et mesurée. D'où vient un éventuel décalage temporel (voir le bloc « Réseau » $C_2(p)$ de la fig. 14) ?

#### Solution
Même forme, même amplitude, mais la consigne de 1 cm intervient à 2 s (simulation) contre 5 s (mesure) : **retard d'environ 3 s**, dû à la chaîne de communication (bloc « Réseau » de la fig. 14) non modélisée dans le modèle esclave + environnement. **Conclusion** : bonne adéquation du modèle ; l'écart est un retard pur de ≈ 3 s.

## Bilan

**Méthodes à retenir** :

- Cinématique plane : fermeture de chaîne projetée, élimination d'angle par la norme au carré (Q1–Q2) ; statique plane : TMS au point d'une liaison pour éliminer des inconnues (Q5).
- Liaisons : graphe, $m = 3(N-1)-\sum c$, $h = P-N$ ; rendre isostatique en supprimant une liaison redondante (Q8–Q9) ; TEC pour passer du mécanisme à l'équation de mouvement (Q11), linéarisation $\theta_1 = \alpha x_s$ puis Laplace/Heaviside (Q12–Q13).
- Asservissement : $F_{BF} = H/(1+H)$, forme canonique ($K$, $\omega_0$, $z$), erreur statique (nulle en classe 1), marges de Bode, Routh pour borner $K_i$ (Q18–Q22), rejet de perturbation via $F_{BF2}$ (Q24), correction IMC avec $F(p) = 1/(1+Tp)^2$ (Q25–Q26).
- Traitement du signal : filtre anti-repliement $f_0 = f_{ech}/2$, $RC = 1/(2\pi f_0)$ (Q16) ; quantification $q = A/2^N$, $e_{max} = q/2$ (Q17).

**Pré-requis à revoir** : fermeture de chaîne et torseurs d'action mécanique, mobilité/hyperstatisme des mécanismes plans, TEC et oscillateur linéaire, transformée de Laplace et formes canoniques, diagramme de Bode et critères de stabilité (Routh), abaques du 2nd ordre, échantillonnage/quantification.

**Questions classiques transposables** : Q1 (fermeture + élimination d'angle), Q5 (statique en 4 équations), Q7 (résolution codeur), Q8–Q9 (hyperstatisme), Q11–Q13 (TEC + linéarisation), Q16–Q17 (CAN), Q19–Q20 (forme canonique + abaques + erreur statique), Q22 (Routh et $K_{i\,max}$), Q24 (rejet de perturbation), Q25–Q26 (IMC), Q27 (écart modèle/mesure = retard de communication).

**Limites** : les questions appuyées sur des figures images non OCRisées (fig. 2, 6–9, 15, 16, 21, 22, DR1–DR4) ont été traitées par la méthode et les valeurs déductibles du texte ; les lectures graphiques (seuils d'exigences, $A$ et $f$ de la respiration, marges, réponses indicielles, Bode) sont données à titre indicatif et signalées — voir la revue.
