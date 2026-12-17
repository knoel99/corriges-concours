# Mines-Ponts MP — Physique 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, porte sur la loi de Wiedemann-Franz. On note $\sigma$ la conductivité électrique, $\lambda$ la conductivité thermique et $\kappa=\lambda/(\sigma T)$ le coefficient de Lorenz. La partie I mesure $\sigma$ sur un fil de cuivre ; la partie II calcule $\kappa$ dans deux modèles du métal ; la partie III détermine comment déduire $\lambda$ du temps de diffusion de la chaleur à travers une plaque.

## Partie I — Détermination expérimentale de la conductivité électrique du cuivre

### Q1
#### Solution

Le calibre **$500\,\Omega$** est le plus petit calibre non dépassé ; il offre la meilleure résolution, $0{,}1\,\Omega$. La limite d'erreur annoncée par la notice est

$$\Delta R_{\max}=0{,}003\times 0{,}1\,\Omega+3\times 0{,}1\,\Omega\simeq 0{,}3\,\Omega.$$

La mesure est donc **$(0{,}1\pm 0{,}3)\,\Omega$** au sens de la notice. La limite d'erreur représente environ $300\,\%$ de la lecture : l'ohmmètre ne distingue pas utilement la résistance du fil de zéro.

### Q2
#### Solution

Les fils de connexion de la figure 1 ne sont pas restitués dans l'extrait. Pour chacun des deux indices $i$, le branchement des prises de tension détermine la réponse :

| Branchement de V | Grandeurs mesurées | $R_i=U_i/I_i$ | $\varepsilon_i$ |
|---|---|---|---|
| Longue dérivation : V aux bornes de A et de $R$ ensemble | $I_i=I_R$ ; $U_i=(R+R_A)I_R$ | $R+R_A$ | $R_A/R$ |
| Courte dérivation : V aux bornes de $R$ seule | $U_i=RI_R$ ; $I_i=I_R+U_i/R_V$ | $RR_V/(R+R_V)$ | $R/(R+R_V)$ |

La longue dérivation surestime $R$, la courte la sous-estime. Allure sur les mêmes axes, en échelles logarithmiques, avec L pour longue et C pour courte :

```text
ε
^  L
|   \
1....\.....................................  asymptote de C
|     \                         ________ C
|      \                  _____/
|       \             ___/
|        \         __/
|         \      /
|          \   /
|           ×
|         /   \
|       C       L
+-----------|-----------------------------> R
            Rc
```

L'intersection vérifie $R_c^2=R_A(R_c+R_V)$, d'où

$$R_c=\frac{R_A+\sqrt{R_A^2+4R_AR_V}}{2}.$$

Pour une résistance de l'ordre de $0{,}1\,\Omega$ et $R_V=11\,\mathrm{M\Omega}$, l'erreur de courte dérivation est de l'ordre de $10^{-8}$. Sur le calibre $10\,\mathrm A$, la chute de tension maximale garantit seulement $R_A<0{,}070\,\Omega$ : on ne peut pas négliger a priori $R_A$ devant la résistance du fil. **Il faut brancher V directement aux bornes du fil, et A en amont de la dérivation.**

### Q3
#### Solution

Les calibres adaptés sont $10\,\mathrm A$ et $500\,\mathrm{mV}$. L'erreur de branchement est négligeable. Le quotient

$$R_{\mathrm m}=\frac{0{,}2875}{5{,}23}\,\Omega$$

vaut environ $55\,\mathrm{m\Omega}$, mais est strictement inférieur à $55\,\mathrm{m\Omega}$. **À un seul chiffre significatif, en arrondissant directement le quotient : $R\simeq 5\times10^{-2}\,\Omega$.**

Les limites d'erreur instrumentales sont

$$\begin{aligned}
\Delta U&=0{,}003\,U+2\times0{,}1\,\mathrm{mV}\simeq1{,}1\,\mathrm{mV},\\
\Delta I&=0{,}01\,I+3\times0{,}010\,\mathrm A\simeq0{,}082\,\mathrm A.
\end{aligned}$$

Au premier ordre, la limite relative sur le quotient s'estime par

$$\frac{\Delta R}{R}\simeq\frac{\Delta U}{U}+\frac{\Delta I}{I}\simeq1{,}9\,\%.$$

Cela représente environ $1{,}1\,\mathrm{m\Omega}$, soit **un gain d'un facteur $1{,}5\times10^2$ en précision relative** par rapport aux $300\,\%$ de Q1. On peut relever plusieurs couples $(I,U)$, aux deux polarités, puis déterminer la pente de $U(I)$ à température constante. Des prises de tension séparées des contacts de puissance évitent d'inclure leurs résistances dans la mesure.

### Q4
#### Solution

Pour le fil uniforme de longueur $\ell_f$ et de section $S=\pi d^2/4$, on a $R=\ell_f/(\sigma S)$. On utilise le quotient de Q3 avant arrondi :

$$\boxed{\sigma=\frac{4\ell_f I}{\pi d^2 U}\simeq5{,}8\times10^7\,\mathrm{S\,m^{-1}}.}$$

## Partie II — Relation entre conductivités thermique et électrique dans un métal

### Q5
#### Solution

La charge de l'électron est $-e$. Son équation du mouvement est

$$m\frac{d\vec v}{dt}=-e\vec E-\frac{m}{\tau}\vec v.$$

Le transitoire décroît en $e^{-t/\tau}$. La vitesse limite est donc

$$\boxed{\vec v_{\mathrm{lim}}=-\frac{e\tau}{m}\vec E.}$$

La densité de courant est $\vec j=-ne\vec v_{\mathrm{lim}}$. Par identification à $\vec j=\sigma\vec E$,

$$\boxed{\sigma=\frac{ne^2\tau}{m}.}$$

### Q6
#### Solution

Sans collision, de probabilité $1-dt/\theta$, l'impulsion finale est $\vec p_i(t)+\vec f_C\,dt$. En cas de collision, elle est $\vec p_{i,0}^++O(dt)$ : l'impulsion de la force après le choc est d'ordre $dt$. Ce dernier correctif est pondéré par une probabilité elle-même d'ordre $dt$. La moyenne sur les deux issues vaut donc, au premier ordre,

$$\mathbb E_t[\vec p_i(t+dt)]=\frac{dt}{\theta}\langle\vec p_{i,0}^+\rangle_{\mathrm{choc}}+\left(1-\frac{dt}{\theta}\right)\vec p_i(t)+\vec f_C\,dt+o(dt).$$

C'est la relation demandée, **au sens d'une espérance**, la valeur après choc étant prise en moyenne si elle est elle-même aléatoire.

### Q7
#### Solution

En moyennant sur les porteurs, en retranchant $\vec p(t)$ et en divisant par $dt$, on obtient à la limite

$$\frac{d\vec p}{dt}=\vec f_C+\frac{\langle\vec p_{i,0}^+\rangle-\vec p}{\theta}.$$

On suppose que le choc efface la dérive : les impulsions juste après collision sont isotropes dans le référentiel du matériau, donc de moyenne nulle. Il vient

$$\boxed{\frac{d\vec p}{dt}=\vec f_C-\frac{\vec p}{\theta}.}$$

Cette équation est celle de Q5 pour l'impulsion moyenne, avec **$\theta=\tau$**.

### Q8
#### Solution

Pour survivre sans choc jusqu'à $t+dt$, il faut survivre jusqu'à $t$ puis ne pas subir de choc pendant $dt$. Ainsi $\Pi(t+dt)=\Pi(t)(1-dt/\tau)+o(dt)$. Avec $\Pi(0)=1$,

$$\begin{aligned}
\Pi'(t)&=-\Pi(t)/\tau,\\
\Pi(t)&=e^{-t/\tau}.
\end{aligned}$$

La densité de la durée $s$ entre deux chocs est $-\Pi'(s)$. Une intégration par parties donne

$$\boxed{\langle s\rangle=\int_0^\infty s\,\frac{e^{-s/\tau}}{\tau}\,ds=\tau.}$$

**$\tau$ est à la fois le temps moyen de vol libre et le temps de relaxation de l'impulsion moyenne dans ce modèle.**

### Q9
#### Solution

Pendant $dt$, une section $S$ est traversée dans chaque sens par $(n/2)Sv\,dt$ électrons. Dans l'approximation du libre parcours moyen $\ell=v\tau$, les porteurs dirigés vers $+x$ ont acquis leur énergie thermique en $x-\ell$, les autres en $x+\ell$. Le transfert net d'énergie vers $+x$, divisé par $S\,dt$, vaut

$$\boxed{j_q=\frac{nv}{2}\left[E_T(x-v\tau)-E_T(x+v\tau)\right].}$$

### Q10
#### Solution

On se place en régime stationnaire, avec thermalisation locale aux chocs, sans courant net de particules. La longueur $v\tau$ doit être petite devant l'échelle de variation du profil thermique ; les paramètres de transport sont pris localement. Au premier ordre en $v\tau$,

$$E_T(x-v\tau)-E_T(x+v\tau)\simeq-2v\tau\,\frac{dE_T}{dx}.$$

Puisque $dE_T/dx=C_V\,dT/dx$, on obtient

$$j_q\simeq-nv^2\tau C_V\,\frac{dT}{dx}.$$

La loi de Fourier $j_q=-\lambda\,dT/dx$ donne

$$\boxed{\lambda_{\mathrm{1D}}=nv^2\tau C_V.}$$

### Q11
#### Solution

En dimension un, l'équipartition donne $E_T=k_BT/2$. Ainsi $C_V=k_B/2$ par électron et la vitesse quadratique moyenne vérifie $v^2=k_BT/m$. D'où

$$\boxed{\lambda_{\mathrm{1D}}=\frac{n k_B^2T\tau}{2m}.}$$

### Q12
#### Solution

Le quotient des expressions de Q11 et Q5 donne

$$\boxed{\frac{\lambda_{\mathrm{1D}}}{\sigma T}=\frac12\left(\frac{k_B}{e}\right)^2.}$$

En trois dimensions, seule la composante $v_x$ intervient dans le transport selon $x$, une fois pour la traversée de la section, une fois pour la distance parcourue suivant $x$. Par isotropie, $\langle v_x^2\rangle=v^2/3$, où $v^2=\langle\|\vec v\|^2\rangle$. Ainsi $\lambda_{\mathrm{3D}}=n\tau C_Vv^2/3$. Avec $v^2=3k_BT/m$ et $C_V=3k_B/2$, il vient

$$\boxed{\kappa_{\mathrm{Drude}}=\frac{\lambda_{\mathrm{3D}}}{\sigma T}=\frac32\left(\frac{k_B}{e}\right)^2.}$$

### Q13
#### Solution

Dans l'expression tridimensionnelle de $\lambda$, on prend $v=v_F$ et la capacité thermique donnée. En utilisant $mv_F^2=2\epsilon_F$, on trouve

$$\lambda_{\mathrm S}=\frac{\pi^2}{3}\frac{n\tau k_B^2T}{m}.$$

La conductivité électrique restant celle de Q5,

$$\boxed{\kappa_{\mathrm S}=\frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2.}$$

### Q14
#### Solution

Avec les constantes de l'énoncé, les deux coefficients tridimensionnels valent

$$\begin{aligned}
\kappa_{\mathrm{Drude}}&\simeq1{,}1\times10^{-8}\,\mathrm{W\,\Omega\,K^{-2}},\\
\kappa_{\mathrm S}&\simeq2{,}5\times10^{-8}\,\mathrm{W\,\Omega\,K^{-2}}.
\end{aligned}$$

Le rapport quantique/classique est $2\pi^2/9\simeq2{,}2$. **Le bon ordre de grandeur classique ne valide pas l'équipartition** : $k_BT\ll\epsilon_F$ à température ambiante. Le gaz électronique est dégénéré. Le modèle classique sous-estime la vitesse caractéristique et surestime la capacité thermique ; ces deux erreurs se compensent partiellement dans $\lambda$.

## Partie III — Détermination expérimentale de la conductivité thermique du cuivre

### Q15
#### Solution

On pèse un échantillon de cuivre nu de masse $M$. On l'immerge complètement, sans bulles, dans une éprouvette graduée ; le volume passe de $V_1$ à $V_2$. On obtient

$$\boxed{\rho=\frac{M}{V_2-V_1}.}$$

On porte ensuite le cuivre à une température connue $T_h$. On l'introduit rapidement, sec, dans un calorimètre de capacité connue $C_{\mathrm{cal}}$ contenant une masse $M_e$ d'eau de capacité thermique massique $c_e$. L'eau et le calorimètre sont initialement à $T_c<T_h$. On agite et on relève la température d'équilibre $T_f$. En négligeant les pertes, la chaleur cédée par le cuivre est reçue par l'eau et le calorimètre :

$$\boxed{c=\frac{(M_ec_e+C_{\mathrm{cal}})(T_f-T_c)}{M(T_h-T_f)}.}$$

### Q16
#### Solution

Après le flash, il n'y a pas de source volumique. Pour une tranche de section $S$ et d'épaisseur $dx$, la variation d'énergie interne par unité de temps vaut la puissance thermique entrante moins la puissance sortante :

$$\rho cS\,dx\,\frac{\partial T}{\partial t}=S\left[j_q(x,t)-j_q(x+dx,t)\right].$$

Avec la loi de Fourier et des coefficients constants,

$$\boxed{\frac{\partial T}{\partial t}=D\frac{\partial^2 T}{\partial x^2}},\qquad D=\frac{\lambda}{\rho c}.$$

### Q17
#### Solution

La substitution $T=fg$ sépare les variables : $f''/f=g'/(Dg)=\mu$, constante. Les équations sont $f''=\mu f$ et $g'=D\mu g$. Les modes séparés sont :

- pour $\mu=-k^2<0$, $T=[A\cos(kx)+B\sin(kx)]e^{-Dk^2t}$ ;
- pour $\mu=0$, $T=A+Bx$ ;
- pour $\mu=q^2>0$, $T=[Ae^{qx}+Be^{-qx}]e^{Dq^2t}$.

**La solution générale s'obtient par superposition des modes admissibles** ; les conditions aux limites de la plaque isolée excluent les modes croissants.

### Q18
#### Solution

L'isolation impose un flux nul aux deux faces, donc $\partial_x T(0,t)=\partial_x T(L,t)=0$. Pour un mode non nul, $f'(0)=f'(L)=0$. Une intégration par parties donne

$$\mu\int_0^L f^2\,dx=-\int_0^L (f')^2\,dx\leq0.$$

Le mode $\mu=0$ est constant. Les autres sont trigonométriques, avec des nombres d'onde sélectionnés par les conditions aux deux faces. Le profil initial en créneau se développe en série de Fourier ; par linéarité, on cherche donc

$$\boxed{T(x,t)=\sum_{n=0}^{\infty}e^{-\alpha_nt}\big[u_n\cos(k_nx)+w_n\sin(k_nx)\big].}$$

### Q19
#### Solution

La condition en zéro impose $k_nw_n=0$, donc $w_n=0$ pour $k_n\ne0$. Le sinus du mode zéro est identiquement nul et on pose aussi $w_0=0$. Pour un mode non constant non nul, la condition en $L$ impose $\sin(k_nL)=0$. En incluant le mode uniforme,

$$\boxed{k_n=\frac{n\pi}{L}\quad(n=0,1,\ldots)}$$

et

$$\boxed{\alpha_n=D\left(\frac{n\pi}{L}\right)^2.}$$

### Q20
#### Solution

Notons $\delta$ l'épaisseur chauffée, $T_s$ la hauteur du créneau initial et $\Theta=T_s\delta/L$ la température moyenne initiale. Le coefficient constant est $u_0=\Theta$. Pour $n\geq1$, l'orthogonalité des cosinus donne

$$\begin{aligned}
u_n&=\frac{2}{L}\int_0^\delta T_s\cos(k_nx)\,dx\\
&=2\Theta\,\frac{\sin(n\pi\delta/L)}{n\pi\delta/L}.
\end{aligned}$$

Par conséquent,

$$\boxed{T(x,t)=\Theta\left[1+2\sum_{n=1}^{\infty}\frac{\sin(n\pi\delta/L)}{n\pi\delta/L}\,e^{-\alpha_nt}\cos(k_nx)\right].}$$

### Q21
#### Solution

Sur la face arrière, $\cos(k_nL)=(-1)^n$. À $t>0$ fixé, les grands indices sont amortis par $e^{-n^2\alpha_1t}$. Pour les indices qui contribuent, le rapport $\sin(n\pi\delta/L)/(n\pi\delta/L)$ tend vers $1$ lorsque $\delta/L$ tend vers zéro. D'où

$$\boxed{T(L,t)\simeq\Theta\,\zeta(t)},$$

avec

$$\zeta(t)=1+2\sum_{n=1}^{\infty}(-1)^ne^{-n^2\alpha_1t}.$$

La température finale uniforme est $\Theta$.

### Q22
#### Solution

Soit $s_*=\alpha_1t_{1/2}$. La demi-montée vérifie

$$e^{-s_*}-e^{-4s_*}+e^{-9s_*}-\cdots=\frac14.$$

Le premier terme seul donne $s_*\simeq\ln4$ ; la prise en compte du deuxième terme abaisse légèrement cette valeur. À deux chiffres significatifs, la relation cherchée est

$$\boxed{\alpha_1t_{1/2}\simeq1{,}4.}$$

### Q23
#### Solution

Sur l'enregistrement, on repère l'instant du flash $t_f$ et l'instant $t_m$ où le signal atteint la moitié de sa montée entre ligne de base et plateau. La durée cherchée est $t_{1/2}=t_m-t_f$. Puisque $\alpha_1=\pi^2D/L^2$,

$$D=\frac{s_*L^2}{\pi^2t_{1/2}}.$$

Avec $s_*/\pi^2\simeq0{,}14$, $L=3{,}12\,\mathrm{mm}$ et les valeurs de $\rho$ et $c$ fournies,

$$\boxed{\lambda=\rho cD\simeq\frac{4{,}9\times10^3}{t_{1/2}/\mathrm{ms}}\,\mathrm{W\,m^{-1}\,K^{-1}}.}$$

**La trace expérimentale de la figure 3 n'est pas visible dans l'extrait.** Les graduations seules ne donnent pas $t_m$ ; on ne peut pas chiffrer davantage la mesure.

### Q24
#### Solution

La loi de Wiedemann-Franz avec le coefficient de Sommerfeld prévoit, à $T\simeq300\,\mathrm K$,

$$\boxed{\lambda_{\mathrm{WF}}=\kappa_{\mathrm S}\sigma T\simeq4{,}4\times10^2\,\mathrm{W\,m^{-1}\,K^{-1}}.}$$

D'après Q23, cela correspond à **une demi-montée d'environ $11\,\mathrm{ms}$ après le flash**. La compatibilité se teste en comparant le délai mesuré à cette valeur, compte tenu des incertitudes. **Sans la lecture de la figure 3, on dispose du critère, mais pas d'un verdict expérimental.**

## Bilan

La mesure électrique donne $\sigma\simeq5{,}8\times10^7\,\mathrm{S\,m^{-1}}$. Dans le rapport $\lambda/(\sigma T)$, la densité de porteurs et le temps de relaxation s'éliminent ; le préfacteur dépend en revanche de la statistique électronique. La méthode flash fournit une mesure indépendante de $\lambda$ par une durée, et non par l'amplitude du signal thermique.
