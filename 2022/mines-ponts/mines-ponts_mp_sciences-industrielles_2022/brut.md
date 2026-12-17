# Mines-Ponts MP — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b814a41a8a717f49f1318bf7667c7912f487b471#diff-156b4067cddd6fc602feea1f5299aadc89710543e7efee1ceb0dc92abb2d084f) |

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, étudie la stabilisation en roulis d'un bateau à l'ancre. Un volant tourne à la vitesse $\omega_m$ dans une enceinte orientable. La commande hydraulique de l'orientation de l'enceinte permet d'agir sur le roulis sans modifier la consigne de vitesse du volant.

La partie 1 présente le dispositif. Les parties 2 à 4 portent respectivement sur le pupitre, le modèle mécanique et hydraulique, puis les performances de l'asservissement. On note $\alpha$ l'angle de roulis, $\beta$ l'angle de Cardan et $h=C_3\omega_m$ le moment cinétique axial dû à la rotation propre du volant.

## 2. Gestion du système

### Q1
#### Solution

AFF commute le cadran et la courbe indépendamment de la rotation du volant. Au démarrage du volant, ONOFF devient bleu et la barre apparaît. STAB apparaît en gris après 25 min de rotation, puis passe en bleu à l'activation de la stabilisation et en gris à sa désactivation. La barre disparaît après 35 min. L'arrêt du volant remet ONOFF en gris et masque STAB et la barre.

| Situation | Affichage | ONOFF | STAB | Barre visible |
|---|---|---|---|---|
| S1 | Courbe | Gris | Caché | Non |
| S2 | Courbe | Bleu | Caché | Oui |
| S3 | Courbe | Bleu | Gris | Oui |
| S4 | Courbe | Bleu | Bleu | Oui |
| S5 | Courbe | Bleu | Gris | Non |
| S6 | Cadran | Bleu | Bleu | Non |
| S7 | Cadran | Gris | Caché | Non |

**Appuis impossibles à entourer** : les deux appuis STAB alors que le bouton est caché, l'un avant l'apparition de STAB après 25 min de rotation et l'autre après l'arrêt du volant.

## 3. Modélisation du système de contrôle

**3.1. Architecture du système**

### Q2
#### Solution

| Repère | Constituant | Entrée | Sortie |
|---|---|---|---|
| 1 | Contrôleur électronique | Écart $\varepsilon$ | Courant $i$ |
| 2 | Servo-distributeur | Courant $i$ | Débit $q$ |
| 3 | Deux vérins hydrauliques | Alimentation hydraulique modulée | Efforts et translations des tiges |
| 4 | Structure articulée | Actions des tiges | Couple de commande et rotation de l'enceinte autour de l'axe de Cardan |
| 5 | Bateau | Couple gyroscopique et actions de la mer | Angle de roulis $\alpha$ |
| 6 | Centrale inertielle | Roulis du bateau | Mesure $\alpha_{\rm mes}$ renvoyée au comparateur |

Au sommateur, $\varepsilon=\alpha_c-\alpha_{\rm mes}$. Entre les blocs 4 et 5, le gyroscope transforme le mouvement de Cardan en couple de roulis.

**3.2. Modélisation de la chaîne d'énergie — Stabilisateur gyroscopique et bateau**

### Q3
#### Solution

Pour tracer les figures, placer le premier axe initial du tableau vers la droite, le second vers le haut et l'axe commun sortant de la feuille. L'angle positif se trace du premier axe initial vers son image dans le sens trigonométrique.

| Rotation | Axe commun | Premier vecteur tourné | Second vecteur tourné |
|---|---|---|---|
| $\alpha$, de 0 à 1 | $\vec x_0=\vec x_1$ | $\vec y_1=\cos\alpha\,\vec y_0+\sin\alpha\,\vec z_0$ | $\vec z_1=-\sin\alpha\,\vec y_0+\cos\alpha\,\vec z_0$ |
| $\beta$, de 1 à 2 | $\vec y_1=\vec y_2$ | $\vec z_2=\cos\beta\,\vec z_1+\sin\beta\,\vec x_1$ | $\vec x_2=-\sin\beta\,\vec z_1+\cos\beta\,\vec x_1$ |
| Rotation propre $\gamma$, de 2 à 3 | $\vec z_2=\vec z_3$ | $\vec x_3=\cos\gamma\,\vec x_2+\sin\gamma\,\vec y_2$ | $\vec y_3=-\sin\gamma\,\vec x_2+\cos\gamma\,\vec y_2$ |

On compose $\dot\alpha\,\vec x_1$, $\dot\beta\,\vec y_1$ et $\omega_m\vec z_2$. Comme $\vec x_1=\cos\beta\,\vec x_2+\sin\beta\,\vec z_2$, il vient

$$\boxed{\vec\Omega_{3/0}=\dot\alpha\cos\beta\,\vec x_2+\dot\beta\,\vec y_2+(\omega_m+\dot\alpha\sin\beta)\vec z_2}$$

### Q4
#### Solution

La répartition de masse du volant est de révolution autour de $(O,\vec z_2)$. Cet axe est principal ; dans le plan transverse, tous les diamètres sont équivalents. Les produits d'inertie sont donc nuls dans la base 2, et les deux moments transverses sont égaux :

$$[I(O,3)]_2=\begin{pmatrix}A_3&0&0\\0&A_3&0\\0&0&C_3\end{pmatrix}.$$

### Q5
#### Solution

| Solides reliés | Liaison |
|---|---|
| 0 et 1 | Pivot d'axe $(O,\vec x_0)$ |
| 1 et 2 | Pivot d'axe $(O,\vec y_1)$ |
| 2 et 3 | Pivot d'axe $(O,\vec z_2)$ |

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

Sa dérivée dans 0 est sa dérivée dans 2 augmentée de $\vec\Omega_{2/0}\times\vec\sigma_O$. La composante du produit vectoriel suivant $\vec y_2$ vaut

$$\begin{aligned}
(\vec\Omega_{2/0}\times\vec\sigma_O)\cdot\vec y_2
&=\dot\alpha\sin\beta\,A_3\dot\alpha\cos\beta
  -\dot\alpha\cos\beta\,C_3(\omega_m+\dot\alpha\sin\beta).
\end{aligned}$$

La projection du théorème donne

$$C_h=A_3\ddot\beta+(A_3-C_3)\dot\alpha^2\sin\beta\cos\beta-C_3\omega_m\dot\alpha\cos\beta.$$

Ainsi,

$$\boxed{A_3\ddot\beta=C_h+C_3\omega_m\dot\alpha\cos\beta+(C_3-A_3)\dot\alpha^2\sin\beta\cos\beta}$$

### Q7
#### Solution

Au premier ordre autour de la position droite au repos en roulis, $\cos\beta$ est remplacé par 1. Le terme en $\dot\alpha^2\sin\beta$ est d'ordre supérieur, alors que $\omega_m\dot\alpha$ est du premier ordre, la vitesse propre étant constante et grande devant $|\dot\alpha|$. D'où

$$\boxed{I_g\ddot\beta=C_h+h\dot\alpha}$$

avec $I_g=A_3$.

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

On a $\overrightarrow{OA}=e\vec z_2$ et $\overrightarrow{OB}=-L\vec x_1+d\vec z_1$. La fermeture $\overrightarrow{BA}=\overrightarrow{OA}-\overrightarrow{OB}$ donne

$$\lambda_a\vec x_{3a}=(L+e\sin\beta)\vec x_1+(e\cos\beta-d)\vec z_1.$$

Or $\vec x_{3a}=\cos\gamma_a\,\vec x_1-\sin\gamma_a\,\vec z_1$. La norme et les projections donnent

$$\boxed{\lambda_a=\sqrt{(L+e\sin\beta)^2+(d-e\cos\beta)^2}}$$

$$\boxed{\gamma_a=\arctan\!\left(\frac{d-e\cos\beta}{L+e\sin\beta}\right)}$$

sur la branche de la figure 8, où $\overrightarrow{BA}$ a une composante positive suivant $\vec x_1$.

### Q10
#### Solution

On isole le vérin $a$ complet, tige, corps et fluide, dans le modèle où poids et inertie du vérin sont négligés. Les efforts internes de pression ne figurent pas au bilan. Les deux actions extérieures retenues sont les glisseurs du bâti en $B$ et de l'enceinte en $A$, ce dernier de résultante $-\vec F_a$.

Dans le référentiel galiléen, les théorèmes de la résultante et du moment dynamiques se ramènent à l'équilibre. Les résultantes sont opposées. Le moment en $B$ impose $\overrightarrow{BA}\times\vec F_a=\vec 0$, donc la droite d'action est $(BA)$.

Avec le même isolement en $C,D$ pour le vérin $b$, on obtient, avec des scalaires algébriques :

$$\boxed{\begin{aligned}
\vec F_a&=F_a\vec x_{3a},\\
\vec F_b&=F_b\vec x_{3b}.
\end{aligned}}$$

### Q11
#### Solution

Les points d'application vérifient $\overrightarrow{OA}=e\vec z_2$ et $\overrightarrow{OC}=-e\vec z_2$. Le moment recherché est

$$C_h=(\overrightarrow{OA}\times\vec F_a+\overrightarrow{OC}\times\vec F_b)\cdot\vec y_1.$$

Comme $(\vec z_2\times\vec x_{3a})\cdot\vec y_1=\cos(\beta-\gamma_a)$, et de même pour $b$ :

$$\boxed{C_h=e\big[F_a\cos(\beta-\gamma_a)-F_b\cos(\beta-\gamma_b)\big]}$$

### Q12
#### Solution

Sur la figure 9, pour $|\beta|\leq45^\circ$, l'inclinaison $|\gamma_a|$ reste inférieure à environ $0{,}1\,\mathrm{rad}$. Par symétrie, $\gamma_b(\beta)=-\gamma_a(-\beta)$. Les deux tiges sont donc presque parallèles à $\vec x_1$. En prenant les deux inclinaisons nulles dans le résultat de Q11, on obtient

$$\boxed{C_h\simeq e(F_a-F_b)\cos\beta}.$$

Au voisinage de $\beta=0$, une linéarisation supplémentaire donne $C_h\simeq e(F_a-F_b)$.

### Q13
#### Solution

Posons $D_b(p)=I_b p^2+f_b p+k_b$ et $\chi=V_0/(2B_{\rm huile}Se)$, où $B_{\rm huile}$ désigne le coefficient de l'huile noté $B$ dans (3). Avec $Q=K_{sv}I$ et des conditions initiales nulles, les trois relations de Laplace sont

$$\begin{aligned}
Q&=Se\,\Omega_\beta+\chi p C_h,\\
I_g p\,\Omega_\beta&=C_h+h\Omega_\alpha,\\
D_b(p)\alpha&=C_{\rm mer}-h\Omega_\beta.
\end{aligned}$$

On isole les sorties indiquées sur le document-réponse, en utilisant $\Omega_\alpha=p\alpha$.

| Bloc | Entrée vers sortie | Transfert |
|---|---|---|
| $H_1$ | $Q-H_6\Omega_\beta\ \to C_h$ | $1/(\chi p)$ |
| $H_2$ | $C_h-H_3\Omega_\alpha\ \to\Omega_\beta$ | $1/(I_g p)$ |
| $H_3$ | Vitesse de roulis ou de Cardan vers le couple gyroscopique correspondant | $-h$ |
| $H_4$ | $C_{\rm mer}+H_3\Omega_\beta\ \to\Omega_\alpha$ | $p/D_b(p)$ |
| $H_5$ | $\Omega_\alpha\ \to\alpha$ | $1/p$ |
| $H_6$ | $\Omega_\beta\ \to$ débit dû au mouvement | $Se$ |

### Q14
#### Solution

Notons $D=1+H_1H_2H_6$. Les équations des sommateurs de Q13 donnent successivement

$$\begin{aligned}
D\Omega_\beta&=H_1H_2 Q-H_2H_3\Omega_\alpha,\\
(D+H_2H_3^2H_4)\Omega_\alpha&=H_4D C_{\rm mer}+H_1H_2H_3H_4 Q.
\end{aligned}$$

Avec $\alpha=H_5\Omega_\alpha$, on identifie les coefficients dans $\alpha=H_b(Q-H_a C_{\rm mer})$ :

$$\boxed{H_b=\frac{H_1H_2H_3H_4H_5}{1+H_1H_2H_6+H_2H_3^2H_4}}$$

$$\boxed{H_a=-\frac{1+H_1H_2H_6}{H_1H_2H_3}}$$

### Q15
#### Solution

Les oscillations amorties autour d'un plateau conduisent à proposer un second ordre sous-amorti sans zéro.

$$\boxed{G(p)=K_{sv}H_b(p)\simeq\frac{K_G}{1+2\xi p/\omega_0+p^2/\omega_0^2}}.$$

On trace le plateau à $\alpha_\infty\simeq1{,}8^\circ$, l'horizontale du premier maximum à $\alpha_{\max}\simeq3{,}1^\circ$ et la verticale de ce maximum à $t_p\simeq2{,}7\,\mathrm s$. Pour un échelon de $1\,\mathrm A$, on obtient

$$\begin{aligned}
K_G&\simeq1{,}8^\circ/\mathrm A\simeq3{,}1\times10^{-2}\,\mathrm{rad\,A^{-1}},\\
d_1&=\frac{\alpha_{\max}-\alpha_\infty}{\alpha_\infty}\simeq0{,}72,\\
\xi&=\frac{-\ln d_1}{\sqrt{\pi^2+(\ln d_1)^2}}\simeq0{,}10,\\
\omega_0&=\frac{\pi}{t_p\sqrt{1-\xi^2}}\simeq1{,}2\,\mathrm{rad\,s^{-1}}.
\end{aligned}$$

Pour la partie 4, l'énoncé impose $K_G=2\,\mathrm{rad\,A^{-1}}$.

## 4. Performances du système de contrôle

### Q16
#### Solution

Avec le gain positif adopté en partie 4, le retour unitaire négatif et $C_{\rm mer}=0$, le transfert consigne–écart est $1/(1+K_pG)$. Pour $K_p\geq0$, le dénominateur de boucle fermée est un polynôme du second degré à coefficients strictement positifs. La boucle fermée est donc stable. Pour un échelon d'amplitude $\alpha_{c0}$, le théorème de la valeur finale donne

$$\boxed{\varepsilon_\infty=\frac{\alpha_{c0}}{1+K_pK_G}}.$$

L'erreur relative doit être au plus égale à $0{,}05$, soit $K_pK_G\geq 19$. Avec $K_G=2\,\mathrm{rad\,A^{-1}}$ :

$$\boxed{K_{p,\min}=9{,}5\ \mathrm{A\,rad^{-1}}}$$

### Q17
#### Solution

Sur le diagramme de référence, la verticale à $10\,\mathrm{rad\,s^{-1}}$ coupe le gain vers $g_{10}\simeq-20\,\mathrm{dB}$. On relève donc le diagramme d'environ $20\,\mathrm{dB}$ pour amener cette intersection à $0\,\mathrm{dB}$. Avec $K_{p,\rm ref}=1\,\mathrm{A\,rad^{-1}}$, cela donne

$$\boxed{K_p=K_{p,\rm ref}\,10^{-g_{10}/20}\simeq10\,\mathrm{A\,rad^{-1}}}.$$

Sur la même verticale, la phase de la boucle se lit vers $-115^\circ$ et reste inchangée par le réglage de $K_p$. **La marge de phase vaut environ $180^\circ-115^\circ=65^\circ$**, légèrement au-dessus des $60^\circ$ visés.

### Q18
#### Solution

Pour une consigne nulle, $H_r=-H_aH_b/(1+C G)$ avec la convention de Q14. En régime sinusoïdal établi,

$$\boxed{\alpha(t)=C_0\lvert H_r(j\omega)\rvert\sin\big(\omega t+\arg H_r(j\omega)\big)}.$$

La figure 11 donne des gains d'environ $-111\,\mathrm{dB}$ et $-134\,\mathrm{dB}$. On divise le gain en décibels par 20 pour obtenir l'exposant du rapport d'amplitudes. En reprenant les données sans stabilisation du document-réponse :

| $\omega$ en $\mathrm{rad\,s^{-1}}$ | Rapport sans stabilisation | Rapport avec stabilisation | Phase sans stabilisation | Phase avec stabilisation |
|---|---|---|---|---|
| 1 | $10^{-90/20}$ | $\simeq10^{-111/20}$ | $-20^\circ$ | $\simeq-20^\circ$ |
| 10 | $10^{-135/20}$ | $\simeq10^{-134/20}$ | $-180^\circ$ | $\simeq-167^\circ$ |

Les rapports sont exprimés en $\mathrm{rad/(N\,m)}$. **À $1\,\mathrm{rad\,s^{-1}}$, l'amplitude du roulis est divisée par environ onze pour un même couple de houle. À $10\,\mathrm{rad\,s^{-1}}$, elle varie peu.**

### Q19
#### Solution

Si deux crêtes de même sens distantes de $n$ périodes sont relevées aux instants $t_1,t_2$ dans un régime établi, alors

$$\boxed{\omega_{\rm mer}=\frac{2\pi n}{t_2-t_1}}.$$

La figure 12 montre sept périodes entre les crêtes à environ $52$ et $96\,\mathrm s$, d'où $T_{\rm mer}\simeq44/7\,\mathrm s\simeq6{,}3\,\mathrm s$ et **$\omega_{\rm mer}\simeq1\,\mathrm{rad\,s^{-1}}$**.

On mesure ensuite les excursions crête à crête avant l'activation et après extinction du transitoire. Le rapport demandé est

$$\boxed{\rho=\frac{\alpha_{\max,\rm avec}-\alpha_{\min,\rm avec}}{\alpha_{\max,\rm sans}-\alpha_{\min,\rm sans}}}.$$

L'excursion crête à crête passe d'environ $67^\circ$ juste avant l'activation à environ $5{,}7^\circ$ en régime établi avec stabilisation. On obtient **$\rho\simeq0{,}085$**, soit une réduction d'environ 92 %.

## Bilan

Les termes $+h\dot\alpha$ dans l'équation de Cardan et $-h\dot\beta$ dans celle de roulis traduisent le couplage gyroscopique. Les vérins exploitent ce couplage en commandant l'enceinte. Le gain proportionnel minimal de précision est $9{,}5\,\mathrm{A\,rad^{-1}}$. L'avance de phase est centrée près de la coupure voulue. Dans la simulation à environ $1\,\mathrm{rad\,s^{-1}}$, l'activation laisse environ 8 à 9 % de l'amplitude de roulis initiale.
