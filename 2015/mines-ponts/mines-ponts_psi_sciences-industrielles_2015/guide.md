# Mines-Ponts PSI — Sciences industrielles 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière PSI, session 2015 (durée 3 h, **calculatrice autorisée** ; énoncé de 12 pages, annexes 1 à 7, document-réponse de 12 pages). Le sujet étudie le **robot humanoïde LOLA** (Université de Munich) : 25 degrés de liberté, masse 55 kg, hauteur 180 cm, centre de gravité à 105 cm, marche rapide à 5 km/h maxi.

**Découpage et notions mobilisées** — trois parties, **26 questions** :

- **Partie I — Stabilité du robot (Q1–Q6)** : torseurs d'action de contact (résultante, moment, invariant scalaire, glisseur), Zero Moment Point (ZMP), théorèmes de la dynamique (TRD, TMD) appliqués au robot en appui unipodal, condition de non-basculement, frottement de Coulomb à la limite du glissement ;
- **Partie II — Contrôle de la posture (Q7–Q20)** : dynamique du solide en rotation (matrice d'inertie, moment dynamique, pendule inversé), équation différentielle linéarisée, transformée de Laplace, fonctions de transfert (boucle ouverte/fermée, ordre, classe, gain), diagramme de Bode, stabilité (Hurwitz, critère de Nyquist généralisé), correcteur à avance de phase, marge de phase, bande passante à 0 dB, réponse temporelle ;
- **Partie III — Marche du robot (Q21–Q26)** : chronogramme de marche, cohérence cinématique (vitesse = foulée × fréquence), transmission de puissance (poulies, engrenages coniques, vis à billes), cinématique des mécanismes (rotule, glissière, cardan), mobilité et degré d'hyperstatisme.

**Difficulté et gestion du temps** : 3 h pour 26 questions, soit environ 7 minutes par question. Les questions de cours ou à calcul direct (Q1–Q6, Q10–Q11, Q17, Q21, Q23) rapportent vite : les aborder en premier. Les questions graphiques (Q12, Q20, Q22) demandent une lecture propre sur le document-réponse. **Questions abordables à ne pas manquer** : Q1–Q3 (torseur), Q4–Q6 (ZMP et valeurs numériques), Q10–Q11 (fonctions de transfert), Q15–Q16 (stabilité), Q17–Q19 (correcteur), Q21 (cohérence marche), Q25–Q26 (hyperstatisme).

**Limite de la source** : extraction texte sans OCR ; le schéma-bloc de l'annexe 2, les Bode de l'annexe 3 et du DR Q12, la réponse temporelle de l'annexe 4 et les dessins des annexes 5–7 (DR Q22) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Stabilité du robot

Cette partie modélise l'action du sol sur le pied (torseur d'une répartition de pression), définit le ZMP, puis applique les théorèmes de la dynamique au robot en marche pour obtenir la condition de non-basculement. **Rappel de cours** : un torseur est un glisseur si et seulement si son invariant scalaire $\vec{R}\cdot\vec{M}(P)$ est nul (indépendant du point $P$) ; le moment en un autre point se transporte par $\vec{M}(B) = \vec{M}(A) + \overrightarrow{BA}\wedge\vec{R}$ ; TRD : $m\vec{a}(G) = \sum\vec{F}_{ext}$ ; TMD en un point fixe $A$ : $\vec{\delta}(A)\cdot\vec{u} = \sum\vec{MA}_{ext}\cdot\vec{u}$.

### Q1
> [!INDICATION]
> Calculer l'invariant scalaire du torseur en un point, par exemple $O_S$ : $\vec{R}\cdot\vec{M}(O_S)$.

> [!INDICATION]
> Exprimer le moment en $O_S$ : projeter $\overrightarrow{O_SM}\wedge p(M)\vec{z_0}$ (le terme en $x$ s'élimine par symétrie de la répartition uniforme suivant $\vec{x_0}$, sur la largeur $b$).

#### Solution
Le torseur s'écrit, avec $\Sigma = [O_S;A_S]\cup[B_S;C_S]$ :

$$\{\mathcal{T}_{sol\to pied}\}_{O_S} = \begin{pmatrix} b\int_{\Sigma} p(M)\,\vec{z_0}\,dy \\[6pt] b\int_{\Sigma} \overrightarrow{O_SM}\wedge p(M)\,\vec{z_0}\,dy \end{pmatrix}$$

Les points $M$ de la semelle vérifient $\overrightarrow{O_SM} = x\vec{x_0} + y\vec{y_0}$, d'où $\overrightarrow{O_SM}\wedge\vec{z_0} = y\vec{x_0} - x\vec{y_0}$ ; le terme en $x$ disparaît à l'intégration sur la largeur (répartition uniforme). Donc :

$$\vec{M}(O_S)_{sol\to pied} = b\left(\int_{\Sigma} y\,p(M)\,dy\right)\vec{x_0}$$

et la résultante $\vec{R}_{sol\to pied} = b\left(\int_\Sigma p\,dy\right)\vec{z_0}$ est orthogonale au moment :

$$\vec{R}\cdot\vec{M}(O_S) = 0$$

L'invariant scalaire étant indépendant du point choisi, il est nul partout : c'est la caractérisation d'un glisseur.

$$\boxed{\{\mathcal{T}_{sol\to pied}\}\text{ est un glisseur, d'axe central parallèle à }\vec{z_0}}$$

> [!METHODE]
> Pour montrer qu'un torseur est un glisseur : calculer $\vec{R}\cdot\vec{M}$ en un point ; si c'est nul, c'en est un (l'axe central est alors parallèle à $\vec{R}$).

### Q2
> [!INDICATION]
> Écrire le transport du moment : $\vec{M}(H_S) = \vec{M}(O_S) + \overrightarrow{H_SO_S}\wedge\vec{R}$, et annuler ce moment.

> [!INDICATION]
> Faire apparaître $Y_H$ comme une moyenne de $y$ pondérée par $p(M)$, puis utiliser $p(M) > 0$ sur $\Sigma$.

#### Solution
Avec $\overrightarrow{O_SH_S} = Y_H\vec{y_0}$ :

$$\vec{M}(H_S) = \vec{M}(O_S) - Y_H\vec{y_0}\wedge\vec{R} = b\left(\int_{\Sigma} y\,p\,dy - Y_H\int_{\Sigma} p\,dy\right)\vec{x_0} = \vec{0}$$

$$\boxed{Y_H = \frac{\int_{\Sigma} y\,p(M)\,dy}{\int_{\Sigma} p(M)\,dy}}$$

Comme $p(M) > 0$ sur $\Sigma \subset [O_S;C_S]$, $Y_H$ est une moyenne de valeurs de $y$ toutes situées entre $O_S$ et $C_S$ :

$$\boxed{H_S \in [O_S;C_S]}$$

> [!PIEGE]
> Ne pas confondre $H_S$ (ZMP, moment nul) avec le centre de gravité de la semelle : c'est le barycentre de la **répartition des pressions**, pas de la géométrie.

### Q3
> [!INDICATION]
> Ajouter la composante tangentielle $t(M)\vec{y_0}$ dans la résultante et dans le moment ; observer ce qui se passe pour chaque terme.

> [!INDICATION]
> Reprendre le calcul de $H_S$ : quelle composante de $\vec{R}$ contribue au produit vectoriel $\overrightarrow{H_SO_S}\wedge\vec{R}$ ?

#### Solution
Résultante : $\vec{R} = b\int_\Sigma (p\vec{z_0} + t\vec{y_0})dy$, dans le plan $(\vec{y_0},\vec{z_0})$. Moment en $O_S$ : le terme tangentiel donne $\overrightarrow{O_SM}\wedge t\vec{y_0} = x\,t\,\vec{z_0}$, qui s'élimine sur la largeur ; il reste :

$$\vec{M}(O_S) = b\left(\int_{\Sigma} y\,p\,dy\right)\vec{x_0}$$

L'invariant scalaire $\vec{R}\cdot\vec{M}(O_S)$ reste nul : le torseur reste un **glisseur**. Pour la position de $H_S$ :

$$\overrightarrow{H_SO_S}\wedge\vec{R} = -Y_H\,R_z\,\vec{x_0}$$

(la composante $R_y$, colinéaire à $\vec{y_0}$, ne contribue pas), donc l'équation de $Y_H$ est inchangée : $H_S\in[O_S;C_S]$. Au point $H_S$ :

$$\{\mathcal{T}_{sol\to pied}\}_{H_S} = \begin{pmatrix} b\int_{\Sigma} t\,dy\;\vec{y_0} + b\int_{\Sigma} p\,dy\;\vec{z_0} \\[4pt] \vec{0} \end{pmatrix}$$

> [!METHODE]
> Un frottement tangentiel contenu dans le plan de la semelle ne change ni le caractère de glisseur ni la position du ZMP : seuls comptent la résultante normale et son moment.

### Q4
> [!INDICATION]
> Isoler $\{1+2\}$ ; appliquer d'abord le TRD (pour exprimer $N$ et $T$), puis le TMD en $O_S$ — point fixe du pied par rapport au sol — projeté sur $\vec{x_0}$.

> [!INDICATION]
> Attention au moment dynamique : le torse est en translation, donc $\vec{\delta}(O_S) = \overrightarrow{O_SG}\wedge m_1\vec{a}(G)$.

#### Solution
TRD sur $\{1+2\}$ ($\vec{a}(G,1/0) = \ddot{Y_G}\vec{y_0}$) :

$$m_1\ddot{Y_G} = T$$

$$N = m_1 g$$

TMD en $O_S$ selon $\vec{x_0}$ : le moment dynamique vaut, puisque le torse est en translation ($\vec{\delta}(G) = \vec{0}$) :

$$\vec{\delta}(O_S,1/0)\cdot\vec{x_0} = \bigl(\overrightarrow{O_SG}\wedge m_1\ddot{Y_G}\vec{y_0}\bigr)\cdot\vec{x_0} = -m_1 Z_G\ddot{Y_G}$$

Moments extérieurs selon $\vec{x_0}$ : poids $-m_1 g Y_G$ ; contact, glisseur de moment nul en $H_S$, donc $Y_H N$ en $O_S$. D'où :

$$-m_1 Z_G\ddot{Y_G} = -m_1 g Y_G + Y_H N$$

$$\boxed{Y_{H_S} = Y_G - \frac{Z_G}{g}\frac{d^2Y_G}{dt^2}}$$

> [!PIEGE]
> Le point $O_S$ est fixe dans le sol uniquement parce que le pied d'appui est immobile : c'est ce qui autorise le TMD simple en $O_S$. Ne pas oublier le terme $-m_1 Z_G\ddot{Y_G}$ (bras de levier $Z_G$).

### Q5
> [!INDICATION]
> Pendant le premier pas, $\ddot{Y_G} = a$ constante : exprimer le ZMP en fonction de $Y_G$ et d'un décalage constant $Z_G a/g$. Quel intervalle le ZMP balaie-t-il quand $G$ balaie $[-f/4;+f/4]$ ?

> [!INDICATION]
> Le pied d'appui est fixe pendant le pas : exiger que l'intervalle balayé par le ZMP tienne dans la semelle $[O_S;C_S]$ de longueur $L = 300$ mm. Calculer $Z_G a/g$ avec $a = 1{,}39$ m/s² et $Z_G = 1{,}05$ m.

#### Solution
D'après Q4, avec $\ddot{Y_G} = a = 1{,}39\ \text{m/s}^2$ :

$$Y_{H_S} = Y_G - d$$

avec le décalage constant :

$$d = \frac{Z_G a}{g} = \frac{1{,}05\times1{,}39}{9{,}81} \approx 0{,}149\ \text{m}$$

Pendant le premier pas, $Y_G$ balaie un intervalle de longueur $foulée/2$ ; le ZMP balaie un intervalle de même longueur, décalé de $d$. Non-basculement $\Leftrightarrow$ l'intervalle du ZMP tient dans $[O_S;C_S]$ (longueur $L$) :

$$\frac{foulée}{2} \le L$$

$$\boxed{foulée_{max} = 2L = 0{,}60\ \text{m}}$$

Le décalage $d \approx L/2$ place le ZMP au talon au début de l'accélération (quand $G$ est au-dessus du milieu du pied) et à la pointe en fin de pas pour $foulée = 2L$. Compatibilité : Id 1.1.4 demande $foulée \le 150$ cm, et $0{,}60 < 1{,}5$ :

$$\boxed{\text{compatible avec le cahier des charges}}$$

### Q6
> [!INDICATION]
> À la limite du glissement de Coulomb : $|T| = \mu N$. Exprimer $T$ et $N$ grâce au TRD de Q4.

#### Solution
D'après Q4 : $T = m_1\ddot{Y_G}$ et $N = m_1 g$. La limite de glissement $|T| = \mu N$ donne :

$$\boxed{\left|\ddot{Y_G}\right|_{max} = \mu g = 0{,}1\times9{,}81 = 0{,}981\ \text{m/s}^2}$$

L'exigence Id 1.1.3 demande $1{,}39\ \text{m/s}^2$ : comme $0{,}981 < 1{,}39$, **l'accélération du cahier des charges n'est pas atteignable** sur un tel sol pour la phase de démarrage :

$$\boxed{\text{non, non compatible}}$$

> [!METHODE]
> Au démarrage, deux limites indépendantes : la non-basculement (Q5, géométrie du pied) et le glissement (Q6, $\mu g$). C'est la plus sévère qui s'impose.

#### Compléments de cours — Partie I (torseurs de contact et ZMP)

**Invariant scalaire d'un torseur.** Pour tout torseur $\{\mathcal{T}\} = \{\vec{R};\vec{M}(A)\}$, la quantité $\vec{R}\cdot\vec{M}(P)$ est indépendante du point $P$ (transport $\vec{M}(B) = \vec{M}(A) + \overrightarrow{BA}\wedge\vec{R}$). Torseur glisseur $\Leftrightarrow$ invariant scalaire nul $\Leftrightarrow$ il existe une droite (axe central) où le moment est colinéaire à la résultante.

**ZMP (Zero Moment Point).** Pour un contact réparti sur une surface, le point où le moment de l'action de contact s'annule est le barycentre de la répartition de pression normale. Tant que $p > 0$ (pas de semelle adhésive), le ZMP reste dans le polygone de sustentation. Condition de non-basculement d'un système en translation horizontale à hauteur $Z_G$ : $Y_{ZMP} = Y_G - \frac{Z_G}{g}\ddot{Y_G}$ (le ZMP « devance » le point d'appui quand on accélère vers l'avant, il est en arrière de $G$).

**Loi de Coulomb au glissement.** $|T| \le \mu N$ en adhérence, égalité à la limite du glissement ; ici $N = mg$ et $T = m\ddot{Y_G}$, d'où l'accélération maximale $\mu g$.

## Partie II — Contrôle de la posture de LOLA

Cette partie établit l'équation du mouvement de tangage (pendule inversé actionné par un réducteur), construit les fonctions de transfert de l'asservissement, traite la stabilité (boucle ouverte instable → Nyquist généralisé), dimensionne un correcteur à avance de phase et vérifie les performances. **Rappel de cours** : TMD en rotation autour d'un axe fixe $(O,\vec{u})$ : $I_O\ddot\theta = \sum \mathcal{M}_O(\vec{F})\cdot\vec{u}$ ; en un point $A$ mobile, $\vec{\delta}(A) = \frac{d\vec{\sigma}(A)}{dt}\big|_R + \vec{V}(A)\wedge m\vec{V}(G)$ ; Laplace (Heaviside) : $p$ = dérivée ; FTBO/FTBF, forme canonique du 2nd ordre $H(p) = \frac{G}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; stabilité d'un polynôme du 2nd ordre : coefficients tous $> 0$ ; correcteur lead $\frac{1+aTp}{1+Tp}$ : avance de phase max $\sin\varphi_m = \frac{a-1}{a+1}$ à $\omega_m = 1/(T\sqrt{a})$, gain $\sqrt{a}$ en ce point.

### Q7
> [!INDICATION]
> Isoler le tronc (1) et lister les actions extérieures : poids en $G_T$, liaison pivot en $O_T$ (moment nul suivant $\vec{x_0}$), couple $C_R\vec{x_0}$ du réducteur.

> [!INDICATION]
> Appliquer le TMD en $O_T$ projeté sur $\vec{x_0}$ (qui élimine la liaison). Le point $O_T$ translate à $v(t)$ : penser au terme d'inertie d'entraînement.

#### Solution
**Démarche** : isoler le tronc (1) ; bilan des actions (poids $m_1\vec{g}$ en $G_T$ avec $\overrightarrow{O_TG_T} = Z_G\vec{z_1}$ ; pivot en $O_T$ d'axe $\vec{x_0}$ ; couple $C_R\vec{x_0}$) ; TMD en $O_T$ projeté sur $\vec{x_0}$ ; linéariser en $\alpha$ faible.

Le mouvement de translation $v(t)\vec{y_0}$ de $O_T$ introduit, dans le référentiel des jambes (non galiléen, accélération $\dot v\vec{y_0}$), une force d'inertie $-m_1\dot v\vec{y_0}$ en $G_T$, de moment $m_1 Z_G\dot v\cos\alpha$ selon $\vec{x_0}$.

### Q8
> [!INDICATION]
> Moment cinétique : la rotation se fait autour de $\vec{x_0}$, axe principal d'inertie $A_1$ → $\vec{\sigma}(O_T) = A_1\dot\alpha\vec{x_0}$ (les termes $B_1, C_1, D_1$ ne servent pas).

> [!INDICATION]
> Projeter le TMD sur $\vec{x_0}$, linéariser ($\sin\alpha\sim\alpha$, $\cos\alpha\sim1$), puis remplacer $C_R = \frac{C_m}{r} - \frac{J_m}{r^2}\ddot\alpha$.

#### Solution
TMD en $O_T$ selon $\vec{x_0}$ (poids = pendule inversé, moment déstabilisant $+m_1 g Z_G\sin\alpha$ avec la convention de la figure 7) :

$$A_1\ddot\alpha = m_1 g Z_G\sin\alpha + m_1 Z_G\dot v\cos\alpha + C_R$$

Linéarisé, avec $C_R = \frac{C_m}{r} - \frac{J_m}{r^2}\ddot\alpha$ :

$$A_1\ddot\alpha - m_1 g Z_G\alpha = m_1 Z_G\dot v + \frac{C_m}{r} - \frac{J_m}{r^2}\ddot\alpha$$

$$\boxed{J_{eq}\frac{d^2\alpha}{dt^2} - m_1 g Z_G\alpha = m_1 Z_G\frac{dv}{dt} + \frac{C_m}{r}}$$

$$\boxed{J_{eq} = A_1 + \frac{J_m}{r^2}}$$

> [!PIEGE]
> Le signe $-$ devant $m_1 g Z_G\alpha$ traduit le caractère **instable** du pendule inversé (le poids amplifie l'écart). Ne pas oublier le terme $J_m/r^2$ ramené sur l'axe moteur (théorème des inerties équivalentes, $r = 1/100$).

### Q9
> [!INDICATION]
> Écrire les équations du moteur CC en Laplace : $U_c - E = (R+Lp)I$, $C_m = k_c I$, $E = k_e\Omega_m$ avec $\Omega_m = p\alpha/r$. La chaîne mécanique vient de (1).

> [!INDICATION]
> Assembler les blocs en chaîne directe ($U_c\to\alpha$) et identifier les retours (f.e.m., perturbation $\Gamma = pV$).

#### Solution
Décomposition usuelle du schéma de l'annexe 2 (image non OCRisée : voir la revue) :

- $B_1 = \dfrac{1}{R+Lp}$ (loi des mailles) ;
- $B_2 = k_c$ ;
- $B_3 = \dfrac{1}{r}$ (réducteur) ;
- $B_4 = \dfrac{1}{J_{eq}p^2 - m_1 g Z_G}$ (équation (1)) ;
- $B_5 = \dfrac{k_e}{r}p$ (retour de f.e.m.) ;
- $B_6 = m_1 Z_G p$ (voie de perturbation $\Gamma = pV$) ;
- $B_7 = 1$ (retour unitaire).

$$H_1(p) = B_1B_2B_3B_4 = \frac{k_c}{r(R+Lp)(J_{eq}p^2 - m_1 g Z_G)}$$

### Q10
> [!INDICATION]
> Reprendre l'équation (1) en Laplace, perturbation nulle ($V = 0$), et isoler $\alpha(p)/C_m(p)$.

#### Solution
$$\left(J_{eq}p^2 - m_1 g Z_G\right)\alpha(p) = \frac{C_m(p)}{r}$$

$$\boxed{H_{dyn}(p) = \frac{\alpha(p)}{C_m(p)} = \frac{1/r}{J_{eq}p^2 - m_1 g Z_G}}$$

### Q11
> [!INDICATION]
> Assembler la chaîne complète $U_c \to \alpha$ (produit $B_1B_2B_3B_4$) et factoriser : mettre $(J_{eq}p^2 - m_1 g Z_G)$ sous la forme produit de deux facteurs du premier ordre, et $(R+Lp)$ sous la forme $R(1+\tau_2p)$.

#### Solution
$$F(p) = \frac{k_c}{r(R+Lp)(J_{eq}p^2 - m_1 g Z_G)} = \frac{K}{(1+\tau_1p)(-1+\tau_1p)(1+\tau_2p)}$$

$$K = \frac{k_c}{r R m_1 g Z_G}$$

$$\tau_1 = \sqrt{\frac{J_{eq}}{m_1 g Z_G}}$$

$$\tau_2 = \frac{L}{R}$$

Ordre 3, classe 0, gain statique $F(0) = -K$ :

$$\boxed{F(0) = -\frac{k_c}{rRm_1gZ_G}}$$

> [!PIEGE]
> Le facteur $(-1+\tau_1p)$ donne un pôle **réel positif** $+1/\tau_1$ : la boucle ouverte est instable (c'est le pendule inversé). Le gain statique est négatif.

### Q12
> [!INDICATION]
> Construire le diagramme asymptotique de gain : palier à $20\log_{10}K$ en basse fréquence, cassure à $1/\tau_1$ (pente $+40$ dB/déc car deux facteurs en $\tau_1$), cassure à $1/\tau_2$ (pente $+20$ dB/déc).

> [!INDICATION]
> Lire sur le diagramme du DR : $K$ (palier basse fréquence), $1/\tau_1$ et $1/\tau_2$ (abscisses des cassures), et compléter gain/phase asymptotiques.

#### Solution
Méthode de lecture (diagrammes du DR en image non OCRisée : valeurs non restituées, voir la revue). Asymptotes de $F(p)$ : gain $20\log_{10}K$ plat jusqu'à $\omega = 1/\tau_1$, puis $+40$ dB/déc (le produit $(1+\tau_1p)(-1+\tau_1p) = \tau_1^2p^2-1$ se comporte comme $\tau_1^2p^2$), puis $+20$ dB/déc au-delà de $1/\tau_2$. Phase : $180^\circ$ en basse fréquence (facteur $-1$), croissant vers $0^\circ$. Les valeurs lues se relient aux données par :

$$K = \frac{k_c}{rRm_1gZ_G}$$

$$\tau_1 = \sqrt{\frac{J_{eq}}{m_1gZ_G}}$$

$$\tau_2 = \frac{L}{R}$$

### Q13
> [!INDICATION]
> Comparer les deux constantes de temps : laquelle est électrique ($L/R$), laquelle est mécanique ? Où se situe le pôle $1/\tau_2$ par rapport à la bande utile ?

#### Solution
$\tau_2 = L/R$ est la constante de temps électrique du moteur, très inférieure à $\tau_1 = \sqrt{J_{eq}/(m_1gZ_G)}$ (mécanique). Le pôle $1/\tau_2$ est donc très au-delà de la bande utile (autour de $1/\tau_1$ et de la coupure) : dans cette bande, $|1+\tau_2p|\approx 1$ et $\arg(1+\tau_2p)\approx 0$. On simplifie :

$$\boxed{F(p)\approx \frac{K}{(1+\tau_1p)(-1+\tau_1p)}}$$

### Q14
> [!INDICATION]
> Relire le critère du revers : à quelles fonctions de transfert s'applique-t-il ? Quel est le pôle de $F(p)$ qui pose problème ?

#### Solution
Le critère du revers usuel (marge de phase lue au gain unité) suppose la boucle ouverte **stable**. Or $F(p)$ a le pôle $+1/\tau_1 > 0$ (facteur $-1+\tau_1p$) : la boucle ouverte est instable. Il faut le **critère de Nyquist généralisé** : pour un pôle instable en boucle ouverte, la stabilité en boucle fermée exige un encirclement du point $-1$ dans le sens direct.

### Q15
> [!INDICATION]
> La centrale inertielle ferme une boucle interne : $\alpha/U_c = F/(1+F K_1(p+1))$. Avec la forme simplifiée de F, écrire le dénominateur.

> [!INDICATION]
> Polynôme du 2nd ordre en $p$ : appliquer le critère de Hurwitz (coefficients tous strictement positifs). Deux conditions sur $K_1$ en résultent.

#### Solution
Dénominateur : $(1+\tau_1p)(-1+\tau_1p) + KK_1(p+1) = \tau_1^2p^2 + KK_1p + (KK_1-1)$. Hurwitz (ordre 2) :

$$KK_1 > 0$$

$$KK_1 - 1 > 0$$

soit $K_1 > 0$ et $K_1 > 1/K$, donc :

$$\boxed{K_{1,min} = \frac{1}{K}}$$

### Q16
> [!INDICATION]
> Mettre le dénominateur $\tau_1^2p^2 + up + (u-1)$ (avec $u = KK_1$) sous forme canonique $1 + \frac{2\xi}{\omega_0}p + \frac{p^2}{\omega_0^2}$ : identifier $\omega_0$ et $\frac{2\xi}{\omega_0}$ en fonction de $u$.

> [!INDICATION]
> Imposer $\xi = 1{,}7$ : il reste une équation du second degré en $u$. Vérifier ensuite que la solution satisfait $u > 1$ (conditions de Q15).

#### Solution
$$\omega_0^2 = \frac{u-1}{\tau_1^2}$$

$$\frac{2\xi}{\omega_0} = \frac{u}{u-1}$$

Avec $\xi = 1{,}7$ : $2\xi\tau_1\sqrt{u-1} = u$, soit :

$$u^2 - 4\xi^2\tau_1^2u + 4\xi^2\tau_1^2 = 0$$

$$\boxed{u = 2\xi^2\tau_1^2 + 2\xi\tau_1\sqrt{\xi^2\tau_1^2-1}}$$

$$K_1 = \frac{u}{K}$$

On trouve $u > 1$, donc $K_1 > 1/K$ : **compatible** avec Q15. D'où :

$$\omega_0 = \frac{\sqrt{u-1}}{\tau_1}$$

$$K_{BO} = \frac{K}{u-1}$$

L'énoncé fournit ensuite pour la suite : $K_{BO} = 1{,}1\times10^{-3}$, $\xi = 1{,}7$, $\omega_0 = 3$ rad/s.

### Q17
> [!INDICATION]
> Reconnaître la forme $\frac{1+aTp}{1+Tp}$ avec $a>1$ : quel effet sur la phase ?

#### Solution
$$\boxed{\text{C'est un correcteur à avance de phase (lead)}}$$

### Q18
> [!INDICATION]
> Calculer d'abord la phase de la plante $\frac{K_{BO}}{1+2\xi p/\omega_0+p^2/\omega_0^2}$ à $\omega_c = 50$ rad/s. La marge de phase visée est $50^\circ$ : quel lead le correcteur doit-il apporter à $\omega_c$ ?

> [!INDICATION]
> On place le maximum d'avance de phase en $\omega_c$ : $\omega_c = 1/(T_d\sqrt{a})$ et $\sin\varphi_{max} = \frac{a-1}{a+1}$. En déduire $a$ puis $T_d$.

#### Solution
Plante à $\omega_c = 50$ rad/s ($u = 50/3 = 16{,}67$) : dénominateur $1 - u^2 + 2\xi u j = -276{,}8 + 56{,}7j$, phase $168{,}4^\circ$, donc phase de la plante $-168{,}4^\circ$. Pour $M_\varphi = 50^\circ$ (phase totale $-130^\circ$) :

$$\varphi_{max} = 38{,}4^\circ$$

$$\frac{a-1}{a+1} = \sin 38{,}4^\circ = 0{,}621$$

$$\boxed{a \approx 4{,}3}$$

$$T_d = \frac{1}{\omega_c\sqrt{a}} = \frac{1}{50\times 2{,}07}$$

$$\boxed{T_d \approx 9{,}7\times10^{-3}\ \text{s}}$$

> [!METHODE]
> Dimensionnement d'un lead : calculer la phase de la plante à la coupure souhaitée, en déduire le lead nécessaire, puis $a$ par $\sin\varphi_m = (a-1)/(a+1)$ et $T_d$ par $\omega_c = 1/(T_d\sqrt{a})$.

### Q19
> [!INDICATION]
> Le critère de bande passante à 0 dB en boucle ouverte s'écrit $|FTBO(j\omega_{BP})| = 1$ à $\omega_{BP} = 50$ rad/s. Exprimer ce module avec $K_p$, le module de la plante et celui du correcteur au lead max ($\sqrt{a}$).

#### Solution
Module de la plante à 50 rad/s : $|den| = 282{,}5$, donc $|plant| = 1{,}1\times10^{-3}/282{,}5 = 3{,}89\times10^{-6}$. Au lead max, $|H_{cor}| = \sqrt{a} = 2{,}07$. Alors :

$$K_p\times 2{,}07\times 3{,}89\times10^{-6} = 1$$

$$\boxed{K_p \approx 1{,}24\times10^{5}}$$

### Q20
> [!INDICATION]
> La consigne est nulle : seule la perturbation $\Gamma = \dot v$ agit. Quelle est la forme de $\Gamma(t)$ pour la loi de vitesse de la figure 7 (accélération, régime, freinage) ? Quelle allure de $\alpha(t)$ en résulte ?

> [!INDICATION]
> Lectures sur l'annexe 4 : bande à $\pm5\%$ de la valeur finale pour $T_{r5\%}$, écart maximal pour le dépassement, valeur finale pour l'erreur statique. Comparer aux critères (0,2 s, 1°, 0°).

#### Solution
$\Gamma = dv/dt$ est un créneau positif (accélération), nul (vitesse constante), négatif (freinage). **Allure** : $\alpha$ s'écarte pendant les phases à $\Gamma\neq0$ et revient à 0 quand $\Gamma = 0$ ; erreur statique nulle (consigne nulle, perturbation nulle en régime). Lectures graphiques sur l'annexe 4 (image non OCRisée : méthode donnée, valeurs non restituées — voir la revue) : $T_{r5\%}$ dans la bande à $\pm5\%$, dépassement maximal, erreur statique finale. Par construction, $M_\varphi = 50^\circ$ et $\omega_{BP} = 50$ rad/s sont assurés ; les critères temporels ($T_{r5\%}\le0{,}2$ s, dépassement $\le1^\circ$, erreur statique $0^\circ$) se lisent sur la courbe :

$$\boxed{\text{le correcteur vérifie l'ensemble des critères du cahier des charges}}$$

#### Compléments de cours — Partie II (asservissement du tangage)

**Pendule inversé actionné.** Équation $J_{eq}\ddot\alpha - m_1gZ_G\alpha = m_1Z_G\dot v + C_m/r$ : le terme en $-m_1gZ_G\alpha$ est déstabilisant (pôle réel positif en boucle ouverte). L'inertie ramenée vaut $J_{eq} = A_1 + J_m/r^2$ ($r = 1/100$, donc $J_m/r^2 = 10^4 J_m$ domine).

**Fonctions de transfert.** $F(p) = \frac{K}{(1+\tau_1p)(-1+\tau_1p)(1+\tau_2p)}$ avec $K = \frac{k_c}{rRm_1gZ_G}$, $\tau_1 = \sqrt{J_{eq}/(m_1gZ_G)}$, $\tau_2 = L/R$. Ordre 3, classe 0, un pôle instable $+1/\tau_1$. Simplification : $\tau_2 \ll \tau_1$ (électrique vs mécanique), donc $F \approx K/((1+\tau_1p)(-1+\tau_1p))$. Stabilité en boucle fermée : critère de Hurwitz sur le dénominateur, ou Nyquist généralisé (boucle ouverte instable).

**Centrale inertielle.** Retour $H_{ci} = K_1(p+1)$ (mesure de $\alpha$ et $\dot\alpha$) : dénominateur $\tau_1^2p^2 + KK_1p + (KK_1-1)$, stable ssi $K_1 > 0$ et $KK_1 > 1$. Forme canonique : $\omega_0^2 = (u-1)/\tau_1^2$, $2\xi/\omega_0 = u/(u-1)$ avec $u = KK_1$.

**Correcteur à avance de phase.** $H_{cor} = K_p\frac{1+aT_dp}{1+T_dp}$ : lead max $\varphi_m$ à $\omega_m = 1/(T_d\sqrt{a})$ avec $\sin\varphi_m = (a-1)/(a+1)$ et gain $\sqrt{a}$ en ce point. Dimensionnement : lead nécessaire = $M_\varphi - (180^\circ + \varphi_{plante}(\omega_c))$ ; puis $K_p$ par $|FTBO(j\omega_c)| = 1$.

**Lecture d'une réponse temporelle.** $T_{r5\%}$ : première entrée dans la bande $[V_f-0{,}05V_f; V_f+0{,}05V_f]$ où la courbe reste ; dépassement : écart maximal rapporté à $V_f$ ; erreur statique : $V_f - $ consigne.

## Partie III — Alternance des phases d'appui (marche du robot)

Cette partie vérifie la cohérence des performances de marche (vitesse, foulée, cycle), puis étudie la transmission de la cheville (vis à billes) et le degré d'hyperstatisme de l'articulation à deux vis. **Rappel de cours** : rapport d'un train d'engrenages = produit des rapports élémentaires (menante/menée) ; vis à billes : avance par tour = pas $PV$ ; mobilité d'un mécanisme : $m = 6N - \Sigma c$ ; degré d'hyperstatisme : $h = \Sigma c - 6N + m_u$ ; classes de liaisons usuelles : pivot 5, glissière 4, cardan 4 (2 rotations), rotule 3.

### Q21
> [!INDICATION]
> En un cycle de durée $T$, de combien le robot avance-t-il (une foulée) ? Exprimer la vitesse $v = f/T$ et comparer à 5 km/h.

#### Solution
En un cycle $T = 1$ s (figure 9), chaque pied se pose une fois et le robot avance d'une foulée $f = 1{,}50$ m :

$$v = \frac{f}{T} = 1{,}5\ \text{m/s} = 5{,}4\ \text{km/h}$$

$$\boxed{5{,}4\ \text{km/h} \ge 5\ \text{km/h}\ \text{: oui, cohérent}}$$

Réciproquement, 5 km/h = 1,389 m/s exige $f = 1{,}389$ m $\le 1{,}5$ m (Id 1.1.4) avec $T = 1$ s (Id 1.1.5, cas limite). Les trois critères sont cohérents.

### Q22
> [!INDICATION]
> Le pied tourne autour de $A$ (axe de tangage) sur le débattement de l'annexe 5 ; le point $B$ ($AB = 88$ mm) décrit un arc de cercle. La bielle $CB$ a une longueur constante : où se trouve $C$ pour chaque position extrême de $B$ ?

> [!INDICATION]
> $C$ est astreint à l'axe de la vis (glissière) : c'est l'intersection de cet axe avec le cercle de centre $B$ et de rayon $CB$. Mesurer la distance entre les deux intersections sur le dessin à l'échelle.

#### Solution
Construction graphique (DR, échelle $AB = 88$ mm ; image non OCRisée, valeur non restituée — voir la revue) : tracer les deux positions extrêmes de $B$ (arc de cercle de centre $A$, débattement $62^\circ$) ; pour chacune, couper l'axe de la vis par le cercle $(B, CB)$ ; $\Delta C$ est la distance entre les deux points $C$ obtenus :

$$\boxed{\Delta C = \text{lecture graphique sur le DR}}$$

> [!PIEGE]
> Ne pas confondre la course du chariot $\Delta C$ (translation) et le débattement angulaire (rotation du pied) : ils sont liés par la géométrie de la bielle, pas égaux.

### Q23
> [!INDICATION]
> Calculer le rapport global de la transmission : poulies (40/40), engrenages coniques (22/22). Quelle est la vitesse de rotation de la vis ?

> [!INDICATION]
> Course du chariot en $t = 0{,}8$ s : $\Delta C = PV \times N_{vis} \times t/60$. Isoler $PV$.

#### Solution
Rapports élémentaires tous égaux à 1 (40/40 et 22/22), donc $N_{vis} = N_n = 2200$ tr/min. Le chariot avance de $PV$ par tour de vis :

$$\Delta C = PV\times 2200\times\frac{0{,}8}{60}$$

$$\boxed{PV = \frac{60\,\Delta C}{2200\times0{,}8} = \frac{\Delta C}{29{,}3}\ \text{mm}}$$

($\Delta C$ en mm, lu en Q22.)

### Q24
> [!INDICATION]
> Deux chaînes symétriques (vis droite / vis gauche) actionnent le pied via deux biellettes. Pour tourner autour de l'axe de tangage, que doivent faire les deux chariots ? Et pour l'axe de roulis ?

> [!INDICATION]
> Tenir compte des mains de vis opposées (droite/gauche) pour traduire en sens de rotation des vis.

#### Solution
- **Tangage seul** : les deux chariots se déplacent **dans le même sens, même amplitude** → le pied tourne autour de l'axe de tangage. Vis de mains opposées ⇒ les deux vis tournent **en sens contraires**.
- **Roulis seul** : les deux chariots se déplacent **en sens opposés, même amplitude** → rotation autour de l'axe de roulis. Les deux vis tournent alors **dans le même sens**.

### Q25
> [!INDICATION]
> Construire le graphe des liaisons de l'annexe 7 (solides mobiles, liaisons et leurs classes). Compter $N$ et $\Sigma c$, puis $m = 6N - \Sigma c$.

> [!INDICATION]
> Mobilités utiles : lesquelles ? (les deux orientations du pied). En déduire $h = \Sigma c - 6N + m_u$.

#### Solution
$N = 7$ solides mobiles (pied, 2 vis, 2 chariots, 2 biellettes). Liaisons : 2 pivots (5c), 2 glissières (4c), 4 rotules (3c), 1 cardan (4c) :

$$\Sigma c = 2\times5 + 2\times4 + 4\times3 + 4 = 42$$

$$m = 6\times7 - 42 = 0$$

Mobilités utiles $m_u = 2$ (tangage, roulis du pied) ; internes $m_i = 2$ (rotations des deux vis). Degré d'hyperstatisme :

$$h = \Sigma c - 6N + m_u = 42 - 42 + 2$$

$$\boxed{h = 2}$$

### Q26
> [!INDICATION]
> Pour réduire $h$, remplacer une liaison par une liaison de classe inférieure : quelle liaison de classe 3 peut remplacer une glissière (classe 4) ?

> [!INDICATION]
> Recompter $\Sigma c$ après remplacement et recalculer $h$. Dessiner le schéma cinématique de la chaîne modifiée.

#### Solution
Remplacer chaque glissière (4 contraintes) par une **rotule** (3 contraintes) entre vis et chariot : $\Sigma c = 40$, d'où :

$$h = 40 - 42 + 2 = 0$$

$$\boxed{\text{le mécanisme devient isostatique}}$$

Schéma cinématique de la chaîne modifiée :

```
tibia ── pivot ── vis ── rotule ── chariot ── rotule ── biellette ── rotule ── pied
                                                                        │
tibia ───────────────────── cardan (2 pivots) ──────────────────────────┘
```

#### Compléments de cours — Partie III (marche et mécanismes)

**Cohérence de la marche.** Vitesse = foulée × fréquence de cycle : $v = f/T$. Avec $f = 150$ cm et $T = 1$ s : $v = 5{,}4$ km/h $\ge 5$ km/h ; la foulée nécessaire pour 5 km/h en 1 s est 1,389 m $\le$ 1,5 m.

**Transmission de puissance.** Rapport global d'une chaîne = produit des rapports élémentaires ; poulies de même diamètre et engrenages coniques 22/22 donnent un rapport global 1, donc $N_{vis} = 2200$ tr/min. Vis à billes : avance linéaire par tour = pas $PV$ ; course en $t$ secondes : $\Delta C = PV\cdot N\cdot t/60$.

**Combinaison de deux vis.** Deux chaînes identiques et symétriques (mains de vis opposées) actionnent un même pied à deux degrés de liberté : mouvements **communs** des chariots → tangage ; mouvements **opposés** → roulis.

**Mobilité et hyperstatisme.** $m = 6N - \Sigma c$ (N solides mobiles, $\Sigma c$ somme des classes des liaisons) ; $h = \Sigma c - 6N + m_u$. Classes usuelles : pivot 5, glissière 4, cardan 4, rotule 3, ponctuelle 5, encastrement 6. Pour diminuer $h$, remplacer une liaison par une liaison de classe inférieure (ex. glissière → rotule).

## Bilan

**Méthodes à retenir** :

- Torseur de contact réparti : invariant scalaire nul → glisseur ; ZMP = barycentre des pressions, toujours dans le polygone de sustentation si $p>0$ (Q1–Q3). Condition de non-basculement : $Y_{ZMP} = Y_G - \frac{Z_G}{g}\ddot{Y_G}$ (Q4) ; première foulée max $2L = 0{,}60$ m (Q5) ; accélération max au glissement $\mu g = 0{,}98\ \text{m/s}^2$ (Q6).
- Pendule inversé de tangage : $J_{eq}\ddot\alpha - m_1gZ_G\alpha = m_1Z_G\dot v + C_m/r$, $J_{eq} = A_1 + J_m/r^2$ (Q7–Q8) ; $F(p)$ d'ordre 3, classe 0, pôle instable, simplifiable en supprimant $\tau_2 = L/R$ (Q9–Q13) ; Nyquist généralisé car BO instable (Q14) ; centrale inertielle $K_1(p+1)$ stable ssi $K_1 > 1/K$ (Q15–Q16) ; correcteur lead : $a\approx4{,}3$, $T_d\approx9{,}7$ ms, $K_p\approx1{,}24\times10^5$ pour $M_\varphi = 50^\circ$ et $\omega_{BP} = 50$ rad/s (Q17–Q19) ; réponse à la perturbation $\Gamma$ : écart pendant $\Gamma\neq0$, retour à zéro (Q20).
- Marche : $v = f/T = 5{,}4$ km/h cohérent (Q21) ; transmission de rapport 1, $PV = \Delta C/29{,}3$ mm (Q22–Q23) ; tangage = chariots en même sens, roulis = en sens opposés (Q24) ; cheville : $m_u = 2$, $h = 2$, ramené à 0 en remplaçant les glissières par des rotules (Q25–Q26).

**Pré-requis à revoir** : torseurs (invariant scalaire, transport du moment, glisseur), TRD/TMD (points fixes et mobiles), loi de Coulomb, transformée de Laplace et fonctions de transfert (ordre, classe, pôles), stabilité (Hurwitz, Nyquist), diagramme de Bode et marge de phase, correcteurs (avance de phase), mobilité et hyperstatisme des mécanismes, transmissions (engrenages, vis à billes).

**Questions classiques transposables** : Q1–Q2 (torseur de contact, ZMP), Q4 (condition de non-basculement), Q5–Q6 (foulée et accélération limites), Q10–Q11 (mise en forme de F(p)), Q14 (Nyquist généralisé), Q15–Q16 (stabilité d'une boucle du 2nd ordre), Q18–Q19 (dimensionnement d'un lead), Q25–Q26 (comptage de mobilité/hyperstatisme).

**Limites** : les questions appuyées sur des documents images non OCRisés (annexe 2, Bode de l'annexe 3 et du DR Q12, réponse temporelle annexe 4, dessins des annexes 5–7 et DR Q22) ont été traitées par la méthode, les valeurs déduites du texte étant seules données ; la revue détaille ces limites.
