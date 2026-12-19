# Mines-Ponts MP — Sciences industrielles 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c3b2129ec5364fe8afcde49a7186733a6af8a44f#diff-af5e66d7bf7f2c17969794f98444e2c1d78295f0fd9480d74f83965e90bccca8) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2020 : durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 16 pages et fascicule de 3 pages d'annexes, travail reporté sur un document-réponse de 12 pages. Le sujet porte sur le **manipulateur cartésien FESTO EXCM-30** (deux axes, deux moteurs pas à pas et une unique courroie crantée) équipé d'un **troisième axe Z** portant une unité de vissage, intégré à un poste de vissage automatisé.

Le sujet comporte **trois parties et 30 questions** :

- **Partie II — Établissement de la logique de commande (Q1 à Q8)** : diagramme d'états et chronogramme (exigences de sécurité Id.1221/Id.1222), modèle géométrique direct puis inverse de la transmission à courroie unique, algorithme de retour en position initiale ;
- **Partie III — Commande des axes du manipulateur (Q9 à Q25)** : modélisation discrète de la courroie par ressorts (raideur équivalente), fonction de transfert mécanique et approximation du premier ordre, puis asservissements : chaîne d'acquisition du codeur (Kpos), précision de la commande, boucle tachymétrique (erreur statique, correcteur PI), boucle de position (FTBO/FTBF, correcteur proportionnel, Bode, marges) ;
- **Partie IV — Compatibilité de l'axe Z embarqué (Q26 à Q30)** : matrice d'inertie de la broche, moment dynamique, torseur d'encastrement porte-outil/chariot (théorème du moment dynamique), facteur de charge des guidages en translation.

**Limite de la source** : l'énoncé disponible (16 pages) ne contient ni les annexes 1 à 3 ni le document-réponses (figures R1 à R4). Les figures de l'énoncé (5, 6, 8, 11, 12, 14, 16 et 19) ont été exploitées. Pour les questions qui s'appuient sur l'annexe 1 ou sur les figures R1 à R4 (Q1, Q2, Q7, Q8, Q20, Q21, Q23 et Q24), la méthode et les résultats littéraux sont donnés ; les valeurs à lire sur ces figures ne le sont pas, et la limite est signalée dans chaque question.

## Partie II — Établissement de la logique de commande

### Q1
#### Solution
Le chronogramme se complète en appliquant, à chaque front des variables d'entrée, les transitions du diagramme d'états (figure 5) :

| État courant | Événement [condition de garde] | État suivant |
|---|---|---|
| Attente | ↑manu | Mode manuel |
| Mode manuel | ↑auto | Attente |
| Attente | ↑ret_pi [`pos_init` fausse] | Retour en PI |
| Retour en PI | ↑pos_init | Attente |
| Attente | ↑dep [`auto` et `pos_init`] | Mode automatique |
| Mode automatique | ↑pos_init [`auto` et `stop`] | Attente |
| Attente | ↑arrêt machine | état final |

Un front qui n'étiquette aucune transition issue de l'état courant, ou dont la condition de garde est fausse, ne change pas l'état. Trois conséquences pour le tracé :

- un appui sur `dep` alors que `pos_init` est fausse laisse le manipulateur en **Attente** ;
- un appui sur `ret_pi` n'est pris en compte que depuis l'état **Attente** ; le manipulateur reste alors en **Retour en PI** pendant les **3 s** d'exécution de `Prog_RET_PI`, puis revient en **Attente** au front montant de `pos_init` ;
- le **Mode automatique** ne se quitte qu'au front montant de `pos_init` (fin d'un cycle), si un arrêt a été demandé (`stop` mémorisée).

Exemple de séquence : Attente → (↑manu) → Mode manuel → (↑auto) → Attente → (↑dep, sans effet car `pos_init` est fausse) → Attente → (↑ret_pi) → Retour en PI pendant 3 s → (↑pos_init) → Attente → (↑dep) → Mode automatique → (↑pos_init avec `stop`) → Attente.

**Conclusion** : l'exigence 1.2.2.1 (Id.1221 du tableau 2) est respectée. La seule transition vers le Mode automatique part de l'état Attente et porte la garde [`auto` et `pos_init`] : l'appui sur `dep` est inopérant tant que le manipulateur n'est pas en position initiale, et il faut d'abord un retour en position initiale (`ret_pi`). L'exigence Id.1222 l'est aussi : `ret_pi` n'agit que depuis l'état Attente, où le manipulateur est immobile.

*Limite* : la figure R1 (chronogrammes des variables d'entrée) ne figure pas dans la source disponible ; les instants des changements d'état se placent sur R1 avec les règles ci-dessus.

### Q2
#### Solution
La courroie est inextensible et ne glisse pas sur les poulies : une rotation $\Delta\theta$ d'une poulie motrice fait passer une longueur $R_P\,\Delta\theta$ de courroie d'un côté à l'autre de cette poulie.

Poulie P2 arrêtée, la rotation $\Delta\theta_1 > 0$ de P1 amène une longueur $R_P\,\Delta\theta_1$ de courroie sur la portion comprise entre A et D. Cette portion est formée des brins $\ell_{y1}$ et $\ell_{x1}$ (et d'un enroulement de longueur constante), donc :

$$\boxed{\Delta\ell_{x1} + \Delta\ell_{y1} = R_P\,\Delta\theta_1}$$

En inversant les rôles (P1 arrêtée), la rotation $\Delta\theta_2 > 0$ de P2 retire une longueur $R_P\,\Delta\theta_2$ à la portion comprise entre P2 et l'extrémité L, formée des brins $\ell_{x2}$ et $\ell_{y2}$ :

$$\boxed{\Delta\ell_{x2} + \Delta\ell_{y2} = -R_P\,\Delta\theta_2}$$

*Limite* : le sens de chaque variation (allongement pour P1, raccourcissement pour P2) se lit sur l'annexe 1, absente de la source disponible. Les signes retenus sont ceux qu'impose l'algorigramme de la figure 6, en prenant les coordonnées $x$ et $y$ du chariot croissantes avec $\ell_{x2}$ et $\ell_{y2}$ ; ils sont vérifiés en Q7. Les deux relations sont dans tous les cas de signes opposés.

### Q3
#### Solution
Les longueurs $L_x$ et $L_y$ sont constantes. Les quatre contraintes géométriques de l'énoncé donnent donc, en variations :

$$\Delta\ell_{x1} + \Delta\ell_{x3} = 0$$

$$\Delta\ell_{y1} + \Delta\ell_{y2} = 0$$

$$\Delta\ell_{x1} = \Delta\ell_{x2}$$

$$\Delta\ell_{x3} = \Delta\ell_{x4}$$

### Q4
#### Solution
On reporte $\Delta\ell_{x1} = \Delta\ell_{x2}$ et $\Delta\ell_{y1} = -\Delta\ell_{y2}$ (Q3) dans les relations de Q2 :

$$\Delta\ell_{x2} - \Delta\ell_{y2} = R_P\,\Delta\theta_1$$

$$\Delta\ell_{x2} + \Delta\ell_{y2} = -R_P\,\Delta\theta_2$$

Par demi-somme et demi-différence :

$$\boxed{\Delta\ell_{x2} = \frac{R_P}{2}\,(\Delta\theta_1 - \Delta\theta_2)}$$

$$\boxed{\Delta\ell_{y2} = -\frac{R_P}{2}\,(\Delta\theta_1 + \Delta\theta_2)}$$

### Q5
#### Solution
Les deux équations intermédiaires de Q4 donnent directement les consignes articulaires :

$$\boxed{\Delta\theta_1 = \frac{\Delta\ell_{x2} - \Delta\ell_{y2}}{R_P}}$$

$$\boxed{\Delta\theta_2 = -\frac{\Delta\ell_{x2} + \Delta\ell_{y2}}{R_P}}$$

### Q6
#### Solution
Pour $\Delta\ell_{x2} > 0$ et $\Delta\ell_{y2} = 0$, les relations de Q5 donnent :

$$\Delta\theta_1 = \frac{\Delta\ell_{x2}}{R_P} > 0$$

$$\Delta\theta_2 = -\frac{\Delta\ell_{x2}}{R_P} < 0$$

**Les deux moteurs doivent tourner, du même angle et en sens opposés : M1 dans le sens positif, M2 dans le sens négatif.** Un seul moteur en rotation donnerait $\Delta\ell_{y2} \neq 0$, donc un déplacement en diagonale.

### Q7
#### Solution
D'après Q4, les trois commandes utilisées par l'algorigramme (figure 6), à vitesses de même valeur absolue, produisent les déplacements suivants :

| Commande | $\Delta\theta_1$ | $\Delta\theta_2$ | $\Delta\ell_{x2}$ | $\Delta\ell_{y2}$ | Déplacement du chariot |
|---|---|---|---|---|---|
| M2+ seul | nul | positif | négatif | négatif, égal à $\Delta\ell_{x2}$ | diagonale à 45° vers $x_{mini}$ et $y_{mini}$ |
| M1+ et M2+ | positif | positif | nul | négatif | selon $-\vec y$, traverse immobile |
| M1− et M2+ | négatif | positif | négatif | nul | selon $-\vec x$, chariot immobile sur la traverse |

Ces déplacements sont ceux qu'attend l'algorigramme : M1+ et M2+ sont commandés quand fc_x0 est atteinte, jusqu'à fc_y0 ; M1− et M2+ quand fc_y0 est atteinte, jusqu'à fc_x0. Les signes de Q2 sont ainsi vérifiés.

Depuis la position de la figure R2 (aucune fin de course atteinte), le programme commande d'abord M2+ seul. La trajectoire à tracer est donc une **ligne brisée** : un **segment incliné à 45°** dirigé vers le coin $(x_{mini}\,;\,y_{mini})$, jusqu'à la première fin de course rencontrée, puis un **segment le long de ce bord** jusqu'à la position initiale :

- si le chariot est plus près du bord $x_{mini}$ que du bord $y_{mini}$, il atteint d'abord fc_x0, puis se déplace selon $-\vec y$ (M1+ et M2+) jusqu'à fc_y0 ;
- sinon, il atteint d'abord fc_y0, puis se déplace selon $-\vec x$ (M1− et M2+) jusqu'à fc_x0.

*Limite* : la figure R2 ne figure pas dans la source disponible ; le cas à retenir dépend de la position de départ qui y est dessinée (comparer ses distances aux deux bords).

### Q8
#### Solution
La droite à 45° issue du coin $(x_{mini}\,;\,y_{mini})$ partage l'espace de travail en deux zones, et l'algorigramme traite aussi les départs situés sur les bords. Les autres trajectoires de retour possibles sont donc :

- depuis l'autre zone : la ligne brisée symétrique (segment à 45°, puis segment le long de l'autre bord) ;
- depuis un point de la droite à 45° issue du coin : un seul segment à 45°, qui aboutit directement à la position initiale ;
- depuis le bord $x_{mini}$ (fc_x0 vraie au départ) : un seul segment selon $-\vec y$ (M1+ et M2+) ;
- depuis le bord $y_{mini}$ (fc_y0 vraie au départ) : un seul segment selon $-\vec x$ (M1− et M2+) ;
- depuis la position initiale (fc_x0 et fc_y0 vraies) : aucun déplacement, le programme se termine aussitôt.

Tous les déplacements se font à vitesse lente (`v_mini`).

## Partie III — Commande des axes du manipulateur

### Q9
#### Solution
On applique le théorème de la résultante dynamique en projection sur $\vec x$.

**Cas 1** :

$$m\,\ddot x = F - k\,x$$

**Cas 2 (ressorts en série)** : le point A est de masse nulle, donc la somme des efforts qu'il reçoit est nulle :

$$k_2\,(x - x_1) - k_1\,x_1 = 0$$

Les deux ressorts transmettent ainsi le même effort $T = k_1 x_1 = k_2 (x - x_1)$, et leurs allongements s'ajoutent :

$$x = \frac{T}{k_1} + \frac{T}{k_2}$$

La masse $m$ vérifie $m\,\ddot x = F - T$. Le déplacement $x(t)$ est celui du cas 1, pour le même effort $F$ et les mêmes conditions initiales, si $T = k\,x$, soit :

$$\boxed{k = \frac{k_1 k_2}{k_1 + k_2}}$$

**Cas 3 (ressorts en parallèle)** : les deux ressorts ont le même allongement $x$ et leurs efforts s'ajoutent, $m\,\ddot x = F - k_1 x - k_2 x$, d'où :

$$\boxed{k = k_1 + k_2}$$

### Q10
#### Solution
On isole la poulie PR. Actions mécaniques extérieures : l'action du bâti 0 par la liaison pivot d'axe $(H, \vec z)$ ; l'action du tronçon 2 de la courroie (tension $T_2$) ; l'action du tronçon 3 (tension $T_3$). Ces deux tensions sont tangentes à la poulie, à la distance $R_P$ de son axe.

Hypothèses : masse et inertie de PR négligées, liaison pivot parfaite (dissipations négligées), courroie de masse négligeable et sans glissement sur la poulie.

Théorème du moment dynamique appliqué à PR au point H, en projection sur $\vec z$ : le moment dynamique est nul (inertie négligée) et la liaison pivot ne transmet aucun moment autour de son axe, donc

$$R_P\,(T_2 - T_3) = 0$$

Les tronçons 2 et 3 transmettent le **même effort** ($T_2 = T_3$) et leurs allongements s'ajoutent entre le point K et la poulie motrice : les ressorts $k_{c2}$ et $k_{c3}$ sont **en série**. La poulie PR joue le rôle du point A sans masse du cas 2.

### Q11
#### Solution
D'après Q9 (cas 2), les tronçons 2 et 3 en série équivalent à un ressort de raideur $\dfrac{k_{c2}\,k_{c3}}{k_{c2} + k_{c3}}$.

Ce ressort et le tronçon 1 relient tous deux le point K de l'ensemble E à la poulie motrice PM. Pour un déplacement de E par rapport à la jante de PM, l'une des deux branches s'allonge de ce que l'autre se raccourcit : leurs efforts sur E s'ajoutent. Les deux branches sont **en parallèle** (cas 3), d'où :

$$\boxed{K_{eq} = k_{c1} + \frac{k_{c2}\,k_{c3}}{k_{c2} + k_{c3}}}$$

### Q12
#### Solution
Le schéma-blocs de la figure 11 se lit :

$$\Omega_m = \frac{C_m - R_P\,T_c}{f_1 + J_R\,p}$$

$$V_c = R_P\,\Omega_m$$

$$T_c = \frac{K_{eq}}{p}\,(V_c - V_x)$$

$$V_x = \frac{T_c}{f_2 + M_t\,p}$$

On exprime tout en fonction de $V_x$. La dernière relation donne $T_c = (f_2 + M_t p)\,V_x$, la troisième $V_c = V_x + \dfrac{p}{K_{eq}}\,T_c$, et les deux premières $C_m = (f_1 + J_R p)\,\dfrac{V_c}{R_P} + R_P\,T_c$. D'où :

$$C_m = \frac{(f_1 + J_R p)(K_{eq} + f_2 p + M_t p^2) + R_P^2 K_{eq}(f_2 + M_t p)}{R_P\,K_{eq}}\;V_x$$

En développant le numérateur et en ordonnant selon les puissances de $p$ :

$$\boxed{H(p) = \frac{V_x(p)}{C_m(p)} = \frac{R_P\,K_{eq}}{a_0 + a_1 p + a_2 p^2 + a_3 p^3}}$$

avec :

$$\boxed{a_0 = K_{eq}\,(f_1 + R_P^2 f_2)}$$

$$\boxed{a_1 = K_{eq}\,(J_R + R_P^2 M_t) + f_1 f_2}$$

$$\boxed{a_2 = J_R f_2 + f_1 M_t}$$

$$\boxed{a_3 = J_R M_t}$$

### Q13
#### Solution
La figure 12 montre trois pôles, tous à partie réelle négative : un pôle réel $p_1 \approx -20\ \text{s}^{-1}$ et deux pôles complexes conjugués $p_{2,3} \approx -115 \pm 380\,j\ \text{s}^{-1}$.

La réponse de $H(p)$ superpose un mode apériodique en $e^{-20t}$ (constante de temps 50 ms) et un mode oscillant d'enveloppe $e^{-115t}$ (constante de temps 9 ms environ). La partie réelle des pôles complexes est près de six fois plus grande, en valeur absolue, que celle du pôle réel : le mode oscillant s'éteint beaucoup plus vite. Le pôle réel est **dominant**, et on peut approcher $H(p)$ par un premier ordre de même gain statique :

$$H(p) \approx H_a(p) = \frac{K_a}{1 + \tau_a p}$$

avec $\tau_a \approx -1/p_1 = 0{,}05$ s. Les pôles complexes sont peu amortis (coefficient d'amortissement voisin de 0,3) : c'est le comportement oscillant résiduel que mentionne la conclusion partielle III.1.3.

### Q14
#### Solution
On divise numérateur et dénominateur de $H(p)$ (Q12) par $K_{eq}$ :

$$H(p) = \frac{R_P}{\dfrac{a_0}{K_{eq}} + \dfrac{a_1}{K_{eq}}\,p + \dfrac{a_2}{K_{eq}}\,p^2 + \dfrac{a_3}{K_{eq}}\,p^3}$$

Lorsque $K_{eq}$ est grande, $a_2/K_{eq}$ et $a_3/K_{eq}$ tendent vers 0. Le premier coefficient vaut $f_1 + R_P^2 f_2$ et le deuxième tend vers $J_R + R_P^2 M_t$. Il reste :

$$H_a(p) = \frac{R_P}{(f_1 + R_P^2 f_2) + (J_R + R_P^2 M_t)\,p}$$

soit, sous forme canonique :

$$\boxed{H_a(p) = \frac{K_a}{1 + \tau_a p}}$$

$$\boxed{K_a = \frac{R_P}{f_1 + R_P^2 f_2}}$$

$$\boxed{\tau_a = \frac{J_R + R_P^2 M_t}{f_1 + R_P^2 f_2}}$$

$K_a$ et $\tau_a$ sont **indépendants de $K_{eq}$** : pour une courroie très raide, le système se comporte comme une inertie ramenée à l'axe moteur ($J_R + M_t R_P^2$) soumise à un frottement visqueux ramené ($f_1 + f_2 R_P^2$), du premier ordre.

### Q15
#### Solution
Le disque comporte deux pistes de 500 fentes chacune, décalées d'un quart de pas ; l'électronique compte les fronts montants et descendants des deux voies : 4 points par période de fente, soit $4 \times 500 = 2000$ points par tour.

$$\boxed{K_{pos} = \frac{2000}{2\pi} \approx 318\ \text{pt}\cdot\text{rad}^{-1}}$$

### Q16
#### Solution
L'asservissement est bien réglé si l'écart $\varepsilon_\Theta$ est nul lorsque la sortie $X$ est égale à la consigne $X_C$. D'après la figure 14, $\varepsilon_\Theta = K_a\,X_C - K_{pos}\,\Theta_m$ et $X = R_P\,\Theta_m$. L'écart s'annule pour $X = X_C$ si :

$$\boxed{K_a = \frac{K_{pos}}{R_P} = \frac{2000}{2\pi R_P} \approx 6{,}37\times10^4\ \text{pt}\cdot\text{m}^{-1}}$$

avec $R_P = 5$ mm, soit environ 64 points par millimètre.

### Q17
#### Solution
Un pas de commande vaut $\frac{2\pi}{N_{pas}}$ rad ; le déplacement élémentaire correspondant de la traverse est :

$$\Delta x = R_P\,\frac{2\pi}{N_{pas}} = 0{,}005 \times \frac{2\pi}{2000}\ \text{m}$$

$$\boxed{\Delta x \approx 1{,}57\times10^{-5}\ \text{m} \approx 0{,}016\ \text{mm}}$$

L'erreur de quantification maximale vaut $\pm \Delta x/2 \approx \pm 0{,}008$ mm. Dans les deux cas, $0{,}016\ \text{mm} < 0{,}05\ \text{mm}$ : **l'exigence Id 1.1.1 (erreur statique de position < 0,05 mm) est respectée** par la seule résolution de la commande du moteur.

### Q18
#### Solution
Boucle tachymétrique non corrigée ($C_\Omega(p) = 1$), à retour unitaire (figure 16) : la fonction de transfert en boucle ouverte est

$$H_{bo\_\Omega}(p) = \frac{K_m\,K_{vit}}{1 + \tau_m p}$$

Elle est de classe 0. Pour une consigne en échelon unitaire, le théorème de la valeur finale donne $\varepsilon_{\Omega\infty} = \dfrac{1}{1 + H_{bo\_\Omega}(0)}$, soit :

$$\boxed{\varepsilon_{\Omega\infty} = \frac{1}{1 + K_m K_{vit}} \neq 0}$$

**Conclusion** : l'erreur statique de vitesse n'est pas nulle → l'exigence du tableau 5 (erreur statique de vitesse nulle) **n'est pas respectée** sans correction.

### Q19
#### Solution
Le correcteur $C_\Omega(p) = K_{cor\Omega}\left(1 + \frac{1}{T_i p}\right)$ apporte une **action intégrale** : la FTBO devient de classe 1, donc l'erreur statique pour un échelon de consigne de vitesse est nulle :

$$\varepsilon_{\Omega\infty} = \lim_{p\to 0}\frac{1}{1 + C_\Omega(p)\,\dfrac{K_m K_{vit}}{1 + \tau_m p}} = 0$$

C'est exactement ce qu'exige le cahier des charges (erreur statique de vitesse nulle). L'action proportionnelle, par le zéro en $-1/T_i$, compense à haute fréquence le retard de phase de l'intégrateur : la phase de la FTBO reste comprise entre −180° et −90°, et la boucle reste stable quel que soit $K_{cor\Omega} > 0$.

### Q20
#### Solution
Avec le correcteur PI, **toutes** les réponses de la figure R3 tendent vers la consigne de 20 rad/s (erreur statique nulle, quel que soit $K_{cor\Omega}$). Le critère qui départage les gains est donc la rapidité : $t_{5\%} \leq 30$ ms.

Tracés sur R3 : les deux horizontales de la bande à ±5 % de la valeur finale, soit 19 et 21 rad/s, et la verticale $t = 30$ ms. Pour chaque courbe, $t_{5\%}$ est l'instant à partir duquel la réponse reste dans la bande. Conviennent les valeurs de $K_{cor\Omega}$ dont la courbe est entrée dans la bande avant 30 ms et n'en ressort plus.

Sens de variation attendu : en notant $K = K_{cor\Omega}\,K_m\,K_{vit}$, la fonction de transfert en boucle fermée s'écrit

$$\frac{\Omega_m(p)}{\Omega_c(p)} = \frac{K\,(1 + T_i p)}{K + T_i\,(1+K)\,p + T_i \tau_m\,p^2}$$

Sa pulsation propre $\sqrt{K/(T_i \tau_m)}$ croît avec $K$. Son coefficient d'amortissement vaut $\dfrac{1+K}{2}\sqrt{\dfrac{T_i}{K\,\tau_m}}$ ; il est minimal pour $K = 1$, où il vaut $\sqrt{T_i/\tau_m} \approx 0{,}45$ : augmenter le gain accélère la réponse sans la déstabiliser. Ce sont donc les plus grandes valeurs de $K_{cor\Omega}$ proposées qui respectent $t_{5\%} \leq 30$ ms.

*Limite* : la figure R3 ne figure pas dans la source disponible ; les valeurs numériques de $K_{cor\Omega}$ proposées ne sont donc pas connues ici.

### Q21
#### Solution
**Structure.** D'après la figure 14, avec $C_\Theta(p) = 1$, la boucle ouverte de position comprend l'adaptateur $K_b$, la boucle tachymétrique fermée, l'intégration $1/p$ et le gain $K_{pos}$. Corrigée par le PI, la boucle tachymétrique a une erreur statique nulle, donc un gain statique $1/K_{vit}$ entre sa consigne et $\Omega_m$ ; bien réglée, elle se comporte comme un premier ordre de constante de temps $\tau$, de l'ordre de 10 ms puisque $t_{5\%} \leq 30$ ms. La fonction de transfert attendue est donc :

$$\boxed{H_{bo\_\Theta}(p) = \frac{K_{bo}}{p\,(1 + \tau p)}}$$

avec $K_{bo} = \dfrac{K_b\,K_{pos}}{K_{vit}}$.

**Diagramme asymptotique sur R4.** Gain : asymptote de pente −20 dB/décade aux basses pulsations (intégrateur), qui coupe l'axe 0 dB en $\omega = K_{bo}$ ; cassure en $\omega = 1/\tau$, puis pente −40 dB/décade. Phase : −90° avant la cassure, −180° après ; la courbe réelle passe par −135° en $\omega = 1/\tau$. On identifie ainsi $K_{bo}$ (pulsation où l'asymptote basse fréquence coupe 0 dB) et $\tau$ (inverse de la pulsation de cassure), en s'aidant des valeurs approchées de l'énoncé ($\log 2 \approx 0{,}3$ ; $\log 3 \approx 0{,}5$ ; $\log 5 \approx 0{,}7$).

**Boucle fermée non corrigée.** Grâce à l'adaptateur $K_a = K_{pos}/R_P$ (Q16), $X/X_C = H_{bo\_\Theta}/(1 + H_{bo\_\Theta})$ :

$$\boxed{H_{bf\_\Theta}(p) = \frac{K_{bo}}{\tau p^2 + p + K_{bo}}}$$

C'est un second ordre de gain statique 1, dont les paramètres caractéristiques sont :

$$\omega_0 = \sqrt{\frac{K_{bo}}{\tau}}$$

$$z = \frac{1}{2\sqrt{K_{bo}\,\tau}}$$

*Limite* : la figure R4 ne figure pas dans la source disponible. Les valeurs numériques de $K_{bo}$ et $\tau$, donc les expressions numériques demandées, s'obtiennent en reportant dans ces formules les deux lectures faites sur R4 ; la forme ci-dessus est à confirmer par l'allure du diagramme (pentes −20 puis −40 dB/décade, phase de −90° à −180°).

### Q22
#### Solution
Avec le correcteur proportionnel $C_\Theta(p) = K_{cor\Theta}$ dans la chaîne directe, $K_{bo}$ est remplacé par $K_{cor\Theta}\,K_{bo}$ :

$$\boxed{H_{bf\_cor}(p) = \frac{K_{cor\Theta}\,K_{bo}}{\tau p^2 + p + K_{cor\Theta}\,K_{bo}}}$$

Le coefficient d'amortissement vaut $z_{cor} = \dfrac{1}{2\sqrt{K_{cor\Theta}\,K_{bo}\,\tau}}$. La réponse indicielle d'un second ordre est sans dépassement si et seulement si $z_{cor} \geq 1$, soit :

$$K_{cor\Theta} \leq \frac{1}{4 K_{bo}\,\tau}$$

$$\boxed{K_{cor\Theta,\,max} = \frac{1}{4\,K_{bo}\,\tau}}$$

### Q23
#### Solution
Puisque $H_{bo\_cor}(p) = K_{cor\Theta}\,H_{bo\_\Theta}(p)$, la courbe de gain corrigée est celle de R4 **translatée verticalement de $20\log K_{cor\Theta}$ dB** ; la courbe de phase est inchangée. Allure : mêmes pentes (−20 dB/décade puis −40 dB/décade), même pulsation de cassure $1/\tau$ ; seule la pulsation de coupure à 0 dB est déplacée.

Pour le réglage $K_{cor\Theta} = K_{cor\Theta,\,max}$, on a $K_{cor\Theta}\,K_{bo} = \dfrac{1}{4\tau}$ : l'asymptote basse fréquence coupe l'axe 0 dB en $\omega = \dfrac{1}{4\tau}$, deux octaves avant la cassure. À la cassure, le gain asymptotique vaut $-20\log 4 \approx -12$ dB.

### Q24
#### Solution
**Stabilité en boucle fermée.** Le dénominateur de la fonction de transfert en boucle fermée est $\tau p^2 + p + K_{cor\Theta} K_{bo}$. Ses deux racines ont pour somme $-1/\tau < 0$ et pour produit $K_{cor\Theta} K_{bo}/\tau > 0$ : elles sont à partie réelle strictement négative, donc le modèle est stable en boucle fermée pour tout $K_{cor\Theta} > 0$. Le critère du revers le confirme sur le diagramme de Bode : la phase de la boucle ouverte reste strictement supérieure à −180°, en particulier à la pulsation de coupure à 0 dB.

**Marges** (à mettre en évidence sur R4). La phase n'atteint −180° qu'asymptotiquement : la **marge de gain est infinie**. À la pulsation de coupure à 0 dB, notée $\omega_{c0}$ :

$$\boxed{M_\varphi = 180^\circ + \arg H_{bo\_cor}(j\omega_{c0}) = 90^\circ - \arctan(\omega_{c0}\,\tau)}$$

Pour $K_{cor\Theta} = K_{cor\Theta,\,max}$, la condition $|H_{bo\_cor}(j\omega_{c0})| = 1$ s'écrit, avec $u = \omega_{c0}\,\tau$ :

$$u\,\sqrt{1 + u^2} = \frac{1}{4}$$

d'où $u \approx 0{,}24$ et :

$$\boxed{M_\varphi \approx 90^\circ - 14^\circ = 76^\circ}$$

**Conclusion** : $M_G$ infinie $\geq 10$ dB et $M_\varphi \approx 76^\circ \geq 40^\circ$ : l'exigence de stabilité est respectée. Un gain plus faible augmente encore la marge de phase.

### Q25
#### Solution
Bilan de la boucle de position avec un correcteur proportionnel $K_{cor\Theta} \leq K_{cor\Theta,\,max}$ :

- **précision** : l'intégrateur $1/p$ de la chaîne directe annule l'erreur statique de position pour une consigne en échelon ; la précision n'est alors limitée que par le pas de la commande, 0,016 mm < 0,05 mm (Q17) ;
- **dépassement** : nul, puisque $z_{cor} \geq 1$ (Q22) ;
- **stabilité** : marge de gain infinie et marge de phase d'au moins 76° (Q24), pour 10 dB et 40° exigés.

**Conclusion** : la commande de la boucle de position avec un correcteur proportionnel est **validée vis-à-vis du cahier des charges** (exigence Id 1.1.1 et critères de stabilité du tableau 5), pour tout gain $0 < K_{cor\Theta} \leq K_{cor\Theta,\,max}$ ; on retient la valeur maximale, qui donne la réponse la plus rapide. Cette conclusion vaut dans le cadre du modèle du second ordre identifié en Q21.

## Partie IV — Compatibilité de l'axe Z embarqué avec le manipulateur

### Q26
#### Solution
La broche 5 étant un solide de révolution d'axe $(G_5, \vec z)$, les produits d'inertie sont nuls et les moments d'inertie selon $\vec x_5$ et $\vec y_5$ sont égaux (notés $A_5$), le moment selon $\vec z$ étant noté $C_5$ :

$$I(G_5,5) = \begin{pmatrix} A_5 & 0 & 0 \\ 0 & A_5 & 0 \\ 0 & 0 & C_5 \end{pmatrix}_{B_5}$$

### Q27
#### Solution
On note $m_i$ la masse du solide $i$. La broche tourne à vitesse constante : $\vec\Omega(5/0) = \omega_Z\,\vec z$ avec $\omega_Z$ constante et $\vec z$ fixe dans le référentiel 0, donc le moment dynamique en $G_5$ est nul :

$$\vec\delta(G_5,5/0) = \frac{d}{dt}\bigl(C_5\,\omega_Z\,\vec z\bigr) = \vec 0$$

Le moment dynamique en $O_2$ vaut alors :

$$\vec\delta(O_2,5/0) = m_5\,\overrightarrow{O_2G_5} \wedge \vec a(G_5/0)$$

avec $\overrightarrow{O_2G_5} = x_5\vec x + z_5\vec z$ et $\vec a(G_5/0) = \dfrac{dv_x}{dt}\vec x + \dfrac{dv_z}{dt}\vec z$ ($G_5$ fixe dans 4, coulisseau 4 en translation selon $\vec z$ par rapport à 3, ensemble {2, 3} solidaire de la traverse 1 en translation selon $\vec x$). Comme $\vec x \wedge \vec z = -\vec y$ et $\vec z \wedge \vec x = \vec y$ :

$$\boxed{\vec\delta(O_2,5/0)\cdot\vec y = m_5\left(z_5\,\frac{dv_x}{dt} - x_5\,\frac{dv_z}{dt}\right)}$$

### Q28
#### Solution
On isole $S = \{3, 4, 5\}$ (porte-outil, coulisseau avec le corps de visseuse, broche). **Théorème du moment dynamique en $O_2$, projeté sur $\vec y$** :

$$\vec\delta(O_2,S/0)\cdot\vec y = \vec{\mathcal{M}}(O_2, 2\to3)\cdot\vec y + \vec{\mathcal{M}}(O_2, \text{pesanteur}\to S)\cdot\vec y$$

Actions mécaniques extérieures : poids de 3, 4 et 5 ($-m_i g\,\vec z$ appliqués en $G_i$) ; action de l'encastrement 2→3, opposée à l'action 3→2 du sujet, donc de moment $-M_{32}$ selon $\vec y$ en $O_2$. Hypothèses : référentiel bâti galiléen, solides indéformables, broche en rotation à vitesse constante (pas de moment dynamique de rotation, Q27).

Moment des poids : $\sum_i (x_i\vec x + z_i\vec z) \wedge (-m_i g\,\vec z) = g \sum_i m_i x_i\,\vec y$.

Moment dynamique : le porte-outil 3 n'a que l'accélération $\dfrac{dv_x}{dt}\vec x$ ; 4 et 5 ont en plus $\dfrac{dv_z}{dt}\vec z$. Le calcul de Q27 appliqué à chaque solide donne :

$$\vec\delta(O_2,S/0)\cdot\vec y = \left(\sum_{i=3}^{5} m_i z_i\right)\frac{dv_x}{dt} - (m_4 x_4 + m_5 x_5)\,\frac{dv_z}{dt}$$

D'où :

$$\boxed{M_{32} = g\sum_{i=3}^{5} m_i x_i - \left(\sum_{i=3}^{5} m_i z_i\right)\frac{dv_x}{dt} + (m_4 x_4 + m_5 x_5)\,\frac{dv_z}{dt}}$$

### Q29
#### Solution
La liaison est d'autant plus sollicitée que $|M_{32}|$ est grand. Sur la figure 19, $M_{32}$ est une fonction affine croissante de $\dfrac{dv_x}{dt}$ et, à $\dfrac{dv_x}{dt}$ fixée, décroissante de $\dfrac{dv_z}{dt}$ : la droite tracée pour $\dfrac{dv_z}{dt} = 10\ \text{m}\cdot\text{s}^{-2}$ est la plus basse. Les extremums sont donc aux bornes du domaine :

- maximum : $M_{32} \approx +1{,}2\ \text{N}\cdot\text{m}$ pour $\dfrac{dv_x}{dt} = +10$ et $\dfrac{dv_z}{dt} = -10\ \text{m}\cdot\text{s}^{-2}$ ;
- minimum : $M_{32} \approx -2\ \text{N}\cdot\text{m}$ pour $\dfrac{dv_x}{dt} = -10$ et $\dfrac{dv_z}{dt} = +10\ \text{m}\cdot\text{s}^{-2}$.

La condition la plus contraignante est donc :

$$\left(\frac{dv_x}{dt}\,;\,\frac{dv_z}{dt}\right) = (-10\,;\,+10)\ \text{m}\cdot\text{s}^{-2}$$

$$\boxed{M_{32} \approx -2\ \text{N}\cdot\text{m}}$$

Cette lecture est cohérente avec Q28 : les centres d'inertie étant sous $O_2$ ($z_i < 0$), $M_{32}$ croît avec $\dfrac{dv_x}{dt}$.

### Q30
#### Solution
Dans la configuration étudiée, $L_{32} = N_{32} = 0$, donc :

$$f_v = \frac{|Z_{32}|}{Z_{32max}} + \frac{|M_{32}|}{M_{32max}}$$

Le théorème de la résultante dynamique appliqué à $S = \{3, 4, 5\}$, de masse totale $m = 1$ kg, en projection sur $\vec z$, donne :

$$Z_{32} = -\left(m\,g + (m_4 + m_5)\,\frac{dv_z}{dt}\right)$$

Dans la configuration de Q29, $\dfrac{dv_z}{dt} = +10\ \text{m}\cdot\text{s}^{-2}$ et $m_4 + m_5 \leq m$, donc $|Z_{32}|$ est compris entre le poids seul, $m\,g = 10$ N, et $m\,(g + 10) = 20$ N. En retenant la borne supérieure :

$$f_v \leq \frac{20}{100} + \frac{2}{67} \approx 0{,}20 + 0{,}03$$

$$\boxed{f_v \approx 0{,}23 < 1}$$

Avec le poids seul, on trouve $f_v \approx 0{,}13$. **Conclusion** : le facteur de charge reste très inférieur à 1 → les guidages en translation du chariot supportent les actions mécaniques → **l'utilisation de l'EXCM-30 sur le poste de vissage est possible** du point de vue des efforts de liaison.

## Bilan

- **Logique de commande (Q1, Q7–Q8)** : diagramme d'états dont les gardes assurent les exigences de sécurité (`dep` inopérant hors position initiale) ; algorigramme de retour en position initiale : segment à 45° (M2+ seul) jusqu'à une fin de course, puis segment le long du bord.
- **Modèles géométriques (Q2–Q6)** : une rotation $\Delta\theta$ d'une poulie motrice déplace $R_P\,\Delta\theta$ de courroie ; avec les contraintes entre brins, $\Delta\ell_{x2} = \frac{R_P}{2}(\Delta\theta_1 - \Delta\theta_2)$ et $\Delta\ell_{y2} = -\frac{R_P}{2}(\Delta\theta_1 + \Delta\theta_2)$ — moteurs en sens opposés = déplacement de la traverse, dans le même sens = déplacement du chariot sur la traverse.
- **Modélisation mécanique (Q9–Q14)** : ressorts en série ($k_1k_2/(k_1+k_2)$) et en parallèle ($k_1+k_2$) ; $K_{eq} = k_{c1} + k_{c2}k_{c3}/(k_{c2}+k_{c3})$ ; fonction de transfert du 3e ordre ; pôle réel dominant ($-20\ \text{s}^{-1}$) → premier ordre ; $K_{eq}$ grande → $K_a = R_P/(f_1+R_P^2f_2)$ et $\tau_a = (J_R+R_P^2M_t)/(f_1+R_P^2f_2)$.
- **Asservissements (Q15–Q20)** : codeur à 2 voies de 500 fentes → $K_{pos} = 2000/2\pi \approx 318$ pt/rad ; $K_a = K_{pos}/R_P$ ; un pas = 0,016 mm < 0,05 mm ; boucle tachymétrique de classe 0 ($\varepsilon_{\Omega\infty} = 1/(1+K_mK_{vit})$) → correcteur PI, $t_{5\%} \leq 30$ ms à lire sur R3.
- **Boucle de position (Q21–Q25)** : $H_{bo} = K_{bo}/[p(1+\tau p)]$, boucle fermée du second ordre, dépassement nul si $K_{cor\Theta} \leq 1/(4K_{bo}\tau)$ ; pour ce réglage, marge de gain infinie et marge de phase de 76°.
- **Mécanique du solide (Q26–Q30)** : matrice d'inertie d'un solide de révolution ; moment dynamique $m(z\,dv_x/dt - x\,dv_z/dt)$ selon $\vec y$ ; théorème du moment dynamique sur {3, 4, 5} en $O_2$ → $M_{32}$ ; figure 19 → $M_{32} \approx -2$ N·m ; $f_v \approx 0{,}23 < 1$ → poste de vissage compatible.
- **Limites** : annexes 1 à 3 et document-réponses (R1 à R4) absents de la source disponible → pour Q1, Q2, Q7, Q8, Q20, Q21, Q23 et Q24, méthodes et résultats littéraux donnés (signes de Q2 fixés par l'algorigramme), lectures graphiques non chiffrées.
