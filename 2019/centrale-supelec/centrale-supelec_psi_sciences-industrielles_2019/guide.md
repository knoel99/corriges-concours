# Centrale-Supélec PSI — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Si le chirurgien immobilise la main, que doit faire le robot ? Pas nécessairement s'arrêter : il doit pouvoir **accompagner l'organe** pour que la pointe de l'outil reste immobile *par rapport à lui*. Le sujet étudie ce changement de référence, depuis l'enregistrement de la respiration jusqu'au calcul du couple moteur.

| Partie | Questions | Travail à réaliser |
|---|---|---|
| I | Q1–Q9 | Reconnaître les harmoniques utiles, programmer leur mesure, traduire une précision de suivi en contrainte dynamique. |
| II | Q10–Q23 | Passer de la précision cartésienne à la résolution angulaire ; isoler un ensemble de solides et identifier son modèle sur un essai. |
| III | Q24–Q29 | Régler la boucle de position et construire un observateur pour rejeter une perturbation constante. |
| IV | Q30–Q34 | Expliquer l'échec du suivi sinusoïdal par retour seul, puis calculer et évaluer une anticipation. |

**Organisation des 4 heures.** Une répartition possible est 45 minutes pour I, 85 pour II, 60 pour III, 40 pour IV et 10 pour la relecture. Q2–Q6 forment une seule construction matricielle ; il est rentable de la mener jusqu'au code. Le point délicat en mécanique est moins le calcul d'inertie que le choix du système et du signe du poids. Si cette partie bloque, reprendre en Q24 : l'inertie y est un paramètre donné. En automatique, noter dès le départ quelles entrées sont annulées pour chaque fonction de transfert.

Les schémas peuvent être reconstruits à partir des liaisons et des équations. En revanche, certaines courbes expérimentales ne sont pas visibles dans le texte fourni. Les solutions indiquent alors ce qu'il faudrait lire et jusqu'où vont réellement les conclusions numériques.

## Partie I — Analyse des propriétés des signaux physiologiques

On cherche moins à reconstruire toute la respiration qu'à identifier les signaux qui dimensionnent l'asservissement. Le passage important est celui du **spectre du déplacement** au **spectre de l'écart de suivi**.

**I.A — Analyse des propriétés des signaux des mouvements physiologiques**

### Q1
> [!INDICATION]
> Distinguer la durée de répétition du motif, sa forme à l'intérieur d'un cycle et l'ordre de grandeur du déplacement. Un motif qui se répète doit-il être sinusoïdal ?

#### Solution

En respiration assistée, on peut représenter le mouvement par un motif approximativement périodique. Le déplacement est de l'ordre du millimètre. Une seule sinusoïde ne suffit pas : le texte associé au spectre précise qu'une raie de fréquence double de la première a une amplitude notable.

| Grandeur utile à la commande | Fondamentale | Harmonique de rang 2 |
|---|---:|---:|
| Fréquence $f_k$ | 0,24 Hz | 0,48 Hz |
| Amplitude $A_k$ | 2,94 mm | 1,30 mm |
| Période $1/f_k$ | 4,17 s | 2,08 s |

Le cycle respiratoire correspond à la **première** période, soit environ 14 cycles par minute. Le terme à $0{,}48\ \mathrm{Hz}$ décrit la forme du cycle ; il ne correspond pas à une deuxième respiration indépendante. Ce tableau fournit les fréquences et amplitudes des exigences 1.3.1 et 1.3.2. La boucle devra en outre limiter le déphasage, car le synchronisme compte autant que l'amplitude pour maintenir la pointe en place par rapport à l'organe.

### Q2
> [!INDICATION]
> Fixer une fréquence et écrire mentalement les termes correspondant aux trois premiers échantillons. Qu'est-ce qui multiplie chacun des échantillons ?

#### Solution

Dans $V_s$, l'échantillon d'indice $k$ est $s[kT_e]$. Le produit d'une ligne par cette colonne somme les échantillons, chacun multiplié par le coefficient de même indice de la ligne. Or la somme demandée est

$$\widehat S(f_n)=\sum_{k=0}^{N-1}\left(\frac{e^{-\mathrm{i}2\pi f_n kT_e}}{N}\right)s[kT_e].$$

Il suffit donc de prendre $L_n$ de taille $1\times N$ avec

$$\boxed{l_k(f_n)=N^{-1}e^{-\mathrm{i}2\pi f_n kT_e}}$$

Cela donne bien $\widehat S(f_n)=L_nV_s$. À fréquence nulle, tous les coefficients sont égaux : on retrouve la moyenne des $N$ échantillons.

### Q3
> [!INDICATION]
> Une ligne calcule un nombre complexe. Comment disposer les lignes pour obtenir une colonne de résultats dans l'ordre demandé ?

#### Solution

La première composante de $S_p$ doit être $L_0V_s$, la suivante $L_1V_s$, et ainsi de suite. Il faut donc **superposer** les lignes et non les juxtaposer :

$$M=\begin{pmatrix}L_0\\L_1\\\vdots\\L_{N_f-1}\end{pmatrix}.$$

Le contrôle des dimensions est immédiat : $(N_f\times N)(N\times1)$ donne $N_f\times1$. On a donc **$S_p=MV_s$**, que le nombre de fréquences soit ou non égal au nombre d'échantillons.

### Q4
> [!INDICATION]
> Identifier lequel des deux indices est un indice de fréquence. L'autre doit parcourir les échantillons d'une ligne déjà construite.

#### Solution

Dans $M$, le coefficient $a_{n,m}$ est celui placé sur la ligne de $f_n$, devant la valeur du signal à l'instant $mT_e$. La Q2 donne donc directement

$$\boxed{a_{n,m}=\frac{e^{-\mathrm{i}2\pi f_n mT_e}}{N}}$$

L'indice $n$ varie de 0 à $N_f-1$ et $m$ de 0 à $N-1$. C'est **$N$** qui normalise la somme temporelle ; augmenter le nombre de fréquences examinées ne doit pas diminuer l'amplitude calculée à une fréquence donnée.

### Q5
> [!INDICATION]
> Former d'abord une matrice réelle contenant tous les produits « fréquence × instant ». Vérifier son nombre de lignes avant de prendre l'exponentielle.

#### Solution

$E_f$ est une colonne de $N_f$ fréquences et $t_k$ une ligne de $N$ instants. Leur produit, dans cet ordre, fabrique une table dont le coefficient $(n,m)$ est $f_n mT_e$. Il reste à multiplier cette table par $-\mathrm{i}2\pi$, à appliquer l'exponentielle à chacune des cases, puis à normaliser :

$$\boxed{M=\frac{1}{N}\exp(-\mathrm{i}2\pi E_f t_k)}$$

> [!PIEGE]
> Il ne s'agit pas d'une exponentielle matricielle définie par des puissances de $M$. La table peut d'ailleurs être rectangulaire.

### Q6
> [!INDICATION]
> Construire séparément la grille de fréquences, bornes comprises, et la grille des instants. Donner une forme colonne à la première et une forme ligne à la seconde.

> [!INDICATION]
> Distinguer deux opérations : la somme complexe pondérée des échantillons, puis le passage d'un coefficient complexe à une amplitude réelle.

#### Solution

```python
import numpy as np

def calculSpectre(Signal:np.ndarray, Nf:int, fmax:float, Te:float) -> np.ndarray:
    s = np.asarray(Signal).reshape(-1)
    N = s.size
    frequences = np.linspace(0.0, fmax, Nf)
    instants = Te * np.arange(N)
    produits = frequences[:, None] * instants[None, :]
    M = np.exp(-2j * np.pi * produits) / N
    coefficients = M @ s
    return 2 * np.abs(coefficients)
```

`instants` s'arrête à $(N-1)T_e$, et `linspace` inclut `fmax`. La multiplication construisant `produits` fabrique la table de Q5. En revanche, `M @ s` effectue la **sommation** sur les échantillons. Prendre le module avant cette sommation détruirait l'information sur la fréquence.

Le code applique la convention $A_n=2|\widehat S(f_n)|$ demandée. Pour un signal réel, le facteur deux rassemble les contributions des deux fréquences opposées d'une sinusoïde. Si l'on construit un spectre physique unilatéral qui comporte une case **continue**, la moyenne est $\widehat S(0)$ sans doublement ; la fréquence de Nyquist, lorsqu'elle est présente, n'a pas non plus de partenaire distinct.

**I.B — Cahier des charges partiel de la chaine d'asservissement en position du robot esclave**

### Q7
> [!INDICATION]
> La sortie et l'écart sont deux signaux différents. Écrire leur relation dans le domaine de Laplace avant d'utiliser la réponse harmonique.

#### Solution

Le cahier des charges porte sur la différence instantanée entre consigne et déplacement. Avec $\varepsilon(p)=Z^*(p)-Z(p)$, son transfert vaut

$$
\begin{aligned}
H(p)&=1-F(p)\\
&=\frac{p^2+2\xi\omega_0p}{p^2+2\xi\omega_0p+\omega_0^2}.
\end{aligned}
$$

En régime sinusoïdal établi, la réponse à une sinusoïde conserve sa fréquence. Le module du transfert multiplie l'amplitude et son argument s'ajoute à la phase :

$$\boxed{\varepsilon_2=A_2|H(\mathrm{i}\omega_2)|}$$

$$\boxed{\Theta_2=\Phi_2+\arg H(\mathrm{i}\omega_2)\pmod{2\pi}}$$

> [!PIEGE]
> $|1-F|$ n'est pas en général égal à $1-|F|$. Deux sinusoïdes de même amplitude mais déphasées ont une différence non nulle.

### Q8
> [!INDICATION]
> Comparer séparément les termes du numérateur et ceux du dénominateur lorsque le rapport $\omega/\omega_0$ tend vers zéro.

#### Solution

Posons $u=\omega/\omega_0$. L'écriture sans dimension du transfert est

$$H(\mathrm{i}\omega)=\frac{-u^2+2\mathrm{i}\xi u}{1-u^2+2\mathrm{i}\xi u}.$$

Pour un amortissement fixé non nul, le premier terme non nul du numérateur est du premier ordre en $u$. Le dénominateur, lui, tend vers 1. Ainsi :

$$|H(\mathrm{i}\omega)|\simeq\frac{2\xi}{\omega_0}\omega.$$

On identifie **$K=2\xi/\omega_0$**, homogène à un temps. En reprenant l'amplitude d'entrée de Q7 :

$$\boxed{\varepsilon_2\simeq\frac{2\xi}{\omega_0}A_2\omega_2}$$

À basse fréquence, l'écart est donc proportionnel à l'amplitude de la **vitesse** demandée, et non simplement à celle de la position.

### Q9
> [!INDICATION]
> Écrire le critère en erreur *relative*. Ne pas introduire en hertz une fréquence qui doit multiplier un temps dans une réponse harmonique.

#### Solution

Après division par $A_2$, on impose $2\xi\omega_2/\omega_0<0{,}01$. La borne inférieure est donc $200\xi\omega_2$. Or $\omega_2=2\pi f_2\simeq3{,}016\ \mathrm{rad\,s^{-1}}$. Pour $\xi=1$ :

$$\boxed{\omega_0>6{,}03\times10^2\ \mathrm{rad\,s^{-1}}\ \text{environ}}$$

À la limite obtenue, $\omega_2/\omega_0$ est voisin de $1/200$ : l'approximation employée pour établir cette borne est cohérente.

La pulsation propre est une échelle de rapidité, pas nécessairement la coupure exacte. Pour $\xi=1$, le transfert de position vaut $1/(1+p/\omega_0)^2$ ; son module vaut $1/[1+(\omega/\omega_0)^2]$. En imposant un module de $1/\sqrt 2$, on trouve une bande passante d'environ $0{,}644\omega_0$, soit encore **$388\ \mathrm{rad\,s^{-1}}$** à la borne. La limite de $30\ \mathrm{rad\,s^{-1}}$ n'est donc pas compatible avec un réglage par **seule augmentation de la rapidité**. La partie IV exploitera le fait que la consigne respiratoire est prévisible.

## Partie II — Analyse géométrique et élaboration du modèle dynamique du robot esclave

L'axe primaire est immobilisé dans la configuration opératoire. Cela rend $B$ fixe et permet de séparer deux mouvements : une rotation de 3 autour de $\vec z'_2$ et une translation de 4 parallèlement à ce même axe.

**II.A — Vérification de la capabilité du robot esclave**

### Q10
> [!INDICATION]
> Revenir au dénominateur indiqué dans l'exigence 1.3.3. Pour une même résolution absolue, quelle composante est la plus difficile à mesurer à une précision relative donnée ?

#### Solution

Pour un déplacement d'amplitude $A_j$, une erreur relative de 1 % correspond à une longueur $0{,}01 A_j$. La résolution est une longueur : on peut directement la comparer à ce budget. Avec les amplitudes publiées pour le signal de la figure 4, on trouve :

- pour $2{,}94\ \mathrm{mm}$ : un plafond de $0{,}0294\ \mathrm{mm}$ ;
- pour $1{,}30\ \mathrm{mm}$ : un plafond de $0{,}0130\ \mathrm{mm}$.

La plus petite de ces deux longueurs impose **$s_{\max}=13\ \mu\mathrm{m}$** pour le suivi des composantes retenues. Une résolution plus fine est nécessaire si l'on ne veut pas consommer à elle seule tout le budget d'erreur.

Une lecture temporelle d'une amplitude globale centrée se ferait par $(z_{\max}-z_{\min})/2$ à partir des pics du **tracé**. Les graduations ne donnent pas ces pics. Surtout, $1\,\%$ de cette amplitude globale ne garantirait pas $1\,\%$ sur la plus petite composante. Les $10\ \mu\mathrm{m}$ mentionnés ailleurs dans la figure 3 relèvent, eux, d'une exigence de positionnement à **consigne constante**.

### Q11
> [!INDICATION]
> Pour fixer le signe du pas, nommer le solide dont on écrit la translation et celui dont l'angle est donné. Ce ne sont pas les mêmes.

> [!INDICATION]
> Une fois la translation obtenue, joindre $B$ à $D$ en passant par $C$. Vérifier la position à l'instant initial.

#### Solution

La vis 8 pivote par rapport à 3, mais ne translate pas par rapport à 3. L'écrou de 4 translate et ne tourne pas par rapport à 3. Dans le mouvement **de 4 par rapport à 8**, l'angle relatif varie donc de $-\theta_{83}$. Pour un pas à droite, à un tour relatif positif correspondent $p$ de translation relative positive. En notant $h=p/(2\pi)$, cela donne

$$\lambda(t)-\lambda_0=-h\theta_{83}(t).$$

La constante est fixée sans ambiguïté par $\theta_{83}(0)=0$. On ajoute alors la translation du porte-outil suivant $\vec z_4=\vec z_3$ à $\overrightarrow{BC}$ :

$$\boxed{\overrightarrow{BD}=l_3\vec y_3+\bigl(\lambda_0+l_4-h\theta_{83}(t)\bigr)\vec z_3}$$

> [!METHODE]
> Dans une liaison hélicoïdale, associer la vitesse de rotation et la vitesse de translation **du même mouvement relatif** avant d'introduire le pas. C'est ce choix, non le seul mot « droite », qui fixe le signe dans l'équation finale.

### Q12
> [!INDICATION]
> Exprimer d'abord $\vec y_3$ dans la base fixe primée par une rotation plane. Linéariser seulement après projection.

#### Solution

Si $\theta_{32}$ augmente à partir de zéro, $\vec x_3$ tourne vers $\vec y'_2$ et $\vec y_3$ tourne vers $-\vec x'_2$. Ainsi,

$$\vec y_3=-\sin\theta_{32}\,\vec x'_2+\cos\theta_{32}\,\vec y'_2.$$

La coordonnée axiale est inchangée par cette rotation. La colonne des coordonnées de $\overrightarrow{BD}$ vaut exactement

$$\begin{pmatrix}-l_3\sin\theta_{32}\\l_3\cos\theta_{32}\\\lambda_0+l_4-h\theta_{83}\end{pmatrix}.$$

À l'ordre un en $\theta_{32}$, elle devient

$$\begin{pmatrix}-l_3\theta_{32}\\l_3\\\lambda_0+l_4-h\theta_{83}\end{pmatrix}.$$

Le déplacement latéral utile apparaît à l'ordre un sur $x'_2$. Sur $y'_2$, la première variation serait d'ordre deux : il ne faut pas attribuer aux deux directions la même variation $l_3\theta_{32}$.

### Q13
> [!INDICATION]
> Faire varier un angle d'un pas de capteur dans la position linéarisée. Recommencer pour l'autre angle, puis appliquer la règle de composition imposée.

#### Solution

L'incertitude angulaire sur $\theta_{32}$ se convertit en une incertitude de longueur $l_3s_{\rm capteur}$ dans la direction $x'_2$. Celle sur $\theta_{83}$ se convertit en $h s_{\rm capteur}$ selon $z'_2$. Dans la direction $y'_2$, la sensibilité est nulle au point de linéarisation. Le coefficient de sécurité intervient **après** la composition des longueurs :

$$s_D=3\sqrt{(l_3s_{\rm capteur})^2+(hs_{\rm capteur})^2}.$$

En imposant $s_D\leq s_{\max}$, le plafond obtenu est

$$\boxed{s_{\rm capteur,max}=\frac{s_{\max}}{3\sqrt{l_3^2+(p/2\pi)^2}}}$$

Pour le calcul, $p=6{,}3\times10^{-4}\ \mathrm{m}$ par tour, d'où $h\simeq1{,}00\times10^{-4}\ \mathrm{m\,rad^{-1}}$. Le dénominateur numérique vaut pratiquement $3\times0{,}92\ \mathrm{m\,rad^{-1}}$. Avec $13\ \mu\mathrm{m}$ en numérateur, on trouve **$4{,}7\ \mu\mathrm{rad}$**. C'est le grand bras de levier $l_3$, et non le pas fin de la vis, qui dimensionne les capteurs identiques.

**II.B — Détermination et vérification du modèle dynamique du robot esclave**

**II.B.1 — Vérification du fonctionnement du réducteur 9**

### Q14
> [!INDICATION]
> Écrire une relation entre puissances avant de chercher un rapport de couples. Repérer si $r_9$ est un rapport sortie/entrée ou son inverse.

#### Solution

Le bras secondaire tourne à la vitesse $r_9\dot\theta_{72}$. Pour le transfert moteur vers bras décrit par le constructeur, le rendement multiplie la puissance d'entrée :

$$C_{73}\dot\theta_{32}=\eta_9 C_{m2}\dot\theta_{72}.$$

En substituant le rapport de vitesses, puis en reportant la direction du couple :

$$\boxed{\vec C_{73}=\frac{\eta_9}{r_9}C_{m2}\vec z'_2}$$

La multiplication du couple vaut $0{,}78/0{,}25=3{,}12$. Un réducteur sans pertes de même rapport multiplierait le couple par 4 ; la valeur obtenue est inférieure, ce qui vérifie le sens d'intervention du rendement.

### Q15
> [!INDICATION]
> Prévoir la forme de la caractéristique couple-couple. Demander ensuite combien de paramètres indépendants une mesure de pente permet d'identifier.

#### Solution

On attend $C_{73}=3{,}12 C_{m2}$. Pour vérifier la loi sur la figure 9, il faut contrôler la linéarité, l'absence d'ordonnée à l'origine significative et mesurer la pente, de préférence entre deux points éloignés. Un point de comparaison **calculé** est $(10\,;\,31{,}2)$ en N·m.

Si la pente mesurée est voisine de $3{,}12$, les valeurs du constructeur sont **compatibles avec l'essai**. L'extraction ne contient pas le trait permettant de faire la mesure. Même sur la figure complète, la mesure des couples ne détermine que $\eta_9/r_9$. Un relevé de $\dot\theta_{32}/\dot\theta_{72}$ permettrait d'identifier $r_9$, puis de déduire le rendement de la pente.

**II.B.2 — Élaboration du modèle dynamique d'un axe du robot esclave**

### Q16
> [!INDICATION]
> Compter les composantes de l'action de liaison en trois dimensions. Distinguer cette action passive du couple fourni par un moteur.

#### Solution

Un torseur d'action mécanique spatial a six composantes. Pour une liaison parfaite à un degré de liberté, la puissance des actions de liaison est nulle dans le mouvement autorisé ; cela impose une relation et laisse cinq composantes indépendantes. Ainsi, pour l'hélicoïdale, l'effort axial et le moment axial sont liés, même si aucun des deux n'est imposé nul séparément.

| Branche de la figure A | Réponse à porter | NI-AM |
|---|---|---:|
| 1–2 | Pivot $(A,\vec z_1)$ | 5 |
| 1–6 | Pivot $(M,\vec z_1)$ | 5 |
| 6–2 | Contact de transmission entre roues | 1, donné |
| 2–3 | Pivot $(B,\vec z'_2)$ | 5 |
| 2–7 | Pivot $(N,\vec z'_2)$ | 5 |
| 7–3 | Transmission par 9 | 1, donné |
| 3–4 | Glissière suivant $\vec z_3$ | 5 |
| 3–8 | Pivot $(P,\vec z_3)$ | 5 |
| 8–4 | Hélicoïdale $(P,\vec z_3)$ | 5 |
| 4–5 | Pivot $(C,\vec z_4)$ | 5 |

**Actions à ajouter au graphe.** La Terre agit en $G_3$ et $G_4$ par les forces $-m_3g\vec z_0$ et $-m_4g\vec z_0$. Les moteurs appliquent les couples $C_{m1}\vec z_1$ sur 6, $C_{m2}\vec z'_2$ sur 7 et $C_{m3}\vec z_3$ sur 8. Pour des bilans par classe séparée, leurs réactions sur 1, 2 et 3 sont opposées. Le support maintient la table 1 ; sur 5, l'effort de l'organe est ici négligé. Les autres poids ne sont pas retenus.

> [!PIEGE]
> Une rotation nulle pendant l'essai n'est pas une modification de la liaison sur le graphe. On conserve notamment le pivot 1–2, même si le premier axe est maintenu en position.

### Q17
> [!INDICATION]
> Choisir un système qui inclut la vis et l'écrou mais laisse le couple transmis par le réducteur à l'extérieur.

> [!INDICATION]
> Chercher un point de réduction et une projection qui éliminent la réaction du pivot principal.

#### Solution

1. Prendre le référentiel galiléen lié à 1 et isoler l'ensemble entraîné en rotation **$\{3,4,5,8\}$**. Les actions entre la vis et son écrou, dans la glissière et dans l'entraînement de 8 n'ont plus à être déterminées.
2. Écrire le théorème du moment dynamique au point fixe $B$ en projection sur $\vec z_3$. La résultante de la liaison pivot en $B$ ne donne pas de moment en $B$, et cette liaison parfaite ne transmet pas de couple sur son axe.
3. Au membre des actions extérieures restent **le couple délivré par 9 et les moments des deux poids**. Au membre dynamique, additionner les contributions des solides massifs 3 et 4 pour la trajectoire imposée.
4. Isoler $C_{73}$ dans cette seule équation scalaire, puis revenir au moteur par $C_{m2}=(r_9/\eta_9)C_{73}$.

Il n'est donc pas nécessaire de résoudre le système complet des inconnues de toutes les liaisons pour calculer le couple recherché.

### Q18
> [!INDICATION]
> Joindre $B$ à $G_4$ et dériver dans 1. Parmi les vecteurs de la base de 3, lequel est fixe malgré la rotation ?

#### Solution

Dans $\overrightarrow{BG_4}=l_3\vec y_3+(\lambda+b_4)\vec z_3$, la première longueur est constante mais sa direction tourne. C'est l'inverse pour la composante axiale : la direction est fixe et la longueur varie. La dérivée du vecteur transversal est

$$\left.\frac{\mathrm d\vec y_3}{\mathrm dt}\right|_1
=\dot\theta_{32}\vec z_3\wedge\vec y_3=-\dot\theta_{32}\vec x_3.$$

Comme la vitesse de $B$ est nulle, on trouve

$$\boxed{\vec V_{G_4,4/1}=-l_3\dot\theta_{32}\vec x_3+\dot\lambda\vec z_3}$$

La coordonnée $b_4$ ne modifie pas le rayon de la trajectoire autour de l'axe : elle ne figure donc pas dans la vitesse tangentielle.

### Q19
> [!INDICATION]
> L'ordonnée de la figure est une vitesse. Quelle construction graphique donne la variation angulaire ? A-t-on besoin de lire exactement les sommets du trapèze ?

#### Solution

Puisque $\theta_{32}(0)=0$, l'angle à tout instant de l'essai est l'intégrale de la vitesse depuis l'instant initial. L'aire sous le trapèze est majorée par l'aire du rectangle qui contient le profil. Pour l'essai sur environ $1\ \mathrm{s}$ avec une échelle allant jusqu'à $0{,}08\ \mathrm{rad\,s^{-1}}$, cette majoration donne **$|\theta_{32}|\lesssim0{,}08\ \mathrm{rad}$**, soit environ $4{,}6^\circ$ au plus.

Or $1-\cos\theta\leq\theta^2/2$ et $|\sin\theta|\leq|\theta|$. L'erreur absolue sur le cosinus vaut donc au plus environ $0{,}0032$ ; le sinus reste petit devant 1. Pour évaluer le couple de pesanteur à l'ordre zéro, **on peut prendre $\cos\theta_{32}\simeq1$ et $\sin\theta_{32}\simeq0$**. En Q12, on cherchait au contraire le premier déplacement non nul : on devait conserver le terme linéaire du sinus.

### Q20
> [!INDICATION]
> Transporter le moment cinétique du centre de masse en $B$. Dans sa projection sur l'axe, identifier le terme qui dépend du rayon $l_3$.

#### Solution

Le solide 4 a la vitesse de rotation $\dot\theta_{32}\vec z_4$. Son moment cinétique en $G_4$, projeté sur l'axe, vaut donc $J_4\dot\theta_{32}$. Il faut ajouter le moment cinétique du déplacement de son centre de masse. Dans cette projection, seuls comptent le rayon transversal $l_3\vec y_3$ et la vitesse tangentielle $-l_3\dot\theta_{32}\vec x_3$ :

$$\left(\overrightarrow{BG_4}\wedge m_4\vec V_{G_4,4/1}\right)\cdot\vec z_4=m_4l_3^2\dot\theta_{32}.$$

$B$ est fixe dans le référentiel de calcul et $\vec z_4$ garde une direction fixe. On peut dériver directement la projection du moment cinétique total :

$$\boxed{\vec\delta_{B,4/1}\cdot\vec z_4=(J_4+m_4l_3^2)\ddot\theta_{32}}$$

La translation axiale peut avoir une accélération non nulle : il n'est pas nécessaire de l'annuler. Elle ne contribue pas à ce **moment projeté**.

### Q21
> [!INDICATION]
> Dans le moment d'un poids, éliminer immédiatement la partie du vecteur position qui est parallèle à l'axe de projection.

> [!INDICATION]
> Chercher la composante verticale de $\vec x_3$ près de $\theta_{32}=0$. Vérifier ensuite le signe du couple moteur nécessaire au maintien.

#### Solution

Pour un centre de masse décalé de $a\vec y_3$ transversalement, le moment projeté de son poids est

$$\bigl(a\vec y_3\wedge(-mg\vec z_0)\bigr)\cdot\vec z_3
=amg\,(\vec z_0\cdot\vec x_3).$$

Les distances transversales sont $a_3$ pour 3 et $l_3$ pour 4. Pour déterminer le produit scalaire, on utilise $\vec x_3\simeq\vec x'_2=\vec x_2$ et

$$\vec x_2=\cos\theta_{21}\vec x_1+\sin\theta_{21}\vec y_1.$$

La première direction est horizontale ; la seconde a pour composante verticale $\sin\alpha_1$. D'où $\vec z_0\cdot\vec x_3\simeq\sin\theta_{21}\sin\alpha_1$.

Au membre dynamique, on ajoute la contribution de Q20 à $J_3\ddot\theta_{32}$. Comme $J_3$ est fourni autour de l'axe en $B$, on ne lui ajoute pas de terme de transport. Le théorème de Q17 donne

$$J_{\rm eq}\ddot\theta_{32}=A C_{m2}+C_r.$$

| Paramètre | Calcul | Résultat |
|---|---|---:|
| $J_{\rm eq}$ | $J_3+J_4+m_4l_3^2$ | $16{,}4\ \mathrm{kg\,m^2}$ |
| $A$ | $\eta_9/r_9$ | $3{,}12$ |
| $C_r$ | $g(m_3a_3+m_4l_3)\sin\alpha_1\sin\theta_{21}$ | $+148\ \mathrm{N\,m}$ |

On a pris $g=9{,}81\ \mathrm{m\,s^{-2}}$. **Contrôle de signe :** à accélération nulle, la pesanteur tend ici à entraîner l'articulation dans le sens positif. Le moteur doit exercer un couple de maintien négatif, d'environ $-47{,}5\ \mathrm{N\,m}$.

### Q22
> [!INDICATION]
> Utiliser d'abord le palier de vitesse pour supprimer le terme inertiel. Sur une rampe, soustraire le bilan du palier pour éliminer le couple de charge.

#### Solution

Il faut lire simultanément les courbes de vitesse et de couple, en distinguant les trois phases de l'essai :

| Phase | Accélération de 3/2 | Couple moteur à relever |
|---|---:|---|
| Rampe montante | $a_+>0$, pente de la vitesse | $C_+$ |
| Vitesse constante | $0$ | $C_0$ |
| Rampe descendante | $a_-<0$ | $C_-$ |

Le palier donne $0=A C_0+C_r^{\rm exp}$. La différence « rampe montante moins palier » donne $J_{\rm eq}^{\rm exp}a_+=A(C_+-C_0)$. Les résultats de l'identification sont donc

$$\boxed{C_r^{\rm exp}=-A C_0}$$

$$\boxed{J_{\rm eq}^{\rm exp}=\frac{A(C_+-C_0)}{a_+}}$$

On peut aussi comparer directement les deux rampes : $J_{\rm eq}^{\rm exp}=A(C_+-C_-)/(a_+-a_-)$. Ces formules utilisent les accélérations **articulaires**, car l'inertie demandée en Q22 est sur l'axe de 3.

Le cadre de la figure 10 conserve une information : si le palier est dans la plage affichée $[-55{,}5;-50{,}5]\ \mathrm{N\,m}$, le couple de charge sur l'articulation est positif et compris entre environ **158 et 173 N·m**. Ni les valeurs des paliers ni les extrémités des rampes ne sont restituées. Assimiler le milieu de l'axe à $C_0$, ou une graduation temporelle à la durée d'une rampe, ne serait pas une mesure.

### Q23
> [!INDICATION]
> Indiquer quelle accélération multiplie l'inertie annoncée : celle de l'arbre 7 ou celle du bras 3. Préciser aussi où intervient le rendement.

#### Solution

En Q21, l'accélération est celle du **bras**, mais $C_{m2}$ est un couple **moteur**. Diviser par $A$ donne une pente couple moteur/accélération du bras, $J_{\rm eq}/A\simeq5{,}25\ \mathrm{kg\,m^2}$. Pour écrire l'équation entièrement côté moteur, il faut encore remplacer $\ddot\theta_{32}$ par $r_9\ddot\theta_{72}$. Avec la convention que le coefficient de $C_{m2}$ vaut 1, les paramètres deviennent :

| Paramètre dans l'équation sur 7 | Prévision | Identification à partir de l'essai |
|---|---:|---|
| Inertie effective | $(r_9^2/\eta_9)J_{\rm eq}\simeq1{,}31\ \mathrm{kg\,m^2}$ | $(r_9^2/\eta_9)J_{\rm eq}^{\rm exp}$ |
| Couple de charge signé | $(r_9/\eta_9)C_r\simeq+47{,}5\ \mathrm{N\,m}$ | $-C_0$ |

Une autre convention usuelle consiste à ramener **l'énergie cinétique** sans y incorporer les pertes. En égalant $J_{\rm eq}\dot\theta_{32}^2/2$ à $J_7\dot\theta_{72}^2/2$, on obtient $J_7=r_9^2J_{\rm eq}\simeq1{,}02\ \mathrm{kg\,m^2}$. On laisse alors le rendement dans le bilan de transmission. Ces deux nombres ne doivent pas être comparés comme une théorie et une mesure.

Le cadre du relevé donne pour $-C_0$ environ $50{,}5$ à $55{,}5\ \mathrm{N\,m}$. L'ordre de grandeur du couple de maintien est donc retrouvé, sans égalité exacte : l'écart par rapport à $47{,}5\ \mathrm{N\,m}$ se situe entre environ 6 et 17 %. Pour l'inertie, il manque les lectures de Q22. Les masses tournantes négligées influencent surtout les phases accélérées ; les frottements, le rendement réel et la géométrie effective influencent aussi le couple. **Le modèle explique la structure du comportement sans que l'extrait permette d'en certifier toute la précision.**

## Partie III — Définition et analyse de la chaine d'asservissement du robot esclave

Le procédé est désormais un double intégrateur : le couple crée une accélération, non directement une position. La question est de savoir si un même réglage assure le suivi de consigne et le rejet d'une action appliquée **après** le correcteur.

**III.A — Calcul d'un correcteur et analyse partielle des performances de la chaine d'asservissement**

### Q24
> [!INDICATION]
> Écrire le couple de commande à partir des deux soustracteurs de la figure 11. La dérivation porte-t-elle sur la consigne, sur l'écart ou sur la sortie ?

#### Solution

Notons $J=J_{\rm eq}$ pour alléger les écritures. Avec des conditions initiales nulles et sans perturbation, $Jp^2Q_j=C_j$, donc **$T(p)=1/(Jp^2)$**. Le correcteur réalise

$$C_j=K_1(Q_j^*-Q_j)-K_2pQ_j.$$

En rassemblant à gauche les termes en $Q_j$, on trouve $(Jp^2+K_2p+K_1)Q_j=K_1Q_j^*$. La forme canonique du transfert direct est donc

$$
\begin{aligned}
F_j(p)&=\frac{K_1/J}{p^2+(K_2/J)p+K_1/J}\\
&=\frac{\omega_0^2}{p^2+2\xi\omega_0p+\omega_0^2}.
\end{aligned}
$$

L'identification du terme constant fixe le gain de position, celle du terme en $p$ le gain de retour de vitesse :

$$\boxed{K_1=J\omega_0^2}$$

$$\boxed{K_2=2\xi J\omega_0}$$

Le gain statique de $F_j$ est 1. Pour $\xi=1$, les pôles sont confondus en $-\omega_0$ ; cette propriété sera utilisée pour le temps de réponse.

> [!PIEGE]
> Placer un correcteur dérivé sur l'écart au lieu d'un retour dérivé sur la sortie changerait le **numérateur** du transfert de consigne. La distinction sera essentielle pour l'anticipation en Q31.

### Q25
> [!INDICATION]
> Annuler la consigne, mais ne pas ouvrir la boucle. À l'équilibre sous un couple extérieur constant, quel signal produit le couple de correction qui doit le compenser ?

#### Solution

L'équation complète de la boucle est

$$(Jp^2+K_2p+K_1)Q_j=K_1Q_j^*+C_{\rm ext}.$$

Le dénominateur est commun aux deux entrées, mais la perturbation **ne traverse pas** le bloc $K_1$. Son transfert vers la sortie est

$$\boxed{D(p)=\frac{1}{J(p^2+2\xi\omega_0p+\omega_0^2)}}$$

En régime permanent pour une consigne et une perturbation constantes, la vitesse est nulle. Le couple proportionnel doit équilibrer le couple appliqué : $K_1\varepsilon_\infty+C_{\rm ext0}=0$. On retrouve le même résultat en appliquant le théorème de la valeur finale au transfert stable :

$$\boxed{\varepsilon_\infty=-\frac{C_{\rm ext0}}{K_1}=-\frac{C_{\rm ext0}}{J\omega_0^2}}$$

Le signe négatif signifie qu'un couple extérieur positif décale la position au-dessus de la consigne. Le suivi d'un échelon **sans** perturbation serait exact à terme ; le rejet statique exigé en 5.1.2 n'est pas obtenu.

**III.B — Amélioration des performances par compensation du couple de perturbation**

### Q26
> [!INDICATION]
> Construire côte à côte le procédé et son modèle. Ils connaissent tous les deux la commande moteur, mais un seul subit la perturbation réelle.

#### Solution

Pour compléter la figure B :

1. **En haut**, sommer positivement $C_j$ et $C_{\rm ext}$, puis placer $T(p)$. La sortie est la position mesurée $Q_j$.
2. **Sur la branche modèle**, envoyer la même commande $C_j$ et lui ajouter $\widehat C_{\rm ext}$. Après un deuxième bloc $T(p)$, inscrire $\widehat Q_j$.
3. **Au comparateur de positions**, mettre $Q_j$ sur l'entrée positive et $\widehat Q_j$ sur l'entrée négative. Envoyer la différence dans $K(p)$.
4. Nommer la sortie de $K(p)$ **$\widehat C_{\rm ext}$** ; la ramener au sommateur de la branche modèle.

Si les deux positions s'écartent, le modèle ne reçoit pas le bon couple. C'est cette différence de position, disponible, qui alimente l'estimation ; le couple extérieur réel, lui, n'est pas mesuré.

### Q27
> [!INDICATION]
> Soustraire les sorties des deux blocs $T$. Un signal commun aux deux chemins doit disparaître.

#### Solution

Dans le modèle nominal, le procédé et sa réplique ont la même fonction de transfert. Par linéarité,

$$
\begin{aligned}
Q_j-\widehat Q_j
&=T(C_j+C_{\rm ext})-T(C_j+\widehat C_{\rm ext})\\
&=T(C_{\rm ext}-\widehat C_{\rm ext}).
\end{aligned}
$$

En appliquant $K$ à cette différence, on obtient $\widehat C_{\rm ext}=KT(C_{\rm ext}-\widehat C_{\rm ext})$. C'est exactement l'équation d'une chaîne directe $KT$ avec **retour unitaire négatif**. En transfert scalaire, l'ordre des deux facteurs en série ne change pas le résultat :

$$\boxed{\frac{\widehat C_{\rm ext}}{C_{\rm ext}}=\frac{KT}{1+KT}}$$

La « consigne » $C_{\rm ext}$ de la figure 13 est fictive : la réduction sert à **calculer** l'estimateur, pas à supposer qu'on sait mesurer le signal à estimer.

### Q28
> [!INDICATION]
> Avec un double intégrateur, quels termes du correcteur peuvent faire apparaître respectivement un terme constant et un terme en $p$ dans le polynôme caractéristique ?

> [!INDICATION]
> Pour la précision statique, étudier le transfert vers la différence des couples, ou vérifier le gain statique du transfert d'estimation.

#### Solution

Choisissons $K(p)=K'_1+K'_2p$. En multipliant numérateur et dénominateur du transfert de Q27 par $Jp^2$, on obtient

$$\frac{\widehat C_{\rm ext}}{C_{\rm ext}}=\frac{K'_1+K'_2p}{Jp^2+K'_2p+K'_1}.$$

Le polynôme normalisé doit être $p^2+2\xi\omega'_0p+(\omega'_0)^2$ avec $\xi=1$. Pour $\omega'_0=5\omega_0$, l'identification donne :

$$\boxed{K'_1=J(\omega'_0)^2=25J\omega_0^2}$$

$$\boxed{K'_2=2\xi J\omega'_0=10\xi J\omega_0}$$

L'estimation a deux pôles en $-5\omega_0$ et son gain statique est 1. Plus explicitement, le transfert d'erreur est

$$\frac{C_{\rm ext}-\widehat C_{\rm ext}}{C_{\rm ext}}=\frac{p^2}{(p+5\omega_0)^2}.$$

Pour une entrée $C_{\rm ext0}/p$, le théorème de la valeur finale s'applique : les pôles de la dynamique sont stables et la limite de l'erreur vaut **zéro**.

> [!METHODE]
> Le placement des pôles fixe la dynamique, pas le numérateur. Ici l'estimateur a bien le polynôme demandé, sans être le même passe-bas que le transfert de position de Q24.

### Q29
> [!INDICATION]
> Traiter le couple non compensé comme l'entrée perturbatrice de la boucle de Q25. Relier ensuite ce couple résiduel au couple réel par le résultat de Q27.

#### Solution

La commande effectivement envoyée au procédé, à consigne nulle, vaut $-(K_1+K_2p)Q_j-\widehat C_{\rm ext}$. En rajoutant le couple physique $C_{\rm ext}$, le bilan devient

$$[1+(K_1+K_2p)T]Q_j=T(C_{\rm ext}-\widehat C_{\rm ext}).$$

Or la Q27 donne $C_{\rm ext}-\widehat C_{\rm ext}=C_{\rm ext}/(1+KT)$. Ainsi,

$$\boxed{\frac{Q_j}{C_{\rm ext}}=\frac{T}{[1+(K_1+K_2p)T](1+KT)}}$$

En remplaçant $T$ et $K$ par leurs expressions, on fait apparaître les deux dynamiques :

$$\frac{Q_j}{C_{\rm ext}}
=\frac{Jp^2}{(Jp^2+K_2p+K_1)(Jp^2+K'_2p+K'_1)}.$$

Pour $\xi=1$, le polynôme caractéristique unitaire est donc **$(p+\omega_0)^2(p+5\omega_0)^2$**. Il comporte les pôles de la boucle de position et ceux de l'observateur ; tous sont strictement négatifs pour $\omega_0>0$. Le numérateur s'annule en zéro. La sortie revient à zéro après un échelon de perturbation à consigne nulle : **pas d'écart permanent**. Ces résultats sont ceux du modèle nominal ; ils ne constituent pas une démonstration de stabilité en présence d'un retard arbitraire de mesure.

## Partie IV — Analyse des performances vis-à-vis des mouvements respiratoires

Suivre un signal connu et rejeter un signal inconnu sont deux tâches différentes. L'observateur répond à la seconde ; il reste à calculer le couple que l'on peut fournir **avant que l'écart respiratoire ne se forme**.

### Q30
> [!INDICATION]
> Pour une sinusoïde, remplacer $p$ par $\mathrm{i}\omega$ et prendre le module. Commencer par l'erreur relative, qui ne demande pas de connaître l'amplitude angulaire exacte.

#### Solution

Dans la bande étudiée, le transfert de la consigne à l'écart est voisin d'un dérivateur de coefficient $0{,}066\ \mathrm{s}$. Pour la composante $k$ :

$$\varepsilon_k\simeq0{,}066\,(2\pi f_k) B_k.$$

On distingue ainsi le résultat relatif, entièrement déterminé, et le résultat en radians, proportionnel à l'amplitude de la consigne :

| Composante | Pulsation en $\mathrm{rad\,s^{-1}}$ | Erreur relative | Écart pour $0{,}04\leq B_k\leq0{,}09\ \mathrm{rad}$ |
|---|---:|---:|---:|
| 1 | 1,508 | 9,95 % | 3,98 à 8,96 mrad |
| 2 | 3,016 | 19,9 % | 7,96 à 17,9 mrad |

Si les deux harmoniques cartésiennes sont converties suivant le même gain local, le rapport des amplitudes angulaires reste voisin de $2{,}94/1{,}30$. Cela associe la grande amplitude, environ $0{,}09\ \mathrm{rad}$, à la fondamentale et la petite, environ $0{,}04\ \mathrm{rad}$, à l'harmonique 2. Les écarts valent alors **environ 9 et 8 mrad**. Le texte donne une plage d'amplitude ; la conclusion sur l'exigence 5.2.2, elle, ne dépend d'aucune affectation : **les deux pourcentages sont trop élevés**.

### Q31
> [!INDICATION]
> Imposer provisoirement la trajectoire parfaite. Calculer d'un côté le couple nécessaire à la mécanique, de l'autre ce que produit encore le correcteur quand l'écart de position est nul.

#### Solution

Si $q_j=q_j^*$, le couple requis par le double intégrateur est

$$c_j(t)=J\ddot q_j^*(t).$$

L'écart nul annule $K_1(q_j^*-q_j)$, mais la vitesse de l'axe n'est pas nulle. Le retour de vitesse fournit encore

$$c_u(t)=-K_2\dot q_j^*(t).$$

L'anticipation doit fournir le **complément** entre le couple requis et ce couple déjà présent :

$$\boxed{c_a(t)=J\ddot q_j^*(t)+K_2\dot q_j^*(t)}$$

Le terme en accélération entraîne l'inertie ; le terme en vitesse compense l'action de freinage que la boucle appliquerait à un axe qui suit déjà la bonne trajectoire. Omettre ce second terme laisserait une erreur même avec une inertie parfaitement connue.

### Q32
> [!INDICATION]
> Traduire les dérivées de la consigne en puissances de $p$. Pour fermer ensuite la boucle, distinguer les termes qui multiplient $Q_j^*$ de ceux qui multiplient $Q_j$.

#### Solution

À conditions initiales nulles, l'anticipation est décrite par

$$\boxed{K_a(p)=Jp^2+K_2p}$$

La loi complète s'écrit $C_j=(K_1+K_a)Q_j^*-(K_1+K_2p)Q_j$. Le procédé $Q_j=TC_j$ conduit ainsi à

$$
\begin{aligned}
F(p)&=\frac{(K_1+K_a)T}{1+(K_1+K_2p)T}\\
&=\frac{K_1+K_a}{Jp^2+K_2p+K_1}.
\end{aligned}
$$

Avec le $K_a$ calculé, le numérateur est identique au dénominateur : **$F(p)=1$**. Le gain vaut un et la phase zéro, notamment aux deux fréquences respiratoires. Pour une trajectoire régulière avec des conditions initiales concordantes, l'erreur est identiquement nulle. Si l'on part avec un écart initial, il reste un transitoire obéissant à $J\ddot\varepsilon+K_2\dot\varepsilon+K_1\varepsilon=0$.

> [!PIEGE]
> La simplification dans le transfert de **consigne** ne fait pas disparaître la dynamique physique du robot. De plus, deux dérivations idéales d'un signal arbitraire ne sont pas réalisables telles quelles : un échelon demanderait des actions impulsionnelles.

### Q33
> [!INDICATION]
> Dans la figure 17, repérer quelle branche est envoyée au calcul d'anticipation. Ses dérivées peuvent-elles être fabriquées directement à partir de ses paramètres ?

#### Solution

La branche anticipée est $\delta q_j^*$, somme de deux sinusoïdes dont on connaît amplitudes, fréquences et phases estimées. Pour chaque composante, la dérivée est proportionnelle au cosinus et la dérivée seconde à l'opposé du sinus. En utilisant Q31 :

$$\boxed{c_a(t)=\sum_{k=1}^{2} B_k\left[K_2\omega_k\cos(\omega_kt+\theta_k)-J\omega_k^2\sin(\omega_kt+\theta_k)\right]}$$

À chaque instant d'échantillonnage, il suffit donc d'évaluer ces fonctions. On évite de former la dérivée seconde par différences de positions successives, opération très sensible au bruit. Le **changement de point de fonctionnement** reste commandé par la boucle normale : il n'est pas envoyé dans ce calcul de dérivées. C'est pourquoi la figure 18 doit encore présenter une dynamique indicielle, bien que la Q32 ait donné un transfert idéal unité pour la consigne anticipée.

**Question de synthèse**

### Q34
> [!INDICATION]
> Préparer deux tests distincts : entrée définitive dans une bande après le saut de consigne, puis comparaison d'une amplitude d'erreur à celle du mouvement périodique.

> [!INDICATION]
> Pour conclure sur la chirurgie téléopérée, préciser quel mouvement devient petit, dans quel référentiel, et sous quelle hypothèse de synchronisation.

#### Solution

**1. Positionnement au point de fonctionnement.** La variation demandée est $0{,}3\ \mathrm{rad}$ : la bande à 5 % a une demi-largeur de $0{,}015\ \mathrm{rad}$, quelle que soit la position initiale. Sur la figure 18 complète, on chercherait le premier instant à partir duquel la sortie reste dans cette bande, puis on retrancherait l'instant du saut. On vérifierait aussi que le palier final coïncide avec la consigne.

Le comportement attendu peut être chiffré indépendamment du tracé. Pour $\xi=1$, le transfert du point de fonctionnement est le second ordre de Q24, et l'écart normalisé après le saut vaut

$$\frac{\varepsilon(t)}{\Delta q}=(1+\omega_0t)e^{-\omega_0t},$$

où $t$ est compté depuis le saut. La réponse est monotone. L'équation $(1+x)e^{-x}=0{,}05$ donne $x\simeq4{,}74$. Pour le réglage $\omega_0\simeq30\ \mathrm{rad\,s^{-1}}$ correspondant au coefficient de Q30, on obtient **$t_{r,5\,\%}\simeq0{,}158\ \mathrm{s}<0{,}2\ \mathrm{s}$** et un écart final nul. C'est une prévision du modèle, pas une lecture du temps expérimental dans le texte extrait.

**2. Suivi de la respiration.** Sur la figure 19, le graphe de l'écart est plus discriminant que la superposition des positions. Pour $B=0{,}04\ \mathrm{rad}$, le budget de 1 % représente déjà $400\ \mu\mathrm{rad}$. L'échelle affichée pour l'erreur va de $-100$ à $+100\ \mu\mathrm{rad}$. Si la trace est entièrement contenue dans le cadre, même sa borne haute en valeur absolue donne

$$\frac{\max|\varepsilon|}{B}\leq\frac{100\times10^{-6}}{0{,}04}=0{,}0025.$$

Cela représente **au plus 0,25 %**, contre près de 10 à 20 % calculés sans anticipation. L'échelle ne permet pas, à elle seule, d'annoncer une crête expérimentale précise.

**3. Portée.** Le dispositif ne supprime pas la respiration du patient : il fait suivre à l'outil la partie estimée de ce mouvement, de sorte que le déplacement **relatif à l'organe** corresponde au geste du chirurgien. La commande conserve un retour de position de bande passante limitée, traite les couples quasi constants par l'observateur et fournit par anticipation le couple nécessaire aux harmoniques respiratoires. Cette répartition répond au conflit mis en évidence en Q9. Elle est pertinente pour le mouvement étudié, sous réserve d'une bonne estimation de la phase respiratoire, d'un modèle d'axe suffisamment fidèle et de couples disponibles suffisants. Ni la sûreté clinique globale, ni la qualité du retour d'effort, ni le comportement sous une respiration imprévue ne sont établis par ces deux essais.

## Bilan

- **Suivi périodique :** étudier le transfert de la consigne vers l'écart, pas seulement l'atténuation de la sortie. Un retard minime en temps peut coûter plusieurs pour cent en précision relative.
- **Métrologie et mécanique :** passer d'un angle à une longueur avec la sensibilité locale ; ramener ensuite couples et inerties sur un arbre explicitement nommé. La résolution d'un capteur, la précision d'une boucle et la validité d'un modèle sont trois vérifications distinctes.
- **Commande :** le retour stabilise et corrige, l'observateur estime ce qui manque au bilan de couple, l'anticipation fournit ce que la trajectoire connue permet de calculer. Aucune de ces trois fonctions ne se substitue aux deux autres.
- **Lecture d'essai :** une graduation donne une échelle, pas une mesure. Pour identifier une inertie, il faut une différence de couples **et** une pente de vitesse ; pour valider une rapidité, il faut un franchissement définitif de la bande de tolérance.
