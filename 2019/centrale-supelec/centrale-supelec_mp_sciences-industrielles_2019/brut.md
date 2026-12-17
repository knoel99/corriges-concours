# Centrale-Supélec MP — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve (4 h, calculatrice autorisée, 25 questions) porte sur la mise à l’eau d’un robot sous-marin d’ensouillage de câbles. Il faut distinguer trois vérifications : la capacité du portique à porter le ROV, l’atténuation du déplacement dû à la houle et la rapidité de mise en tension du câble. Les parties III et IV étudient respectivement une compensation passive hydropneumatique et une compensation active par treuil asservi.

Pour les applications numériques, on prend $g\simeq 10\ \mathrm{m\,s^{-2}}$, comme en fin de sujet, et $P_{\rm atm}\simeq 1\ \mathrm{bar}$. Les constructions graphiques sont décrites ci-dessous ; une valeur calculée n’est pas présentée comme une lecture de courbe.

## Partie I — Introduction

### I.A — Étude de l’effet de la houle sur les mouvements du ROV au début de l’étape 1

### Q1
#### Solution

Pour un transfert $B$ entre deux déplacements, le gain en régime sinusoïdal est $B_{\rm dB}(\omega)=20\log_{10}|B(j\omega)|$. Le rapport des amplitudes doit être strictement inférieur à $1/5$. Le seuil vaut donc

$$\boxed{20\log_{10}(1/5)=-13{,}98\ \mathrm{dB}\simeq -14\ \mathrm{dB}.}$$

### Q2
#### Solution

Sur la figure A, tracer les verticales $\omega=0{,}5$ et $\omega=1{,}7\ \mathrm{rad\,s^{-1}}$, puis l’horizontale à $-14\ \mathrm{dB}$. Dans cette bande, le domaine admissible est **sous** l’horizontale. La courbe du bateau ne reste pas dans ce domaine sur toute la bande : **le bateau seul ne satisfait pas Id 1.1**. Cette conclusion est explicitée en I.B ; l’extraction ne conserve pas le trait permettant de situer les franchissements.

### I.B — Conclusion

Une compensation du mouvement transmis par le bateau est nécessaire, indépendamment de la vérification de résistance du matériel de mise à l’eau.

## Partie II — Transfert du ROV : étude de l’actionneur de mise à l’eau

### Q3
#### Solution

Posons $\phi=\theta+\delta$. Le vecteur $\vec{\jmath}$ a pour composantes $(-\sin\phi,\cos\phi)$ dans la base du bateau. La fermeture $\overrightarrow{AB}=\overrightarrow{AC}+\overrightarrow{CB}$ donne

$$
\begin{aligned}
x\cos\psi&=\ell-r\sin\phi,\\
x\sin\psi&=r\cos\phi.
\end{aligned}
$$

La somme des carrés élimine $\psi$. Comme $x$ est une longueur,

$$\boxed{x(\theta)=\sqrt{\ell^2+r^2-2\ell r\sin(\theta+\delta)}.}$$

### Q4
#### Solution

Sur l’intervalle étudié, $\phi$ varie de $4^\circ$ à $69^\circ$. Le sinus y est croissant, donc $x$ décroît. La course nécessaire est

$$\boxed{c=\sqrt{\ell^2+r^2-2\ell r\sin(4^\circ)}-\sqrt{\ell^2+r^2-2\ell r\sin(69^\circ)}.}$$

Avec $\ell=6{,}300\ \mathrm m$ et $r=3{,}259\ \mathrm m$, les deux longueurs sont respectivement $6{,}888$ et $3{,}461\ \mathrm m$. Ainsi **$c\simeq 3{,}43\ \mathrm m$**.

### Q5
#### Solution

La boucle mécanique à câbler sur la figure B est la suivante :

| Solides à relier | Liaison |
|---|---|
| Bâti du bateau – bras du portique | Pivot en C, d’axe $\vec z_0$ |
| Bâti – corps du vérin | Articulation en A |
| Corps – tige du vérin | Guidage de la tige, translation commandée suivant $\vec u$ |
| Tige – bras du portique | Articulation en B |

A et B sont des pivots du mécanisme, assimilés à des rotules pour le calcul d’effort. **Le tambour, le trancannage et le câble ombilical non porteur n’interviennent pas dans cette chaîne.** Les deux vérins ne sont pas individualisés ; le snubber et le ROV interviennent dans l’étude statique par la charge en E, non par leur cinématique propre. Les ports des blocs de la figure B ne sont pas visibles dans l’extrait.

### Q6
#### Solution

Sur la figure 7, il faut soustraire la plus petite ordonnée du déplacement tige/corps à la plus grande, entre $-12^\circ$ et $53^\circ$. L’origine de ce déplacement n’affecte pas la différence. **L’écart attendu d’après la géométrie est d’environ $3\,400\ \mathrm{mm}$**, en accord à la précision graphique avec $3\,428\ \mathrm{mm}$ si la simulation reproduit la chaîne de Q3. Le trait de simulation n’est pas conservé pour une lecture indépendante.

### Q7
#### Solution

On isole le vérin équivalent entier. Son poids est négligé ; ses deux actions extérieures, aux rotules A et B, sont des forces. Par équilibre du vérin, elles sont opposées et portées par $(AB)$. Ainsi $\vec B_{\rm tige\to bras}=F\vec u$, où $F>0$ désigne une poussée.

On isole le bras. Le moment en C projeté sur $\vec z_0$ élimine la liaison pivot. On note $CE=h$ la longueur demandée en Q7, notée $d$ dans la ligne $\overrightarrow{CE}=d\vec y_1$ de l’extrait. Pour le chargement statique, l’équation de moment est

$$-rF\cos(\theta+\delta-\psi)+Mgh\sin\theta=0.$$

On obtient, pour le vérin équivalent avant majoration,

$$\boxed{\vec B_{\rm tige\to bras}=\frac{Mgh\sin\theta}{r\cos(\theta+\delta-\psi)}\,\vec u.}$$

### Q8
#### Solution

La majoration multiplie l’effort statique par deux ; le partage entre deux vérins identiques le divise par deux. **L’effort de dimensionnement par vérin a donc la valeur algébrique $F$ de Q7.**

D’après Q3, $\cos(\phi-\psi)=\ell\cos\phi/x$. Ainsi

$$F=\frac{Mgh}{r\ell}\frac{x\sin\theta}{\cos\phi}.$$

Cet effort croît sur l’intervalle : la dérivée de $x\sin\theta/\cos\phi$ a le signe de $x^2\cos\delta-\ell r\sin\theta\cos^2\phi$, positif car $x^2\geq\ell^2\cos^2\phi$ et $\ell\cos\delta>r$. Avec $h=9{,}2\ \mathrm m$ et $M=13\,000\ \mathrm{kg}$, on reconstitue les extrêmes de l’effort. En pression relative, chambre opposée au retour :

| Position | Effort par vérin | Surface sous pression | Pression nécessaire |
|---|---:|---|---:|
| $53^\circ$ | $+4{,}49\times10^5\ \mathrm N$ | Port A, $S_A=\pi D^2/4$ | $F/S_A\simeq 92\ \mathrm{bar}$ |
| $-12^\circ$ | $-8{,}36\times10^4\ \mathrm N$ | Port B, $S_B=\pi(D^2-d^2)/4$ | $\lvert F\rvert/S_B\simeq 35\ \mathrm{bar}$ |

**La pression théorique maximale, environ $92\ \mathrm{bar}$, est compatible avec les $200\ \mathrm{bar}$ disponibles.**

### Q9
#### Solution

La course requise, $3{,}43\ \mathrm m$, est inférieure aux $3{,}80\ \mathrm m$ disponibles. La pression maximale requise après majoration est inférieure à la capacité du groupe. **Le vérin convient pour les deux critères étudiés.**

## Partie III — Étude du système de compensation de houle PHC (Passiv Heave Compensator)

### Q10
#### Solution

Sur $\Sigma$ agissent le poids, les pressions d’huile et d’atmosphère de part et d’autre du piston, l’action de guidage, le frottement visqueux et les actions du câble. Les composantes verticales de traction sur la charge et sur la poulie mobile se compensent ; le brin entre poulies est horizontal. Le guidage parfait n’exerce pas d’effort suivant la translation et le frottement visqueux est nul au repos. Le ROV est hors de l’eau.

L’équilibre vertical s’écrit $A(P_{E0}-P_{\rm atm})-Mg=0$, d’où

$$\boxed{P_{E0}=P_{\rm atm}+\frac{Mg}{A}.}$$

### Q11
#### Solution

Avec la masse majorée $M=26\,000\ \mathrm{kg}$ et la pression absolue $P_{E0}=180\ \mathrm{bar}$ :

$$\boxed{A=\frac{Mg}{P_{E0}-P_{\rm atm}}\simeq\frac{260\,000}{179\times10^5}\ \mathrm{m^2}\simeq 0{,}0145\ \mathrm{m^2}.}$$

La valeur imposée pour la suite est $0{,}015\ \mathrm{m^2}$.

### Q12
#### Solution

La résultante dynamique verticale donne

$$M\ddot y_{\rm ROV}=A(p_E-P_{\rm atm})-Mg-c(\dot y_{\rm ROV}-\dot y_h).$$

En retranchant la relation d’équilibre :

$$\boxed{M\ddot y_{\rm ROV}+c(\dot y_{\rm ROV}-\dot y_h)=A\Delta p_E.}$$

Ainsi $\alpha=M$, $\beta=c$ et $\gamma=A$.

### Q13
#### Solution

Dans (III.1), négliger le stockage par compression de l’huile revient à écrire

$$A(\dot y_h-\dot y_{\rm ROV})=C_{qR}(\Delta p_E-\Delta p_G).$$

Posons $D_y=Y_h-Y_{\rm ROV}$. À conditions initiales nulles, le bilan de débit puis (III.2) donnent

$$
\begin{aligned}
\Delta P_E-\Delta P_G&=\frac{A}{C_{qR}}pD_y,\\
p\Delta P_G&=\frac{rP_{G0}A}{V_{G0}}pD_y .
\end{aligned}
$$

Par conséquent $\Delta P_E=K_1(1+\tau_1p)D_y$ avec

$$\boxed{K_1=\frac{rP_{G0}A}{V_{G0}}},\qquad
\boxed{\tau_1=\frac{V_{G0}}{rP_{G0}C_{qR}}}.$$

C’est le terme de débit $(V_E/K)\,\mathrm d\Delta p_E/\mathrm dt$ qui est négligé, non la variation de pression nécessaire à l’équilibre dynamique.

### Q14
#### Solution

Notons $k_h=\gamma K_1$ et $b_h=\beta+k_h\tau_1$. La substitution de (III.4) dans la transformée de (III.3) donne $\alpha p^2Y_{\rm ROV}=(k_h+b_hp)(Y_h-Y_{\rm ROV})$. D’où

$$\boxed{H(p)=\frac{k_h+b_hp}{k_h+b_hp+\alpha p^2}.}$$

En divisant par $k_h$, on identifie :

$$
\begin{aligned}
\omega_n&=\sqrt{\frac{\gamma K_1}{\alpha}},\\
\zeta&=\frac{\beta+\gamma K_1\tau_1}{2\sqrt{\alpha\gamma K_1}},\\
\tau&=\tau_1+\frac{\beta}{\gamma K_1}.
\end{aligned}
$$

Il en résulte $\tau\omega_n=2\zeta$.

### Q15
#### Solution

Le premier abaque peut être remplacé par le calcul du pic. Avec $u=(\omega/\omega_n)^2$ et $a=4\zeta^2$,

$$|H(j\omega)|^2=\frac{1+au}{(1-u)^2+au}.$$

Au maximum, la dérivée par rapport à $u$ s’annule, soit $2-2u_*-au_*^2=0$. En ce point, le module au carré vaut $1/(1-u_*^2)$. En l’égalant à $10^{3/10}$, on obtient $u_*=\sqrt{1-10^{-3/10}}$, puis

$$\boxed{\zeta=\sqrt{\frac{1-u_*}{2u_*^2}}\simeq 0{,}54.}$$

Soit $\lambda_*=\lambda(0{,}54)$ l’ordonnée à relever sur le **second** abaque de la figure 11. Les résultats déductibles sont

$$
\begin{aligned}
\omega_n&=0{,}7\,\lambda_*\ \mathrm{rad\,s^{-1}},\\
V_{G0}&=\frac{rA(Mg+P_{\rm atm}A)}{M(0{,}7\lambda_*)^2}
       \simeq \frac{0{,}410}{\lambda_*^2}\ \mathrm{m^3}.
\end{aligned}
$$

Le trait donnant $\lambda_*$ manque et aucune loi de cet abaque n’est fournie ; les deux dernières valeurs numériques absolues ne sont donc pas déterminées.

### Q16
#### Solution

**En vert**, placer le zéro à $\omega_z=1/\tau=\omega_n/(2\zeta)\simeq0{,}92\,\omega_n$ et la cassure du dénominateur à $\omega_n$. Tracer successivement :

- une horizontale à $0\ \mathrm{dB}$ jusqu’à $\omega_z$ ;
- une pente de $+20\ \mathrm{dB}$ par décade de $\omega_z$ à $\omega_n$ ;
- une pente de $-20\ \mathrm{dB}$ par décade au-delà de $\omega_n$.

**En bleu**, tracer $10\log_{10}[(1+au)/((1-u)^2+au)]$ avec les notations de Q15. La courbe part de $0\ \mathrm{dB}$, atteint **$+3\ \mathrm{dB}$** à $\omega=\sqrt{u_*}\,\omega_n\simeq0{,}84\,\omega_n$, recoupe $0\ \mathrm{dB}$ à $\sqrt{2}\,\omega_n$, puis rejoint l’asymptote descendante. Le placement absolu en abscisse dépend de la lecture manquante de Q15.

### Q17
#### Solution

Le produit en cascade vaut

$$\boxed{G(p)=H(p)B(p).}$$

**En rouge**, reporter à chaque pulsation l’ordonnée $G_{\rm dB}=B_{\rm dB}+H_{\rm dB}$. La courbe rouge est pratiquement confondue avec celle du bateau aux très basses pulsations, est $3\ \mathrm{dB}$ au-dessus au pic du PHC et la recoupe à $\sqrt{2}\,\omega_n$. Le trait de $B$ nécessaire au report point par point n’est pas visible sur la figure C extraite.

### Q18
#### Solution

Sur la figure 12, retenir les réglages $i$ tels que

$$\boxed{\max_{0{,}5\leq\omega\leq1{,}7}20\log_{10}|G_i(j\omega)|<-14\ \mathrm{dB}.}$$

Si plusieurs réglages satisfont le critère, on peut préférer parmi eux celui de plus faible encombrement en gaz. **Le volume seul n’établit pas l’atténuation** : le tableau 2 ne remplace pas les quatre courbes, dont les traits manquent. Le numéro du réglage admissible ne peut être certifié à partir de l’extrait.

## Partie IV — Étude du système actif de compensation de houle AHC (Active Heave Compensator)

### Q19
#### Solution

La masse du cylindre vaut $M_{\rm tamb}=\rho\pi L(R_{\max}^2-R_{\min}^2)$. Son moment d’inertie axial est

$$\boxed{I_{\rm tamb}=\tfrac12 M_{\rm tamb}(R_{\max}^2+R_{\min}^2)\simeq1{,}49\times10^4\ \mathrm{kg\,m^2}.}$$

C’est bien le produit par $L$, et non la division par $L$, qui intervient dans l’expression en fonction de $\rho$.

Le tambour et la poulie tournent à $k\dot\theta_m$ ; la charge a la vitesse $k(D_{\max}/2)\dot\theta_m$. En identifiant l’énergie cinétique totale à $\tfrac12 I_{\rm eq}\dot\theta_m^2$ :

$$\boxed{I_{\rm eq}=k^2\left[I_{\rm tamb}+J_{\rm poulie}+M_{\rm ROV}\left(\frac{D_{\max}}{2}\right)^2\right].}$$

Ainsi $I_{\rm eq}\simeq 2{,}56\times10^4\,k^2\ \mathrm{kg\,m^2}$, soit **$256\ \mathrm{kg\,m^2}$** pour la réduction $k=1/10$ figurant dans le modèle.

### Q20
#### Solution

On choisit la rotation positive dans le sens de la montée et on pose $R_e=D_{\max}/2$. Le réducteur parfait transmet à $E$ la puissance $C_m\dot\theta_m$. Le poids du ROV fournit $-M_{\rm ROV}gkR_e\dot\theta_m$. Les poids des éléments à centre fixe et les réactions des liaisons parfaites ont une puissance nulle ; les tractions du câble ne contribuent pas à la somme des puissances pour l’ensemble entraîné sans glissement.

Le théorème de l’énergie cinétique donne

$$I_{\rm eq}\dot\theta_m\ddot\theta_m=(C_m-M_{\rm ROV}gkR_e)\dot\theta_m.$$

Ainsi, en montée,

$$\boxed{C_m=I_{\rm eq}\ddot\theta_m+k\frac{D_{\max}}2M_{\rm ROV}g.}$$

### Q21
#### Solution

À conditions initiales nulles, $Q_p-Q_m=(V/\beta)pP_m$, puis $C_m=cP_m$. Le couple net $C_m-C_r$ après soustraction du couple résistant vaut $I_{\rm eq}p^2\Theta_m$. Enfin $Q_m=cp\Theta_m$. Les blocs sont donc :

| Bloc | Sortie / entrée | Transfert |
|---|---|---|
| $H_1$ | Pression / débit de compression | $\beta/(Vp)$ |
| $H_2$ | Couple moteur / pression | $c$ |
| $H_3$ | Angle moteur / couple net | $1/(I_{\rm eq}p^2)$ |
| $H_4$ | Débit moteur / angle moteur | $cp$ |

L’écart est $K_{\rm adapt}T_c-K_{\rm capt}T$ ; pour avoir $\varepsilon=K_{\rm capt}(T_c-T)$, il faut **$K_{\rm adapt}=K_{\rm capt}$**.

### Q22
#### Solution

Figure 16 : tracer les deux verticales à $0{,}5$ et $1{,}7\ \mathrm{rad\,s^{-1}}$ et l’horizontale à $-15\ \mathrm{dB}$. Garder les correcteurs dont le gain $20\log_{10}|T/F_{\rm pert}|$ reste **strictement inférieur** au seuil dans toute la bande, à consigne constante.

Figure D : pour une valeur finale de $130\,000\ \mathrm N$, tracer les horizontales à **$123\,500$ et $136\,500\ \mathrm N$**, ainsi que la verticale $t=3\ \mathrm s$. L’entrée **définitive** dans la bande à 5 % doit précéder cette verticale.

**Retenir l’intersection des deux sélections.** Les légendes subsistent mais pas les réponses tracées ; le numéro du correcteur et son temps de réponse ne sont pas lisibles dans l’extrait.

### Q23
#### Solution

Le ROV seul subit la traction ascendante du câble et son poids descendant. La projection du théorème de la résultante dynamique donne

$$\boxed{M_{\rm ROV}\Delta\ddot y(t)=T(t)-M_{\rm ROV}g.}$$

### Q24
#### Solution

Le poids $M_{\rm ROV}g=130\,000\ \mathrm N$ annule la composante constante de $T$. En intégrant deux fois la composante sinusoïdale de l’accélération, avec les constantes prescrites :

$$\boxed{\Delta y(t)=-\frac{5\,500}{M_{\rm ROV}\omega^2}\sin(\omega t).}$$

La pulsation vaut $\omega=2\pi/T_p\simeq0{,}661\ \mathrm{rad\,s^{-1}}$. L’amplitude vaut $5\,500/(13\,000\,\omega^2)\simeq0{,}97\ \mathrm m$. **Elle est inférieure à $1\ \mathrm m$ : Id 1.1 est respectée pour cet essai.**

## Partie V — Conclusion sur la problématique

### Q25
#### Solution

**Non.** L’essai à $5\ \mathrm m$ valide un point proche de $0{,}66\ \mathrm{rad\,s^{-1}}$, avec seulement quelques centimètres de marge. Il ne donne pas le maximum sur $[0{,}5;1{,}7]\ \mathrm{rad\,s^{-1}}$.

Il faut mesurer la houle et le déplacement absolu du ROV en régime établi lors d’un balayage de la bande à l’amplitude spécifiée. On peut aussi déduire le déplacement de la composante dynamique de tension par Q23 pour chaque excitation sinusoïdale. Un modèle fréquentiel recalé sur ces mesures permet de rechercher les pics entre points d’essai ; il faut tester en particulier les configurations les plus défavorables. **L’amplitude maximale, incertitude comprise, doit rester inférieure à $1\ \mathrm m$ sur toute la bande.**

## Bilan

Le portique exige environ $3{,}43\ \mathrm m$ de course et au plus $92\ \mathrm{bar}$ par vérin dans le modèle majoré. Le bateau seul est insuffisant. Pour le PHC, c’est le gain du produit *bateau × compensateur* qui décide de la conformité. Pour l’AHC, le rejet des perturbations de tension et la rapidité du suivi de consigne sont deux vérifications distinctes ; la mesure finale atteste une atténuation du déplacement suffisante à une seule pulsation.
