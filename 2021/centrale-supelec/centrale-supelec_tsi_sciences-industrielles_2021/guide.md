# Centrale-Supélec TSI — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c2a1e4df6eb257c5d46023d01f463ffbb507ef23#diff-5626a61a13707ee7ead99ab42962cd691e77ef4f9b4f12f0969afe64840598cf) |

## Présentation du sujet

La TC200 ne visse pas elle-même : elle transporte et positionne le robot qui visse. Cette répartition des fonctions donne le fil directeur des 34 questions. Comment passer d'une trajectoire exprimée dans la carlingue à quatre consignes moteur ? Et que reste-t-il de la précision prévue lorsque les quatre roues ne rencontrent pas la même résistance ?

| Partie | Travail demandé | Point de vigilance |
|---|---|---|
| I, Q1–Q10 | Chaînes fonctionnelles, appuis, cinématique des roues, états successifs, résistance de l'axe | Le modèle d'appui sans adhérence et la loi de roulement sans glissement ne servent pas au même calcul. |
| II, Q11–Q18 | Moteur synchrone, diagramme de Fresnel, codeur et boucle de courant | Distinguer fréquence électrique, fréquence de découpage et fréquence des événements du codeur. |
| III, Q19–Q24 | Projections d'efforts et inertie ramenée à l'arbre moteur | Le signe de l'angle du rouleau change d'une diagonale à l'autre. |
| IV et V, Q25–Q34 | Boucle de vitesse, suivi de trajectoire, précision du vissage | Une erreur nulle sur échelon de vitesse ne prouve pas à elle seule une précision centimétrique en position. |

**Gestion des 4 h, calculatrice autorisée.** Une répartition possible est de consacrer 60 min à I, 55 min à II, 50 min à III, 55 min à IV–V et 20 min à la relecture. Les questions de dimensionnement Q8–Q13 et l'étude du premier ordre Q25–Q28 sont abordables indépendamment d'une grande partie des calculs précédents. Les difficultés se concentrent sur le comptage de Q2, les signes de Q4 et le changement d'arbre de Q22–Q24.

Pour les lectures graphiques, repérer sur le PDF le palier de courant de la figure 25, la coupure à $0\ \mathrm{dB}$ de la figure 20 et l'instant d'arrivée commun aux figures 21 à 23.

## Partie I — Structure de la base TC200

### I.A — Présentation de la base TC200

L'exigence de déplacement porte sur la base entière. L'exigence d'isostatisme porte sur les liaisons mécaniques base-sol ; elle ne demande pas que le nombre de moteurs soit égal au nombre de mouvements plans.

### I.B — Analyse de la solution de déplacement de la base TC200

On commence par une seule chaîne de motorisation avant de mettre les quatre roues en relation. Le paramétrage distingue le centre de la roue, le centre du rouleau et le point de contact au sol.

### Q1
> [!INDICATION]
> Suivre la puissance depuis la batterie jusqu'au sol. Examiner ensuite séparément ce qui est mesuré et ce qui reçoit un ordre.

#### Solution

La batterie fournit une énergie électrique ; l'onduleur du contrôleur la met sous la forme requise par le moteur. La conversion en énergie mécanique a lieu **dans le moteur**. Le réducteur n'effectue pas cette conversion : il adapte couple et vitesse et transmet la puissance à la roue.

| Position dans la figure A | Inscription fonctionnelle | Inscription matérielle |
|---|---|---|
| Mesure angulaire | **Acquérir** | Codeur incrémental |
| Mesure électrique | Acquérir | Capteur de courant |
| Élaboration des ordres | **Traiter** | Carte de commande |
| Source d'énergie | Alimenter | Batterie |
| Entre batterie et moteur | **Distribuer / moduler** | **Contrôleur moteur** |
| Conversion | Convertir | Moteur brushless |
| Entre moteur et roue | **Transmettre / adapter** | **Réducteur à couple conique** |
| Action terminale | **Agir** | Roue mecanum |

Le signal électrique issu de la carte est un **ordre**, tandis que la liaison contrôleur-moteur transporte la puissance électrique modulée.

### Q2
> [!INDICATION]
> Représenter le sol par un seul sommet commun aux quatre branches. Un rouleau en contact compte comme un solide distinct de sa roue.

> [!INDICATION]
> Dans le comptage des mobilités, se demander si, avec les seuls contacts normaux de cette question, la vitesse de rotation de chaque roue ou rouleau est imposée par la vitesse du châssis.

#### Solution

Pour le modèle 1, les quatre chemins du graphe sont identiques :

```text
châssis — pivot — roue i0 — pivot — rouleau i1 — ponctuelle — sol
```

Pour le modèle 2, il y a toujours deux chemins de ce type à l'arrière. À l'avant :

```text
châssis — pivot — essieu avant
                   ├─ pivot — roue 10 — pivot — rouleau 11 — ponctuelle — sol
                   └─ pivot — roue 20 — pivot — rouleau 21 — ponctuelle — sol
```

Dans le modèle 1, il y a neuf solides mobiles : le châssis, quatre roues et quatre rouleaux. Les huit pivots fournissent quarante inconnues statiques, les quatre contacts normaux en fournissent quatre. Les trois mouvements possibles du châssis sont deux translations et un lacet. Il faut y ajouter les huit rotations internes : sans contrainte tangentielle au contact, elles ne sont pas imposées. Ainsi $m=11$.

On utilise la relation spatiale $h=I_s-6n+m$, où le sol est exclu du nombre $n$ de solides mobiles :

$$h_1=44-6\times9+11=1.$$

Dans le modèle 2, l'essieu ajoute un solide et son pivot ajoute cinq inconnues. Il n'y a pas de douzième mobilité indépendante sur sol plan : on ne peut pas faire basculer librement l'essieu tout en maintenant les quatre contacts et en immobilisant le châssis. D'où :

$$h_2=49-6\times10+11=0.$$

**Interprétation.** Sur le châssis rigide, trois appuis non alignés suffisent à définir le plan d'appui ; le quatrième introduit une contrainte redondante. Le débattement de l'essieu supprime cette redondance. Le modèle 2 répond donc à **l'exigence 3**, sans que ce seul calcul démontre une capacité chiffrée de franchissement.

### Q3
> [!INDICATION]
> Le contact ponctuel empêche l'interpénétration. Quelle condition supplémentaire annule les deux composantes de vitesse parallèles au sol ?

#### Solution

Il faut écrire le **roulement sans glissement en $I_1$** entre le rouleau et le sol. Le point matériel du rouleau qui touche le sol a une vitesse instantanée nulle dans le référentiel du sol :

$$\vec V_{11/0}(I_1)=\vec 0.$$

Dans cette vitesse interviennent le mouvement du châssis, la rotation de la roue par rapport au châssis et celle du rouleau par rapport à la roue. Les projections sur $\vec x_1$ et $\vec y_1$ donnent les deux relations demandées.

> [!PIEGE]
> Il ne s'agit ni d'annuler la vitesse du centre de la roue, ni de bloquer son rouleau. La rotation libre de ce dernier participe précisément à l'annulation de la vitesse au contact.

### Q4
> [!INDICATION]
> Dans chaque paire, éliminer la vitesse propre du rouleau avant d'essayer d'assembler les quatre équations.

> [!INDICATION]
> Relire l'ordre des coefficients du vecteur d'entrée : le terme en vitesse de lacet doit figurer dans la première colonne.

#### Solution

Notons $R_t=r+R$ et $\ell=a+b$. Pour la première roue :

$$
\begin{aligned}
r\dot\beta_{11}/\sqrt 2&=-V_x+b\omega,\\
R_t\omega_{10}&=-V_y-a\omega-r\dot\beta_{11}/\sqrt 2\\
&=V_x-V_y-\ell\omega.
\end{aligned}
$$

Pour la deuxième roue, le signe devant $\dot\beta_{21}$ dans la première équation est inversé : c'est maintenant $V_x-b\omega$ qu'il faut substituer à $r\dot\beta_{21}/\sqrt 2$ dans la seconde. Pour les roues arrière, le signe de la contribution due à $b$ change, puisque les contacts sont en arrière de $O$. On obtient **$W=MV$** avec :

$$
M=\frac{1}{R_t}
\begin{pmatrix}
-\ell&1&-1\\
\ell&-1&-1\\
\ell&1&-1\\
-\ell&-1&-1
\end{pmatrix}.
$$

Deux contrôles sont immédiats. Lorsque $\omega=0$, les roues des diagonales 10–30 et 20–40 ont respectivement des vitesses égales. Lorsque seul $V_y$ est non nul, toutes les vitesses ont le même signe. On retrouve bien (I.1) dans les deux cas.

### Q5
> [!INDICATION]
> Les deux premières commandes de translation sélectionnent chacune une colonne de $M$. Utiliser ensuite la linéarité.

> [!INDICATION]
> Pour le problème inverse, traiter séparément l'existence d'une solution et son unicité. Une matrice peut avoir plus de lignes que de colonnes et ne pas perdre d'information sur l'entrée.

#### Solution

Pour $u=1\ \mathrm{m\,s^{-1}}$, le facteur de vitesse est $q=u/R_t$, soit $6{,}845\ \mathrm{rad\,s^{-1}}$ environ. Les quatre composantes ci-dessous sont les multiplicateurs de $q$ :

| Mouvement | $\omega_{10}/q$ | $\omega_{20}/q$ | $\omega_{30}/q$ | $\omega_{40}/q$ |
|---|---:|---:|---:|---:|
| $V_1$ : suivant $+\vec y_1$ | $-1$ | $-1$ | $-1$ | $-1$ |
| $V_2$ : suivant $+\vec x_1$ | $1$ | $-1$ | $1$ | $-1$ |
| $V_3=V_1+V_2$ | $0$ | $-2$ | $0$ | $-2$ |

En diagonale, deux roues ne tournent donc pas autour de leur axe moteur ; cela n'immobilise pas leurs rouleaux.

Pour vérifier l'unicité, on peut se passer de toute inversion de matrice. Par combinaisons des trois premières lignes de Q4 :

$$
\begin{aligned}
2\ell\omega&=R_t(\omega_{30}-\omega_{10}),\\
2V_x&=R_t(\omega_{30}-\omega_{20}),\\
-2V_y&=R_t(\omega_{10}+\omega_{20}).
\end{aligned}
$$

Ces trois relations fixent tout $V$. La quatrième roue doit alors tourner à la vitesse compatible avec ce mouvement, ce qui s'écrit :

$$\boxed{\omega_{10}+\omega_{20}-\omega_{30}-\omega_{40}=0}$$

Il y a **un seul $V$ si cette condition est satisfaite, aucun sinon**. La quatrième commande doit être coordonnée avec les trois autres ; ce constat n'est pas un degré d'hyperstatisme supplémentaire pour le modèle de contact de Q2.

> [!PIEGE]
> Le troisième essai ne correspond pas à une norme de vitesse de $1\ \mathrm{m\,s^{-1}}$ : ce sont les deux composantes qui valent chacune $1\ \mathrm{m\,s^{-1}}$. Le produit matriciel est un test cinématique, pas une validation de la limite de vitesse.

### Q6
> [!INDICATION]
> Pour chaque état, former la différence et la somme des deux vitesses de roue indépendantes. En déduire le vecteur vitesse, pas seulement sa norme.

> [!INDICATION]
> Tenir un compteur des retours à l'état 1 : la variable $e$ est modifiée en sortie d'état et détermine la transition suivante.

#### Solution

Posons $u_1=\omega_{10}=\omega_{30}$ et $u_2=\omega_{20}=\omega_{40}$. Il résulte de (I.1) que :

$$
\begin{aligned}
V_x&=R_t(u_1-u_2)/2,\\
V_y&=-R_t(u_1+u_2)/2.
\end{aligned}
$$

Avec $v_*=6{,}85R_t\simeq1{,}00\ \mathrm{m\,s^{-1}}$, la table des déplacements élémentaires est :

| État | $(u_1,u_2)$ en $\mathrm{rad\,s^{-1}}$ | $(V_x,V_y)/v_*$ |
|---|---|---|
| 1 | $(-6{,}85,-6{,}85)$ | $(0,1)$ |
| 2 | $(6{,}85,-6{,}85)$ | $(1,0)$ |
| 3 | $(-6{,}85,6{,}85)$ | $(-1,0)$ |
| 4 | $(0,-13{,}7)$ | $(1,1)$ |
| 5 | $(-13{,}7,0)$ | $(-1,1)$ |

L'état 0 initialise $e$. Le premier passage en 1 est suivi de 2 ; la sortie de 2 fixe $e=1$. Le passage suivant en 1 envoie en 3, dont la sortie fixe $e=2$. Viennent ensuite le passage par 1, la séquence 4–5, puis le dernier passage par 1 avec $e=3$. La séquence active est donc **1, 2, 1, 3, 1, 4, 5, 1**, avant le retour en 0.

Chaque état actif dure $2\ \mathrm s$. En posant $D=(2\ \mathrm s)v_*\simeq2{,}00\ \mathrm m$, on obtient les **coordonnées successives en unités de $D$** :

| $t$ (s) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $x/D$ | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| $y/D$ | 0 | 1 | 1 | 2 | 2 | 3 | 4 | 5 | 6 |

Sur la figure B, partir de $O$ et prendre les directions **$\vec x_1,\vec y_1$ dessinées au départ**. La base garde cette orientation. Une unité du tableau représente environ $4\ \mathrm{cm}$ sur la feuille ; pour un segment diagonal, reporter cette longueur **sur chacun des deux axes**. Le dernier point est à environ $12\ \mathrm m$ du départ dans la direction $\vec y_1$.

### I.C — Validation du dimensionnement de l'articulation de l'essieu avant

On change de modèle et de repère : les abscisses sont maintenant celles des sections d'une poutre. Le calcul se fait en deux isolements successifs, d'abord la poutre entière, puis une partie de poutre après coupure.

### Q7
> [!INDICATION]
> Écrire l'équilibre global avant les conditions de coupure. Les charges sont symétriques par rapport au milieu de l'axe.

> [!INDICATION]
> Pour une section dans $BC$, regarder séparément la résultante et le moment des forces situées à sa gauche.

#### Solution

Choisissons $x=0$ en $A$, avec $x$ croissant vers $D$ et $L=2L_1+L_2$.

L'appui articulé en $A$ peut transmettre deux composantes de force. L'appui à rouleaux en $D$ ne transmet qu'un effort vertical. L'équilibre horizontal impose $X_A=0$.

Les efforts donnés en $B$ et $C$ sont **$+F\vec y$**. Les équilibres de la résultante verticale et du moment en $A$ donnent les deux relations suivantes.

$$
\begin{aligned}
Y_A+Y_D+2F&=0,\\
L Y_D+L_1F+(L_1+L_2)F&=0.
\end{aligned}
$$

La deuxième équation donne $Y_D=-F$ et la première $Y_A=-F$. Il n'y a ni chargement axial ni couple d'appui. **Les deux réactions sont donc $-500\,\vec y\ \mathrm N$.**

À une coupure en $G$, on cherche l'action de la partie droite sur la partie gauche. Elle est l'opposée du torseur des autres actions extérieures sur cette partie gauche, **réduit en $G$**.

- Dans $AB$, la seule force extérieure à gauche est $-F\vec y$ en $A$. Son moment à la coupure vaut $+Fx\vec z$.

  $$\begin{aligned}T_y&=F,\\M_{fz}&=-Fx.\end{aligned}$$
- Dans $BC$, la charge en $B$ annule la résultante de la réaction en $A$, mais ces forces forment un couple : $T_y=0$ et $M_{fz}=-FL_1$.
- Dans $CD$, on peut équilibrer directement la partie droite avec la réaction en $D$, en tenant compte de l'action réciproque à la coupure : $T_y=-F$ et $M_{fz}=-F(L-x)$.

Le torseur de cohésion est complètement défini, sa résultante étant $T_y\vec y$ et son moment $M_{fz}\vec z$. **Les tronçons extérieurs sont en flexion avec cisaillement ; le tronçon central est en flexion pure.**

### Q8
> [!INDICATION]
> Placer d'abord les valeurs aux appuis. En l'absence de couple ponctuel, le diagramme de moment ne saute pas en traversant une force ponctuelle.

#### Solution

Le moment en $A$ et $D$ est nul. En $B$, l'expression de $AB$ donne $-FL_1=-25\ \mathrm{N\,m}$ ; c'est encore la valeur en $C$. Voici le tracé sous forme de sommets, avec interpolation **linéaire** entre colonnes :

| | $A$ | $B$ | $C$ | $D$ |
|---|---:|---:|---:|---:|
| Abscisse (m) | 0 | 0,050 | 0,200 | 0,250 |
| Ordonnée du diagramme ($\mathrm{N\,m}$) | 0 | $-25$ | $-25$ | 0 |

Le plateau au milieu n'indique pas l'absence de sollicitation : c'est au contraire une zone où le moment a partout **sa plus grande valeur absolue**. Dans la convention retenue, on peut contrôler le tracé par $\mathrm dM_{fz}/\mathrm dx=-T_y$ à l'intérieur de chaque tronçon.

### Q9
> [!INDICATION]
> Chercher deux maxima différents : le long de l'axe pour le moment, puis à l'intérieur de la section pour la distance à la fibre neutre.

#### Solution

Le moment maximal en valeur absolue est $FL_1$ sur $BC$. À section donnée, la loi de Navier est linéaire en $y$ : le maximum de $|\sigma|$ est atteint à la périphérie, pour $|y|=d/2$. D'où :

$$
\begin{aligned}
|\sigma|_{\max}&=\frac{FL_1}{\pi d^4/64}\,\frac d2\\
&=\frac{32FL_1}{\pi d^3}.
\end{aligned}
$$

En prenant les longueurs en millimètres, le résultat sort directement en $\mathrm{N\,mm^{-2}}$, donc en $\mathrm{MPa}$ :

$$\boxed{|\sigma|_{\max}=\frac{32\times500\times50}{\pi\times15^3}\ \mathrm{MPa}\simeq75{,}5\ \mathrm{MPa}}$$

La fibre opposée porte une contrainte de même valeur absolue, de signe contraire.

### Q10
> [!INDICATION]
> Le tableau 3 ne demande pas seulement de rester sous la limite d'élasticité : il fixe le rapport minimal entre cette limite et la contrainte de service.

#### Solution

La contrainte admissible vaut $R_e/5=90\ \mathrm{MPa}$, supérieure à la contrainte calculée. On peut présenter la même vérification sous la forme :

$$s_{\rm effectif}=\frac{450}{75{,}5}\simeq5{,}96.$$

**Les deux critères du tableau 3 sont respectés** : pas de plastification prévue, et coefficient de sécurité supérieur à 5. La conclusion porte sur le modèle de poutre et les deux forces de $500\ \mathrm N$ spécifiées.

## Partie II — Motorisation de la base TC200

### II.A — Validation des machines et des contrôleurs

On travaille d'abord avec les grandeurs sinusoïdales efficaces d'un enroulement réel. Plus loin, le modèle en quadrature aura ses propres grandeurs et constantes de couple.

### Q11
> [!INDICATION]
> Convertir les tours par minute en radians par seconde. Identifier ce que représente un tour électrique pour une machine multipolaire.

#### Solution

Le rotor effectue $N_m/60$ tours par seconde. D'après la relation de synchronisme, la fréquence électrique est $p$ fois cette fréquence mécanique, où $p$ est **le nombre de paires** de pôles. En multipliant les deux fréquences par $2\pi$ :

$$\boxed{\omega=p\omega_m}$$

Avec huit pôles, $p=4$. À $3000\ \mathrm{tr\,min^{-1}}$, la fréquence mécanique est $50\ \mathrm{Hz}$ ; la fréquence électrique maximale demandée est donc **$200\ \mathrm{Hz}$**. Ce n'est pas la fréquence de découpage de l'onduleur.

### Q12
> [!INDICATION]
> Prendre le courant pour origine des phases et construire la tension par addition de vecteurs, extrémité à origine.

#### Solution

À $\Psi=0$, la fém et le courant sont en phase. Sur l'axe réel orienté comme $\underline I$, tracer d'abord $\overrightarrow{OA}=\underline E$, puis $\overrightarrow{AB}=R\underline I$. À l'extrémité $B$, porter $\overrightarrow{BC}=jX\underline I$ perpendiculairement, vers les imaginaires positifs :

```text
                              C
                          ↗   ↑
                     ↗        │ j X I
                ↗  V          │
           ↗                  │
      ↗                       │
O ─────────────→ A ─────────→ B
        E              R I
```

La tension totale $\underline V$ va de $O$ à $C$. L'angle $\varphi$ est l'angle $\widehat{BOC}$ entre le courant et la tension. On lit les relations suivantes dans le triangle.

$$
\begin{aligned}
V&=\sqrt{(E+RI)^2+(XI)^2},\\
\tan\varphi&=\frac{XI}{E+RI}.
\end{aligned}
$$

Le couple à courant efficace fixé vaut $3K_E I\cos\Psi$. Sa valeur motrice est maximale à $\Psi=0$. Inversement, pour fournir un couple demandé sans changer le flux, ce réglage permet **le plus petit courant**, donc les plus faibles pertes $3RI^2$ dans les enroulements.

> [!PIEGE]
> $\Psi$ compare la fém au courant ; $\varphi$ compare la tension au courant. Annuler $\Psi$ n'annule pas la chute inductive et n'impose pas $\varphi=0$.

### Q13
> [!INDICATION]
> Commencer par remonter du déplacement de la base à la vitesse du rotor. Pour la réactance, revenir ensuite à la pulsation électrique.

> [!INDICATION]
> En vitesse stabilisée, quelle égalité impose le bilan des couples si le couple de pertes est négligé ?

#### Solution

Pour le trajet type suivant un axe de la base, $v=1\ \mathrm{m\,s^{-1}}$ et $|\omega_{\rm roue}|=v/R_t$. Le rotor tourne plus vite que la roue :

$$
\begin{aligned}
|\omega_m|&=\frac{32}{0{,}1461}\ \mathrm{rad\,s^{-1}}\\
&\simeq219\ \mathrm{rad\,s^{-1}}.
\end{aligned}
$$

Cela représente environ $2090\ \mathrm{tr\,min^{-1}}$. Pour un déplacement oblique quelconque, la seule norme de la vitesse ne suffirait pas à faire ce calcul pour chaque roue : il faudrait appliquer (I.1) aux deux composantes.

Le couple électromagnétique équilibre le couple résistant de $1\ \mathrm{N\,m}$. Avec le réglage de Q12, la constante du tableau 4 est $K_T=3K_E=0{,}15\ \mathrm{N\,m\,A^{-1}}$. Ainsi :

$$\boxed{I=\frac{C_r}{3K_E}\simeq6{,}67\ \mathrm A}$$

Pour la tension, il faut utiliser la vitesse **mécanique** dans la loi de fém, mais la pulsation **électrique** dans la réactance :

$$
\begin{aligned}
E&=K_E|\omega_m|\simeq10{,}95\ \mathrm V,\\
X&=(0{,}1\times10^{-3})\,p|\omega_m|\simeq0{,}0876\ \Omega.
\end{aligned}
$$

La chute en phase $RI$ vaut environ $1{,}67\ \mathrm V$ ; la chute en quadrature $XI$ vaut environ $0{,}584\ \mathrm V$. Par addition de Fresnel :

$$\boxed{V=\sqrt{(E+RI)^2+(XI)^2}\simeq12{,}6\ \mathrm V}$$

Il s'agit de la tension efficace **d'une phase**, et non de la tension continue de batterie.

### Q14
> [!INDICATION]
> Séparer le palier après accélération de la fenêtre du zoom. Sur le palier, la grandeur tracée est un courant de phase instantané, pas sa valeur efficace.

> [!INDICATION]
> Pour interpréter une excursion de vitesse à consigne fixe, examiner le signe du couple accélérateur et la réaction du courant. Chercher sur le schéma où un couple extérieur pourrait être imposé.

#### Solution

Sur la figure 25, après l'accélération et avant $t=1\ \mathrm s$, le courant de phase oscille entre environ $-9{,}5$ et $+9{,}5\ \mathrm A$. Pour cette sinusoïde centrée sur zéro, on divise l'amplitude crête à crête par $2\sqrt 2$.

$$
\begin{aligned}
I&=\frac{I_{\rm pp}}{2\sqrt 2}\\
&\simeq \frac{19}{2\sqrt 2}\ \mathrm A\\
&\simeq 6{,}7\ \mathrm A.
\end{aligned}
$$

Cette lecture concorde avec les **$6{,}67\ \mathrm A$ efficaces** calculés en Q13.

Le zoom de vitesse montre un creux vers $2030\ \mathrm{tr\,min^{-1}}$ juste après $1\ \mathrm s$, suivi d'un retour vers $2095\ \mathrm{tr\,min^{-1}}$. La crête de courant augmente vers $14\ \mathrm A$ pendant la surcharge. Le bilan $J_{\rm eq}\dot\omega_m=C_{\rm em}-C_{\text{résistant}}$ explique l'ordre des événements. La hausse du couple résistant ralentit d'abord le moteur. Le correcteur augmente ensuite le courant et le couple moteur pour rétablir la vitesse.

À $1{,}2\ \mathrm s$, le retrait de la surcharge laisse brièvement un excès de couple moteur. La vitesse monte vers $2155\ \mathrm{tr\,min^{-1}}$ avant que la vitesse et le courant retrouvent leur palier initial. Le bloc **« couple résistant »** de la figure 11 applique ce créneau de charge à l'entrée mécanique Tm du moteur.

### Q15
> [!INDICATION]
> Faire le test dans le cas le plus défavorable : à la vitesse maximale du moteur et en comptant tous les événements détectables, pas seulement les périodes d'une voie.

#### Solution

Le codeur est monté sur le moteur. À sa vitesse maximale, il effectue $3000/60=50$ tours par seconde. Une voie produit donc $512\times50=25\,600$ périodes par seconde. En exploitant les fronts montants et descendants des deux voies en quadrature, le traitement reçoit au plus :

$$f_{\rm evt}=2048\times50=102\,400\ \mathrm{s^{-1}}.$$

Même cette dernière valeur, équivalente à **$102{,}4\ \mathrm{kHz}$**, est inférieure aux $500\ \mathrm{kHz}$ admissibles. La capacité de traitement est suffisante avec un facteur d'environ $4{,}9$. Les deux contrôleurs permettent bien de desservir quatre moteurs. Les crêtes de courant relevées en Q14 restent sous la limite de $60\ \mathrm A$ pendant l'essai simulé.

### II.B — Étude de la boucle de courant

La commande fixe le courant direct à zéro. Sur l'axe en quadrature, la tension provoque un courant, le courant produit un couple, et la vitesse engendre une fém qui s'oppose à la tension appliquée. C'est cette dernière interaction qu'il ne faut pas omettre dans le calcul de $T$.

### Q16
> [!INDICATION]
> Identifier, pour chaque bloc de la figure 14, la grandeur située juste après le sommateur et la grandeur en sortie du bloc.

#### Solution

À conditions initiales nulles, l'équation électrique s'écrit :

$$(R_{\rm eq}+L_{\rm eq}p)I_q=V_q-K_e\Omega_m.$$

Le premier bloc transforme une différence de tensions en courant. De même l'équation mécanique, $J_{\rm eq}p\Omega_m=C_{\rm em}-C_f$, montre que le second bloc transforme un couple résultant en vitesse. Il vient :

$$\boxed{H_1(p)=\frac{1}{R_{\rm eq}+L_{\rm eq}p}}$$

$$\boxed{H_2(p)=\frac{1}{J_{\rm eq}p}}$$

Ici $p$ est la variable de Laplace ; il ne désigne plus le nombre de paires de pôles.

### Q17
> [!INDICATION]
> Avec un couple perturbateur nul, éliminer la vitesse entre les deux équations. Normaliser ensuite le dénominateur par son coefficient constant.

#### Solution

Puisque $C_{\rm em}=K_t I_q$ et $C_f=0$ :

$$\Omega_m=\frac{K_t I_q}{J_{\rm eq}p}.$$

La chute de tension due à la fém dépend donc elle aussi du courant. En la remplaçant dans l'équation électrique puis en multipliant par $J_{\rm eq}p$, on trouve :

$$\left(L_{\rm eq}J_{\rm eq}p^2+R_{\rm eq}J_{\rm eq}p+K_eK_t\right)I_q=J_{\rm eq}p V_q.$$

La fonction de transfert canonique est :

$$\boxed{T(p)=\frac{\dfrac{J_{\rm eq}}{K_eK_t}\,p}{1+\dfrac{R_{\rm eq}J_{\rm eq}}{K_eK_t}\,p+\dfrac{L_{\rm eq}J_{\rm eq}}{K_eK_t}\,p^2}}$$

Dans l'écriture usuelle du dénominateur $1+2\xi(p/\omega_0)+(p/\omega_0)^2$, l'identification des coefficients donne la pulsation propre $\omega_0$ et le coefficient d'amortissement $\xi$.

$$
\begin{aligned}
\omega_0&=\sqrt{\frac{K_eK_t}{L_{\rm eq}J_{\rm eq}}},\\
\xi&=\frac{R_{\rm eq}}{2L_{\rm eq}\omega_0}.
\end{aligned}
$$

Dans la forme factorisée adoptée indépendamment par le sujet, le coefficient de $p$ au dénominateur vaut $\tau_e+\tau_m$ et celui de $p^2$ vaut $\tau_e\tau_m$. Le zéro au numérateur traduit le régime à vide. Sous tension constante, le moteur peut tourner à vitesse constante sans courant de couple en l'absence de frottement et de charge.

### Q18
> [!INDICATION]
> Simplifier le produit du PI et du procédé avant d'évaluer le gain de boucle à basse fréquence.

> [!INDICATION]
> La précision demandée porte sur l'erreur, non sur la sortie : utiliser la fonction de transfert entre consigne et erreur.

#### Solution

On multiplie le correcteur et le système donné dans l'énoncé. Le facteur $1+\tau_i p$ compense le pôle mécanique puisque $\tau_i=\tau_m$. Le $p$ du numérateur de $T$ compense le $p$ de l'intégrateur du PI. En notant $A=K_1K_0\tau_0/\tau_m$, il reste :

$$C_1(p)T(p)=\frac{A}{1+\tau_e p}.$$

En retour unitaire, $\varepsilon/I_{qc}=1/(1+C_1T)$. Pour une consigne $I_{qc0}/p$, le théorème de la valeur finale donne, pour le réglage positif considéré :

$$
\begin{aligned}
\varepsilon_\infty&=\frac{I_{qc0}}{1+A},\\
\mu_{i\infty}&=\frac{1}{1+A}.
\end{aligned}
$$

Pour $I_{qc0}=1\ \mathrm A$, l'erreur absolue ne doit pas dépasser $0{,}05\ \mathrm A$. Cela impose $1+A\ge20$ et donc :

$$\boxed{K_1\ge\frac{19\times0{,}026}{0{,}1}\ \Omega=4{,}94\ \Omega}$$

Un choix $K_1=5\ \mathrm{V\,A^{-1}}$ satisfait l'exigence.

> [!PIEGE]
> La présence du mot « intégral » dans le nom du correcteur ne suffit pas à conclure à une erreur nulle. C'est le nombre d'intégrateurs **restant dans la boucle ouverte** qui détermine ce résultat.

## Partie III — Modélisation dynamique de la base TC200

### III.A — Commande particulière étudiée dans le cas de la translation

Les consignes sont appariées en diagonale. L'objectif est d'éviter de traiter la masse entière de la base comme quatre charges indépendantes de même masse $M$. Les efforts au sol vont permettre de calculer la part d'inertie de translation qui apparaît dans l'équation de chaque moteur.

### III.B — Élaboration du modèle dynamique

**III.B.1 — Modélisation des efforts exercés par le sol sur les rouleaux**

### Q19
> [!INDICATION]
> Pour éliminer l'action inconnue du pivot, chercher la projection de moment sur laquelle ce pivot ne peut rien transmettre.

#### Solution

On isole le rouleau $i1$. Il est sans masse ni inertie : son torseur dynamique est nul. Le pivot avec la roue est parfait, donc son moment projeté sur son propre axe $(B_i,\vec x_{i1})$ est nul. Il suffit de calculer la même projection pour la force de contact. Avec $\overrightarrow{B_iI_i}=-r\vec z_1$ :

$$
\left[(-r\vec z_1)\mathbin{\times}(X_i\vec x_{i1}+Y_i\vec y_{i1}+Z_i\vec z_1)\right]\cdot\vec x_{i1}=rY_i.
$$

Le bilan exige $rY_i=0$. Comme $r\ne0$, **la composante $Y_i$ disparaît**.

L'action du sol se réduit en $I_i$ à la force $T_i\vec x_{i1}+N_i\vec z_1$, avec $T_i=X_i$ et $N_i=Z_i$. Le moment est nul au contact.

> [!PIEGE]
> C'est la composante perpendiculaire à l'axe du rouleau **dans le plan du sol** qui ferait tourner le rouleau autour de son pivot. L'effort tangentiel restant est parallèle à l'axe ; il n'est pas nécessairement nul.

### Q20
> [!INDICATION]
> Isoler toute la base pour faire disparaître les actions internes. Écrire les composantes de chaque direction de rouleau dans la base du châssis.

#### Solution

Le théorème de la résultante dynamique s'écrit pour le centre de masse de $S$. En translation, sa vitesse et son accélération sont celles du point $O$. L'orientation ne varie pas : la dérivée de la vitesse a pour composantes $\dot V_x,\dot V_y$ dans les directions $\vec x_1,\vec y_1$.

La force $T_i\vec x_{i1}$ a pour projections $T_i\cos\alpha_{i1}$ et $T_i\sin\alpha_{i1}$. Le cosinus a même signe sur les deux diagonales, mais pas le sinus. Le poids et les composantes normales sont perpendiculaires au plan. Avec deux rouleaux par diagonale :

$$
\begin{aligned}
M\dot V_x&=2T\cos(-45^\circ)+2T'\cos(45^\circ)\\
&=\sqrt 2(T+T'),\\
M\dot V_y&=2T\sin(-45^\circ)+2T'\sin(45^\circ)\\
&=\sqrt 2(-T+T').
\end{aligned}
$$

En projection horizontale, les contacts 1 et 3 sont symétriques par rapport à $O$ et portent deux forces égales : leurs moments suivant $\vec z_1$ en $O$ se compensent. Il en est de même pour 2 et 4. L'appariement des efforts ne crée donc pas de couple de lacet en $O$.

### Q21
> [!INDICATION]
> Le système de deux équations obtenu en Q20 est une somme et une différence. Choisir la combinaison qui élimine d'abord $T'$.

#### Solution

En retranchant l'équation suivant $\vec y_1$ de celle suivant $\vec x_1$, on conserve deux fois le terme en $T$. En les ajoutant, on conserve deux fois le terme en $T'$. Ainsi :

$$\boxed{T=\frac{M}{2\sqrt 2}(\dot V_x-\dot V_y)}$$

$$\boxed{T'=\frac{M}{2\sqrt 2}(\dot V_x+\dot V_y)}$$

Par exemple, pour une accélération pure suivant $+\vec x_1$, les deux efforts algébriques sont égaux : leurs projections suivant $\vec y_1$ s'annulent. Ce test vérifie le signe entre les deux accélérations.

### III.B.2 — Équation du mouvement pour chaque motorisation

### Q22
> [!INDICATION]
> On cherche l'accélération de rotation de la roue, pas celle du rouleau. Choisir le solide, le centre de réduction et l'axe de projection en conséquence.

> [!INDICATION]
> Transporter la force du sol au centre de roue ; distinguer le rayon du rouleau de la distance totale entre centre de roue et sol.

#### Solution

On applique le **théorème du moment dynamique en $A_i$, centre de masse de la roue, projeté sur $\vec x_1$**, dans le référentiel galiléen du sol. On isole la roue et le rouleau en contact : ce dernier n'ajoute pas d'inertie, et son pivot devient interne. Comme le châssis est en translation, la vitesse angulaire de la roue dans le référentiel du sol est bien $\omega_{i0}\vec x_1$.

Le pivot qui guide la roue ne transmet pas de moment sur $\vec x_1$. Restent le couple moteur en sortie de réducteur et le moment du sol. Le bras de levier est $\overrightarrow{A_iI_i}=-(r+R)\vec z_1$. La composante normale a un moment nul en $A_i$, et seule la composante tangentielle **suivant $\vec y_1$** intervient dans la projection cherchée :

$$
\left[\overrightarrow{A_iI_i}\mathbin{\times}\vec T_i\right]\cdot\vec x_1
=(r+R)T_i\sin\alpha_{i1}.
$$

Le moment dynamique projeté vaut $J_{\rm roue}\dot\omega_{i0}$. Par identification avec (III.1) :

$$\boxed{\rho_i=(r+R)\sin\alpha_{i1}}$$

Ce bras de levier algébrique est de signe opposé sur les deux diagonales.

### Q23
> [!INDICATION]
> Isoler le couple de sortie dans l'équation de roue. Le convertir en couple exercé sur l'entrée du réducteur en utilisant la convention de signe du tableau 7.

#### Solution

Le rapport défini par le sujet est $k=\omega_{mi}/\omega_{i0}$, supérieur à 1. L'accélération angulaire en sortie est donc $\dot\omega_{mi}/k$. L'équation de roue donne d'abord :

$$c_{ri}=\frac{J_{\rm roue}}{k}\dot\omega_{mi}-\rho_iT_i.$$

Ce couple est l'action **sur la roue**. L'action réciproque ramenée à l'entrée vaut :

$$c_{{\rm red}i}=-\frac{J_{\rm roue}}{k^2}\dot\omega_{mi}+\frac{\rho_i}{k}T_i.$$

On remplace ce terme dans (III.2). En faisant passer le terme d'inertie à gauche, on obtient $J\dot\omega_{mi}=c_{{\rm em}i}+\delta_iT_i-C_{fi}$ avec :

$$\boxed{J=J_m+J_{\rm red}+\frac{J_{\rm roue}}{k^2}}$$

$$\boxed{\delta_i=\frac{\rho_i}{k}=\frac{(r+R)\sin\alpha_{i1}}{k}}$$

> [!METHODE]
> Pour contrôler le facteur de réduction d'une inertie, égaler les énergies cinétiques : l'inertie équivalente d'une roue qui tourne $k$ fois moins vite que le moteur est $J_{\rm roue}/k^2$. L'inertie $J_{\rm red}$ du tableau est, elle, déjà ramenée à l'entrée.

### Q24
> [!INDICATION]
> Dériver la loi de roulement de chaque diagonale. Les combinaisons d'accélérations obtenues apparaissent déjà dans Q21.

> [!INDICATION]
> Vérifier le signe du produit entre le coefficient de moment et l'effort, pas seulement le signe de l'effort.

#### Solution

Notons encore $R_t=r+R$. Pour $i=1,3$, la grandeur de Q21 à remplacer est $\dot V_x-\dot V_y$. Par (I.1) et par le rapport de réduction :

$$
\begin{aligned}
\dot V_x-\dot V_y&=\frac{R_t}{k}\dot\omega_{mi},\\
T_i&=\frac{MR_t}{2\sqrt 2\,k}\dot\omega_{mi},\\
\delta_i&=-\frac{R_t}{\sqrt 2\,k}.
\end{aligned}
$$

Pour $i=2,4$, on utilise $\dot V_x+\dot V_y=-R_t\dot\omega_{mi}/k$. Le signe reliant $T_i$ à l'accélération moteur est alors inversé, mais celui de $\delta_i$ l'est aussi. Pour **les quatre moteurs** :

$$\delta_iT_i=-\frac{MR_t^2}{4k^2}\dot\omega_{mi}.$$

La force nécessaire pour accélérer la base intervient comme une inertie supplémentaire positive lorsqu'on transporte ce terme à gauche de (III.3) :

$$\boxed{J_{\rm eq}=J+\frac{M(r+R)^2}{4k^2}}$$

L'équation finale est $J_{\rm eq}\dot\omega_{mi}=c_{{\rm em}i}-C_{fi}$. On peut vérifier le facteur $1/4$ par l'énergie : d'après les deux lois de vitesse en translation,

$$
\frac12\frac{MR_t^2}{4k^2}\sum_{i=1}^4\omega_{mi}^2
=\frac12M(V_x^2+V_y^2).
$$

La somme des quatre contributions représente bien **une seule fois** l'énergie cinétique de translation de la base.

## Partie IV — Validation du suivi de trajectoire de la base TC200

### IV.A — Étude de l'asservissement de vitesse d'un moteur

La boucle interne de courant vaut désormais 1. De la consigne de courant au couple, on utilise **$K_t=0{,}09\ \mathrm{N\,m\,A^{-1}}$ du tableau 9**, et non la constante associée au courant efficace par phase du tableau 4. Le couple accélère ensuite l'inertie identifiée en partie III.

### Q25
> [!INDICATION]
> Écrire l'écart à l'entrée du correcteur en fonction des deux vitesses physiques. Les gains d'adaptation et de retour sont identiques.

#### Solution

L'écart électrique est $\varepsilon=K_{\rm cod}(\Omega_{mc}-\Omega_m)$. À perturbation nulle, le courant commandé vaut $K_2\varepsilon$ et l'intégrateur mécanique est $1/(J_{\rm eq}p)$. Par conséquent :

$$J_{\rm eq}p\Omega_m=K_t K_2 K_{\rm cod}(\Omega_{mc}-\Omega_m).$$

En posant $g=K_{\rm cod}K_2K_t/J_{\rm eq}$, on reconnaît une boucle ouverte $g/p$. Entre vitesses physiques, la boucle fermée est un premier ordre :

$$\boxed{H_{\rm BF}(p)=\frac{g}{p+g}=\frac{1}{1+\tau_v p}}$$

Son gain statique est 1 et sa constante de temps vaut $\tau_v=1/g$. Numériquement, $K_{\rm cod}K_t/J_{\rm eq}=0{,}2\times0{,}09/(1{,}5\times10^{-3})$ ; d'où **$g=12K_2$ en $\mathrm{s^{-1}}$** pour une valeur de $K_2$ en $\mathrm{A\,V^{-1}}$.

### Q26
> [!INDICATION]
> Justifier la stabilité sur la boucle fermée. Pour la marge de phase, revenir à la boucle ouverte et se placer à la pulsation de gain unitaire.

#### Solution

Pour un gain de correcteur positif, $g>0$ et le pôle fermé est $p=-g$. La réponse libre décroît exponentiellement : le système est stable. Une réponse indicielle de ce premier ordre est monotone, donc le dépassement est **nul**.

En boucle ouverte, l'intégrateur a un module $g/\omega$ et une phase constante de $-90^\circ$. Le module vaut 1 pour $\omega_c=g$ ; à cette pulsation la phase est à $90^\circ$ de $-180^\circ$. Ainsi :

$$\boxed{M_\varphi=90^\circ}$$

La marge est supérieure à $60^\circ$ et le dépassement inférieur à 10 %. Ces conclusions valent pour la boucle de courant supposée parfaite dans le sujet.

### Q27
> [!INDICATION]
> Traduire l'entrée dans la bande des 5 % en une inégalité sur l'exponentielle de la réponse d'un premier ordre.

#### Solution

En réponse à un échelon, la fraction de variation non encore accomplie vaut $\exp(-t/\tau_v)$. La réponse étant monotone, le premier passage à 5 % d'écart est aussi l'instant à partir duquel elle reste dans la bande :

$$
\begin{aligned}
t_{5\%}&=\tau_v\ln(20)\\
&=\frac{\ln(20)}{g}.
\end{aligned}
$$

Le cahier des charges donne $0{,}180\ \mathrm s$ au maximum, donc $g\ge\ln(20)/0{,}180\simeq16{,}64\ \mathrm{s^{-1}}$. Avec les paramètres du tableau 9 :

$$\boxed{K_2\ge\frac{\ln(20)}{12\times0{,}180}\ \mathrm{A\,V^{-1}}\simeq1{,}39\ \mathrm{A\,V^{-1}}}$$

L'approximation usuelle $t_{5\%}\simeq3\tau_v$ donne le même dimensionnement à la précision des données.

### Q28
> [!INDICATION]
> L'erreur relative demandée compare deux vitesses. Examiner le gain en régime permanent entre ces deux vitesses.

#### Solution

Pour un échelon de valeur $\omega_{mc0}$, le premier ordre stable tend vers $H_{\rm BF}(0)\omega_{mc0}$. Or $H_{\rm BF}(0)=1$ : en l'absence de perturbation, le moteur atteint la consigne exactement. Pour un échelon non nul :

$$\boxed{\mu_{v\infty}=\frac{\omega_{mc0}-\omega_m(\infty)}{\omega_{mc0}}=0}$$

Le critère $\mu_{v\infty}\le1\,\%$ est donc respecté sans imposer une nouvelle borne sur le gain positif. C'est la présence de l'intégrateur **mécanique** dans la boucle ouverte qui rend ce résultat possible avec un correcteur seulement proportionnel.

### Q29
> [!INDICATION]
> Choisir sur le diagramme de module un point dont l'ordonnée est facile à convertir de décibels en gain linéaire. La courbe de phase permet-elle à elle seule de distinguer deux gains positifs ?

#### Solution

Le module de la boucle ouverte de Q25 est $g/\omega$. Un point de la droite de gain de coordonnées $(\omega_*,G_*)$, avec $G_*$ en décibels, donne :

$$g=\omega_*\,10^{G_*/20}.$$

Sur la figure 20, la droite de gain coupe le niveau $0\ \mathrm{dB}$ vers $\omega_c\simeq40\ \mathrm{rad\,s^{-1}}$. À cette pulsation, le module vaut 1, donc $g=\omega_c$. Le réglage du constructeur est alors donné par

$$
\begin{aligned}
K_2&=\frac{J_{\rm eq}\omega_c}{K_{\rm cod}K_t}\\
&\simeq\boxed{3{,}3\ \mathrm{A\,V^{-1}}}.
\end{aligned}
$$

On retrouve la même valeur à partir du gain d'environ $32\ \mathrm{dB}$ à $1\ \mathrm{rad\,s^{-1}}$. La phase reste à $-90^\circ$ pour tous les gains positifs.

### Q30
> [!INDICATION]
> Écrire la transformée de la rampe puis celle de l'écart de vitesse physique. N'appliquer le théorème de la valeur finale qu'à cet écart, pas à la consigne qui croît indéfiniment.

#### Solution

La consigne est $\Omega_{mc}=a/p^2$. La fonction qui relie l'écart physique à la consigne est $1-H_{\rm BF}=p/(p+g)$. Ainsi :

$$
\begin{aligned}
\Delta\Omega(p)&=\frac{a}{p(p+g)},\\
\Delta\omega_\infty&=\lim_{p\to0}p\Delta\Omega(p)\\
&=\frac{a}{g}.
\end{aligned}
$$

La vitesse réelle finit par croître avec la même pente que la consigne et garde un retard en vitesse égal au produit de la pente par la constante de temps. Avec $a=1800\ \mathrm{rad\,s^{-2}}$ et la coupure relevée en Q29, on obtient

$$
\begin{aligned}
\Delta\omega_\infty&=\frac{a}{\omega_c}\\
&\simeq\boxed{45\ \mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

**Le réglage satisfait le critère de précision en rampe**, dont le seuil vaut $100\ \mathrm{rad\,s^{-1}}$. Ce critère impose $\omega_c\ge18\ \mathrm{rad\,s^{-1}}$, soit $K_2\ge1{,}50\ \mathrm{A\,V^{-1}}$, une borne légèrement supérieure à celle de Q27 pour la rapidité.

### IV.B — Validation des performances du suivi de trajectoire

Le changement essentiel est celui de la grandeur observée : on ne compare plus des vitesses de rotor, mais des positions de la base dans la carlingue. Il faut à la fois changer de repère si nécessaire et tenir compte de l'intégration des vitesses.

### Q31
> [!INDICATION]
> Placer au même instant le point réel et le point commandé dans le repère de la carlingue. Quelle longueur les sépare ?

#### Solution

Les coordonnées $x,y$ comme $x_c,y_c$ du tableau 6 sont exprimées dans le repère du sol. Le vecteur écart, orienté du réel vers la consigne, est :

$$\vec e(t)=[x_c(t)-x(t)]\vec x_0+[y_c(t)-y(t)]\vec y_0.$$

Comme la base de projection est orthonormée, l'écart scalaire tracé vaut :

$$\boxed{e(t)=\|\vec e(t)\|=\sqrt{[x_c(t)-x(t)]^2+[y_c(t)-y(t)]^2}}$$

Si les positions sont en mètres, il faut multiplier cette valeur par 100 avant de la comparer à une ordonnée exprimée en centimètres.

> [!PIEGE]
> La distance au point de consigne à l'instant $t$ n'est pas la distance minimale à toute la courbe géométrique. Un robot en retard sur la bonne courbe peut avoir un écart $e(t)$ non nul.

### Q32
> [!INDICATION]
> Relire les mots qui précisent **quand** le centimètre est exigé. Un écart de poursuite pendant une phase à vitesse non nulle a-t-il la même signification ?

> [!INDICATION]
> Repérer la fin du mouvement sur les courbes de consigne de la figure 21, puis reporter cet instant sur la figure 22.

#### Solution

Sur la figure 21, les deux composantes de la vitesse de consigne s'annulent à la fin du mouvement, vers $9\ \mathrm s$. La figure 22 indique à cet instant un écart d'environ $0{,}5\ \mathrm{cm}$, qui devient rapidement quasi nul. **L'exigence 1.1.1 est satisfaite à l'arrivée au poste dans la simulation sans perturbation.** Le maximum d'environ $2{,}75\ \mathrm{cm}$ est atteint pendant le déplacement.

Les consignes des roues d'une même paire sont égales. Avec quatre boucles identiques, sans frottement ni autre perturbation et avec les bonnes conditions initiales, elles le restent en sortie. Le mouvement reste une translation. Les composantes de vitesse étant des combinaisons linéaires des vitesses de roue, elles suivent elles aussi le premier ordre de constante $\tau_v$. Dans le repère fixe, en notant $\vec r$ la position de $O$ :

$$
\begin{aligned}
\vec V_c-\vec V&=\tau_v\dot{\vec V},\\
\vec r_c(t)-\vec r(t)&=\tau_v[\vec V(t)-\vec V(0)]
\end{aligned}
$$

pour une position initiale exacte. Le départ ayant lieu au repos, **$e(t)=\tau_v\|\vec V(t)\|$** dans ce modèle. Cela explique l'écart observé en mouvement et sa disparition à l'arrêt stabilisé.

### Q33
> [!INDICATION]
> Chercher ce qui produit le couple compensant une charge constante avec un correcteur de vitesse proportionnel. Les quatre erreurs nécessaires sont-elles encore identiques ?

> [!INDICATION]
> Pour proposer un capteur, identifier la grandeur que les codeurs moteur ne mesurent pas directement et le référentiel dans lequel la précision est demandée.

#### Solution

À l'arrivée vers $9\ \mathrm s$, la figure 23 indique un écart d'environ $3\ \mathrm{cm}$. Il atteint environ $7\ \mathrm{cm}$ à $10\ \mathrm s$, avec un angle de lacet d'environ $5^\circ$. **La simulation perturbée enfreint l'exigence de $1\ \mathrm{cm}$ au poste.**

À une vitesse établie non nulle, pour une charge constante, le couple moteur doit équilibrer le couple résistant. Or ce couple moteur est proportionnel à l'écart de vitesse. Dans le modèle de la figure 19 :

$$\omega_{mic}-\omega_{mi}=\frac{C_{fi}}{K_{\rm cod}K_2K_t}.$$

Le frottement diffère d'une motorisation à l'autre et le sujet ajoute des couples aléatoires. Les vitesses des deux roues d'une même diagonale peuvent donc se séparer. La base peut non seulement prendre du retard, mais changer d'orientation : une vitesse exprimée dans ses axes propres ne pointe alors plus dans la direction prévue dans la carlingue. Rien dans une boucle mesurant seulement la vitesse du moteur ne ramène la base vers la **position** perdue.

Une solution est de **mesurer la pose par rapport à des références fixes** : par exemple, une caméra embarquée localise des repères étalonnés aux postes. On compare la pose obtenue à $(x_c,y_c,\theta_c)$, on convertit l'écart en consignes de translation et de lacet, puis en consignes de roue. Cette boucle externe de position permet d'effectuer un recalage jusqu'à l'entrée dans la tolérance, sous réserve d'une précision suffisante de la mesure. Une intégrale dans les boucles de vitesse améliore le rejet d'une charge constante, mais ne mesure ni un glissement au sol ni une erreur de position déjà accumulée.

## Partie V — Conclusion

### Q34
> [!INDICATION]
> Répartir les fonctions entre le porteur, le capteur qui observe la zone de vissage et le bras. Le diamètre de la vis fixe-t-il directement la précision nécessaire au porteur ?

#### Solution

La base remplace des déplacements manuels répétés du robot visseur dans un espace partagé. Ses roues mecanum permettent les translations latérales aussi bien que longitudinales, ce qui facilite l'approche des postes dans une carlingue. Les roues peuvent également commander un lacet. L'essieu articulé évite la contrainte d'appui redondante et le calcul de flexion valide l'axe sous le chargement donné.

La boucle de courant maîtrise le couple et le réglage de la boucle de vitesse satisfait les critères étudiés sans perturbation. La simulation valide alors le positionnement au poste. **Les charges dissymétriques de l'autre simulation portent l'écart au-delà du centimètre.** Un recalage sur la carlingue permet de corriger cette erreur de pose. L'évitement des personnes fait partie de la mission et reste hors du périmètre de ces calculs.

Enfin, il ne faut pas comparer directement le centimètre de la base au diamètre minimal de $0{,}4\ \mathrm{cm}$ d'une vis. La base doit amener le site de vissage **dans le champ de la caméra et dans l'espace accessible au bras**. Le bras identifie ensuite la position réelle à partir de l'image et utilise sa propre commande pour aligner l'outil. Une erreur d'approche de $1\ \mathrm{cm}$ n'est donc pas une erreur de centrage de $1\ \mathrm{cm}$ au moment du vissage. C'est cette localisation fine qui rend compatible le positionnement de la base avec toute la plage de diamètres indiquée.

## Bilan

Trois méthodes sont transposables. Pour un mécanisme à plusieurs contacts, **annoncer le modèle de contact avant de compter** : les contraintes normales donnent l'isostatisme, le roulement sans glissement donne la loi de vitesse. Pour une transmission, **choisir l'arbre de référence** avant d'ajouter les inerties ; un contrôle par l'énergie repère une erreur de facteur $k^2$ ou de nombre de moteurs. Pour un asservissement, **associer à chaque exigence une grandeur et un instant de mesure** : marge calculée en boucle ouverte, erreur de rampe mesurée sur la vitesse, tolérance de vissage évaluée sur la position au poste.

Le résultat physique qui relie ces méthodes est simple : même si chaque rotor suit correctement sa consigne en régime non perturbé, les codeurs ne disent pas à eux seuls où se trouve le bras dans la carlingue. Le passage de la vitesse de roue à la précision du vissage nécessite à la fois un modèle cinématique et une référence de position.
