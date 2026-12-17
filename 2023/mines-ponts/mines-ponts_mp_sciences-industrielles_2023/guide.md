# Mines-Ponts MP — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b313b9a3a3436d6af7f76c2e8edee5a02f5e87dc#diff-63fe594ca7293505d0da19cfd91e595cc44197ec104e3dce1a249fcf99b95486) |

## Présentation du sujet

Sujet « Le sismomètre SEIS » de l'épreuve de Sciences industrielles Mines-Ponts MP 2023 (11 pages, 26 questions, 7 parties). La sonde InSight, posée sur Mars le 26 novembre 2018, embarque le sismomètre SEIS : deux sismomètres indépendants (VBB et SP) protégés par un bouclier thermique et une coque de protection. Le VBB comporte **trois systèmes pendulaires identiques** enfermés dans une sphère en titane sous vide, sensibles à la bande [0,01 ; 0,5] Hz ; le SP couvre les hautes fréquences [0,1 ; 50] Hz. On n'étudie ici que le VBB.

Chaque système du VBB associe un **pendule inversé** à un bâti : l'articulation à lamelles constitue l'axe de rotation du pendule (mouvements de très faible amplitude, sans jeu, frottements visqueux faibles) ; un **ressort à lame souple** recourbé en demi-cercle exerce en permanence un moment de rappel qui compense l'instabilité du pendule inversé ; un **mécanisme de réglage à distance** déplace une masselotte le long du pendule pour ajuster la position d'équilibre (utile contre les défauts d'inclinaison du sol martien) ; des **bobines de contre-réaction** (HF et BF) génèrent un moment de rappel commandé pour l'asservissement.

**Découpage et notions mobilisées** :

- **Partie 2 — Réglage de la position d'équilibre (Q1–Q2)** : statique du solide (PFS, moment en un point, projection sur l'axe de rotation), moment de précontrainte, exigence 1.1 (±0,9 N·mm) ;
- **Partie 3 — Sensibilité intrinsèque (Q3–Q10)** : moment cinétique/dynamique, point mobile dans un référentiel galiléen, équation du mouvement, linéarisation autour de $\alpha_0$, transformée de Laplace, FT du second ordre, stabilité, gain A, Bode, exigences 2.1 et 2.2 ;
- **Partie 4 — Asservissement (Q11–Q18)** : schéma-blocs, FTBO/FTBF, pôles, choix de $K_1$, forme simplifiée, correcteur PI ($\tau_4$, $K_4$), écart statique, exigences 3.1–3.4, type de filtre ;
- **Partie 5 — Insensibilité au bruit (Q19–Q22)** : trois directions de sensibilité à 120° en azimut, matrice P, recombinaison, bruit commun, choix de $\alpha_0$ ;
- **Partie 6 — Filtrage et stockage (Q23–Q25)** : Shannon, échantillonnage, 24 bits, capacité mémoire ;
- **Partie 7 — Synthèse (Q26)**.

**Difficulté et gestion du temps** : 26 questions enchaînées sur un même support ; les questions de calcul direct (Q2, Q7–Q9, Q12–Q13, Q23–Q25) rapportent vite, la partie 4 (asservissement) est la plus longue — la réserver après avoir traité les parties 2, 3 et 6. **Questions abordables à ne pas manquer** : Q2, Q7–Q9, Q12–Q13, Q20–Q22, Q23–Q25.

## Partie 2 — Réglage de la position d'équilibre du pendule

Cette partie applique la statique du solide au pendule inversé à l'équilibre sur Mars : on exprime le moment de précontrainte du ressort (Q1), puis le moment créé par le déplacement de la masselotte de réglage (Q2), que l'on compare à l'exigence 1.1. **Rappel de cours** : pour un solide en équilibre autour d'un axe fixe $(O,\vec{z})$, la projection du théorème du moment statique s'écrit $\sum \vec{\mathcal{M}}_O^{\,\mathrm{ext}}\cdot\vec z=0$ ; le moment d'une force $\vec{F}$ appliquée en P vaut $(\overrightarrow{OP}\wedge\vec{F})\cdot\vec{z}$ ; une liaison pivot parfaite transmet un moment nul selon son axe.

### Q1
> [!INDICATION]
> Isoler le pendule (2) et faire le bilan des actions mécaniques extérieures : poids, ressort, articulation.

> [!INDICATION]
> Projeter le théorème du moment statique sur l'axe du pivot en $O_1$. Chercher le bras de levier du poids à partir de la projection horizontale de $\overrightarrow{O_1G}$.

#### Solution
On isole le pendule (2) dans le référentiel du sol, supposé galiléen en l'absence de séisme. D'après l'annexe 2, il subit trois actions extérieures.

- Le poids $-M g_M\vec y_1$ appliqué en $G$ a pour moment axial $(d\vec y_2\wedge(-M g_M\vec y_1))\cdot\vec z_1=dM g_M\sin\alpha_{eq}$.
- L'ensemble ressort et articulation exerce le couple de rappel de moment axial $C_0-k(\alpha_{eq}-\alpha_0)$.
- La réaction du bâti au pivot en $O_1$ comporte un moment visqueux $-\mu\dot\alpha$ selon $\vec z_1$, nul à l'équilibre.

PFS à l'équilibre ($\alpha = \alpha_{eq}$), en O1, projeté sur $\vec{z_1}$ :

$$
0 = C_0 - k(\alpha_{eq}-\alpha_0) + dM g_M \sin\alpha_{eq}
$$

$$
\boxed{C_0 = k(\alpha_{eq}-\alpha_0) - dM g_M \sin\alpha_{eq}}
$$

Si $\alpha_{eq} = \alpha_0$ : $C_0 = -dM g_M\sin\alpha_0$ (le ressort compense exactement le moment de pesanteur du pendule inversé).

> [!METHODE]
> Au pivot, projeter le bilan des moments sur l'axe de rotation élimine les inconnues de liaison transversales. Vérifier séparément si un couple de frottement subsiste sur cet axe.

### Q2
> [!INDICATION]
> Le déplacement de la masselotte le long de $\vec{y_2}$ change la position du centre d'inertie : exprimer le moment supplémentaire de son poids par rapport à l'axe de rotation.

> [!INDICATION]
> Repérer sur la figure 3 les deux extrémités de la cote $c$ et la position centrale. Projeter horizontalement le déplacement depuis cette position.

#### Solution
La cote $c=18\ \mathrm{mm}$ de la figure 3 relie les deux butées. Le déplacement algébrique $\ell$ de la masselotte de masse $m=60\ \mathrm{g}$ le long de $\vec y_2$ varie donc entre les positions $\pm9\ \mathrm{mm}$ autour du centre. La variation du moment du poids selon $\vec z_1$ vaut

$$
\Delta C=m g_M\ell\sin\alpha_0.
$$

Avec $\alpha_{eq}=\alpha_0=30^\circ$ et $g_M\simeq 4\ \mathrm{m\,s^{-2}}$, on obtient en N·mm

$$
\begin{aligned}
\max|\Delta C|&=m g_M\frac{c}{2}\sin\alpha_0\\
&=0{,}060\times4\times9\times0{,}5\\
&=\boxed{1{,}08\ \mathrm{N\,mm}}.
\end{aligned}
$$

La plage de réglage de $-1{,}08$ à $+1{,}08\ \mathrm{N\,mm}$ couvre les $\pm0{,}9\ \mathrm{N\,mm}$ demandés. **L'exigence 1.1 est satisfaite.**

> [!PIEGE]
> Les $2{,}16\ \mathrm{N\,mm}$ correspondent à la variation totale entre les butées. Pour vérifier l'exigence symétrique, comparer les moments par rapport au réglage central.

#### Compléments de cours — Partie 2 (statique du pendule inversé)

**Moment d'une force par rapport à un axe.** Pour une force $\vec{F}$ appliquée en P, le moment selon l'axe $(O,\vec{z})$ vaut $(\overrightarrow{OP}\wedge\vec{F})\cdot\vec{z}$.

Pour le pendule inversé, $\overrightarrow{OG}=d\vec y_2$. L'angle $\alpha$ est compté de la verticale vers $\vec y_2$. Le moment axial du poids vaut $dM g\sin\alpha$.

Ce moment est nul quand le pendule est vertical et croît entre $0$ et $90^\circ$. La précontrainte $C_0$ et la raideur $k$ de l'ensemble ressort et articulation permettent de le compenser.

**Déplacement du centre d'inertie.** La masselotte est incluse dans la masse totale $M$. Si elle se déplace de $\ell$ le long de $\vec y_2$, la relation du barycentre donne $M\Delta d=m\ell$. La variation du moment du poids vaut donc $M g_M\Delta d\sin\alpha=m g_M\ell\sin\alpha$.

## Partie 3 — Sensibilité intrinsèque d'un pendule à un séisme

En cas de séisme, le bâti (1) est en translation par rapport à R0 selon $\vec{x_1},\vec{y_1}$ (pas de rotation : $\vec{\Omega}_{1/0}=\vec{0}$) : le référentiel du bâti n'est plus galiléen. Cette partie établit l'équation du mouvement du pendule (Q3–Q5), la linéarise autour de $\alpha_0$ (Q6), en déduit la FT du second ordre et sa stabilité (Q7–Q8), le comportement du gain $A$ près de la limite de stabilité (Q9), puis la vérification de l'exigence 2.2 sur le Bode (Q10).

**Rappel de cours.** Le moment cinétique en un point $O$ est $\vec{\sigma}(O,2/R_0) = \int_{(2)}\overrightarrow{OP}\wedge\vec V(P,2/R_0)\,\mathrm dm$. Si $O$ se déplace dans $R_0$, il faut tenir compte de sa vitesse dans le champ des vitesses du solide et dans la dérivation du moment cinétique.

Pour linéariser, on utilise $\sin(\alpha_0+\Delta\alpha) \approx \sin\alpha_0 + \cos\alpha_0\,\Delta\alpha$. La forme canonique du second ordre est $H(p) = \dfrac{A}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$. La stabilité exige des coefficients strictement positifs au dénominateur ainsi normalisé.

### Q3
> [!INDICATION]
> Décomposer la vitesse d'un point du pendule dans $R_0$ en la vitesse du pivot et la vitesse due à la rotation autour de ce pivot. Utiliser la matrice d'inertie de l'annexe 3.

#### Solution
Le pivot est mobile dans $R_0$. On pose $\vec V=\vec V(O_1,1/R_0)=V_x\vec x_1+V_y\vec y_1$. Puisque le bâti est en translation, tout point $P$ du pendule vérifie

$$
\vec V(P,2/R_0)=\vec V+\dot\alpha\,\vec z_1\wedge\overrightarrow{O_1P}.
$$

Dans l'intégrale du moment cinétique en $O_1$, la translation donne $M\overrightarrow{O_1G}\wedge\vec V$. La rotation donne $J\dot\alpha\,\vec z_1$ car $\vec z_1$ est axe principal d'inertie en $O_1$ (annexe 3). Avec $\overrightarrow{O_1G}=d\vec y_2$, on obtient

$$
\begin{aligned}
\vec\sigma(O_1,2/R_0)&=J\dot\alpha\,\vec z_1+dM\vec y_2\wedge\vec V\\
&=\boxed{\big[J\dot\alpha-dM(V_x\cos\alpha+V_y\sin\alpha)\big]\vec z_1}.
\end{aligned}
$$

### Q4
> [!INDICATION]
> Avant de dériver le résultat de Q3, écrire la relation entre moment dynamique et moment cinétique en un point mobile.

> [!INDICATION]
> Utiliser $\dot{\vec x}_2=\dot\alpha\,\vec y_2$ dans $R_0$. Regrouper les termes en $\dot\alpha$ puis projeter l'accélération du sol sur $\vec x_2$.

#### Solution
En $O_1$ mobile, la relation entre les deux moments s'écrit dans $R_0$

$$
\vec\delta(O_1,2/R_0)=\left.\frac{\mathrm d\vec\sigma(O_1,2/R_0)}{\mathrm dt}\right|_{R_0}
+\vec V\wedge M\vec V(G,2/R_0).
$$

Avec $\vec V(G,2/R_0)=\vec V-d\dot\alpha\,\vec x_2$ et $\dot{\vec x}_2=\dot\alpha\,\vec y_2$, la projection donne

$$
\begin{aligned}
\dot{\vec\sigma}\cdot\vec z_1&=J\ddot\alpha-dM\big(\dot{\vec V}\cdot\vec x_2+\dot\alpha\,\vec V\cdot\vec y_2\big),\\
\big(\vec V\wedge M\vec V(G,2/R_0)\big)\cdot\vec z_1&=dM\dot\alpha\,\vec V\cdot\vec y_2 .
\end{aligned}
$$

Les termes en $\dot\alpha$ s'annulent, d'où

$$
\boxed{\begin{aligned}
\vec\delta(O_1,2/R_0)\cdot\vec z_1&=J\ddot\alpha-dM\gamma_{x2},\\
\gamma_{x2}&=\dot V_x\cos\alpha+\dot V_y\sin\alpha.
\end{aligned}}
$$

$\vec{x_2}$ est la direction de sensibilité : seules les accélérations du sol projetées sur $\vec{x_2}$ agissent.

> [!METHODE]
> En dérivant $\overrightarrow{O_1P}$ dans l'intégrale du moment cinétique, on obtient $\vec V(P,2/R_0)-\vec V$. C'est l'origine du terme correctif lorsque le point de réduction se déplace.

### Q5
> [!INDICATION]
> Dans quel référentiel le moment dynamique de Q4 a-t-il été calculé ? Reprendre le bilan de Q1 en tenant compte du mouvement dans la liaison.

> [!INDICATION]
> Repérer dans le moment du poids la dépendance non linéaire en $\alpha$.

#### Solution
On isole le pendule (2) dans le référentiel galiléen $R_0$. D'après le théorème du moment dynamique en $O_1$, la somme des moments extérieurs projetés sur $\vec z_1$ est égale à la projection calculée en Q4. On reprend le bilan de Q1 avec le moment visqueux $-\mu\dot\alpha$ du pivot. En reportant le terme $-dM\gamma_{x2}$ du moment dynamique au second membre, on retrouve l'équation (1) du sujet.

$$
J\ddot{\alpha}(t) + \mu\dot{\alpha}(t) + k(\alpha(t)-\alpha_0) = dM g_M\sin\alpha(t) + dM\gamma_{x2}(t) + C_0
$$

Même en considérant $\gamma_{x2}$ comme une entrée donnée, le moment du poids fait intervenir $\sin\alpha$, fonction non linéaire de l'angle. Le frottement visqueux, lui, est proportionnel à la vitesse angulaire.

### Q6
> [!INDICATION]
> Poser $\alpha = \alpha_0 + \Delta\alpha$ et linéariser $\sin\alpha$ au premier ordre ; utiliser la condition d'équilibre en $\alpha_0$ (Q1) pour éliminer $C_0$.

#### Solution
$\sin\alpha \approx \sin\alpha_0 + \cos\alpha_0\,\Delta\alpha$ ; à l'équilibre en $\alpha_0$ sans séisme, Q1 donne $C_0 = -dM g_M\sin\alpha_0$. En substituant dans (eq. 1), les constantes se compensent :

$$
\boxed{J\Delta\ddot{\alpha}(t) + \mu\Delta\dot{\alpha}(t) + k\Delta\alpha(t) = dM g_M\cos\alpha_0\,\Delta\alpha(t) + dM\gamma_{x2}(t)}
$$

(eq. 2).

> [!PIEGE]
> Ne pas oublier d'éliminer $C_0$ grâce à la condition d'équilibre : c'est ce qui fait disparaître les termes constants.

### Q7
> [!INDICATION]
> Passer en Laplace (CI nulles) l'équation (eq. 2) et isoler $\alpha(p)/\gamma_{x2}(p)$ ; mettre sous forme canonique en introduisant $K = k - dM g_M\cos\alpha_0$.

> [!INDICATION]
> Stabilité d'un second ordre : tous les coefficients du dénominateur strictement positifs. Quel rôle joue alors le ressort ?

#### Solution
On note $\alpha(p)$ la transformée de $\Delta\alpha(t)$, comme dans le sujet. En posant $K=k-dM g_M\cos\alpha_0$, la transformation de Laplace de (2) à conditions initiales nulles donne

$$
\frac{\alpha(p)}{\gamma_{x2}(p)}=\frac{dM}{Jp^2+\mu p+K}.
$$

En divisant par $K$ pour $K\ne0$, on obtient la forme canonique

$$
\boxed{\begin{aligned}
H(p)&=\frac{A}{1+\dfrac{\mu}{K}p+\dfrac{J}{K}p^2},\\
A&=\frac{dM}{K}.
\end{aligned}}
$$

Stabilité (second ordre, $J>0$, $\mu>0$) :

$$
\boxed{K > 0 \iff k > dM g_M\cos\alpha_0}
$$

**Rôle stabilisateur du ressort.** Sa raideur doit dépasser la pente $dM g_M\cos\alpha_0$ du moment du poids à l'équilibre. Le couple résultant s'oppose alors à tout petit écart angulaire et les frottements amortissent le mouvement.

### Q8
> [!INDICATION]
> Identifier $A$, $\omega_0$ et $\xi$ sur la forme canonique $H(p)=\dfrac{A}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$.

#### Solution
On identifie le dénominateur de Q7 à $1+(2\xi/\omega_0)p+p^2/\omega_0^2$.

$$
\boxed{A = \frac{dM}{k - dM g_M\cos\alpha_0}}
$$

$$
\boxed{\omega_0 = \sqrt{\frac{k - dM g_M\cos\alpha_0}{J}}}
$$

$$
\boxed{\xi = \frac{\mu}{2\sqrt{J(k - dM g_M\cos\alpha_0)}}}
$$

($A$ en $\mathrm{rad\cdot s^2\cdot m^{-1}}$, cohérent avec l'exigence 2.1 : $A > 2\ \mathrm{rad\cdot m^{-1}\cdot s^2}$.)

### Q9
> [!INDICATION]
> Chercher à rendre la raideur équivalente aussi petite que possible en conservant l'inégalité stricte de Q7. Que se passe-t-il à la limite de stabilité ?

#### Solution
Comme $A=dM/K$, on cherche à rendre $K$ aussi petit que possible tout en gardant $K>0$. Pour $0<k\leq dM g_M$, la limite de stabilité est accessible. Sur $[0^\circ,90^\circ]$, il faut alors choisir

$$
\boxed{\alpha_0\ \longrightarrow\ \alpha_c=\arccos\!\left(\frac{k}{dM g_M}\right)\quad\text{par valeurs supérieures}.}
$$

Ainsi $K\to0^+$ et $A\to+\infty$. **Il n'y a pas de maximum fini en régime stable**, car à l'angle critique un pôle est nul. C'est le cas pertinent si l'exigence 2.1 est vérifiée à $30^\circ$. Avec $g_M\simeq4\ \mathrm{m\,s^{-2}}$, elle donne

$$
\frac{k}{dM g_M}=\cos 30^\circ+\frac{1}{g_M A(30^\circ)}<\frac{\sqrt3}{2}+\frac18<1.
$$

Si au contraire $k>dM g_M$, la stabilité est assurée même à $\alpha_0=0$ et le gain y est maximal.

### Q10
> [!INDICATION]
> Exigence 2.2 : gain $\geq 10$ dB sur $[0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$. Sur la figure A, tracer la bande et la droite à 10 dB, comparer à la courbe de gain.

#### Solution
Sur la figure A, tracer l'horizontale à $10\ \mathrm{dB}$ et les verticales aux graduations $6\times10^{-2}$ et $3\times10^0\ \mathrm{rad\,s^{-1}}$ de l'axe logarithmique.

Entre ces verticales, le gain $20\log_{10}|H(j\omega)|$ est au niveau du seuil de $10\ \mathrm{dB}$ en bas de bande, s'élève jusqu'au pic de résonance et reste au-dessus du seuil à la borne haute. **L'exigence 2.2 est satisfaite à la précision du tracé.**

> [!METHODE]
> Lecture d'un critère de Bode : tracer la bande de pulsations et le seuil en dB, puis conclure par comparaison visuelle — toujours en dB ($20\log_{10}|H|$), pas en module brut.

#### Compléments de cours — Partie 3 (pendule inversé en régime sismique)

**Équation du pendule inversé.** Avec un ressort de raideur $k$ et une précontrainte $C_0$, le pendule inversé de masse M, de centre d'inertie G à la distance $d$ de l'axe, soumis à la pesanteur $g_M$ et à la composante $\gamma_{x2}$ de l'accélération du sol, a pour équation linéarisée autour de $\alpha_0$

$$
J\Delta\ddot{\alpha} + \mu\Delta\dot{\alpha} + K\Delta\alpha = dM\gamma_{x2}
$$

avec $K = k - dM g_M\cos\alpha_0$. Le terme $-dM g_M\cos\alpha_0$ est **déstabilisant** (il réduit la raideur équivalente) : c'est l'instabilité du pendule inversé, compensée par le ressort ($K>0$).

La FT $\alpha/\gamma_{x2} = A/(1+\frac{\mu}{K}p+\frac{J}{K}p^2)$ a un gain statique $A = dM/K$ d'autant plus grand que $K$ est faible — d'où la haute sensibilité du pendule inversé (et le réglage près de la limite de stabilité, Q9).

**Sensibilité directionnelle.** Seule la projection de l'accélération du sol sur $\vec{x_2}$ excite le pendule : $\gamma_{x2} = \vec{\Gamma}\cdot\vec{x_2}$.

## Partie 4 — Optimisation de la réponse par un asservissement

Un capteur mesure la position angulaire du pendule et des bobines de contre-réaction appliquent un moment de rappel : c'est une régulation visant à annuler en régime permanent l'effet des séismes (exigence 3.2) tout en amplifiant la bande utile (3.3) sans saturer (3.4). On néglige les frottements ($\mu = 0$) et on pose $K = k - dM g_M\cos\alpha_0$. On étudie d'abord la boucle HF seule (figure 4, Q11–Q14), puis la boucle complète avec le correcteur BF (figure 6, Q15–Q18).

**Rappel de cours.** Pour une boucle à retour unitaire, le transfert de la consigne à la sortie est $H_{BO}/(1+H_{BO})$ en l'absence de perturbation. Pour une perturbation à consigne nulle, le numérateur est le transfert direct entre son point d'entrée et la sortie, en incluant le bloc d'entrée de la perturbation. Le dénominateur reste $1+H_{BO}$.

La boucle fermée doit être stable pour appliquer le théorème de la valeur finale. La position de l'intégrateur par rapport au point d'entrée de la perturbation est déterminante pour l'écart statique.

### Q11
> [!INDICATION]
> Repérer sur la figure 4 la sortie de la bobine HF et le point d'entrée de l'accélération. Écrire le couple de la bobine en fonction de l'écart en tension.

> [!INDICATION]
> Éliminer $\varepsilon$ et $\alpha$, puis diviser numérateur et dénominateur par $K$ pour obtenir la forme demandée.

#### Solution
La consigne est nulle, donc $\varepsilon=-U=-K_D\alpha$. D'après la figure 4, $C_{HF}$ désigne le moment fourni par la bobine. Les équations sont

$$
\begin{aligned}
C_{HF}(p)&=\frac{K_1 K_H p}{1+\tau_H p}\,\varepsilon(p),\\
(K+Jp^2)\alpha(p)&=dM\gamma_{x2}(p)+C_{HF}(p).
\end{aligned}
$$

On élimine les grandeurs intermédiaires et l'on obtient

$$
H_\gamma(p) = \frac{U(p)}{\gamma_{x2}(p)} = \frac{dM\,K_D\,(1+\tau_H p)}{(K+Jp^2)(1+\tau_H p) + K_1 K_H K_D\,p}
$$

$$
\boxed{H_\gamma(p) = K_{HF}\,\frac{1+a_1 p}{1+b_1 p+b_2 p^2+b_3 p^3}}
$$

avec :

$$
\boxed{\begin{aligned}
K_{HF}&=\frac{dM K_D}{K},\\
a_1&=\tau_H,\\
b_1&=\tau_H+\frac{K_1 K_H K_D}{K},\\
b_2&=\frac JK,\\
b_3&=\frac{J\tau_H}{K}.
\end{aligned}}
$$

### Q12
> [!INDICATION]
> La table 4 ne fournit que trois exemples. Pour étudier toute la gamme, diviser l'équation caractéristique par $p(1+\tau_H p)$ pour $p$ non nul de partie réelle positive ou nulle. Examiner la partie réelle de chaque terme.

> [!INDICATION]
> Sur la figure 5, écarter les courbes avec un pic de résonance, puis comparer les pulsations de coupure à 3 dB sous le plateau.

#### Solution
**Stabilité.** La table 4 donne des pôles à partie réelle strictement négative pour les trois réglages proposés. Pour couvrir tout l'intervalle, considérons le dénominateur de Q11 avant normalisation,

$$
D(p)=(K+Jp^2)(1+\tau_H p)+K_1K_HK_Dp.
$$

Comme $D(0)=K>0$, zéro n'est pas un pôle. Si $p\ne0$ et $\operatorname{Re}p\geq0$, alors

$$
\frac{D(p)}{p(1+\tau_H p)}=Jp+\frac Kp+\frac{K_1K_HK_D}{1+\tau_H p}.
$$

Les deux premiers termes ont une partie réelle positive ou nulle. Celle du dernier est strictement positive car elle vaut $K_1K_HK_D(1+\tau_H\operatorname{Re}p)/|1+\tau_H p|^2$ et tous les gains sont positifs. La somme ne peut donc pas s'annuler. **Tous les pôles ont une partie réelle strictement négative pour tout $K_1\in[0{,}05\,;5]\ \mathrm s$.**

**Choix de $K_1$.** Sur la figure 5, le réglage à $0{,}05\ \mathrm s$ produit un pic de résonance vers $2{,}3\ \mathrm{rad\,s^{-1}}$. Les deux autres courbes décroissent sans pic.

À 3 dB sous le plateau d'environ 113,3 dB, on lit une coupure voisine de $0{,}64\ \mathrm{rad\,s^{-1}}$ pour $0{,}5\ \mathrm s$, contre environ $0{,}07\ \mathrm{rad\,s^{-1}}$ pour $5\ \mathrm s$.

Pour maximiser la bande passante sans résonance (exigence 3.1), on retient donc

$$
\boxed{K_1 = 0{,}5\ \mathrm{s}}
$$

### Q13
> [!INDICATION]
> Comparer le zéro du numérateur de Q11 au pôle rapide de la table 4 en utilisant l'annexe 4. Pour chaque pôle réel conservé, identifier la constante de temps du facteur associé.

#### Solution
Pour $K_1=0{,}5\ \mathrm s$, l'annexe 4 donne $\tau_H=10^{-3}\ \mathrm s$. Le zéro $-1/\tau_H$ coïncide, à la précision de la table 4, avec le pôle rapide $p_1\simeq-1000\ \mathrm{s^{-1}}$. Le rapport $(1+\tau_H p)/(1-p/p_1)$ est donc assimilable à 1 dans la bande étudiée.

Pour les deux autres pôles de la table 4, on obtient

$$
\begin{aligned}
\tau_2&=-1/p_2=1/0{,}64\simeq1{,}56\ \mathrm s,\\
\tau_3&=-1/p_3=1/9{,}32\simeq0{,}107\ \mathrm s.
\end{aligned}
$$

Le rapport $\tau_2/\tau_3\simeq14{,}6$ justifie $\tau_2\gg\tau_3$. Le gain statique étant inchangé, il reste

$$
\boxed{H_\gamma(p)\simeq\frac{dM K_D}{K}\,\frac{1}{(1+\tau_2p)(1+\tau_3p)}.}
$$

### Q14
> [!INDICATION]
> Pour un échelon d'accélération, appliquer le théorème de la valeur finale à l'écart en tension. Quel est le signe de cet écart lorsque la consigne est nulle ?

> [!INDICATION]
> Exigence 3.3 : sur la figure 5, la courbe de gain pour $K_1 = 0{,}5$ s passe-t-elle au-dessus de 110 dB sur toute la bande $[0{,}06 ; 3]$ rad/s ?

#### Solution
**Exigence 3.2.** Pour un échelon d'accélération d'amplitude $\gamma_0\ne0$, la boucle HF est stable et $\varepsilon=-U$. Le théorème de la valeur finale donne

$$
\begin{aligned}
\varepsilon(\infty)&=-\lim_{p\to0}p\,H_\gamma(p)\frac{\gamma_0}{p}\\
&=-\frac{dM K_D}{K}\gamma_0\ne0.
\end{aligned}
$$

Il reste un déplacement angulaire $\Delta\alpha(\infty)=dM\gamma_0/K$. **L'exigence 3.2 n'est pas satisfaite.**

**Exigence 3.3.** Sur la figure 5, la courbe en tirets pour $K_1=0{,}5\ \mathrm s$ est à environ 113 dB à $0{,}06\ \mathrm{rad\,s^{-1}}$. Elle descend sous 110 dB vers $0{,}69\ \mathrm{rad\,s^{-1}}$ et n'atteint qu'environ 99,3 dB à $3\ \mathrm{rad\,s^{-1}}$. Le gain est donc insuffisant sur le haut de la bande et reste élevé sous sa borne basse. **L'exigence 3.3 n'est pas satisfaite.**

> [!METHODE]
> Distinguer l'effet d'une consigne de celui d'une perturbation. Suivre le trajet de chaque entrée jusqu'à la sortie avant d'écrire le numérateur du transfert.

### Q15
> [!INDICATION]
> Repérer l'intégrateur du correcteur BF par rapport au sommateur qui reçoit la perturbation due au sol.

#### Solution
Le correcteur proportionnel-intégral $K_4(1+\tau_4p)/p$ place un intégrateur **en amont du point d'entrée de la perturbation** $dM\gamma_{x2}$. Pour un échelon d'accélération, la bobine BF peut ainsi maintenir le couple constant qui compense la perturbation, même lorsque l'écart est nul. En régime permanent stable, un écart constant non nul ferait croître indéfiniment la sortie de l'intégrateur. L'écart tend donc vers zéro et le pendule revient à l'équilibre, conformément à l'exigence 3.2.

### Q16
> [!INDICATION]
> Écrire $H_{BO}(p) = U(p)/\varepsilon(p)$ en parcourant la chaîne directe de la figure 6 (produit des blocs, sans la boucle).

> [!INDICATION]
> Comparer les trois constantes de temps de la chaîne en excluant l'intégrateur. Où placer le zéro du correcteur PI pour compenser le pôle non nul le plus lent ?

#### Solution
On ouvre la boucle de la figure 6 en annulant la perturbation. Le gain $dM$ est extérieur à la boucle. Le moment $C_{BF}(p)$ est la sortie de la bobine, de transfert $K_B/(1+\tau_Bp)$. Le produit des blocs donne

$$
\boxed{H_{BO}(p)=\frac{U(p)}{\varepsilon(p)}=\frac{K_4 K_B K_D}{K}\,\frac{1+\tau_4p}{p(1+\tau_Bp)(1+\tau_2p)(1+\tau_3p)}.}
$$

D'après l'annexe 4 et Q13, $\tau_B=0{,}10\ \mathrm s$, $\tau_3\simeq0{,}107\ \mathrm s$ et $\tau_2\simeq1{,}56\ \mathrm s$. Le pôle non nul le plus lent est donc $-1/\tau_2$. Pour le compenser par le zéro $-1/\tau_4$ du PI tout en conservant l'intégrateur, il faut choisir

$$
\boxed{\tau_4 = \tau_2 \approx 1{,}56\ \mathrm{s}}
$$

> [!PIEGE]
> La compensation concerne le pôle non nul dominant. L'intégrateur doit rester actif pour assurer le rejet de la perturbation constante.

### Q17
> [!INDICATION]
> Tracer le gabarit sur la figure B. Comparer aussi les gains sous la borne basse de la bande. Sur quel domaine faut-il respecter la limite de saturation ?

#### Solution
Sur le diagramme de gain de la figure B, tracer les verticales à $0{,}06$ et $3\ \mathrm{rad\,s^{-1}}$ ainsi que les horizontales à 110 et 120 dB. Le gain doit atteindre 110 dB dans la seule bande utile (3.3) et rester **strictement inférieur à 120 dB à toute pulsation** (3.4).

Les trois courbes restent sous 120 dB. Pour distinguer les réglages, on compare notamment le franchissement du seuil de 110 dB à la borne basse de la bande.

| $K_4$ en $\mathrm{s^{-1}}$ | Comparaison au gabarit de la figure B |
|---|---|
| $10^{-4}$ | L'amplification s'étend trop loin vers les basses fréquences, sous $0{,}06\ \mathrm{rad\,s^{-1}}$. |
| $10^{-3}$ | Le seuil est atteint au voisinage de $0{,}06\ \mathrm{rad\,s^{-1}}$. La bande amplifiée est la plus proche de l'intervalle demandé. |
| $10^{-2}$ | Une partie des basses fréquences utiles est atténuée. |

Le meilleur compromis graphique est donc

$$
\boxed{K_4=10^{-3}\ \mathrm{s^{-1}}.}
$$

Le modèle réduit de la figure 6 ne reproduit toutefois pas ce gabarit en haut de bande. D'après Q11 et Q13, $b_1\simeq\tau_H+\tau_2+\tau_3$. Avec les données de l'annexe 4, on en déduit

$$
K\simeq\frac{K_1K_HK_D}{\tau_2+\tau_3}\simeq1{,}33\times10^{-3}\ \mathrm{N\,m\,rad^{-1}}.
$$

À $3\ \mathrm{rad\,s^{-1}}$, Q16 donne alors $|H_{BO}(3j)|\simeq1{,}7\times10^{-3}$ pour le réglage retenu. Comme $U=H_\gamma\gamma_{x2}-H_{BO}U$, le gain de $H_\gamma/(1+H_{BO})$ reste proche des 99,3 dB de Q14 à cette borne. Le choix graphique est donc un compromis.

### Q18
> [!INDICATION]
> Étudier les limites de $U/\gamma_{x2}$ en basse et haute fréquence avec l'asservissement complet. Quelles perturbations le sismomètre doit-il atténuer ?

#### Solution
En basse fréquence, l'intégrateur de la chaîne BF ramène le pendule à l'équilibre et $U/\gamma_{x2}$ tend vers zéro. En haute fréquence, le pendule mécanique atténue le signal et ce transfert tend aussi vers zéro. Le pendule asservi réalise donc un **filtre passe-bande**. Il privilégie les secousses martiennes de la bande visée $[0{,}01\,;0{,}5]\ \mathrm{Hz}$ tout en atténuant les dérives thermiques journalières et saisonnières et le bruit de haute fréquence.

#### Compléments de cours — Partie 4 (asservissement du pendule)

**Boucle HF seule (figure 4).** La chaîne de correction et la bobine transforment l'écart $\varepsilon=U_C-U$ en un moment $C_{HF}=\frac{K_1K_Hp}{1+\tau_Hp}\varepsilon$. Le pendule de transfert $1/(K+Jp^2)$ reçoit la somme des moments et le capteur fournit $U=K_D\alpha$.

La fonction de transfert $H_\gamma$ est du troisième ordre. La table 4 et la figure 5 montrent l'effet de $K_1$ sur l'amortissement. Au plus faible réglage proposé, le pic de résonance est visible. Au plus fort, un pôle lent limite la bande passante.

**Boucle complète (figure 6).** La chaîne BF ajoute un intégrateur en amont de la perturbation et un zéro réglable qui compense le pôle non nul dominant pour $\tau_4=\tau_2$. À consigne nulle, l'équation $U=H_\gamma\gamma_{x2}-H_{BO}U$ donne

$$
\frac{U}{\gamma_{x2}}=\frac{H_\gamma}{1+H_{BO}}.
$$

La dépendance du gain en $K_4$ varie donc avec la pulsation. L'approximation d'un gain proportionnel à $1/K_4$ suppose $|H_{BO}|\gg1$.

## Partie 5 — Insensibilité des pendules au bruit environnant

Les trois systèmes du VBB sont inclinés différemment dans la sphère : leurs directions de sensibilité $\vec{x_{2u}}, \vec{x_{2v}}, \vec{x_{2w}}$ sont réparties à 120° en azimut, ce qui permet de recombiner les trois mesures (matrice P) pour reconstruire le vecteur accélération 3D en éliminant le bruit commun sur deux composantes.

**Rappel de cours** : changement de base — si les lignes de P sont les coordonnées des directions de sensibilité dans la base $b_0$, alors $(\gamma_u,\gamma_v,\gamma_w)^T = P(\gamma_{x0},\gamma_{y0},\gamma_{z0})^T$ et la reconstruction s'écrit $(\gamma_{x0}^*,\gamma_{y0}^*,\gamma_{z0}^*)^T = P^{-1}(\gamma_u+\varepsilon,\gamma_v+\varepsilon,\gamma_w+\varepsilon)^T$.

Puisque $\det P \propto \cos^2\alpha_0\sin\alpha_0$, la matrice est inversible pour $0 < \alpha_0 < 90^\circ$.

### Q19
> [!INDICATION]
> Dans la base de l'annexe 5, identifier la verticale, puis l'axe horizontal à partir duquel les azimuts sont mesurés. Décomposer la projection horizontale suivant les deux axes du sol.

#### Solution
D'après l'annexe 5, la verticale est $\vec y_0$. L'azimut $\beta_i$ est mesuré de $\vec z_0$ vers $\vec x_0$. La direction de sensibilité du pendule $i$ s'écrit donc

$$
\cos\alpha_0\big(\sin\beta_i\,\vec x_0+\cos\beta_i\,\vec z_0\big)+\sin\alpha_0\,\vec y_0.
$$

Les produits scalaires avec l'accélération donnent les lignes de $P$ dans l'ordre $(x_0,y_0,z_0)$. Les six termes à compléter sont ceux des deux dernières colonnes.

$$
P=\begin{pmatrix}
\cos\alpha_0\sin\beta_u & \sin\alpha_0 & \cos\alpha_0\cos\beta_u\\
\cos\alpha_0\sin\beta_v & \sin\alpha_0 & \cos\alpha_0\cos\beta_v\\
\cos\alpha_0\sin\beta_w & \sin\alpha_0 & \cos\alpha_0\cos\beta_w
\end{pmatrix}
$$

### Q20
> [!INDICATION]
> Évaluer les sinus et cosinus des azimuts $0^\circ$, $120^\circ$ et $240^\circ$. Vérifier que les deux dernières lignes ont des premières composantes opposées.

#### Solution
$$
P=\begin{pmatrix}
0 & \sin\alpha_0 & \cos\alpha_0\\
\frac{\sqrt3}{2}\cos\alpha_0 & \sin\alpha_0 & -\frac12\cos\alpha_0\\
-\frac{\sqrt3}{2}\cos\alpha_0 & \sin\alpha_0 & -\frac12\cos\alpha_0
\end{pmatrix}
$$

### Q21
> [!INDICATION]
> Écrire la relation matricielle entre les mesures bruitées ($\gamma_u+\varepsilon$, etc.) et les composantes reconstruites, puis utiliser la matrice $P^{-1}$ imprimée dans l'énoncé.

> [!INDICATION]
> Pour passer en fonction de $\gamma_{x0},\gamma_{y0},\gamma_{z0}$, remarquer que $(\gamma_u,\gamma_v,\gamma_w)^T = P(\gamma_{x0},\gamma_{y0},\gamma_{z0})^T$, donc la reconstruction vaut $\gamma_0^* = \gamma_0 + \varepsilon P^{-1}(1,1,1)^T$.

#### Solution
$$
P\begin{pmatrix}\gamma_{x0}^*\\ \gamma_{y0}^*\\ \gamma_{z0}^*\end{pmatrix} = \begin{pmatrix}\gamma_u+\varepsilon\\ \gamma_v+\varepsilon\\ \gamma_w+\varepsilon\end{pmatrix}
$$

On reprend la matrice inverse donnée page 9 dans l'ordre $(x_0,y_0,z_0)$.

$$
P^{-1}=\begin{pmatrix}
0 & \frac{1}{\sqrt3\cos\alpha_0} & -\frac{1}{\sqrt3\cos\alpha_0}\\
\frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0}\\
\frac{2}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0}
\end{pmatrix}
$$

Le produit par le vecteur des mesures bruitées donne

$$
\begin{aligned}
\gamma_{x0}^*&=\frac{\gamma_v-\gamma_w}{\sqrt3\cos\alpha_0},\\
\gamma_{y0}^*&=\frac{\gamma_u+\gamma_v+\gamma_w+3\varepsilon}{3\sin\alpha_0},\\
\gamma_{z0}^*&=\frac{2\gamma_u-\gamma_v-\gamma_w}{3\cos\alpha_0}.
\end{aligned}
$$

Les trois mesures sans bruit vérifient $(\gamma_u,\gamma_v,\gamma_w)^T=P(\gamma_{x0},\gamma_{y0},\gamma_{z0})^T$. Le bruit commun ajoute à chaque composante $\varepsilon$ multiplié par la somme des coefficients de la ligne correspondante de $P^{-1}$. Ainsi

$$
\boxed{\begin{aligned}
\gamma_{x0}^*&=\gamma_{x0},\\
\gamma_{y0}^*&=\gamma_{y0}+\frac{\varepsilon}{\sin\alpha_0},\\
\gamma_{z0}^*&=\gamma_{z0}.
\end{aligned}}
$$

**Seule la composante verticale $y_0$ est affectée.** Le bruit commun s'annule sur les deux composantes horizontales $x_0$ et $z_0$.

> [!PIEGE]
> Ne pas écrire $\gamma^* = \gamma + \varepsilon$ : le bruit s'ajoute aux mesures projetées, et la reconstruction applique $P^{-1}$ au vecteur $(1,1,1)^T$.

### Q22
> [!INDICATION]
> Étudier l'amplitude de l'erreur sur la verticale en fonction de l'inclinaison, puis vérifier si les trois directions de sensibilité restent indépendantes à l'angle limite.

> [!INDICATION]
> Comparer l'inclinaison obtenue à celle qui permet d'augmenter le gain mécanique en Q9.

#### Solution
Pour $0<\alpha_0<90^\circ$, l'amplitude du bruit sur $y_0$ vaut $|\varepsilon|/\sin\alpha_0$. Pour un bruit non nul, elle décroît vers $|\varepsilon|$ lorsque

$$
\boxed{\alpha_0\longrightarrow90^\circ.}
$$

À $90^\circ$, les trois directions de sensibilité se confondent avec $\vec y_0$ et $\det P=\frac{3\sqrt3}{2}\cos^2\alpha_0\sin\alpha_0=0$. **Cette limite est incompatible avec une mesure dans les trois directions.** Elle donne en outre $A=dM/k$, le gain le plus faible sur le domaine stable considéré en Q9.

Le compromis retenu est

$$
\boxed{\alpha_0=30^\circ.}
$$

Les trois directions sont alors indépendantes, le gain mécanique est supérieur à celui obtenu à $90^\circ$ et l'erreur verticale vaut $2\varepsilon$.

#### Compléments de cours — Partie 5 (recombinaison 3D et bruit)

**Matrice de passage.** Si les trois directions de sensibilité ont pour coordonnées les lignes de P dans $b_0$, alors $\gamma_{uvw} = P\gamma_0$ et la reconstruction après bruit commun vaut $\gamma_0^* = P^{-1}(\gamma_{uvw} + \varepsilon\mathbf{1}) = \gamma_0 + \varepsilon P^{-1}\mathbf{1}$. Avec la disposition à 120°, $P^{-1}\mathbf{1} = (0,1/\sin\alpha_0,0)^T$ : le bruit commun n'affecte que la verticale, amplifié par $1/\sin\alpha_0$.

**Choix de l'inclinaison.** Se rapprocher de la limite de stabilité augmente le gain mécanique mais amplifie le bruit commun sur la verticale. Se rapprocher de $90^\circ$ réduit cette amplification mais dégrade la sensibilité aux mouvements horizontaux. Le choix de $30^\circ$ concilie ces contraintes.

## Partie 6 — Filtrage et stockage des données mesurées

Le signal $u$ du capteur de chaque pendule est intégré deux fois (tension image de la vitesse $u_v$, puis de la position $u_p$).

Les deux signaux sont filtrés ($f_v = 1$ Hz, $f_p = 0{,}1$ Hz), échantillonnés ($f_{ev} = 20$ Hz, $f_{ep} = 1$ Hz) et numérisés sur 24 bits. Cette partie applique le théorème de Shannon (Q23), puis calcule la capacité mémoire (Q24) et l'autonomie de stockage (Q25).

**Rappel de cours** : Shannon — pour éviter le repliement, $f_e \geq 2f_{max}$ ; capacité = nombre d'échantillons × nombre de bits.

### Q23
> [!INDICATION]
> Appliquer Shannon séparément à la voie vitesse ($f_v = 1$ Hz) et à la voie position ($f_p = 0{,}1$ Hz).

#### Solution
$$
\boxed{\begin{aligned}
f_{ev\,\min}&=2f_v=2\ \mathrm{Hz},\\
f_{ep\,\min}&=2f_p=0{,}2\ \mathrm{Hz}.
\end{aligned}}
$$

### Q24
> [!INDICATION]
> Compter les voies : 3 systèmes × (vitesse à 20 Hz + position à 1 Hz) ; puis bits sur 24 h, et convertir en octets.

#### Solution
$3 \times (20+1) = 63$ éch/s, sur 24 bits, pendant $86\,400$ s :

$$
N_{bits} = 63 \times 24 \times 86\,400 = 1{,}306368\times10^{8}\ \mathrm{bits}
$$

$$
\boxed{C = \frac{1{,}306368\times10^{8}}{8} = 1{,}63296\times10^{7}\ \mathrm{o} \approx 16{,}3\ \mathrm{Mo} \; (15{,}6\ \mathrm{Mio})}
$$

### Q25
> [!INDICATION]
> Ajouter les 98,6 Mo/jour des autres instruments, puis diviser la capacité de la carte (500 Mo) par le débit journalier total.

#### Solution
Total : $98{,}6 + 16{,}3 = 114{,}9$ Mo/jour. Avec 500 Mo :

$$
\boxed{N_{jours} = \frac{500}{114{,}9} \approx 4{,}35 \ \Rightarrow\ 4\ \text{jours complets}}
$$

> [!PIEGE]
> Ne pas oublier les 98,6 Mo/jour des autres signaux d'InSight dans le bilan de stockage.

## Partie 7 — Synthèse

### Q26
> [!INDICATION]
> Relire les conclusions des parties 2 à 5 : quels éléments assurent respectivement la mesure 3D et le rejet du bruit, la compensation des défauts de pose, et la fidélité de la mesure (asservissement) ?

#### Solution
Trois éléments, avec leur rôle :

1. **Les trois systèmes pendulaires disposés à 120° en azimut** fournissent trois projections indépendantes. La recombinaison par $P^{-1}$ restitue les trois composantes et élimine le bruit commun sur les deux horizontales. Sur la verticale $y_0$, il reste $\varepsilon/\sin\alpha_0$.
2. **Le réglage à distance de l'équilibre** par la masselotte de 60 g sur une course de 18 mm fournit un moment réglable de $\pm1{,}08\ \mathrm{N\,mm}$. Il compense les défauts d'inclinaison du sol martien lorsque les pieds réglables ne suffisent pas.
3. **L'asservissement par les bobines HF et BF** amortit la résonance, ramène le pendule à l'équilibre en régime permanent et atténue les dérives thermiques lentes. Dans la bande utile, une première intégration de la tension image de l'accélération donne un signal de vitesse, puis une seconde fournit un signal de position (figure 8).

La sphère sous vide et le bouclier thermique complètent la protection contre le vent et les variations de température.

## Bilan

**Méthodes à retenir** :

- En mécanique, isoler le solide et projeter le théorème des moments sur l'axe du pivot. Lors d'un séisme, le pivot est mobile dans le référentiel galiléen. Sa vitesse intervient dans le calcul des deux moments (Q1, Q3–Q5).
- Pendule inversé : équation non linéaire (terme en $\sin\alpha$), linéarisation autour de $\alpha_0$ avec élimination de la précontrainte par la condition d'équilibre (Q6) ; FT du second ordre, stabilité par les coefficients ($K = k - dM g_M\cos\alpha_0 > 0$ : rôle stabilisateur du ressort), gain $A=dM/K$ croissant sans borne à l'approche de la limite $K=0$ du côté stable (Q7–Q9) ;
- En automatique, distinguer consigne et perturbation, puis vérifier la stabilité sur toute la plage de réglage. Choisir $K_1$ d'après la résonance et la bande passante. Comparer le zéro de $H_\gamma$ au pôle rapide avant de simplifier le transfert (Q11–Q13).
- Repérer l'intégrateur en amont de la perturbation pour justifier l'écart statique nul en boucle stable. Choisir $\tau_4=\tau_2$ pour compenser le pôle non nul dominant, puis $K_4=10^{-3}\ \mathrm{s^{-1}}$ d'après le gabarit de la figure B. Reconnaître le filtre passe-bande (Q14–Q18).
- Changement de base : $\gamma_{uvw} = P\gamma_0$, reconstruction bruitée $\gamma_0^* = P^{-1}(\gamma_{uvw}+\varepsilon\mathbf{1})$ ; bruit commun sur la verticale $y_0$, amplifié par $1/\sin\alpha_0$ ; compromis $\alpha_0 = 30^\circ$ (Q19–Q22) ;
- Shannon : $f_e \geq 2f_{max}$ ; capacité = éch/s × bits × durée (Q23–Q25).

**Pré-requis à revoir** : moments et PFS/TMD en projection sur un axe, moments cinétique et dynamique en un point mobile, linéarisation et Laplace, FT du premier et du second ordre et stabilité, schémas-blocs et correcteur PI, changement de base matriciel, théorème de Shannon.

**Questions classiques transposables** : Q2 (moment réglable par déplacement d'une masse), Q6–Q9 (linéarisation et FT d'un pendule inversé, réglage de $\alpha_0$), Q11–Q13 (réduction d'un schéma-bloc, pôles et choix de gain), Q14–Q16 (écart statique, intégrateur, compensation de pôle), Q21 (reconstruction 3D et bruit commun), Q23–Q25 (Shannon et capacité mémoire).
