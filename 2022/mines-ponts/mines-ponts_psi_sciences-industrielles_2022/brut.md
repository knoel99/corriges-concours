# Mines-Ponts PSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

**1. Présentation — Mouvement de roulis et stabilisateur gyroscopique.** L'épreuve dure 4 h, sans calculatrice. Elle étudie la réduction du roulis d'un bateau par un volant d'inertie dont l'axe peut basculer. Les 25 questions portent sur la dynamique du dispositif, la commande hydraulique de son inclinaison, puis le dimensionnement du volant et la gestion de la stabilisation.

On note $\alpha$ le roulis, $\beta$ la rotation de Cardan, $\omega_m$ la vitesse propre du volant et $\Gamma=C_3\omega_m$ son moment cinétique de rotation propre, algébrique. Les réponses aux questions graphiques sont données par les grandeurs ou les connexions à reporter : le document-réponse et plusieurs tracés ne sont pas lisibles dans l'extrait.

## 2. Modélisation dynamique du stabilisateur gyroscopique

**2.1. Paramétrage**

### Q1
#### Solution

Les trois figures de changement de base sont définies par les rotations directes suivantes :

| Passage | Axe commun orienté | Angles orientés égaux |
|---|---|---|
| $0\to1$ | $\vec x_0=\vec x_1$ | $(\vec y_0,\vec y_1)=(\vec z_0,\vec z_1)=\alpha$ |
| $1\to2$ | $\vec y_1=\vec y_2$ | $(\vec z_1,\vec z_2)=(\vec x_1,\vec x_2)=\beta$ |
| $2\to3$ | $\vec z_2=\vec z_3$ | $(\vec x_2,\vec x_3)=(\vec y_2,\vec y_3)=\gamma$, avec $\dot\gamma=\omega_m$ |

Par composition, $\vec\Omega_{3/0}=\dot\alpha\vec x_1+\dot\beta\vec y_1+\omega_m\vec z_2$. Comme $\vec x_1=\cos\beta\,\vec x_2+\sin\beta\,\vec z_2$ :

$$\boxed{\vec\Omega_{3/0}=\dot\alpha\cos\beta\,\vec x_2+\dot\beta\,\vec y_2+(\omega_m+\dot\alpha\sin\beta)\vec z_2}$$

**2.2. Hypothèses et actions mécaniques**

### Q2
#### Solution

Graphe des liaisons, chaque axe passant par $O$ :

$$0\xleftrightarrow{\text{pivot } \vec x_0}1\xleftrightarrow{\text{pivot } \vec y_1}2\xleftrightarrow{\text{pivot } \vec z_2}3.$$

Actions à ajouter :

- **Eau sur 1** : résultante $\vec R_{\rm eau}$ et moment en $O$ égal à $C_{\rm eau}\vec x_0$.
- **Pesanteur** : poids de 1 en $G_1$ et de 3 en $O$, dirigés suivant $-\vec z_0$ ; poids de 2 négligé.
- **Modulateur entre 1 et 2** : sur 2, résultante $\vec R_h$ et moment en $O$ égal à $C_h\vec y_1$ ; action opposée sur 1.
- **Moteur entre 2 et 3** : couple $C_{\rm mot}\vec z_2$ sur 3 et couple opposé sur 2.

### Q3
#### Solution

C'est le **théorème du moment dynamique en $O$, dans le référentiel galiléen 0, appliqué à $\{1,2,3\}$ et projeté sur $\vec x_0$**. Les actions du moteur et du modulateur sont internes. La liaison pivot avec 0 et les poids n'ont pas de moment suivant l'axe de roulis. Il reste le moment de l'eau, d'où, avec les approximations du sujet :

$$I_b\ddot\alpha+\Gamma\dot\beta=C_{\rm eau}.$$

### Q4
#### Solution

La variable $\hat\alpha=\alpha-\alpha_0$ part de zéro, sans vitesse, et répond à un échelon d'amplitude $-\alpha_0$. Le dépassement relatif du premier maximum donne $\xi$ ; la pseudo-période $T_d$ donne ensuite $\omega_0$ :

$$\begin{aligned}
D_1&=\exp\left(-\frac{\pi\xi}{\sqrt{1-\xi^2}}\right),\\
T_d&=\frac{2\pi}{\omega_0\sqrt{1-\xi^2}}.
\end{aligned}$$

L'identification des coefficients de l'équation libre donne :

$$\boxed{k_b=I_b\omega_0^2}$$

$$\boxed{f_b=2I_b\xi\omega_0}$$

La courbe n'est pas graduée dans l'extrait, mais les valeurs de poursuite permettent le calcul inverse : $k_b/I_b=86400/60000$ et $f_b/I_b=14400/60000$. Ainsi **$\omega_0\simeq1{,}2\ \mathrm{rad\,s^{-1}}$ et $\xi\simeq0{,}10$**.

**2.3. Comportement dynamique**

### Q5
#### Solution

On isole $\{2,3\}$ et on écrit le théorème du moment dynamique en $O$ suivant $\vec y_1$. La projection élimine la réaction du pivot $1/2$ ; le moteur est interne, le poids du volant passe par $O$ et l'inertie de 2 est négligée. Le moment extérieur projeté vaut donc $C_h$.

Le volant est de révolution. Son moment cinétique en $O$, dans la base 2, vaut :

$$\vec\sigma_O=A_3\dot\alpha\cos\beta\,\vec x_2+A_3\dot\beta\,\vec y_2+C_3(\omega_m+\dot\alpha\sin\beta)\vec z_2.$$

$O$ étant fixe dans 0, on dérive dans 0, en utilisant le terme de transport $\vec\Omega_{2/0}\times\vec\sigma_O$. Sa projection suivant $\vec y_2$ vaut $(A_3-C_3)\dot\alpha^2\sin\beta\cos\beta-\Gamma\dot\alpha\cos\beta$. Il vient :

$$\boxed{A_3\ddot\beta=C_h+\Gamma\dot\alpha\cos\beta+(C_3-A_3)\dot\alpha^2\sin\beta\cos\beta}$$

### Q6
#### Solution

Au premier ordre autour de l'équilibre, $\cos\beta$ est remplacé par 1 et le terme en $\dot\alpha^2\sin\beta$ est négligé. La vitesse propre $\omega_m$ est constante et grande devant la vitesse de roulis. Ainsi :

$$\boxed{I_g\ddot\beta=C_h+\Gamma\dot\alpha},\qquad I_g=A_3.$$

### Q7
#### Solution

Avec $C_h=0$, les conditions initiales nulles donnent $I_g\dot\beta=\Gamma\alpha$. Le volant tourne dans le sens direct, donc $\Gamma>0$. Pour un couple de mer initialement positif :

| À l'application du couple | Au tout début du mouvement |
|---|---|
| $\ddot\alpha(0^+)=C_{\rm mer}(0^+)/I_b>0$ ; $\dot\alpha(0)=0$ | $\dot\alpha>0$ et $\alpha$ augmente |
| $\ddot\beta(0^+)=0$ ; $\dot\beta(0)=0$ | $\ddot\beta=\Gamma\dot\alpha/I_g>0$, puis $\dot\beta>0$ et $\beta$ augmente |
| Couple gyroscopique de roulis initialement nul | $-\Gamma\dot\beta<0$ : il s'oppose au roulis naissant |

**Pour un couple négatif, tous les sens sont inversés ; l'effet reste antagoniste.**

### Q8
#### Solution

En remplaçant $\dot\beta$ par $\Gamma\alpha/I_g$ dans l'équation de roulis, on obtient :

$$I_b\ddot\alpha+f_b\dot\alpha+\left(k_b+\frac{\Gamma^2}{I_g}\right)\alpha=C_{\rm mer}.$$

À conditions initiales nulles :

$$\boxed{H(p)=\frac{\alpha(p)}{C_{\rm mer}(p)}=\frac{1}{K+Ap+Bp^2}}$$

avec $K=k_b+\Gamma^2/I_g$, $A=f_b$, $B=I_b$. Les trois coefficients du polynôme du second degré sont strictement positifs : **le transfert de roulis est stable**. Cela ne garantit pas que $\beta$ reste borné pour un couple de mer constant.

### Q9
#### Solution

En régime sinusoïdal établi :

$$\boxed{\alpha(t)=C_0\lvert H(j\omega)\rvert\sin\bigl(\omega t+\arg H(j\omega)\bigr)}$$

Posons $K_\star=k_b$ sans stabilisation et $K_\star=k_b+\Gamma^2/I_g$ avec gyroscope libre. Le calcul à effectuer est :

$$\begin{aligned}
\lvert H(j\omega)\rvert&=\frac{1}{\sqrt{(K_\star-I_b\omega^2)^2+(f_b\omega)^2}},\\
\arg H(j\omega)&=-\arg\bigl(K_\star-I_b\omega^2+jf_b\omega\bigr).
\end{aligned}$$

Sans stabilisation, les valeurs du bateau suffisent. Avec stabilisation, la figure 8 est illisible et la vitesse retenue pour son tracé n'est pas chiffrée. On distingue donc les résultats certains d'un **calcul conditionnel** : si le volant est celui du prédimensionnement de Q23 et tourne à sa vitesse maximale, $C_3=4\ \mathrm{kg\,m^2}$, $I_g=56/27\ \mathrm{kg\,m^2}$ et $\Gamma^2/I_g\simeq8{,}51\,10^6\ \mathrm{N\,m\,rad^{-1}}$.

| Configuration | $\omega$ en $\mathrm{rad\,s^{-1}}$ | Rapport en $\mathrm{rad/(N\,m)}$ | Phase |
|---|---:|---:|---:|
| Sans stabilisation | 1 | $10^{-4{,}48}$ | $-28{,}6^\circ$ |
| Sans stabilisation | 10 | $10^{-6{,}77}$ | $-178{,}6^\circ$ |
| Avec, sous l'hypothèse de Q23 à vitesse maximale | 1 | $10^{-6{,}93}$ | $-0{,}10^\circ$ |
| Avec, sous la même hypothèse | 10 | $10^{-6{,}41}$ | $-3{,}2^\circ$ |

**Le gyroscope atténue les oscillations lentes et déplace la résonance vers les pulsations plus élevées.** Il ne réduit pas nécessairement le gain à toute pulsation. Les deux dernières lignes ne sont pas des lectures certifiées de la figure 8.

## 3. Modélisation du régulateur hydraulique

**3.1. Architecture du système**

### Q10
#### Solution

| Fonction | Constituant et flux |
|---|---|
| Alimenter | Source hydraulique : huile sous pression, retour à basse pression |
| Distribuer/moduler | Servo-distributeur commandé par le courant $i$ ; il oriente et règle le débit |
| Convertir | Deux vérins : puissance hydraulique convertie en puissance mécanique de translation |
| Transmettre/transformer | Structure articulée : efforts et déplacements des tiges transformés en couple et rotation de l'enceinte |
| Agir | Faire basculer l'axe du volant pour produire le couple gyroscopique de roulis |

Le contrôleur électronique fournit **l'ordre** au distributeur, et non la puissance aux vérins.

### Q11
#### Solution

Pour la commande $U-$, on lit la **case amenée en position active** par la translation du tiroir vers le haut. On suit sa liaison depuis l'alimentation pour repérer la sortie haute pression ; l'autre sortie communique avec le retour.

| Mouvement requis de la tige | Circuit rouge : $p_{\rm alim}$ | Circuit bleu : $p_{\rm retour}$ |
|---|---|---|
| Sortie | Chambre de fond, pleine section | Chambre annulaire, côté tige |
| Rentrée | Chambre annulaire | Chambre de fond |

Ainsi, **si $a$ sort et $b$ rentre**, on relie fond $a$ et côté tige $b$ à la sortie haute pression ; côté tige $a$ et fond $b$ à l'autre. On permute les circuits pour le mouvement inverse. Le sens à attribuer à chaque vérin se lit en projetant la vitesse de son attache mobile sur l'axe orienté dans le sens de l'allongement. La flèche de rotation et les orifices du document-réponse manquent : leur affectation sur la feuille n'est pas déterminable. En position de blocage, les conduites des vérins doivent être obturées.

**3.2. Modélisation des différents constituants**

### Q12
#### Solution

Un **modèle spatial** compatible avec les contacts annoncés comporte le pivot $(O,\vec y_1)$ entre 1 et 2 et, en parallèle, deux branches de vérin. On peut les décrire ainsi, pour $i=a,b$ :

$$1\xleftrightarrow{\text{pivot } \vec y_1}4i\xleftrightarrow{\text{pivot glissant axial}}3i\xleftrightarrow{\text{rotule}}2.$$

Le contact cylindrique avec arrêt axial est un pivot ; le contact sphérique est une rotule. On place, dans ce modèle, les centres des deux rotules aux attaches $A$ et $C$ de l'enceinte. Sans dispositif antirotation indiqué, le guidage tige-corps permet la translation et la rotation autour de l'axe du vérin. L'épure n'est pas nécessaire au calcul de mobilité, mais serait nécessaire pour vérifier le placement des symboles sur le dessin fourni aux candidats.

### Q13
#### Solution

La **mobilité utile** est la rotation $\beta$ ; les courses des vérins en dépendent. Il y a **deux mobilités internes**, une rotation axiale libre de tige par vérin. Avec 5 solides mobiles, le nombre d'inconnues statiques des liaisons vaut $5+2(5+4+3)=29$. D'où :

$$\boxed{h=29-6\times5+(1+2)=2}$$

Il y a **une condition de montage par vérin** : le centre de l'attache sur 2 doit appartenir au plan de débattement du vérin correspondant, normal à $\vec y_1$. C'est une concordance de cote suivant $\vec y_1$ entre les deux côtés de chaque attache, et non une obligation de transmettre un couple par la rotule.

### Q14
#### Solution

On note $\ell=OA=OC$, $D=S\ell$ et $\lambda=V_0/(2BD)$, coefficient de $\dot C_h$ dans (4), où $B$ est ici le paramètre de l'huile. Posons $P_b(p)=I_bp^2+f_bp+k_b$. Les équations à conditions initiales nulles sont :

$$\begin{aligned}
Q&=D\Omega_\beta+\lambda p C_h,\\
I_gp\Omega_\beta&=C_h+\Gamma\Omega_\alpha,\\
P_b(p)\alpha&=C_{\rm mer}-\Gamma\Omega_\beta,\\
\Omega_\alpha&=p\alpha.
\end{aligned}$$

Voici les blocs repérés **par leurs signaux**. Les indices $H_i$ de ce tableau sont locaux, le schéma numéroté étant absent.

| Bloc | Entrée → sortie | Fonction |
|---|---|---|
| $H_1$ | Débit excédentaire $Q-D\Omega_\beta$ → $C_h$ | $1/(\lambda p)$ |
| $H_2$ | Couple total de Cardan → $\Omega_\beta$ | $1/(I_gp)$ |
| $H_3$ | Vitesse d'un axe → terme de couple sur l'autre | $\Gamma$ ; signe $+$ vers le Cardan, $-$ vers le roulis aux sommateurs |
| $H_4$ | Couple résultant de roulis → $\Omega_\alpha$ | $p/P_b(p)$ |
| $H_5$ | $\Omega_\alpha$ → $\alpha$ | $1/p$ |
| $H_6$ | $\Omega_\beta$ → débit de déplacement | $D$ |

En amont, $Q=K_{\rm sv}I$. Si un bloc du bateau sort directement l'angle, il vaut $H_4H_5=1/P_b(p)$.

### Q15
#### Solution

Avec le repérage de Q14, posons $N=1+H_1H_2H_6$. L'élimination de $C_h$ donne :

$$N\Omega_\beta=H_1H_2Q+H_2H_3\Omega_\alpha.$$

En remplaçant $\Omega_\beta$ dans $\Omega_\alpha=H_4(C_{\rm mer}-H_3\Omega_\beta)$ et en posant $\Delta=N+H_2H_3^2H_4$, on obtient :

$$\Delta\alpha=H_4H_5N C_{\rm mer}-H_1H_2H_3H_4H_5Q.$$

Dans la disposition demandée $\alpha=H_b(K_{\rm sv}I-H_a C_{\rm mer})$ :

$$\boxed{H_b=-\frac{H_1H_2H_3H_4H_5}{\Delta}}$$

$$\boxed{H_a=\frac{N}{H_1H_2H_3}}$$

Les signes correspondent au débit orienté de (4). Pour la commande en courant, le sujet donne ensuite directement la polarité du produit $K_{\rm sv}H_b$.

### Q16
#### Solution

Le modèle retenu sur $]0;10\ \mathrm{rad\,s^{-1}}]$ est un **passe-bas du second ordre résonant** :

$$\boxed{G(p)=\frac{K}{1+2\xi p/\omega_0+(p/\omega_0)^2}}$$

Les signatures recherchées sont un plateau initial, un pic, puis une pente de $-40\ \mathrm{dB/décade}$ et une phase évoluant vers $-180^\circ$. Le plateau à $g_0$ dB donne $K=10^{g_0/20}$ pour le gain positif adopté. La phase $-90^\circ$ repère $\omega_0$ ; à cette pulsation, $\xi=K/(2\lvert G(j\omega_0)\rvert)$. Cette identification ne vaut que sur la bande étudiée.

### Q17
#### Solution

Le schéma à retour négatif est défini par les signaux suivants :

$$\begin{aligned}
\varepsilon&=\alpha_c-K_{\rm capt}\alpha,\\
I&=C(p)\varepsilon,\\
Q&=K_{\rm sv}I,\\
Q_e&=Q-H_a(p)C_{\rm mer},\\
\alpha&=H_b(p)Q_e.
\end{aligned}$$

**Entrée de commande :** $\alpha_c$. **Entrée perturbatrice :** $C_{\rm mer}$. Le retour de $\alpha$ par la centrale inertielle de gain $K_{\rm capt}=1$ aboutit à l'entrée négative du premier comparateur.

### Q18
#### Solution

Avec $C=K_p$ et $K=K_{\rm sv}K_b=2\ \mathrm{rad\,A^{-1}}$, le polynôme caractéristique en boucle fermée, rendu unitaire, est :

$$p^2+2\xi\omega_0p+\omega_0^2(1+KK_p).$$

Pour **tout gain proportionnel positif**, ses deux pôles ont une partie réelle strictement négative. Si « quelle que soit la valeur » inclut des gains signés, la condition exacte est **$1+KK_p>0$**, soit $K_p>-0{,}5\ \mathrm{A\,rad^{-1}}$ ; l'affirmation ne vaut pas sur tout $\mathbb R$.

### Q19
#### Solution

Sans perturbation, $\varepsilon=\alpha_c/(1+K_pG)$. Par le théorème de la valeur finale pour l'échelon demandé :

$$\boxed{\varepsilon_\infty=\frac{\alpha_{c0}}{1+KK_p}}$$

La condition sur l'erreur relative est $1/(1+KK_p)\leq0{,}05$, d'où :

$$\boxed{K_{p,\min}=\frac{19}{K}=9{,}5\ \mathrm{A\,rad^{-1}}}$$

### Q20
#### Solution

Pour $C(p)=K_p(1+a\tau p)/(1+\tau p)$, les cassures sont $\omega_z=1/(a\tau)$ puis $\omega_p=1/\tau$. Le gain asymptotique en dB est :

| Intervalle | Gain asymptotique | Pente |
|---|---|---|
| $\omega<\omega_z$ | $20\log_{10}K_p$ | 0 |
| $\omega_z<\omega<\omega_p$ | $20\log_{10}K_p+20\log_{10}(\omega/\omega_z)$ | $+20\ \mathrm{dB/décade}$ |
| $\omega>\omega_p$ | $20\log_{10}(aK_p)$ | 0 |

Le module réel raccorde progressivement les deux plateaux. La phase asymptotique en marches vaut successivement $0^\circ$, $+90^\circ$, $0^\circ$. Les courbes réelles sont définies par :

$$\begin{aligned}
\lvert C(j\omega)\rvert&=K_p\sqrt{\frac{1+(a\tau\omega)^2}{1+(\tau\omega)^2}},\\
\phi_C(\omega)&=\arctan(a\tau\omega)-\arctan(\tau\omega).
\end{aligned}$$

La phase réelle forme une bosse positive. Au centre logarithmique $\omega_* =1/(\sqrt a\,\tau)$ :

$$\boxed{\lvert C(j\omega_*)\rvert=K_p\sqrt a}$$

$$\boxed{\phi_C(\omega_*)=\phi_{\max}=\arcsin\left(\frac{a-1}{a+1}\right)}$$

### Q21
#### Solution

À $\omega_c=10\ \mathrm{rad\,s^{-1}}$, il faut $\arg(CG)=-120^\circ$. Le modèle donne, pour $r=\omega_c/\omega_0>1$ :

$$\arg G(j\omega_c)=-180^\circ+\arctan\left(\frac{2\xi r}{r^2-1}\right)\simeq-178{,}6^\circ.$$

En centrant l'avance sur la coupure, **$\phi_{\max}\simeq58{,}6^\circ$**, soit environ $60^\circ$ à la précision d'une lecture graphique. Les réglages se déduisent successivement de la phase, de $\omega_*=\omega_c$, puis du module unité de la FTBO :

$$\begin{aligned}
a&=\frac{1+\sin\phi_{\max}}{1-\sin\phi_{\max}},\\
\tau&=\frac{1}{\omega_c\sqrt a},\\
K_p&=\frac{1}{\sqrt a\,\lvert G(j\omega_c)\rvert}.
\end{aligned}$$

### Q22
#### Solution

Les deux régimes forcés ont la pulsation de la mer. Pour $n$ périodes entre deux maxima de même type aux instants $t_k$ et $t_{k+n}$ :

$$\boxed{\omega_{\rm mer}=\frac{2\pi n}{t_{k+n}-t_k}}$$

À cette pulsation, si la figure 10 donne $g_r$ dB, le rapport demandé vaut **$10^{g_r/20}\ \mathrm{rad/(N\,m)}$**. Sans stabilisateur, on lit $g_s$ dB sur le diagramme du bateau seul ou on calcule le module de Q9. L'amélioration correspond à un abaissement du gain là où la mer excite le roulis. Pour le même couple excitateur :

$$\boxed{\frac{A_{\rm avec}}{A_{\rm sans}}=10^{(g_r-g_s)/20}=\frac{(\alpha_{\max}-\alpha_{\min})_{\rm après}}{(\alpha_{\max}-\alpha_{\min})_{\rm avant}}}$$

On mesure de part et d'autre de $40\ \mathrm{s}$, hors transitoires. **$40\ \mathrm{s}$ est l'instant d'activation, pas la période.** Les instants des crêtes, leurs ordonnées et le niveau de la figure 10 manquent ; les valeurs numériques de cette comparaison ne sont pas déductibles.

## 4. Mise en œuvre du système

**4.1. Dimensionnement du volant d'inertie et de la motorisation**

### Q23
#### Solution

Sans pertes et sans autre rotation, la puissance mécanique vaut $C_{\rm mot}\omega_m$. Le théorème du moment dynamique sur l'axe du volant donne $C_{\rm mot}=C_3\dot\omega_m$. Le couple est constant, le départ se fait au repos :

$$\begin{aligned}
C_{\rm mot}&=\frac{P_{\max}}{\omega_{m,\max}}=2{,}0\ \mathrm{N\,m},\\
\dot\omega_m&=\frac{\omega_{m,\max}}{T_{\max}}=0{,}50\ \mathrm{rad\,s^{-2}},\\
C_3&=\frac{P_{\max}T_{\max}}{\omega_{m,\max}^2}=4{,}0\ \mathrm{kg\,m^2}.
\end{aligned}$$

Pour le cylindre plein, $C_3=MR^2/2$ avec $M=\rho\pi R^2 h$. Avec le choix $h=R/3$, on obtient $C_3=\rho\pi R^5/6$. Ainsi :

$$\boxed{R=\left(\frac{6C_3}{\rho\pi}\right)^{1/5}\simeq0{,}25\ \mathrm m}$$

$$\boxed{h=R/3\simeq0{,}083\ \mathrm m}$$

**4.2. Gestion du système**

### Q24
#### Solution

Les règles de remplissage déductibles sont les suivantes :

| Situation fonctionnelle | ONOFF | STAB | Autre indication |
|---|---|---|---|
| Écran initialisé, marche non demandée | Gris | Caché | Barre absente |
| Mise en vitesse, stabilisation non encore disponible | Bleu | Non accessible | Barre de progression pendant l'attente |
| Marche, stabilisation disponible mais non activée | Bleu | Visible, gris | Affichage du roulis dans le mode sélectionné |
| Marche avec stabilisation activée | Bleu | Visible, bleu | Affichage du roulis dans le mode sélectionné |

Chaque appui accepté sur AFF alterne cadran et courbe et inverse la couleur d'AFF. Il faut entourer les appuis impossibles, notamment **STAB lorsque le bouton est caché** ; ils ne changent pas l'état. Le chronogramme S1–S7 et le contenu graphique de l'annexe 4 manquent : les sept colonnes et les appuis datés ne peuvent pas être identifiés individuellement.

### Q25
#### Solution

**Une temporisation comptée depuis ONOFF n'est pas une mesure de vitesse.** Au redémarrage, il faut remplacer les passages fondés sur une montée depuis le repos par des passages conditionnés par le capteur de vitesse :

1. **Mise à disposition de STAB** : passer à « stabilisation disponible » dès que $\lvert\omega_{m,\rm mes}\rvert\geq\omega_{\rm stab}$, et pas seulement après une durée fixe.
2. **Achèvement de la mise en vitesse indiquée à l'utilisateur** : terminer l'attente ou la progression dès que $\lvert\omega_{m,\rm mes}\rvert\geq\omega_{\rm cible}$, au lieu d'attendre la durée nominale de lancement.

Ces gardes doivent être **testées dès le nouvel appui sur ONOFF** : l'entrée systématique dans un cycle complet d'attente est à supprimer si le seuil est déjà franchi. Sinon, la montée se poursuit depuis la vitesse résiduelle. Les deux passages sont désignés ici par leur fonction, les libellés des arcs et les valeurs de seuil de l'annexe 4 n'étant pas lisibles.

## Bilan

Sans action hydraulique, le couplage gyroscopique ajoute au roulis une raideur apparente $\Gamma^2/I_g$, sans ajouter de frottement. La commande hydraulique agit sur la vitesse de Cardan et donc sur le couple opposé aux vagues. Pour le modèle de commande adopté, le gain proportionnel minimal imposé par la précision est $9{,}5\ \mathrm{A\,rad^{-1}}$ ; le réglage en phase fixe ensuite la forme du correcteur. Le prédimensionnement conduit à un volant de rayon voisin de 25 cm et de hauteur voisine de 8,3 cm.
