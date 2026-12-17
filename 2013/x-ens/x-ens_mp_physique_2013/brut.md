# X-ENS MP — Physique 2013 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Quelques aspects de l’interaction coulombienne** étudie la répartition de particules dans un champ de forces. La sédimentation de particules d’or introduit le facteur de Boltzmann (Q1 à Q10). Appliqué aux ions, il permet de calculer le champ au voisinage d’un métal chargé et de discuter la structure de la double couche (Q11 à Q32). L’étude de deux surfaces au même potentiel conduit enfin à la force entre colloïdes et aux conditions d’agrégation (Q33 à Q37).

L’épreuve dure quatre heures, sans calculatrice. Les applications numériques sont données à un chiffre significatif. On prend pour l’eau $\rho_f\simeq10^3\,\mathrm{kg\,m^{-3}}$ et pour la pesanteur $g\simeq10\,\mathrm{m\,s^{-2}}$.

## I — Suspension colloïdale et distribution de Maxwell-Boltzmann

### Q1

#### Solution

Dans un volume $\delta V$, le nombre de colloïdes est $\delta N=n\,\delta V$. L’équation des gaz parfaits $P_c\,\delta V=\delta N k_B T$ donne

$$\boxed{P_c=n k_B T}$$

### Q2

#### Solution

Les colloïdes occupent la fraction volumique $nv$. Le liquide remplit la fraction restante. La masse volumique de la solution vaut donc

$$\rho_{\text{mél}}=(1-nv)\rho_f+nv\rho_{\mathrm{or}}$$

La pression totale est $P_f+P_c$. Sur une tranche horizontale de section $S$ et d’épaisseur $dz$, le bilan vertical des forces s’écrit

$$-S\,d(P_f+P_c)-\rho_{\text{mél}}gS\,dz=0$$

Avec $\Delta\rho=\rho_{\mathrm{or}}-\rho_f$ et $T$ uniforme, il vient bien

$$\boxed{\frac{dP_f}{dz}+g\rho_f+k_B T\frac{dn}{dz}+nvg\Delta\rho=0}$$

### Q3

#### Solution

L’hydrostatique du liquide seul impose $dP_f/dz=-\rho_f g$. Les deux premiers termes de (1) se compensent, d’où

$$\boxed{k_B T\frac{dn}{dz}=-nvg\Delta\rho}$$

Le poids apparent d’une particule a pour intensité $vg\Delta\rho$.

### Q4

#### Solution

Les coefficients étant constants, l’intégration avec $n(0)=n_0$ donne

$$\boxed{n(z)=n_0\exp(-z/L)}$$

$$\boxed{L=\frac{k_B T}{vg\Delta\rho}}$$

Pour $v=4\pi a^3/3$ et $a=50\,\mathrm{nm}$, on obtient

$$\boxed{L\simeq4\times10^{-5}\,\mathrm m}$$

La concentration décroît avec l’altitude puisque l’or est plus dense que l’eau.

### Q5

#### Solution

L’énergie potentielle associée au poids et à la poussée d’Archimède, prise nulle au fond, vaut $U(z)=vg\Delta\rho\,z$. La loi précédente s’écrit

$$\frac{n(z)}{n_0}=\exp\left(-\frac{U(z)}{k_B T}\right)$$

Une montée de $L$ coûte l’énergie thermique $k_B T$. À section constante, la normalisation sur $[0,H]$ donne

$$\delta p=\frac{e^{-z/L}}{L(1-e^{-H/L})}\,\delta z$$

Pour $H\gg L$, on trouve ainsi

$$\boxed{\delta p\simeq e^{-z/L}\frac{\delta z}{L}}$$

### Q6

#### Solution

Le rapport $L/a$ vaut $3k_B T/(4\pi a^4g\Delta\rho)$. Il atteint l’unité pour

$$\boxed{a_c=\left(\frac{3k_B T}{4\pi g\Delta\rho}\right)^{1/4}}$$

$$\boxed{a_c\simeq3\times10^{-7}\,\mathrm m}$$

À ce seuil, le travail nécessaire pour élever le colloïde d’un rayon vaut $k_B T$. Pour $a\ll a_c$, l’agitation thermique répartit les particules sur de nombreux rayons. Pour $a\gg a_c$, la hauteur théorique devient inférieure au rayon et les particules s’accumulent au fond. **Les particules de rayon 50 nm sont du côté de la suspension**, même si celle-ci est très inhomogène.

### Q7

#### Solution

Pour négliger le volume propre, il faut $a\ll n^{-1/3}$, soit une faible fraction volumique. On suppose aussi les interactions entre particules négligeables à cette distance. Ici,

$$\boxed{\phi=\frac{4\pi}{3}na^3}$$

$$\phi\simeq5\times10^{-4}$$

**Le critère de dilution est satisfait à la concentration indiquée.**

### Q8

#### Solution

La variation relative de $n$ sur $\delta z$ est, au premier ordre, de module $\delta z/L$. L’uniformité locale exige donc

$$\boxed{\delta z\ll L}$$

### Q9

#### Solution

Les fluctuations de comptage doivent être faibles, ce qui impose **un grand nombre de particules** dans le volume de mesure, soit $n\,\delta V\gg1$. Pour un élément à peu près cubique, cette condition fournit la borne inférieure

$$\boxed{\delta z\gg n^{-1/3}}$$

À la concentration donnée, $n^{-1/3}\simeq1\,\mu\mathrm m$. On peut choisir une épaisseur intermédiaire entre cette distance et les quelque $40\,\mu\mathrm m$ de Q4. Pour une tranche de section $S$, la condition de comptage devient $nS\,\delta z\gg1$. Dans les deux cas, la taille d’un grain doit rester petite devant $\delta z$.

### Q10

#### Solution

Après un bref régime transitoire, la force de Stokes compense le poids apparent. En notant $u$ la vitesse limite de descente en valeur absolue, on a $6\pi\eta a u=vg\Delta\rho$, d’où

$$u=\frac{2a^2g\Delta\rho}{9\eta}$$

Comme $H\gg L$, les particules initialement proches du sommet doivent parcourir une distance de l’ordre de $H$ pour rejoindre la zone où se concentrent les grains à l’équilibre. Le temps de sédimentation est donc de l’ordre de

$$\boxed{\tau\sim\frac{9\eta H}{2a^2g\Delta\rho}}$$

Avec $H=10\,\mathrm{cm}$, on trouve $u\simeq10^{-7}\,\mathrm{m\,s^{-1}}$, puis

$$\boxed{\tau\sim10^6\,\mathrm s}$$

Il faut compter **une dizaine de jours** au repos. Des mouvements de convection même très lents peuvent perturber l’établissement du profil.

## II — Double couche électrique à la surface d’un colloïde chargé

On prend $V(\infty)=0$ et $E(\infty)=0$. Le métal occupe $x\leqslant0$. Dans l’électrolyte, $n_\infty$ désigne la concentration **de chaque espèce** loin de la surface.

## II.A — Équations générales

### Q11

#### Solution

La dérive à la vitesse $\mu E$ fournit le flux $J_C=n\mu E$. La loi de Fick donne $J_D=-D\,dn/dx$. Avec $E=-dV/dx$, on obtient pour chacune des deux espèces

$$\boxed{J=-\mu n\frac{dV}{dx}-D\frac{dn}{dx}}$$

La mobilité $\mu$ est algébrique. Le flux de particules s’exprime en $\mathrm{m^{-2}\,s^{-1}}$.

### Q12

#### Solution

En régime stationnaire sans source, la conservation du nombre d’ions impose $dJ/dx=0$. Le flux est nul au loin, où le champ et le gradient de concentration s’annulent. Il est donc nul partout. On en déduit

$$\frac{dn}{n}=-\frac{\mu}{D}\,dV$$

En intégrant depuis le cœur de la solution, pour $\mu$ et $D$ constants,

$$\boxed{n(x)=n_\infty\exp\left(-\frac{\mu V(x)}{D}\right)}$$

### Q13

#### Solution

Pour un ion de charge $q$, l’énergie potentielle référencée à l’infini est

$$\boxed{U(x)=qV(x)}$$

L’identification de l’exposant de Q12 à $-U/(k_B T)$ donne la relation d’Einstein

$$\boxed{qD=\mu k_B T}$$

Ainsi $D$ est positif pour les deux espèces puisque $\mu$ a le signe de $q$. Leurs concentrations sont

$$n^\pm(x)=n_\infty\exp\left(\mp\frac{ZeV(x)}{k_B T}\right)$$

### Q14

#### Solution

La densité de charge est $Ze(n^+-n^-)$. La différence des exponentielles donne

$$\boxed{\rho_{\mathrm{sol}}=-2Ze n_\infty\sinh\left(\frac{ZeV}{k_B T}\right)}$$

L’équation de Poisson $V''=-\rho_{\mathrm{sol}}/\varepsilon$ conduit à l’équation non linéaire de Poisson-Boltzmann

$$\boxed{\frac{d^2V}{dx^2}=\frac{2Ze n_\infty}{\varepsilon}\sinh\left(\frac{ZeV}{k_B T}\right)}$$

### Q15

#### Solution

En posant $V=V_T\Psi$ et $x=\lambda_D X$, on obtient

$$\frac{V_T}{\lambda_D^2}\frac{d^2\Psi}{dX^2}=\frac{2Ze n_\infty}{\varepsilon}\sinh\left(\frac{ZeV_T}{k_B T}\Psi\right)$$

On impose $\Psi$ comme argument du sinus hyperbolique, puis on fixe à un le coefficient devant cette fonction dans l’équation réduite. Il faut donc choisir

$$\boxed{V_T=\frac{k_B T}{Ze}}$$

$$\boxed{\lambda_D^2=\frac{\varepsilon k_B T}{2n_\infty Z^2e^2}}$$

L’équation $d^2\Psi/dX^2=\sinh\Psi$ ne contient plus de paramètre matériel. Des électrolytes différents ont le même profil réduit pour les mêmes conditions aux limites réduites.

### Q16

#### Solution

On utilise $Z=1$, $\varepsilon=80\varepsilon_0$ et $n_\infty\simeq6\times10^{24}\,\mathrm{m^{-3}}$. Les expressions de Q15 donnent, à un chiffre significatif,

$$\boxed{V_T\simeq3\times10^{-2}\,\mathrm V}$$

$$\boxed{\lambda_D\simeq3\,\mathrm{nm}}$$

Pour $A^\star=a/\lambda_D$, il vient

$$\boxed{A^\star\simeq2\times10^1}$$

On conserve la valeur fournie $k_B T/e\simeq26\,\mathrm{mV}$ dans les calculs intermédiaires.

## II.B — Approximation linéaire

### Q17

#### Solution

Puisque $\sinh\Psi=\Psi+O(\Psi^3)$, la condition est $|\Psi|\ll1$ sur tout le profil, soit $|ZeV|\ll k_B T$. Il suffit de l’imposer à la surface pour une solution décroissante en valeur absolue. L’équation devient

$$\boxed{\frac{d^2\Psi}{dX^2}=\Psi}$$

### Q18

#### Solution

La condition à l’infini élimine l’exponentielle croissante. On a donc $V(x)=V(0)e^{-x/\lambda_D}$. Le champ étant nul dans le métal, le théorème de Gauss à l’interface donne $\varepsilon E(0^+)=\sigma_0$. Avec $E=-V'$, on trouve dans le liquide

$$\boxed{V(x)=\frac{\sigma_0\lambda_D}{\varepsilon}e^{-x/\lambda_D}}$$

$$\boxed{E(x)=\frac{\sigma_0}{\varepsilon}e^{-x/\lambda_D}}$$

### Q19

#### Solution

Pour $\sigma_0>0$, le champ est nul dans le métal, saute à $\sigma_0/\varepsilon$ à la sortie puis décroît suivant une exponentielle convexe d’asymptote zéro. Sa tangente initiale coupe l’axe en $x=\lambda_D$.

~~~text
 E
                  |
       E(0+)      *.
                  |  .
                  |    .
                  |       .
                  |           .  .  .  .  .
  0  -------------+----------------------------> x
        métal     0       électrolyte
~~~

Dans le vide, pour un conducteur plan de même charge surfacique, le champ extérieur resterait constant, égal à $\sigma_0/\varepsilon_0$. Ici, outre l’effet de la permittivité, l’excès de contre-ions **écrante le champ**.

À permittivité, valence et concentration fixées, $\lambda_D$ varie comme $\sqrt T$. L’agitation thermique étale le nuage ionique. Comme $A^\star\gg1$, la courbure de la surface est faible à l’échelle de la couche diffuse, ce qui justifie **l’approximation plane**.

### Q20

#### Solution

Avec $V_c=V(0)$ et $Q_c=A\sigma_0$, la relation de Q18 s’écrit $Q_c=A\varepsilon V_c/\lambda_D$. Par dérivation à paramètres du bain fixés,

$$\boxed{C_c=\frac{\varepsilon A}{\lambda_D}}$$

On retrouve la capacité d’un condensateur plan de surface $A$ et d’épaisseur $\lambda_D$. Les contre-ions constituent une seconde armature répartie dans le liquide.

### Q21

#### Solution

Dans l’approximation linéaire, à $V(0)=V_T$,

$$\sigma_0=\frac{\varepsilon V_T}{\lambda_D}$$

$$\sigma_0\simeq6\times10^{-3}\,\mathrm{C\,m^{-2}}$$

Comme $1\,\text{Å}^2=10^{-20}\,\mathrm m^2$, l’unité $e\,\text{Å}^{-2}$ vaut $16\,\mathrm{C\,m^{-2}}$. On obtient

$$\boxed{\sigma_0\simeq4\times10^{-4}\,e\,\text{Å}^{-2}}$$

Cette unité mesure le nombre de charges élémentaires par surface de taille atomique. Il y a ici **une charge pour environ $3\times10^3\,\text{Å}^2$**, soit une faible densité à cette échelle. Pour $\Psi_0=1$, on est déjà à la limite de la linéarisation.

## II.C — Solution générale

### Q22

#### Solution

Par changement de variable, $E=-(V_T/\lambda_D)\,d\Psi/dX$. L’identification à $E_c E^\star$ donne

$$\boxed{E_c=\frac{V_T}{\lambda_D}}$$

Les expressions de Q15 conduisent à

$$E_c=\sqrt{\frac{2n_\infty k_B T}{\varepsilon}}$$

On pouvait prévoir l’ordre de grandeur en divisant la variation caractéristique de potentiel par la distance sur laquelle elle se produit. De même, la densité d’énergie $\varepsilon E_c^2/2$ est de l’ordre de la pression thermique des ions.

### Q23

#### Solution

En multipliant (3) par $\Psi'=d\Psi/dX$ et en intégrant, on obtient

$$\frac12(\Psi')^2-\cosh\Psi=C$$

Le potentiel et le champ s’annulent à l’infini, donc $C=-1$. L’identité du formulaire donne alors

$$(E^\star)^2=4\sinh^2(\Psi/2)$$

Pour $\sigma_0>0$, $\Psi'(0)<0$. Le potentiel doit rester positif et décroître vers zéro, car une valeur négative avec une pente négative donnerait $\Psi''<0$ et empêcherait ce retour. La pente ne peut s’annuler qu’à potentiel nul. En incluant la solution nulle pour $\sigma_0=0$,

$$\boxed{E^\star=2\sinh(\Psi/2)}$$

### Q24

#### Solution

D’après Q14 et Q15,

$$\boxed{\rho_{\mathrm{sol}}=-2Ze n_\infty\sinh\Psi}$$

La charge du liquide est de signe opposé au potentiel. Une paroi positive attire les anions et repousse les cations. L’excès de charge négative disparaît au loin.

### Q25

#### Solution

Le saut du champ à la surface impose $\sigma_0=\varepsilon E_c E^\star(0)$. L’équation (4) donne, pour $\Psi_0=V(0)/V_T$,

$$\boxed{\sigma_0=\frac{2\varepsilon V_T}{\lambda_D}\sinh\left(\frac{\Psi_0}{2}\right)}$$

### Q26

#### Solution

À température et composition du bain constantes, $d\Psi_0/dV_c=1/V_T$. En dérivant $Q_c=A\sigma_0$, on obtient

$$\boxed{C_c=\frac{\varepsilon A}{\lambda_D}\cosh\left(\frac{\Psi_0}{2}\right)}$$

La capacité différentielle est paire en $V_c$. Son minimum, à potentiel nul, est la capacité de Q20.

### Q27

#### Solution

L’intégration de $dE/dx=\rho_{\mathrm{sol}}/\varepsilon$ sur le demi-espace liquide donne, par unité de surface,

$$\sigma_{\mathrm{sol}}=\int_0^\infty\rho_{\mathrm{sol}}(x)\,dx$$

$$\sigma_{\mathrm{sol}}=\varepsilon\left[E(\infty)-E(0^+)\right]$$

$$\boxed{\sigma_{\mathrm{sol}}=-\sigma_0}$$

**Le colloïde et son nuage sont globalement neutres.** Le liquide qui l’enrobe porte à lui seul une charge nette. Dans un électrolyte fermé initialement neutre, la redistribution conserve la charge ionique totale. L’excédent opposé se retrouve ailleurs, par exemple près de la contre-électrode. Le liquide loin des interfaces demeure localement neutre.

### Q28

#### Solution

Posons $y=\theta_0e^{-X}$. Pour $|\Psi_0|\ll1$, on a $\theta_0=\Psi_0/4+O(\Psi_0^3)$. Le développement du logarithme dans (5) donne

$$2\ln\left(\frac{1+y}{1-y}\right)=4y+O(y^3)$$

On retrouve donc au premier ordre

$$\boxed{\Psi(X)\simeq\Psi_0e^{-X}}$$

En outre, Q25 donne alors $\sigma_0\simeq\varepsilon V_T\Psi_0/\lambda_D$. Le profil et son amplitude coïncident avec ceux de Q18.

### Q29

#### Solution

Sur la figure 2, la densité de charge est négative et croît rapidement vers zéro. En effet, $\Psi$ décroît et $\rho_{\mathrm{sol}}$ varie comme $-\sinh\Psi$. L’axe horizontal va seulement jusqu’à $X=0{,}01$, soit $x\simeq0{,}3\,\text{Å}$ pour $\lambda_D\simeq30\,\text{Å}$.

À la surface, le modèle donne environ $-32\,e\,\text{Å}^{-3}$ (Q31). Le module de la densité descend à environ $1\,e\,\text{Å}^{-3}$ vers $X\simeq4\times10^{-3}$, donc à quelque $0{,}1\,\text{Å}$ du métal. Or un ion monovalent de diamètre voisin de $1\,\text{Å}$ occupe déjà un volume de l’ordre de $1\,\text{Å}^3$. **L’accumulation prédite au contact est physiquement impossible.**

### Q30

#### Solution

Le modèle prévoit près de la surface beaucoup plus de contre-ions que le volume disponible ne peut en contenir. On s’attend à une **couche compacte** d’anions au contact, fortement retenus par le métal chargé et gênés dans leurs déplacements par leurs voisins.

Plus loin, le potentiel et l’encombrement diminuent. Les ions restent mobiles et l’agitation thermique répartit l’excès de contre-ions dans une **couche diffuse** qui achève l’écrantage. La courbe motive cette interprétation sans décrire le mécanisme microscopique d’adsorption.

### Q31

#### Solution

On estime la densité de charge maximale en module à $\rho_{\max}\sim1\,e\,\text{Å}^{-3}$. D’après les données, le profil diffus atteint cette densité de contact pour $310\,\mathrm{mV}$. Si l’on fait commencer ce profil au bord externe de la couche compacte, la Q27 donne pour la couche diffuse une charge par unité de surface de $-0{,}15\,e\,\text{Å}^{-2}$.

Pour la charge de surface indiquée à $400\,\mathrm{mV}$, la couche compacte doit donc compenser la différence entre les deux charges surfaciques. L’hypothèse d’une couche compacte uniformément saturée donne

$$\rho_{\max}\delta\simeq\sigma_0(400\,\mathrm{mV})-\sigma_0(310\,\mathrm{mV})$$

$$\boxed{\delta\sim\frac{(0{,}85-0{,}15)\,e\,\text{Å}^{-2}}{1\,e\,\text{Å}^{-3}}}$$

$$\boxed{\delta\sim0{,}7\,\text{Å}}$$

Cette épaisseur est de l’ordre d’un diamètre ionique, soit **une monocouche adsorbée**. Il s’agit d’un bilan de charge approché.

### Q32

#### Solution

**Non, au voisinage immédiat du métal.** Une description locale continue exige un volume contenant beaucoup d’ions, assez petit pour que la densité y varie peu. La figure 2 fait apparaître une variation considérable sur une fraction de diamètre ionique. Ces deux exigences sont incompatibles dans cette zone. Le modèle continu peut redevenir pertinent plus loin, dans la couche diffuse.

## III — Quelques aspects de l’interaction entre colloïdes

### Q33

#### Solution

Les deux surfaces étant identiques et au même potentiel, $V$ est symétrique par rapport au plan médian et $E$ antisymétrique. Un minimum intérieur négatif contredirait l’équation de Q14, qui imposerait alors $V''<0$. Un minimum nul avec pente nulle donnerait la solution identiquement nulle, incompatible avec $V_c>0$.

Ainsi $V$ est positif et strictement convexe. Le champ $E=-V'$ est strictement décroissant. En notant $V_m$ le potentiel médian, leurs allures sont les suivantes.

| Grandeur | $0^+$ | Première moitié | $\ell/2$ | Seconde moitié | $\ell^-$ |
|---|---|---|---|---|---|
| $V$ | $V_c$ | décroît | minimum $V_m>0$ | croît | $V_c$ |
| $E$ | $\sigma_0/\varepsilon$ | décroît | $0$ | décroît | $-\sigma_0/\varepsilon$ |

Le potentiel a une tangente horizontale au milieu. **Le champ s’y annule alors que le potentiel reste positif.**

### Q34

#### Solution

**a) Travail reçu.** Chaque surface reçoit la charge $dQ_c$ au potentiel $V_c$. Seule la seconde se déplace. Le travail reçu par le système est donc

$$\boxed{\delta W=2V_c\,dQ_c+F_{\mathrm{op}}\,d\ell}$$

À l’équilibre mécanique, $F_{\mathrm{op}}=-F$. On considère la force d’interaction, la pression du bain extérieur étant compensée.

**b) Énergie interne.** La transformation réversible apporte la chaleur $T\,dS$. Le premier principe donne

$$\boxed{dU=T\,dS+2V_c\,dQ_c+F_{\mathrm{op}}\,d\ell}$$

**c) Variables imposées.** Pour remplacer $S$ et $Q_c$ par $T$ et $V_c$, on pose

$$\boxed{G=U-TS-2V_c Q_c}$$

La différentiation conduit à

$$\boxed{dG=-S\,dT-2Q_c\,dV_c+F_{\mathrm{op}}\,d\ell}$$

**d) Deux chemins isothermes.** On note $\sigma_0(\ell,u)$ la charge surfacique au potentiel commun $u$, à $T$ fixé. À séparation infinie, on retrouve sur chaque face la charge d’une surface isolée calculée en Q25.

$$\boxed{\sigma_0(\ell_\infty,u)=\frac{2\varepsilon V_T}{\lambda_D}\sinh\left(\frac{u}{2V_T}\right)}$$

On charge d’abord les surfaces infiniment éloignées jusqu’à $V_0$, puis on les rapproche à potentiel fixé jusqu’à $\ell_0$. Il vient

$$\Delta G_1=-2A\int_0^{V_0}\sigma_0(\ell_\infty,u)\,du+\int_{\ell_\infty}^{\ell_0}F_{\mathrm{op}}(V_0,\ell)\,d\ell$$

On peut aussi les rapprocher à potentiel nul, puis les charger à séparation constante. À potentiel nul, le champ et la force d’interaction étudiée sont nuls. On obtient

$$\Delta G_2=-2A\int_0^{V_0}\sigma_0(\ell_0,u)\,du$$

Comme les états initial et final sont communs aux deux chemins, les variations de $G$ sont égales. On en déduit la relation (6).

$$\boxed{\int_{\ell_\infty}^{\ell_0}F_{\mathrm{op}}(V_0,\ell)\,d\ell=2A\int_0^{V_0}\left[\sigma_0(\ell_\infty,u)-\sigma_0(\ell_0,u)\right]du}$$

**e) Force et signe.** On dérive par rapport à la borne $\ell_0$ à $V_0$ fixé. En changeant le signe de la force de l’opérateur, on trouve

$$\boxed{F(V_0,\ell_0)=2A\int_0^{V_0}\frac{\partial\sigma_0}{\partial\ell}(\ell_0,u)\,du}$$

Pour $u>0$, montrons qu’écarter les surfaces augmente leur charge à potentiel fixé. Notons $V(x,\ell,u)$ le potentiel. On suppose le profil régulier et on pose $w(x)=\partial_\ell V(x,\ell,u)$ en gardant $x$ et $u$ fixes. En dérivant l’équation de Q14, on obtient

$$w''=\frac{\cosh(V/V_T)}{\lambda_D^2}\,w$$

Le potentiel de gauche est fixe, donc $w(0)=0$. La dérivée totale de $V(\ell,\ell,u)=u$ donne $w(\ell)=-V'(\ell^-)$. Cette valeur est strictement négative d’après Q33. Si $w'(0)$ était strictement positif, $w$ deviendrait positif puis le resterait, car $w''$ serait alors positif et la pente augmenterait. Une pente nulle donnerait $w$ identiquement nul. Ainsi $w'(0)<0$.

Or $\sigma_0=-\varepsilon V'(0^+)$. Par conséquent $\partial_\ell\sigma_0=-\varepsilon w'(0)$ est strictement positif. Pour $V_0>0$, **la force est répulsive**. Elle le reste pour $V_0<0$ par imparité de la charge en $u$ et inversion des bornes. Elle s’annule pour $V_0=0$.

### Q35

#### Solution

À $T$, $Z$ et $\varepsilon$ fixés, $\lambda_D$ est proportionnelle à $n_\infty^{-1/2}$. Une augmentation de la concentration ionique raccourcit donc la portée de la répulsion en $\exp(-\ell/\lambda_D)$. L’attraction de van der Waals en $1/\ell^3$ reste inchangée dans ce modèle.

La barrière d’énergie qui empêche le rapprochement peut devenir comparable à $k_B T$ ou disparaître. Les fluctuations thermiques permettent alors aux particules d’atteindre la zone attractive de courte portée. **L’ajout de sel peut provoquer l’agrégation.**

### Q36

#### Solution

Pour un agrégat compact sans vide, l’addition des volumes donne $R_N=aN^{1/3}$. La charge totale est $NQ_1$. En posant $\sigma_1=Q_1/(4\pi a^2)$, la charge moyenne par unité de surface externe vaut

$$\boxed{\sigma_N=\sigma_1 N^{1/3}}$$

Le module de la charge croît plus vite que l’aire. La densité surfacique augmente en valeur absolue, ce qui renforce la répulsion envers les colloïdes de même signe. **L’effet de charge seul freine la poursuite de la croissance.**

### Q37

#### Solution

La vitesse d’agrégation dépend de **la fréquence des rencontres** et de **la probabilité d’adhésion lors d’une rencontre**.

- À taille fixée, la fréquence des rencontres par unité de volume augmente comme le carré de la concentration en colloïdes pour des collisions binaires en milieu dilué. La diffusion brownienne est plus rapide à température élevée et à faible viscosité. Des particules plus grandes offrent une cible plus large mais diffusent plus lentement. Le brassage et, pour des tailles différentes, la sédimentation différentielle facilitent aussi les rencontres.
- L’adhésion dépend de la barrière d’énergie rapportée à $k_B T$, donc de la charge des particules, de l’écrantage par les ions et de l’intensité de l’attraction. La croissance modifie ces paramètres et réduit le nombre d’objets libres. Un cisaillement intense peut aussi briser les agrégats.

## Bilan

Les longueurs $L$ et $\lambda_D$ ont des origines différentes. La première mesure la hauteur sur laquelle le poids apparent travaille de $k_B T$. La seconde résulte de la redistribution des ions dans le champ qu’ils contribuent à créer. La couche diffuse compense la charge métallique, mais le modèle d’ions ponctuels surestime l’accumulation au contact. À potentiel commun imposé, la force entre les deux surfaces est répulsive. Sa portée diminue avec la concentration ionique, ce qui peut laisser l’attraction de van der Waals provoquer l’agrégation.
