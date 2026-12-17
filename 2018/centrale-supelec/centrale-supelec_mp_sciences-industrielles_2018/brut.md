# Centrale-Supélec MP — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrices autorisées. Ses 37 questions portent sur le robot sphérique Sphero : élaboration des consignes tactiles, commande différentielle de deux moteurs, stabilité en tangage et asservissement en lacet. Les valeurs reconstituées à partir d’un modèle sont distinguées des mesures lorsque le tracé d’une figure manque dans l’extraction.

## Partie I — Présentation du support

**I.A — Description du robot Sphero.** Deux roues motrices prennent appui sur la face intérieure d’une coque sphérique. La coque roule sur le sol.

**I.B — Manipulation et déplacement du robot Sphero.** Le smartphone transmet un cap et une vitesse. Le module interne change d’orientation pour imposer le cap, puis entraîne la coque dans la direction choisie.

## Partie II — Étude préliminaire et respect de l’exigence 2 de maniabilité

### Q1
#### Solution

Il faut **une nouvelle consigne par changement de direction de la trajectoire théorique**, y compris au départ si le premier tronçon n’a pas le cap initial de $0^\circ$. Un clic de mise en marche à cap inchangé n’est pas un changement de cap.

Pour un tronçon de composantes $\Delta d$ vers la droite et $\Delta f$ vers l’avant du repère initial, le cap absolu à imposer, en degrés, est :

$$C=\left(\frac{180}{\pi}\operatorname{atan2}(\Delta d,\Delta f)\right)\bmod 360.$$

La partie VIII indique que **trois clics suffisent lors de l’essai corrigé**. Ce décompte expérimental ne donne pas les directions successives de la ligne théorique. Celle-ci n’est pas visible sur la figure 5 extraite : le minimum géométrique et la liste numérique des caps ne peuvent pas être certifiés à partir des seules étiquettes de clics.

### Q2
#### Solution

La figure 5 recense **huit actions**, de « Clic 1 » à « Clic 8 ». L’utilisateur doit corriger la direction au cours du parcours, alors que l’essai est conduit sans perturbation et à vitesse réduite. Il ne lui faudra que trois actions pour le parcours avec asservissement. **L’exigence 2 de maniabilité n’est pas satisfaite sans asservissement.**

## Partie III — Interfaçage utilisateur / Sphero (exigence 1 de contrôle)

### III.A — Présentation de la technologie des écrans tactiles capacitifs

La matrice des mesures capacitives localise le contact. Dans le modèle retenu, son pas est celui des pixels.

### III.B — Interface graphique et respect de l’exigence 1

### Q3
#### Solution

Soit $d=11{,}938\ \mathrm{cm}$ la diagonale. Les pixels étant carrés, le rapport des côtés vaut $1334/750$. Par le théorème de Pythagore, la largeur $\ell$ et la hauteur $h$ sont :

$$\begin{aligned}
\ell&=\frac{1334d}{\sqrt{1334^2+750^2}}\simeq10{,}41\ \mathrm{cm},\\
h&=\frac{750d}{\sqrt{1334^2+750^2}}\simeq5{,}85\ \mathrm{cm}.
\end{aligned}$$

### Q4
#### Solution

Le côté d’un pixel vaut :

$$\boxed{s=\frac{d}{\sqrt{1334^2+750^2}}\simeq 0{,}00780\ \mathrm{cm}}$$

soit environ $78\ \mu\mathrm{m}$.

### Q5
#### Solution

Le carré de contact a pour côté $1\ \mathrm{cm}$. Le nombre de pixels par côté vaut $\lceil 1/s\rceil$ avec $s$ exprimé en centimètres. Comme $1/s\simeq128{,}2$, les dimensions demandées sont **129 × 129 pixels**.

### Q6
#### Solution

**Oui.** Le diamètre du curseur, 170 pixels, représente environ $1{,}33\ \mathrm{cm}$, contre $1\ \mathrm{cm}$ de largeur de contact. Le doigt peut sélectionner et déplacer le curseur. Il n’est pas nécessaire que tous les coins du carré modélisant le contact soient contenus dans le disque : la commande exploite le centre du contact.

### III.C — Consignes utilisateur

### Q7
#### Solution

Pour un centre de contact en `A[i][j]`, $i$ est la ligne, comptée vers le bas, et $j$ la colonne, comptée vers la droite. Avec le centre entier du cadran en colonne 667 et ligne 375 :

$$\boxed{(X,Y)=(j-667,\ i-375)}$$

### Q8
#### Solution

Le rayon fixe la vitesse. L’angle est compté depuis le haut de l’écran vers la droite. Au centre, le cap est indifférent pour la translation ; on convient de renvoyer `0.0`.

```python
from math import atan2, degrees, hypot

def Get_CV(X, Y):
    r = hypot(X, Y)
    if r > 305:
        return None, None
    if r == 0:
        return 0.0, 0.0
    C = degrees(atan2(X, -Y)) % 360.0
    V = 100.0 * r / 305.0
    return C, V
```

### III.D — Algorithme de commande du Sphero

### Q9
#### Solution

```python
while True:  # tant que le Sphero n'est pas éteint
    A = Get_A()
    while On_cursor(A):
        if On_dial(A):
            C, V = Get_CV(*Get_XY(A))
            if V is not None:
                if V > 0.0:
                    Set_heading(C)
                Set_speed(V)
        # Hors cadran et doigt non levé : ne rien modifier.
        A = Get_A()
    Set_speed(0.0)
    # Le curseur sans contact revient au centre dans l'interface.
```

Le curseur suit le doigt, y compris hors du cadran. La sortie du cadran conserve donc les derniers ordres ; la perte du contact, elle, impose l’arrêt.

## Partie IV — Architecture détaillée du robot Sphero

### Q10
#### Solution

Complétion fonctionnelle de la figure A :

| Fonction | Constituants ou signaux à porter |
|---|---|
| Acquérir les consignes | Écran tactile et application du smartphone : cap et vitesse ; transmission radio Bluetooth à la carte du robot. |
| Acquérir le comportement du Sphero | Centrale inertielle : magnétomètre pour la référence d’orientation, accéléromètre pour les accélérations, gyromètre pour les vitesses angulaires. |
| Acquérir un taux de rotation | Gyromètre pour la rotation du module ; pour un retour pris sur l’arbre moteur, fonction capteur de vitesse de l’arbre. La technologie de ce dernier retour n’est pas lisible. |
| Coder, traiter | Microcontrôleur : élaborer les ordres de pilotage des motorisations. |
| Alimenter → moduler | Batterie → hacheur piloté par la carte : énergie électrique, puis énergie électrique modulée. |
| Convertir → transmettre → agir | Moteur à courant continu droit → réducteur à engrenage → roue droite en contact avec la coque. |

La sortie est le **déplacement du Sphero à la vitesse et au cap commandés**. La seconde chaîne de puissance agit sur la roue gauche.

## Partie V — Déplacement et réglage de cap du robot Sphero

### V.A — Modélisation et paramétrage

### Q11
#### Solution

Dans les matrices ci-dessous, la première colonne est la rotation et la seconde la vitesse en $A$, dans la base $\mathcal B_{6'}$. Le transport de $O$ vers $A$ donne $\vec V_{A,6/1}=Lr_{61}\vec y_{6'}$. Le pivot $2/6$ a une vitesse nulle en $A$. Enfin, on transporte le torseur $1/2$ de $I$ vers $A$ avec $\overrightarrow{IA}=R\vec z_{6'}$. Il vient :

$$\begin{aligned}
\{\mathcal V_{6/1}\}_A&=\begin{pmatrix}p_{61}&0\\0&Lr_{61}\\r_{61}&0\end{pmatrix},\\
\{\mathcal V_{2/6}\}_A&=\begin{pmatrix}p_{26}&0\\0&0\\0&0\end{pmatrix},\\
\{\mathcal V_{1/2}\}_A&=\begin{pmatrix}-p_{21}&-Rq_{21}\\-q_{21}&Rp_{21}\\-r_{21}&0\end{pmatrix}.
\end{aligned}$$

### Q12
#### Solution

La somme des trois torseurs de Q11 est nulle. La projection de la fermeture des rotations sur $\vec z_{6'}$ donne $r_{61}-r_{21}=0$. L’expression de $r_{21}$ fournie conduit à :

$$\boxed{r_{61}=\frac{kR}{2L}(p_{36}-p_{56})}$$

Ainsi $\lambda=kR/(2L)$.

### Q13
#### Solution

La fermeture des vitesses en $A$, projetée sur $\vec y_{6'}$, donne $Lr_{61}+Rp_{21}=0$. En substituant Q12 :

$$\boxed{p_{21}=-\frac{k}{2}(p_{36}-p_{56})}$$

### Q14
#### Solution

Suivant $\vec x_{6'}$, la fermeture des rotations donne $p_{61}=p_{21}-p_{26}$. L’engrenage extérieur impose $p_{26}=-kp_{36}$. Ainsi :

$$\boxed{p_{61}=\frac{k}{2}(p_{36}+p_{56})}$$

On a donc $\mu=k/2=0{,}105$.

### V.B — Comportement des actionneurs pour un changement de cap

### Q15
#### Solution

Le changement de cap pur ne doit induire aucun tangage relatif : **$p_{61}=0$.**

### Q16
#### Solution

D’après Q14, la somme des taux doit s’annuler :

$$\boxed{p_{56}=-p_{36}}$$

Les moteurs tournent à même vitesse en valeur absolue, en sens opposés.

### V.C — Comportement des actionneurs pour un déplacement en ligne droite

### Q17
#### Solution

Le cap étant constant, il ne doit pas y avoir de lacet relatif : **$r_{61}=0$.**

### Q18
#### Solution

D’après Q12, il faut annuler la différence des taux :

$$\boxed{p_{56}=p_{36}}$$

### V.D — Vitesse d’avance et respect de l’exigence 2.3 de déplacement

### Q19
#### Solution

Le roulement sans glissement donne $\vec V_{K,1/0}=\vec 0$. Comme $\overrightarrow{KO_s}=R_s\vec z_s$, le transport de la vitesse en $O_s$, projeté sur $\vec y_s$, donne :

$$\boxed{v=-R_s p_{10}}$$

### Q20
#### Solution

En ligne droite, la vitesse de tangage absolue du châssis est $\dot\alpha$. En régime établi, l’angle est constant : **$p_{60}=0$.**

### Q21
#### Solution

La composition $\vec\Omega_{6/0}=\vec\Omega_{6/1}+\vec\Omega_{1/0}$, projetée sur l’axe commun $\vec x_s$, donne $0=p_{61}+p_{10}$. Donc **$p_{10}=-p_{61}$.**

### Q22
#### Solution

Les résultats de Q14, Q19 et Q21 donnent :

$$\boxed{v=R_s\frac{k}{2}(p_{36}+p_{56})}$$

Les deux moteurs atteignent ensemble $1200(2\pi/60)=40\pi\ \mathrm{rad\,s^{-1}}$. La vitesse maximale calculée est :

$$v_{\max}=0{,}074\times0{,}21\times40\pi\simeq1{,}95\ \mathrm{m\,s^{-1}}.$$

**Le dimensionnement est cohérent avec les $2\ \mathrm{m\,s^{-1}}$ annoncés** pour 2.3.2, à l’arrondi près. Le calcul ne démontre pas le franchissement d’un seuil strict de $2{,}00\ \mathrm{m\,s^{-1}}$, ni les autres critères de 2.3.

## Partie VI — Comportement en tangage du Sphero (exigences 2.2.1 et 2.2.1.1)

### VI.A — Analyse de l’agencement mécanique du robot

### Q23
#### Solution

La symétrie des masses donne $x_g=y_g=0$. Par barycentration suivant $\vec z_{6'}$ :

$$z_g=\frac{m_s h_s-2m_b h_b-2m h_m-2m_r h_r-m_i h_i}{M}.$$

La carte en $O_s$ ne contribue pas au numérateur. En grammes et millimètres, le moment statique est $-2069\ \mathrm{g\,mm}$, d’où :

$$\boxed{(x_g,y_g,z_g)\simeq(0,\ 0,\ -18{,}0)\ \mathrm{mm}}$$

### Q24
#### Solution

À l’arrêt, $G$ est **à la verticale sous $O_s$**. Le poids n’exerce pas de moment de tangage dans cette position. Une inclinaison fait apparaître un moment de rappel : l’équilibre est stable. Cette disposition ne suffit pas, à elle seule, à prouver l’absence d’oscillations transitoires.

### VI.B — Comportement en tangage du module interne

### Q25
#### Solution

Les actions extérieures sur l’ensemble $\{1,2,3,4,5,6\}$ sont :

- le **poids** $-Mg\vec z_s$, appliqué en $G$ ;
- l’**action du sol** en $K$, de résultante $T_{01}\vec y_s+N_{01}\vec z_s$ et de moment nul en $K$.

Les actions des moteurs, des roues et de la coque les uns sur les autres sont internes.

### Q26
#### Solution

À $\alpha$ constant, la masse prise en compte est en translation et $\vec a_G=a\vec y_s$. Le moment dynamique en $G$ est nul. Avec $\overrightarrow{KG}=R_s\vec z_s+z_g\vec z_6$, le transport en $K$ donne :

$$\boxed{\vec\delta_K=\overrightarrow{KG}\wedge Ma\vec y_s=-Ma(R_s+z_g\cos\alpha)\vec x_s}$$

### Q27
#### Solution

On applique le **théorème du moment dynamique en $K$**, dans le référentiel galiléen du sol. La réaction de contact n’y a pas de moment. Comme $\vec z_6=-\sin\alpha\,\vec y_s+\cos\alpha\,\vec z_s$, le moment du poids en $K$ vaut $Mgz_g\sin\alpha\,\vec x_s$. Par Q26 :

$$-Ma(R_s+z_g\cos\alpha)=Mgz_g\sin\alpha.$$

Ainsi :

$$\boxed{a(\alpha,z_g,R_s)=\frac{-g z_g\sin\alpha}{R_s+z_g\cos\alpha}}$$

### Q28
#### Solution

Avec $z_g=-18\ \mathrm{mm}$, $R_s=74\ \mathrm{mm}$ et $g=9{,}81\ \mathrm{m\,s^{-2}}$, on trouve :

$$a(40^\circ)=\frac{9{,}81\times18\sin40^\circ}{74-18\cos40^\circ}\simeq1{,}89\ \mathrm{m\,s^{-2}}.$$

Cette valeur dépasse $1{,}5\ \mathrm{m\,s^{-2}}$. La fonction étant croissante, l’accélération prescrite correspond à **$\alpha\simeq29{,}7^\circ<40^\circ$**. L’exigence **2.2.1.1 est satisfaite dans le régime étudié**.

### VI.C — Conclusion sur l’étude menée

La répartition des masses procure le rappel gravitaire et permet l’assiette calculée sans commande active de tangage. La durée du transitoire d’arrêt n’a pas été calculée.

## Partie VII — Performances en changement de cap du Sphero (exigence 2.1 de suivi de cap)

### VII.A — Commande en lacet du module interne

### Q29
#### Solution

Pour l’échelon de $1\ \mathrm V$, $K_m$ est la vitesse finale divisée par $1\ \mathrm V$ ; $\tau_m$ est l’instant où la vitesse atteint $63{,}2\,\%$ de cette valeur finale.

La courbe de la figure 18 n’est pas lisible. On peut néanmoins reconstituer les valeurs approchées à partir des coefficients de Q31. Posons $G=2\lambda(180/\pi)K_m$ et notons $c_0=1\ \mathrm{V/deg}$ le gain du correcteur unité. Avec $a_0=0{,}019\ \mathrm{s^2}$ et $b_0=0{,}17\ \mathrm s$, Q31 donne :

$$\begin{aligned}
G&=\frac{1}{c_0 b_0-K_g}\simeq7{,}04\ \mathrm{deg\,s^{-1}\,V^{-1}},\\
K_m&=\frac{G}{2\lambda(180/\pi)}\simeq0{,}83\ \mathrm{rad\,s^{-1}\,V^{-1}},\\
\tau_m&=a_0 c_0 G\simeq0{,}134\ \mathrm s.
\end{aligned}$$

Ce sont des **estimations indirectes**, tributaires de l’arrondi des coefficients.

### Q30
#### Solution

Le schéma B est défini par les relations suivantes, sous conditions initiales nulles. $R_{\mathrm{rad}}$ et $R_{\mathrm{deg}}$ désignent le même taux de **lacet** dans deux unités.

$$\begin{aligned}
\varepsilon&=\beta_c-\beta,\\
U_c&=C(p)\varepsilon,\\
U&=U_c-K_g R_{\mathrm{deg}},\\
\Omega_m&=\frac{K_m}{1+\tau_m p}\,U \qquad\text{(sur chaque branche)},\\
R_{\mathrm{rad}}&=\lambda(\Omega_m+\Omega_m),\\
R_{\mathrm{deg}}&=\frac{180}{\pi}R_{\mathrm{rad}},\\
\beta&=\frac{1}{p}R_{\mathrm{deg}}.
\end{aligned}$$

Le retour d’angle est **unitaire et négatif**. Le retour gyrométrique est **négatif, pris avant l’intégrateur et après conversion en degrés par seconde**. Le sommateur des deux branches est positif car le signe opposé du moteur gauche est déjà pris en compte dans $r_{61}=2\lambda\omega_m$.

### Q31
#### Solution

La boucle interne fermée a pour transfert :

$$\frac{R_{\mathrm{deg}}}{U_c}=\frac{G}{1+K_gG+\tau_m p}.$$

On lui associe l’intégrateur, le gain $c_0$ et le retour unitaire d’angle. La fonction en boucle fermée est :

$$\boxed{H(p)=\frac{1}{1+b_0p+a_0p^2}}$$

avec :

$$\begin{aligned}
b_0&=\frac{1+K_gG}{c_0G},\\
a_0&=\frac{\tau_m}{c_0G}.
\end{aligned}$$

C’est un deuxième ordre de gain statique 1, de pulsation propre $\omega_0=1/\sqrt{a_0}$ et d’amortissement $\xi=b_0/(2\sqrt{a_0})$.

### Q32
#### Solution

Les coefficients numériques donnent $\omega_0\simeq7{,}25\ \mathrm{rad\,s^{-1}}$ et $\xi\simeq0{,}617$. Pour cet amortissement, le temps réduit à 5 % vaut environ $5{,}2$ (dernier franchissement de la bande du deuxième ordre). Ainsi :

$$\boxed{t_{r5\%}\simeq\frac{5{,}2}{7{,}25}\simeq0{,}72\ \mathrm s}$$

### Q33
#### Solution

- **Précision : satisfaite.** Le système est stable et $H(0)=1$ ; l’erreur finale sur échelon est nulle.
- **Rapidité : non satisfaite.** Le temps de réponse dépasse $0{,}3\ \mathrm s$.
- **Absence de dépassement : non satisfaite.** Le deuxième ordre est sous-amorti. Son premier dépassement relatif vaut $\exp(-\pi\xi/\sqrt{1-\xi^2})\simeq8{,}5\,\%$.

Une **correction à avance de phase** permet d’augmenter la bande passante tout en apportant de la marge de phase à la coupure.

### VII.B — Optimisation de la commande en lacet

### Q34
#### Solution

Notons $T_z=0{,}12\ \mathrm s$ et $T_p=0{,}01\ \mathrm s$ les constantes du correcteur. Ses cassures sont $\omega_z=1/T_z\simeq8{,}33\ \mathrm{rad\,s^{-1}}$ et $\omega_p=1/T_p=100\ \mathrm{rad\,s^{-1}}$. Pour $K_c=1$, les éléments du tracé sur C sont :

| Intervalle de pulsations | Gain asymptotique en dB | Phase asymptotique en marches |
|---|---:|---:|
| $\omega<\omega_z$ | $0$ | $0^\circ$ |
| $\omega_z<\omega<\omega_p$ | $20\log_{10}(\omega/\omega_z)$ | $+90^\circ$ |
| $\omega>\omega_p$ | $20\log_{10}(T_z/T_p)\simeq21{,}6$ | $0^\circ$ |

La phase réelle vaut $\arctan(T_z\omega)-\arctan(T_p\omega)$, soit environ **$+44{,}5^\circ$ à $10\ \mathrm{rad\,s^{-1}}$**. L’avance est donc disponible près de la coupure visée ; elle permet de rechercher la rapidité sans sacrifier l’amortissement.

### Q35
#### Solution

La boucle ouverte non corrigée est $H/(1-H)=1/[p(b_0+a_0p)]$. Avec l’avance de phase et $K_c=1$, son module à la coupure voulue est :

$$|L_1(j10)|=\frac{\sqrt{1+1{,}2^2}}{\sqrt{1+0{,}1^2}\,10\sqrt{0{,}17^2+0{,}19^2}}\simeq0{,}610.$$

Le niveau à relever sur la figure 20 est donc d’environ $-4{,}3\ \mathrm{dB}$ d’après le modèle. Pour atteindre $0\ \mathrm{dB}$ :

$$\boxed{K_c=\frac{1}{|L_1(j10)|}\simeq1{,}64}$$

### Q36
#### Solution

Pour l’essai de $10^\circ$, les critères sont un palier à $10^\circ$, aucun pic au-dessus de $10^\circ$ et une entrée définitive dans $[9{,}5^\circ,10{,}5^\circ]$ au plus tard à $0{,}3\ \mathrm s$.

Le modèle corrigé de Q35 donne :

$$H_c(p)=\frac{K_c(1+T_zp)}{p(b_0+a_0p)(1+T_pp)+K_c(1+T_zp)}.$$

Son gain statique vaut 1. Avec le réglage calculé, ses pôles sont environ $-7{,}21$, $-13{,}6$ et $-88{,}2$ en $\mathrm{s^{-1}}$. Le zéro $-8{,}33\ \mathrm{s^{-1}}$ s’intercale entre les deux pôles lents : leur facteur avec ce zéro a deux résidus positifs. La mise en série avec le dernier pôle conserve une réponse impulsionnelle positive. **La réponse indicielle prévue est donc sans dépassement, d’erreur finale nulle ; elle atteint $9{,}5^\circ$ vers $0{,}30\ \mathrm s$.**

La rapidité prévue est **au seuil demandé**, à la précision des coefficients. Le tracé de l’essai figure 21 manque : on ne peut pas transformer cette prévision en mesure ni certifier de quel côté du seuil se trouve le temps expérimental.

## Partie VIII — Conclusion et synthèse

### Q37
#### Solution

1.2 (Q8–9, S-C) : cap et vitesse commandables. 2.3.2 (Q22, S-C) : vitesse maximale voisine de 2 m/s. 2.2.1.1 (Q28, S-C) : tangage inférieur à 40° à l’accélération prescrite. 2.1.1 à 2.1.3 (Q36, S-C) : réponse prévue sans dépassement ni erreur finale, rapidité au seuil. 2 (figures 5 et 22, L-C) : trois clics contre huit, la maniabilité s’améliore. 2.3.1 (figure 22, L-C) : le seuil de 25 cm reste à vérifier sur le tracé.

## Bilan

La **somme** des taux moteurs commande l’avance ; leur **différence** commande le lacet. La position basse du centre de gravité permet de respecter la limite de tangage au point de fonctionnement étudié. L’asservissement corrigé traite le défaut essentiel de la commande initiale : le nombre d’interventions de l’utilisateur sur le parcours passe de huit à trois.
