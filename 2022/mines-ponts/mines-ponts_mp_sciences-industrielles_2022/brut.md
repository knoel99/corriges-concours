# Mines-Ponts MP — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, étudie la stabilisation en roulis d'un bateau à l'ancre. Un volant tourne à la vitesse $\omega_m$ dans une enceinte orientable. La commande hydraulique de l'orientation de l'enceinte permet d'agir sur le roulis sans modifier la consigne de vitesse du volant.

La partie 1 présente le dispositif. Les parties 2 à 4 portent respectivement sur le pupitre, le modèle mécanique et hydraulique, puis les performances de l'asservissement. On note $\alpha$ l'angle de roulis, $\beta$ l'angle de Cardan et $h=C_3\omega_m$ le moment cinétique axial dû à la rotation propre du volant. Le document-réponse et les graduations des courbes ne figurent pas dans l'extrait ; les résultats qui exigent une lecture graphique sont distingués des résultats calculables.

## 2. Gestion du système

### Q1
#### Solution

Les règles exploitables pour remplir le chronogramme sont les suivantes :

| Événement ou état | Conséquence pour l'écran |
|---|---|
| Action « Initialiser écran » | Barre temporelle absente ; bouton STAB **caché**. |
| Appui accepté sur AFF | Permutation cadran/courbe et changement de couleur du bouton. |
| Appui accepté sur ONOFF | Commande de lancement ou d'arrêt de la rotation ; permutation gris/bleu. |
| Montée en vitesse | La barre de progression, lorsqu'elle est affichée, indique le temps restant avant la vitesse souhaitée. |
| Appui accepté sur STAB | Basculement de la commande de stabilisation ; permutation gris/bleu. |
| Tentative d'appui sur un bouton caché | **Appui impossible** ; aucun changement d'état dû à cet appui. |

La stabilisation nécessite une vitesse suffisante du volant. Pour chaque événement, il faut vérifier sa garde **avant** de modifier l'écran. La liste des événements S1 à S7 et les transitions détaillées de l'annexe 3 manquent : on ne peut affecter les couleurs à ces sept instants ni entourer des appuis datés.

## 3. Modélisation du système de contrôle

**3.1. Architecture du système**

### Q2
#### Solution

| Fonction ou constituant | Entrée | Sortie |
|---|---|---|
| Comparateur | Consigne et mesure de roulis | Écart $\varepsilon=\alpha_c-\alpha_{\rm mes}$ |
| Contrôleur électronique | Écart $\varepsilon$ | Courant $i$ |
| Servo-distributeur | Courant $i$ | Débit $q$ |
| Deux vérins hydrauliques | Alimentation hydraulique modulée | Efforts et translations des tiges |
| Structure articulée | Actions des tiges | Couple de commande et rotation de l'enceinte autour de l'axe de Cardan |
| Gyroscope | Rotation propre du volant et vitesse de Cardan | Couple gyroscopique de roulis |
| Bateau | Couple gyroscopique et actions de la mer | Angle de roulis $\alpha$ |
| Centrale inertielle | Roulis du bateau | Mesure $\alpha_{\rm mes}$ renvoyée au comparateur |

**3.2. Modélisation de la chaîne d'énergie — Stabilisateur gyroscopique et bateau**

### Q3
#### Solution

Les changements de base, orientés suivant la règle de la main droite, sont :

| Rotation | Axe commun | Premier vecteur tourné | Second vecteur tourné |
|---|---|---|---|
| $\alpha$, de 0 à 1 | $\vec x_0=\vec x_1$ | $\vec y_1=\cos\alpha\,\vec y_0+\sin\alpha\,\vec z_0$ | $\vec z_1=-\sin\alpha\,\vec y_0+\cos\alpha\,\vec z_0$ |
| $\beta$, de 1 à 2 | $\vec y_1=\vec y_2$ | $\vec z_2=\cos\beta\,\vec z_1+\sin\beta\,\vec x_1$ | $\vec x_2=-\sin\beta\,\vec z_1+\cos\beta\,\vec x_1$ |
| Rotation propre $\theta$, de 2 à 3 | $\vec z_2=\vec z_3$ | $\vec x_3=\cos\theta\,\vec x_2+\sin\theta\,\vec y_2$ | $\vec y_3=-\sin\theta\,\vec x_2+\cos\theta\,\vec y_2$ |

On compose $\dot\alpha\,\vec x_1$, $\dot\beta\,\vec y_1$ et $\omega_m\vec z_2$. Comme $\vec x_1=\cos\beta\,\vec x_2+\sin\beta\,\vec z_2$, il vient

$$\boxed{\vec\Omega_{3/0}=\dot\alpha\cos\beta\,\vec x_2+\dot\beta\,\vec y_2+(\omega_m+\dot\alpha\sin\beta)\vec z_2}$$

### Q4
#### Solution

La répartition de masse du volant est de révolution autour de $(O,\vec z_2)$. Cet axe est principal ; dans le plan transverse, tous les diamètres sont équivalents. Les produits d'inertie sont donc nuls dans la base 2, et les deux moments transverses sont égaux :

$$[I(O,3)]_2=\begin{pmatrix}A_3&0&0\\0&A_3&0\\0&0&C_3\end{pmatrix}.$$

### Q5
#### Solution

**Graphe des liaisons :** $0$ — pivot $(O,\vec x_0)$ — $1$ — pivot $(O,\vec y_1)$ — $2$ — pivot $(O,\vec z_2)$ — $3$.

Actions à ajouter aux réactions de liaison :

- Terre sur 1 : poids $-M_1g\vec z_0$ en $G_1$ ; Terre sur 3 : poids $-M_3g\vec z_0$ en $O$. La masse de 2 est négligée.
- Eau sur 1 : résultante $\vec R_{\rm eau}$ et moment $C_{\rm eau}\vec x_0$ en $O$.
- Modulateur entre 1 et 2 : résultante $\vec R_h$ et moment $C_h\vec y_1$ en $O$ sur 2 ; action opposée sur 1.
- Moteur entre 2 et 3 : couple $C_{\rm mot}\vec z_2$ sur 3 et couple opposé sur 2.

### Q6
#### Solution

On isole $\{2,3\}$ et on applique le théorème du moment dynamique en $O$, fixe dans le référentiel galiléen, en projection sur $\vec y_2$. Le moteur est intérieur au système. Le pivot parfait 1–2 ne transmet pas de moment suivant son axe. Le poids de 3 passe par $O$ et l'inertie de 2 est négligée. Le moment extérieur projeté se réduit donc à $C_h$.

D'après Q3 et Q4, le moment cinétique en $O$ vaut

$$\vec\sigma_O=A_3\dot\alpha\cos\beta\,\vec x_2+A_3\dot\beta\,\vec y_2+C_3(\omega_m+\dot\alpha\sin\beta)\vec z_2.$$

Sa dérivée dans 0 est sa dérivée dans 2 augmentée de $\vec\Omega_{2/0}\times\vec\sigma_O$. La projection donne

$$C_h=A_3\ddot\beta+(A_3-C_3)\dot\alpha^2\sin\beta\cos\beta-C_3\omega_m\dot\alpha\cos\beta.$$

Ainsi,

$$\boxed{A_3\ddot\beta=C_h+C_3\omega_m\dot\alpha\cos\beta+(C_3-A_3)\dot\alpha^2\sin\beta\cos\beta}$$

### Q7
#### Solution

Au premier ordre autour de la position droite au repos en roulis, $\cos\beta$ est remplacé par 1. Le terme en $\dot\alpha^2\sin\beta$ est d'ordre supérieur, alors que $\omega_m\dot\alpha$ est du premier ordre, la vitesse propre étant constante et grande devant $|\dot\alpha|$. D'où

$$\boxed{I_g\ddot\beta=C_h+h\dot\alpha},\qquad I_g=A_3.$$

### Q8
#### Solution

Avec $C_h=0$ et des conditions initiales nulles, (1) donne $I_g\dot\beta=h\alpha$. En reportant dans (2) :

$$I_b\ddot\alpha+f_b\dot\alpha+\left(k_b+\frac{h^2}{I_g}\right)\alpha=C_{\rm mer}.$$

D'où la fonction de transfert, avec le terme constant noté $K$, le coefficient de $p$ noté $A$ et celui de $p^2$ noté $B$ :

$$\boxed{H(p)=\frac{1}{k_b+h^2/I_g+f_b p+I_b p^2}}$$

$$\begin{aligned}
K&=k_b+\frac{(C_3\omega_m)^2}{I_g},\\
A&=f_b,\\
B&=I_b.
\end{aligned}$$

**La fonction de transfert est stable** : son dénominateur de degré deux a ses trois coefficients strictement positifs pour une coque avec frottement visqueux et rappel positif.

**Modélisation de la structure articulée**

### Q9
#### Solution

Notons $L$ le rayon $OA$, et $e,d$ les cotes définies par $\overrightarrow{OB}=-e\vec x_1+d\vec z_1$. La fermeture $\overrightarrow{BA}=\overrightarrow{OA}-\overrightarrow{OB}$ donne

$$\lambda_a\vec x_{3a}=(e+L\sin\beta)\vec x_1+(L\cos\beta-d)\vec z_1.$$

Or $\vec x_{3a}=\cos\theta_a\,\vec x_1-\sin\theta_a\,\vec z_1$. En prenant la norme puis en identifiant la direction :

$$\boxed{\lambda_a=\sqrt{(e+L\sin\beta)^2+(d-L\cos\beta)^2}}$$

$$\boxed{\theta_a=\operatorname{atan2}(d-L\cos\beta,\ e+L\sin\beta)}$$

### Q10
#### Solution

On isole le vérin $a$ complet, tige, corps et fluide, dans le modèle où poids et inertie du vérin sont négligés. Les efforts internes de pression ne figurent pas au bilan. Les deux actions extérieures retenues sont les glisseurs du bâti en $B$ et de l'enceinte en $A$, ce dernier de résultante $-\vec F_a$. L'équilibre des résultantes les rend opposés ; l'équilibre des moments en $B$ impose $\overrightarrow{BA}\times\vec F_a=\vec 0$. La droite d'action est donc $(BA)$.

Avec le même isolement en $C,D$ pour le vérin $b$, on obtient, avec des scalaires algébriques :

$$\boxed{\vec F_a=F_a\vec x_{3a}},\qquad \boxed{\vec F_b=F_b\vec x_{3b}}.$$

### Q11
#### Solution

Les points d'application vérifient $\overrightarrow{OA}=L\vec z_2$ et $\overrightarrow{OC}=-L\vec z_2$. Le moment recherché est

$$C_h=(\overrightarrow{OA}\times\vec F_a+\overrightarrow{OC}\times\vec F_b)\cdot\vec y_1.$$

Comme $(\vec z_2\times\vec x_{3a})\cdot\vec y_1=\cos(\beta-\theta_a)$, et de même pour $b$ :

$$\boxed{C_h=L\big[F_a\cos(\beta-\theta_a)-F_b\cos(\beta-\theta_b)\big]}$$

### Q12
#### Solution

L'hypothèse à contrôler sur la figure 9 est celle de vérins peu inclinés par rapport à $\vec x_1$ : $\theta_a\simeq 0$ et, par symétrie, $\theta_b(\beta)=-\theta_a(-\beta)\simeq 0$. Sous cette hypothèse,

$$\boxed{C_h\simeq L(F_a-F_b)\cos\beta}.$$

Si l'on linéarise en outre la géométrie au voisinage de $\beta=0$, le bras de levier devient $L$ et $C_h\simeq L(F_a-F_b)$. Cette dernière simplification ne résulte pas de la seule petitesse des angles des vérins. Les ordonnées de la figure 9 ne permettent pas, dans l'extrait, de chiffrer l'inclinaison maximale.

### Q13
#### Solution

Posons $D_b(p)=I_b p^2+f_b p+k_b$. Notons $\chi=V_0/(2B_{\rm huile}SL)$ le coefficient de $\dot C_h$ dans (3), où $B_{\rm huile}$ désigne le coefficient de l'huile noté $B$ dans cette équation. Avec $Q=K_{sv}I$, les trois relations de Laplace sont

$$\begin{aligned}
Q&=SL\,\Omega_\beta+\chi p C_h,\\
I_g p\,\Omega_\beta&=C_h+h\Omega_\alpha,\\
D_b(p)\alpha&=C_{\rm mer}-h\Omega_\beta.
\end{aligned}$$

Le dessin numéroté du document-réponse manque. Voici un **repérage local par entrées et sorties**, réutilisé en Q14 ; les deux occurrences du gain gyroscopique sont distinguées.

| Bloc local | Entrée vers sortie | Transfert |
|---|---|---|
| $H_1$ | $Q-H_6\Omega_\beta\ \to C_h$ | $1/(\chi p)$ |
| $H_2$ | $C_h+H_7\Omega_\alpha\ \to\Omega_\beta$ | $1/(I_g p)$ |
| $H_3$ | $\Omega_\beta\ \to$ couple retranché au couple de mer | $h$ |
| $H_4$ | $C_{\rm mer}-H_3\Omega_\beta\ \to\Omega_\alpha$ | $p/D_b(p)$ |
| $H_5$ | $\Omega_\alpha\ \to\alpha$ | $1/p$ |
| $H_6$ | $\Omega_\beta\ \to$ débit dû au mouvement | $SL$ |
| $H_7$ | $\Omega_\alpha\ \to$ couple ajouté à $C_h$ | $h$ |

### Q14
#### Solution

Notons $D=1+H_1H_2H_6$. Les équations des sommateurs de Q13 donnent successivement

$$\begin{aligned}
D\Omega_\beta&=H_1H_2 Q+H_2H_7\Omega_\alpha,\\
(D+H_2H_3H_4H_7)\Omega_\alpha&=H_4D C_{\rm mer}-H_1H_2H_3H_4 Q.
\end{aligned}$$

Avec $\alpha=H_5\Omega_\alpha$, on identifie les coefficients dans $\alpha=H_b(Q-H_a C_{\rm mer})$ :

$$\boxed{H_b=-\frac{H_1H_2H_3H_4H_5}{1+H_1H_2H_6+H_2H_3H_4H_7}}$$

$$\boxed{H_a=\frac{1+H_1H_2H_6}{H_1H_2H_3}}$$

Le signe écrit dans $H_b$ correspond aux blocs du tableau : dans (2), c'est $h\Omega_\beta$ qui est **retranché** à $C_{\rm mer}$.

### Q15
#### Solution

Le modèle de comportement retenu dans la suite est un second ordre sans zéro :

$$\boxed{G(p)=K_{sv}H_b(p)\simeq\frac{K_G}{1+2\xi p/\omega_0+p^2/\omega_0^2}}.$$

Pour un échelon de courant $\Delta i=1\,\mathrm A$, $K_G=\Delta\alpha_\infty/\Delta i$. **La valeur adoptée ensuite par l'énoncé est $K_G=2\,\mathrm{rad\,A^{-1}}$.** Si la réponse présente un dépassement, on trace le plateau et on relève le dépassement relatif $d_1$ ainsi que le temps $t_p$ du premier pic compté depuis l'échelon :

$$\begin{aligned}
\xi&=\frac{-\ln d_1}{\sqrt{\pi^2+(\ln d_1)^2}},\\
\omega_0&=\frac{\pi}{t_p\sqrt{1-\xi^2}}.
\end{aligned}$$

On peut aussi mesurer le temps de réponse à 5 % et exploiter l'abaque de $\omega_0 t_{5\%}$ pour l'amortissement identifié. **La courbe indicielle manque : $\xi$ et $\omega_0$ ne sont pas identifiables numériquement sur l'extrait.**

## 4. Performances du système de contrôle

### Q16
#### Solution

Avec le gain positif adopté en partie 4, le retour unitaire négatif et $C_{\rm mer}=0$, le transfert consigne–écart est $1/(1+K_pG)$. Pour un échelon d'amplitude $\alpha_{c0}$ et une boucle fermée stable, le théorème de la valeur finale donne

$$\boxed{\varepsilon_\infty=\frac{\alpha_{c0}}{1+K_pK_G}}.$$

L'erreur relative doit être au plus égale à $0{,}05$, soit $K_pK_G\geq 19$. Avec $K_G=2\,\mathrm{rad\,A^{-1}}$ :

$$\boxed{K_{p,\min}=9{,}5\ \mathrm{A\,rad^{-1}}}$$

### Q17
#### Solution

Soit $g_{10}$ le gain en dB de la FTBO tracée pour $K_{p,\rm ref}=1\,\mathrm{A\,rad^{-1}}$, lu à $10\,\mathrm{rad\,s^{-1}}$. La translation verticale nécessaire est de $-g_{10}$ dB :

$$\boxed{K_p=K_{p,\rm ref}\,10^{-g_{10}/20}}.$$

La phase ne change pas lors de cette translation. À la coupure, il faut lire $-120^\circ$ pour une marge de $60^\circ$. L'avance de phase du correcteur à la pulsation imposée vaut

$$\varphi_{\rm av}=\arctan(3{,}78)-\arctan(0{,}27)\simeq 60^\circ.$$

La phase du second ordre stable étant supérieure à $-180^\circ$, la marge est au moins d'environ $60^\circ$ ; elle est voisine de $60^\circ$ si la phase du procédé est proche de $-180^\circ$ à cette pulsation. **Le niveau $g_{10}$ et la vérification graphique de la valeur de la marge manquent avec le diagramme du document-réponse.**

### Q18
#### Solution

Pour une consigne nulle, $H_r=-H_aH_b/(1+C G)$ avec la convention de Q14. En régime sinusoïdal établi,

$$\boxed{\alpha(t)=C_0\lvert H_r(j\omega)\rvert\sin\big(\omega t+\arg H_r(j\omega)\big)}.$$

Soient $m_\omega$ l'exposant décimal du module exprimé en $\mathrm{rad/(N\,m)}$ et $\varphi_\omega$ la phase lue sur la figure 11. Les cases à remplir sont :

| $\omega$ en $\mathrm{rad\,s^{-1}}$ | Amplitude de roulis / amplitude de couple, en $\mathrm{rad/(N\,m)}$ | Déphasage |
|---|---|---|
| 1 | $10^{m_1}$ | $\varphi_1$ |
| 10 | $10^{m_{10}}$ | $\varphi_{10}$ |

Sur un axe de module directement gradué en puissances de dix, on lit directement $10^{m_\omega}$ ; sur un axe en dB, on divise le gain en dB par 20 pour obtenir $m_\omega$. **L'intérêt recherché est un roulis d'amplitude plus faible pour un même couple de houle.** Les courbes et les valeurs comparatives du document-réponse ne sont pas lisibles : la comparaison chiffrée aux deux pulsations n'est pas possible.

### Q19
#### Solution

Si deux crêtes de même sens distantes de $n$ périodes sont relevées aux instants $t_1,t_2$ dans un régime établi, alors

$$\boxed{\omega_{\rm mer}=\frac{2\pi n}{t_2-t_1}}.$$

On mesure ensuite les excursions crête à crête avant l'activation et après extinction du transitoire. Le rapport demandé est

$$\boxed{\rho=\frac{\alpha_{\max,\rm avec}-\alpha_{\min,\rm avec}}{\alpha_{\max,\rm sans}-\alpha_{\min,\rm sans}}}.$$

Une valeur $\rho<1$ signifie une réduction de l'amplitude de $100(1-\rho)\,\%$. **Les 40 s datent l'activation, non une période.** Sans les abscisses et les ordonnées de la figure 12, ni $\omega_{\rm mer}$ ni $\rho$ ne peuvent être chiffrés.

## Bilan

Les termes $+h\dot\alpha$ dans l'équation de Cardan et $-h\dot\beta$ dans celle de roulis traduisent le couplage gyroscopique. Les vérins exploitent ce couplage en commandant l'enceinte. Le gain proportionnel minimal de précision est $9{,}5\,\mathrm{A\,rad^{-1}}$ ; l'avance de phase est centrée près de la coupure voulue. La validation expérimentale de l'atténuation nécessite les amplitudes avant et après activation, absentes du texte extrait.
