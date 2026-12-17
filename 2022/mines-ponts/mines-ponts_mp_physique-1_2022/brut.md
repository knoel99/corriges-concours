# Mines-Ponts MP — Physique 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b657e742a9830340ba23e43ec229ed6f5deeb39c#diff-268894f8e69cf8a6fb91ee7a9bd0e9a3bf5b2addebfe60dbc1ece9d1a4903ef4) |

## Présentation du sujet

L'épreuve étudie la mesure d'une vitesse d'écoulement par les échanges thermiques d'un fil métallique. La partie I établit le profil stationnaire de température et relie la résistance du fil à la vitesse. La partie II exploite une impulsion de chauffage : on mesure soit le refroidissement de l'émetteur, soit le retard du signal sur un récepteur en aval.

On note $S_w=\pi d_w^2/4$ la section droite du fil et $p_w=\pi d_w$ son périmètre. Les conductivités thermiques du fil et du fluide sont respectivement $\lambda_w$ et $\lambda_f$.

## Partie I — Étude énergétique de l’anémomètre

### I.A — Bilan d’énergie dans le fil chaud

### Q1
#### Solution

La loi d'Ohm locale s'écrit $\vec j=\sigma_w\vec E$. La densité de courant $\vec j$ s'exprime en $\mathrm{A\,m^{-2}}$. Le champ électrique $\vec E$ s'exprime en $\mathrm{V\,m^{-1}}$.

La conductivité électrique $\sigma_w$ s'exprime en $\mathrm{S\,m^{-1}}$. La résistivité $\rho_w=1/\sigma_w$ s'exprime en $\Omega\,\mathrm m$.

Pour un fil homogène parcouru axialement par un courant de densité uniforme, $I=jS_w$ et la chute de tension vaut $U=EL_w$. Par conséquent,

$$\boxed{R_w=\frac{4\rho_w L_w}{\pi d_w^2}}$$

La puissance Joule totale est $P_j=R_wI^2$, soit

$$\boxed{P_j=\frac{4\rho_w L_w I^2}{\pi d_w^2}}$$

La puissance volumique est $P_v=\vec j\cdot\vec E=\rho_w j^2$, d'où

$$\boxed{P_v=\frac{16\rho_w I^2}{\pi^2d_w^4}}$$

### Q2
#### Solution

La loi de Fourier est $\vec j_q=-\lambda_w\nabla T$. Le vecteur $\vec j_q$ est la densité de flux thermique en $\mathrm{W\,m^{-2}}$.

Le gradient de température $\nabla T$ s'exprime en $\mathrm{K\,m^{-1}}$. La conductivité thermique $\lambda_w$ s'exprime en $\mathrm{W\,m^{-1}\,K^{-1}}$. C'est une loi phénoménologique, établie à partir d'observations macroscopiques. Le flux est proportionnel au gradient et dirigé vers les régions froides.

La température étant uniforme sur chaque section, elle ne dépend spatialement que de $x$ et le flux conductif est axial. Sa puissance orientée vers les $x$ croissants est $\Phi(x)=-\lambda_w S_w\partial_xT$. En conduction seule, sans source, la tranche de longueur $\mathrm dx$ reçoit $\Phi(x)-\Phi(x+\mathrm dx)$. Le bilan, pour des propriétés constantes, donne

$$\boxed{\mu_wc_w\,\partial_t T=\lambda_w\,\partial_x^2T}$$

### Q3
#### Solution

La loi de Newton donne $[h]=\mathrm{W\,m^{-2}\,K^{-1}}$. Lorsque $V$ augmente, le fluide échauffé au voisinage du fil est renouvelé plus vite : **$h$ augmente**. Pour un même écart de température, la puissance évacuée augmente. À courant imposé, dans le régime de fonctionnement considéré, **le fil atteint donc une température plus basse**, sauf aux extrémités dont la température est imposée.

### Q4
#### Solution

À la puissance conductive nette $-\partial_x\Phi\,\mathrm dx$ s'ajoutent la production Joule $P_v S_w\,\mathrm dx$ et la perte latérale $h p_w(T_w-T_f)\,\mathrm dx$, cette dernière étant à retrancher. L'accumulation vaut $\mu_wc_w S_w\,\mathrm dx\,\partial_tT_w$. Après division par le volume de la tranche :

$$\boxed{\mu_wc_w\,\partial_tT_w=\lambda_w\,\partial_x^2T_w+\frac{\rho_w I^2}{S_w^2}-\frac{4h}{d_w}(T_w-T_f)}$$

En régime permanent, le membre de gauche est nul.

### Q5
#### Solution

On pose $T_1=T_w-T_f$ et on remplace $\rho_w$ par $\rho_f(1+\alpha T_1)$ dans le bilan stationnaire. En divisant par $\lambda_w$, on obtient $T_1''+K_1T_1+K_2=0$, avec

$$\boxed{K_2=\frac{16\rho_f I^2}{\lambda_w\pi^2d_w^4}}$$

$$\boxed{K_1=\alpha K_2-\frac{4h}{\lambda_w d_w}}$$

On a bien $\alpha K_2=K_1+4h/(\lambda_wd_w)$. La condition cherchée est

$$\boxed{K_1<0\ \Longleftrightarrow\ h>\frac{4\alpha\rho_f I^2}{\pi^2d_w^3}}$$

### Q6
#### Solution

Une résistance thermique relie la chute de température à la puissance thermique qui la traverse : $\Delta T=R_{\mathrm{th}}\dot Q$, avec $R_{\mathrm{th}}$ en $\mathrm{K\,W^{-1}}$. Un contact parfait n'occasionne pas de saut de température pour un flux fini. Ainsi $T_w(-L_w/2)=T_w(L_w/2)=T_f$.

Avec $K_1=-1/\ell_c^2$, la solution générale est

$$T_1(x)=K_2\ell_c^2+a\cosh(x/\ell_c)+b\sinh(x/\ell_c).$$

Le problème est symétrique par rapport au centre, d'où $b=0$. En posant $k=L_w/(2\ell_c)$, la condition à droite donne $a=-K_2\ell_c^2/\cosh k$. Ainsi,

$$\boxed{T_w(x)=T_f+K_2\ell_c^2\left[1-\frac{\cosh(x/\ell_c)}{\cosh k}\right]}$$

### Q7
#### Solution

À l'extrémité droite, $T_w'(L_w/2)=-K_2\ell_c\tanh k$. La gaine droite reçoit $-\lambda_wS_w T_w'(L_w/2)$ et la gauche reçoit la même puissance par symétrie. Au total :

$$\boxed{\dot Q_g=\frac{\pi d_w^2}{2}\lambda_w K_2\ell_c\tanh k}$$

### Q8
#### Solution

On intègre le profil de Q6 sur la longueur du fil. L'intégrale de $\cosh(x/\ell_c)$ entre les extrémités vaut $2\ell_c\sinh k$. Il vient

$$\boxed{\langle T_w\rangle=T_f+K_2\ell_c^2\left[1-\frac{2\ell_c}{L_w}\tanh\left(\frac{L_w}{2\ell_c}\right)\right]}$$

Le coefficient qui multiplie la tangente hyperbolique est donc $\boxed{\Lambda=2\ell_c/L_w}$.

### Q9
#### Solution

Le maximum se situe en $x=0$, où le cosinus hyperbolique est minimal. D'après Q6 et Q8,

$$\xi=\frac{1-1/\cosh k}{1-\tanh k/k}.$$

Ici $\ell_c=30d_w=0{,}15\,\mathrm{mm}$, donc $k=4$. On peut prendre $\tanh 4\simeq1$ et $1/\cosh4\simeq2e^{-4}\simeq0{,}037$. Ainsi,

$$\boxed{\xi\simeq1{,}3}$$

Sur la figure 2, on lit au centre $f(0)\simeq 1{,}4$ pour $k=2$. Pour $k=5$, on lit environ $1{,}2$. Le résultat pour $k=4$ se situe bien entre ces deux valeurs. La surchauffe maximale dépasse d'environ 30 % la surchauffe moyenne, signe que le refroidissement aux extrémités est encore sensible.

### I.B — Puissance thermique cédée au fluide

### Q10
#### Solution

D'après Q6 et Q8, la fonction représentée sur la figure 2 est

$$f(y)=\frac{1-\cosh(2ky)/\cosh k}{1-\tanh k/k}.$$

Les profils sont pairs, nuls en $y=\pm1/2$, maximaux au centre et de moyenne égale à 1. La courbe à $k=0{,}1$ est proche de la parabole limite $\tfrac32(1-4y^2)$. De $k=2$ à $k=5$, le sommet s'aplatit. Pour $k=20$, le profil présente un large plateau et la chute de température se concentre près des gaines.

Un fil est **thermiquement long** lorsque $k\gg1$, soit $L_w\gg2\ell_c$. Sauf à une distance de l'ordre de $\ell_c$ des extrémités, on peut alors prendre

$$\boxed{T_w(x)\simeq\langle T_w\rangle\simeq T_f+K_2\ell_c^2}$$

### Q11
#### Solution

Les tranches du fil sont électriquement en série. Avec $R_f=\rho_fL_w/S_w$, l'intégration de $\mathrm dR=\rho_w(x)\,\mathrm dx/S_w$ donne

$$\boxed{R_{w,\infty}=R_f\left[1+\alpha(\langle T_w\rangle-T_f)\right]}$$

En raison de la loi affine de résistivité, la relation avec la température **moyenne** est même exacte sans uniformité longitudinale.

### Q12
#### Solution

En régime permanent, $\dot Q_j=\dot Q_f+\dot Q_g$. Si les pertes vers les gaines sont négligeables, la puissance Joule $I^2R_{w,\infty}$ est évacuée par la surface latérale du fil :

$$\boxed{\dot Q_j\simeq h\pi d_w L_w(\langle T_w\rangle-T_f)}$$

Du côté électrique, la même puissance est $I^2R_f[1+\alpha(\langle T_w\rangle-T_f)]$.

### Q13
#### Solution

La viscosité dynamique a pour unité $\mathrm{Pa\,s}=\mathrm{kg\,m^{-1}\,s^{-1}}$, qui est aussi celle de $\mu_fVd_w$. **Le nombre de Reynolds est sans dimension.** Il compare le transport de quantité de mouvement par l'écoulement à sa diffusion visqueuse.

### Q14
#### Solution

Le produit $hd_w$ a la même unité que la conductivité thermique $\lambda_f$. **Le nombre de Nusselt est sans dimension.** Il compare le flux surfacique effectivement échangé, $h\Delta T$, à l'échelle du flux par conduction seule dans le fluide sur la distance $d_w$, soit $\lambda_f\Delta T/d_w$.

À fluide et diamètre fixés, **$\mathrm{Nu}$ augmente avec $V$**, comme $h$.

### Q15
#### Solution

D'après Q5,

$$\frac{4h\ell_c^2}{\lambda_wd_w}=1+\alpha K_2\ell_c^2.$$

Pour un fil long, Q8 donne $K_2\ell_c^2\simeq\langle T_w\rangle-T_f$. Le membre de droite s'identifie donc à $R_{w,\infty}/R_f$ au même degré d'approximation. En remplaçant $h$ par $\lambda_f\mathrm{Nu}/d_w$ :

$$\ell_c^2\simeq\frac{d_w^2}{4}\frac{1}{\mathrm{Nu}}\frac{\lambda_w}{\lambda_f}\frac{R_{w,\infty}}{R_f}.$$

Avec $\theta=\mathrm{Nu}^{-1}(\lambda_w/\lambda_f)(R_{w,\infty}/R_f)$, il vient

$$\boxed{\ell_c\simeq\frac{d_w}{2}\theta^{1/2}}$$

L'exposant est $\boxed{\nu=1/2}$.

### Q16
#### Solution

Pour une longueur quelconque, la loi de Newton s'intègre sur toute la surface latérale :

$$\dot Q_f=h p_w\int_{-L_w/2}^{L_w/2}(T_w(x)-T_f)\,\mathrm dx.$$

En utilisant la moyenne exacte de Q8 :

$$\boxed{\dot Q_f=h\pi d_w L_w K_2\ell_c^2\left(1-\frac{\tanh k}{k}\right)}$$

### Q17
#### Solution

Le quotient des résultats de Q16 et Q7 vaut

$$\frac{\dot Q_f}{\dot Q_g}=\frac{4h\ell_c^2}{\lambda_wd_w}\left(\frac{k}{\tanh k}-1\right).$$

Le préfacteur s'écrit $\mathrm{Nu}(\lambda_f/\lambda_w)(2\ell_c/d_w)^2$. Avec (4), il est de l'ordre de $R_{w,\infty}/R_f$. Plus directement, Q5 montre qu'il vaut exactement $1+\alpha K_2\ell_c^2\geq1$.

Pour $k\gg1$, le second facteur est de l'ordre de $k$. Ainsi **$\dot Q_g\ll\dot Q_f$**, et a fortiori $\dot Q_g\ll\dot Q_j$. Cette justification s'applique notamment pour $\mathrm{Nu}\simeq10$ et ne nécessite pas sa valeur précise.

La surchauffe tirée de la résistance est $(R_{w,\infty}-R_f)/(\alpha R_f)$. Dans le modèle du fil long, Q12 permet donc de déterminer

$$\mathrm{Nu}=\frac{\alpha R_f I^2R_{w,\infty}}{\pi\lambda_f L_w(R_{w,\infty}-R_f)}.$$

La loi de King donne $\sqrt{\mathrm{Re}}=(\mathrm{Nu}-A)/B$, sur la branche où ce rapport est positif ou nul. Ainsi,

$$\boxed{V=\frac{\eta}{\mu_f d_w B^2}\left[\frac{\alpha R_f I^2R_{w,\infty}}{\pi\lambda_f L_w(R_{w,\infty}-R_f)}-A\right]^2}$$

À courant imposé, $R_f$ et les constantes étant connus, la mesure de $R_{w,\infty}=U/I$ suffit.

## Partie II — Anémométrie à deux fils

### Q18
#### Solution

La capacité thermique totale de la portion active, en $\mathrm{J\,K^{-1}}$, est

$$\boxed{C=\mu_wc_w S_wL_w}$$

Pendant l'impulsion, le fil ne reçoit que la puissance Joule. En posant $u=T_e-T_f$, le bilan s'écrit $C\dot u=R_f I^2(1+\alpha u)$. D'où

$$\boxed{\frac{\mathrm du}{\mathrm dt}-\frac{u}{\tau_1}=\frac{R_f I^2}{C}}$$

avec

$$\boxed{\tau_1=\frac{C}{\alpha R_f I^2}}$$

### Q19
#### Solution

La quantité $1+\alpha u$ vérifie une équation de croissance exponentielle de constante de temps $\tau_1$ et vaut 1 à $t=0$. Pendant la chauffe :

$$\boxed{T_e(t)=T_f+\frac{e^{t/\tau_1}-1}{\alpha}}$$

Le maximum est atteint à la fin de l'impulsion, à $t=\tau$. Son amplitude au-dessus de $T_f$ est

$$\boxed{\Delta T_{e,\max}=\frac{e^{\tau/\tau_1}-1}{\alpha}}$$

### Q20
#### Solution

Le courant de lecture ayant un effet Joule négligeable, le bilan pour $t>\tau$ est $C\dot u=-hp_wL_wu$. La constante de relaxation vaut $\tau_2=C/(h\pi d_wL_w)$, soit

$$\boxed{\tau_2=\frac{\mu_wc_w d_w^2}{4\lambda_f\mathrm{Nu}}}$$

La température est continue à la fin de la chauffe. Par conséquent,

$$\boxed{T_e(t)=T_f+\Delta T_{e,\max}\exp\left(-\frac{t-\tau}{\tau_2}\right)}$$

### Q21
#### Solution

Une perte convective sensible dépendrait de $h$, donc de la vitesse, et modifierait la montée en température. La superposition des deux courbes de chauffe **conforte l'hypothèse de pertes convectives négligeables pendant la brève impulsion**, devant l'apport Joule.

### Q22
#### Solution

L'ordonnée du graphe de droite de la figure 4 est le logarithme népérien de la surchauffe normalisée. Pendant la relaxation,

$$\ln\left(\frac{T_e(t)-T_f}{\Delta T_{e,\max}}\right)=-\frac{t-\tau}{\tau_2}.$$

La pente vaut $-1/\tau_2$. Sur le graphe, elle augmente en valeur absolue quand la vitesse passe de $10$ à $83\,\mathrm{cm\,s^{-1}}$. Une vitesse plus grande entraîne un $\mathrm{Nu}$ plus élevé, donc une décroissance plus rapide. **On détermine la vitesse par étalonnage de la pente**, ou en tirant $\mathrm{Nu}=C/(\pi\lambda_f L_w\tau_2)$ puis en inversant la loi de King. Seul le signal de l'émetteur est nécessaire.

### Q23
#### Solution

À gauche de la figure 5, l'émetteur, chauffé directement, présente une montée brève, un maximum à la fin de l'impulsion puis une relaxation vers $T_f$. Sur les mêmes axes, le pic du récepteur est **retardé, atténué et plus étalé**. Il faut transporter l'air chaud jusqu'au second fil et la diffusion thermique étale la perturbation et réduit son maximum. De plus, la capacité thermique du récepteur l'empêche de suivre instantanément la température de l'air. Après le passage de la traînée, il revient vers $T_f$.

### Q24
#### Solution

À droite de la figure 5, le pic du récepteur se décale vers les temps courts et se resserre lorsque la vitesse augmente. On repère par exemple l'instant du maximum et on mesure son retard $\Delta t$ par rapport à l'émission. Pour une marque thermique transportée sans déformation ni retard instrumental appréciable, on aurait

$$\boxed{V\simeq\frac{\epsilon}{\Delta t}}$$

La diffusion et l'inertie thermique du récepteur décalent le pic. On détermine donc la vitesse par **interpolation du retard entre les courbes étalonnées à vitesses connues**, ou en comparant les profils normalisés. On identifie ainsi la vitesse sans utiliser l'amplitude absolue du signal.

## Bilan

En régime stationnaire, la résistance mesure la surchauffe moyenne ; pour un fil thermiquement long, celle-ci détermine l'échange avec le fluide et donc la vitesse par la loi de King. En régime pulsé, on dispose de deux observables distinctes : la constante de refroidissement de l'émetteur et le retard de propagation vers le récepteur.
