# Mines-Ponts MP — Physique 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I du concours Mines-Ponts, filière MP, session 2018 (durée 3 h, calculatrice interdite), intitulée « Interaction laser-plasma à haut éclairement ». Le sujet comporte **21 questions** réparties en trois parties et s'appuie sur quatre documents :

- **Partie I (Q1–Q10) — Génération d'harmoniques dans les gaz** : modèle semi-classique de l'atome d'hydrogène soumis au champ laser (puits coulombien déformé, ionisation, accélération de l'électron, recombinaison et émission d'un photon) ; le mécanisme « en trois étapes » explique l'émission d'impulsions attosecondes et la sélection des harmoniques impaires.
- **Partie II (Q11–Q17) — Génération d'harmoniques sur un miroir plasma** : pulsation propre des oscillations d'un plasma, propagation et réflexion d'une onde électromagnétique dans un plasma de densité variable, puis excitation d'oscillations plasma par des paquets d'électrons (« Émission Cohérente de Sillage »).
- **Partie III (Q18–Q21) — Feuille mince** : expansion du plasma dans le vide et mesure de la température électronique à partir de la coupure du spectre émis.

On note $A=e^2/(4\pi\varepsilon_0)$ et l'on prend l'énergie potentielle nulle à l'infini.

**Limite de la source** : la valeur imprimée de $a_0$ en Q3, le tableau numérique du document i et les pics spectraux de la figure iv.b sont illisibles dans le texte extrait. Pour les questions concernées (Q3, Q20, Q21), la méthode est donnée et la réponse déductible du texte (notamment via la donnée $\langle W_c\rangle\simeq60$ eV de Q9) ; la limite est signalée question par question et dans la revue.

## Partie I — Génération d'harmoniques dans les gaz

**I.A — Champ laser et champ coulombien**

### Q1
#### Solution
La force exercée par le proton (charge $+e$) sur l'électron (charge $-e$) est la force de Coulomb :

$$\boxed{\vec F=-\frac{e^2}{4\pi\varepsilon_0}\,\frac{\vec r}{r^3}=-\frac{A}{r^2}\,\vec u_r}$$

Elle est radiale et sa norme ne dépend que de $r=\lVert\vec r\rVert$ : c'est une **force centrale**. Elle dérive de l'énergie potentielle (référence nulle à l'infini) :

$$\boxed{W_p(r)=-\frac{A}{r}=-\frac{e^2}{4\pi\varepsilon_0 r}}$$

puisque $F_r=-A/r^2=-\mathrm dW_p/\mathrm dr$.

### Q2
#### Solution
Sur le cercle de rayon $r$, la force de Coulomb est centripète :

$$m\frac{v^2}{r}=\frac{A}{r^2}$$

d'où $mv^2=A/r$. L'énergie mécanique vaut :

$$W_m=\frac{1}{2}mv^2-\frac{A}{r}$$

$$\boxed{W_m(r)=-\frac{e^2}{8\pi\varepsilon_0 r}}$$

La quantification $mrv=n\hbar$, élevée au carré, combinée à $mv^2=A/r$, donne $m^2r^2v^2=n^2\hbar^2$ puis $r=n^2\hbar^2/(mA)$ :

$$\boxed{r=a_0n^2}$$
avec
$$a_0=\frac{4\pi\varepsilon_0\hbar^2}{me^2}=\frac{\varepsilon_0h^2}{\pi me^2}$$

L'état fondamental correspond à **$n=1$** (énergie la plus basse). Numériquement, avec les constantes de l'énoncé, $a_0\simeq5\times10^{-11}\ \mathrm m$ et :

$$-W_0=\frac{e^2}{8\pi\varepsilon_0 a_0}\simeq2{,}3\times10^{-18}\ \mathrm J$$

$$\boxed{W_m(n=1)=-W_0\simeq-14\ \mathrm{eV}}$$

### Q3
#### Solution
Champ coulombien ressenti par l'électron dans l'état fondamental ($a_0\simeq5\times10^{-11}\ \mathrm m$, valeur cohérente avec le calcul de Q2) :

$$E_c=\frac{e}{4\pi\varepsilon_0 a_0^2}$$

$$\boxed{E_c\simeq6\times10^{11}\ \mathrm{V\cdot m^{-1}}}$$

Puissance de l'impulsion (enveloppe rectangulaire de durée $T=50$ fs) :

$$P=\frac{W_T}{T}$$

$$\boxed{P\simeq2\times10^{13}\left(\frac{W_T}{1\ \mathrm J}\right)\ \mathrm W}$$

Le disque éclairé étant uniforme, $P=\frac12\varepsilon_0cE_0(z)^2\,\pi R(z)^2$. À la lentille ($z=-f'$), $R=D/2$ :

$$\boxed{E_\ell=E_0(-f')=\sqrt{\frac{8P}{\pi\varepsilon_0cD^2}}}$$

Au foyer, les deux expressions de $\tan\alpha$ ($D/(2f')\simeq\lambda_0/(\pi R_0)$) donnent $R_0\simeq2\lambda_0f'/(\pi D)$, d'où :

$$\boxed{E_f=E_0(0)=\frac{1}{R_0}\sqrt{\frac{2P}{\pi\varepsilon_0c}}=\frac{\pi D}{2\lambda_0f'}\sqrt{\frac{2P}{\pi\varepsilon_0c}}}$$

Le gain de focalisation vaut $E_f/E_\ell=(D/2)/R_0=\pi D^2/(4\lambda_0f')\gg1$.

**Comparaison de $E_c$ et $E_f$.** Les cases numériques du tableau du document i (cible « gaz ») ne sont pas lisibles dans le texte extrait ; on évalue $E_f$ à partir de la donnée indépendante de Q9, $U_p=\langle W_c\rangle=e^2E_f^2/(4m\omega_0^2)\simeq60$ eV, avec $\omega_0=2\pi c/\lambda_0\simeq2{,}4\times10^{15}\ \mathrm{s^{-1}}$ :

$$E_f=\frac{2\omega_0}{e}\sqrt{mU_p}$$

$$\boxed{E_f\simeq9\times10^{10}\ \mathrm{V\cdot m^{-1}}}$$
$$\boxed{\frac{E_f}{E_c}\simeq0{,}15}$$

**Conclusion** : $E_f<E_c$ mais du même ordre de grandeur — le champ laser déforme fortement le puits coulombien sans dépasser le champ atomique. Comme on le verra en Q7, le champ de suppression de barrière vaut $E_c/16<E_f$ : l'ionisation est possible.

**I.B — Un mécanisme en trois étapes**

### Q4
#### Solution
Le mouvement étudié est selon $(O,\vec u_x)$, dans le plan $z=0$ : le terme $k_0z$ y est exactement nul. Même pour un atome de taille finie, la variation de phase sur une distance $a_0$ selon $z$ vaut :

$$k_0a_0=\frac{2\pi a_0}{\lambda_0}\simeq4\times10^{-4}\ \mathrm{rad}\ll1$$

Le champ est donc **spatialement uniforme à l'échelle de l'atome** (il varie en revanche au cours du temps).

### Q5
#### Solution
La distance proton-électron est $r=|x|$, donc :

$$\boxed{W_p(x)=-\frac{A}{|x|}=-\frac{e^2}{4\pi\varepsilon_0|x|}}$$

C'est une fonction paire, qui tend vers $-\infty$ en $x=0$ et vers $0^-$ quand $|x|\to\infty$ : c'est bien l'allure du puits de la figure ii.a.

### Q6
#### Solution
Force de Lorentz due au laser :

$$\vec F_{\rm las}=-e(\vec E+\vec v\times\vec B)$$

Relation de structure de l'onde plane harmonique (propagation selon $+\vec u_z$), supposée localement valable :

$$\vec B=\frac{\vec u_z\times\vec E}{c}$$

En norme $B=E/c$, donc $\lVert\vec v\times\vec B\rVert\le(v/c)E$. Si **$v\ll c$** (mouvement non relativiste), le terme magnétique est négligeable : à $t$ fixé, la force $\vec F_{\rm las}\simeq-eE_f\cos(\omega_0t)\,\vec u_x$ est uniforme en espace (Q4) et dérive d'un potentiel. En le prenant nul en $x=0$ :

$$\boxed{W_{p,\rm las}(x,t)=eE_f\,x\cos(\omega_0t)}$$

$$\boxed{W_{p,\rm tot}(x,t)=-\frac{A}{|x|}+eE_f\,x\cos(\omega_0t)}$$

La force est conservative **à instant fixé** (condition $v\ll c$) ; le potentiel dépendant du temps, l'énergie mécanique de l'électron seul n'est pas conservée.

Dans la situation de la figure ii.b (sortie facilitée vers les $x>0$), le terme laser doit abaisser le potentiel à droite, donc $\cos(\omega_0t)<0$ : **le champ électrique est dirigé vers les $x<0$** (la force sur l'électron, $-e\vec E$, pointe vers les $x>0$).

### Q7
#### Solution
Posons $E(t)=E_f\cos(\omega_0t)$ et $s=|x|$ du côté de la sortie (signe de $x$ opposé à celui de $E$) :

$$W(s)=-\frac{A}{s}-e|E|s$$

Le maximum vérifie $\mathrm dW/\mathrm ds=A/s^2-e|E|=0$ (et $\mathrm d^2W/\mathrm ds^2=-2A/s^3<0$) :

$$\boxed{\tilde x_0=-\mathrm{sgn}(E)\sqrt{\frac{A}{e|E|}}}$$
$$\boxed{W_{p,\rm tot}(\tilde x_0,t)=-2\sqrt{Ae|E|}}$$

Le sommet de la barrière est au plus bas quand $|E|=E_f$ : il y a **deux instants privilégiés par cycle optique**, $t=j\pi/\omega_0$ (extrema du champ, séparés de $T_0/2$), avec alternance du côté de sortie.

Au seuil de suppression de la barrière, le sommet atteint le niveau $-W_0$ de l'état fondamental :

$$-2\sqrt{AeE_{f,i}}=-W_0$$

$$\boxed{E_{f,i}=\frac{W_0^2}{4Ae}=\frac{E_c}{16}\simeq3{,}5\times10^{10}\ \mathrm{V\cdot m^{-1}}}$$

(au seuil, $\lvert\tilde x_0\rvert=4a_0\simeq0{,}2\ \mathrm{nm}$). Avec $E_f\simeq9\times10^{10}\ \mathrm{V\cdot m^{-1}}$ (Q3) $>E_{f,i}$ : **oui, l'ionisation est possible** dans les conditions expérimentales (cible « gaz »), sans même invoquer l'effet tunnel.

### Q8
#### Solution
Pour $t\ge t_i$, l'électron n'est soumis qu'au champ laser :

$$m\ddot x=-eE_f\cos(\omega_0t)$$

Avec $\dot x(t_i)=0$ et $x(t_i)=x_0$ :

$$\boxed{\dot x(t)=\frac{eE_f}{m\omega_0}\bigl[\sin(\omega_0t_i)-\sin(\omega_0t)\bigr]}$$

$$\boxed{x(t)=x_0+\frac{eE_f}{m\omega_0^2}\bigl[\cos(\omega_0t)-\cos(\omega_0t_i)+\omega_0(t-t_i)\sin(\omega_0t_i)\bigr]}$$

Condition a posteriori : l'échelle d'excursion est $b=eE_f/(m\omega_0^2)\simeq3\ \mathrm{nm}$ ; il faut donc

$$\boxed{\lvert x_0\rvert\ll b=\frac{eE_f}{m\omega_0^2}}$$

ce qui est vérifié, puisque $x_0\sim4a_0\simeq0{,}2\ \mathrm{nm}$ au seuil (Q7).

### Q9
#### Solution
À l'instant de recombinaison $t_r>t_i$ (tel que $x(t_r)=0$), l'énergie cinétique vaut, d'après Q8 :

$$\boxed{W_c(t_r)=\frac{e^2E_f^2}{2m\omega_0^2}\bigl[\sin(\omega_0t_r)-\sin(\omega_0t_i)\bigr]^2}$$

Sa moyenne sur une période (énergie pondéromotrice de l'oscillation) est :

$$\boxed{\langle W_c\rangle=\frac{e^2E_f^2}{4m\omega_0^2}=U_p}$$

On donne $\langle W_c\rangle\simeq60$ eV, donc $W_{c,\max}\simeq3{,}2\langle W_c\rangle\simeq1{,}9\times10^2$ eV. Lors de la recombinaison, le photon emporte l'énergie cinétique de retour plus l'énergie de liaison $W_0\simeq14$ eV :

$$h\nu_{\max}=W_{c,\max}+W_0$$

$$\boxed{h\nu_{\max}\simeq2{,}1\times10^2\ \mathrm{eV}}$$
$$\boxed{\nu_{\max}\simeq5\times10^{16}\ \mathrm{Hz}}$$

L'impulsion brève exploite une étendue spectrale de l'ordre de $\nu_{\max}$, d'où :

$$\boxed{\delta T\sim\frac{1}{\nu_{\max}}\simeq2\times10^{-17}\ \mathrm s\simeq20\ \mathrm{as}}$$

### Q10
#### Solution
Le signal $s_0$ est $T_0$-périodique : il se décompose en série de Fourier sur les pulsations $n\omega_0$. Le retard de propagation, le changement de signe et la somme sont des opérations **linéaires**, qui agissent séparément sur chaque composante : il suffit de raisonner sur $s_0(t)=S_0\cos(\omega t)$.

À la distance $x$ de l'atome (retard de propagation $x/c$ pour les deux signaux) :

$$s_+(x,t)=S_0\cos\bigl[\omega(t-x/c)\bigr]$$

$$s_-(x,t)=-S_0\cos\bigl[\omega(t-x/c)-\omega T_0/2\bigr]$$

L'amplitude de la somme $s=s_++s_-$ vaut $2S_0\bigl|\sin(\omega T_0/4)\bigr|$. Elle est maximale si

$$\boxed{\omega=(2p+1)\omega_0}$$
pour tout $p\in\mathbb N$

**Spectre du train d'impulsions** : peigne de **harmoniques impaires** de $\omega_0$ (les ordres pairs sont annulés par la superposition en opposition de phase), espacées de $2\omega_0$, avec une coupure de rang $\nu_{\max}/\nu_0\simeq1{,}3\times10^2$ d'après Q9 — soit un train d'impulsions attosecondes émises deux fois par période optique $T_0$.

## Partie II — Génération d'harmoniques sur un miroir plasma

**II.A — Pulsation propre**

### Q11
#### Solution
Pour un déplacement $X>0$ du nuage électronique (longueur $L$, centré en $X$) par rapport au nuage d'ions fixes (centré en 0), la densité volumique de charge est formée de deux créneaux :

| intervalle | charges présentes | $\rho(x)$ |
|---|---|---|
| $x<-L/2$ | aucune | $0$ |
| $-L/2<x<-L/2+X$ | ions seuls | $+ne$ |
| $-L/2+X<x<L/2$ | ions et électrons | $0$ |
| $L/2<x<L/2+X$ | électrons seuls | $-ne$ |
| $x>L/2+X$ | aucune | $0$ |

Par planéité, $\vec E=E_x(x)\vec u_x$ et Maxwell-Gauss donne $\mathrm dE_x/\mathrm dx=\rho/\varepsilon_0$. Le champ étant nul à gauche de la première couche, il vaut, dans toute la zone de recouvrement neutre :

$$\boxed{\vec E=\frac{neX}{\varepsilon_0}\,\vec u_x}$$

(champ **constant**, imposé par les charges accumulées aux bords — et non nul). Pour l'électron central :

$$m\ddot X=-eE_x=-\frac{ne^2}{\varepsilon_0}X$$

$$\ddot X+\omega_p^2X=0$$
avec
$$\boxed{\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}}$$

**II.B — Propagation dans un plasma homogène**

### Q12
#### Solution
Équations de Maxwell (champs réels) :

$$\begin{aligned}
\nabla\cdot\vec E&=\frac{\rho}{\varepsilon_0}\\
\nabla\cdot\vec B&=0\\
\nabla\times\vec E&=-\frac{\partial\vec B}{\partial t}\\
\nabla\times\vec B&=\mu_0\vec j+\frac{1}{c^2}\frac{\partial\vec E}{\partial t}
\end{aligned}$$

Ions fixes, électrons non relativistes, plasma localement neutre : $m\partial_t\vec v=-e\vec E$ et $\vec j=-ne\vec v$, d'où $\partial_t\vec j=(ne^2/m)\vec E$. En notation complexe $e^{i\omega t}$ :

$$\boxed{\underline{\sigma}=\frac{ne^2}{im\omega}=-i\frac{\varepsilon_0\omega_p^2}{\omega}}$$

Par double rotationnel de Maxwell-Faraday (avec $\nabla\cdot\vec E=0$ en zone neutre), l'équation de propagation est :

$$\boxed{\frac{\partial^2\vec E}{\partial t^2}-c^2\Delta\vec E+\omega_p^2\vec E=0}$$

L'onde plane $e^{i(\omega t-\vec k\cdot\vec r)}$ donne la relation de dispersion :

$$\boxed{\omega^2=\omega_p^2+c^2k^2}$$

À $\omega$ fixée, $k^2$ s'annule pour la densité critique :

$$\boxed{n_c=\frac{m\varepsilon_0\omega^2}{e^2}}$$

Pour $n>n_c$ : $k^2<0$, le champ transmis est **évanescent** (décroissance sur la longueur $c/\sqrt{\omega_p^2-\omega^2}$) ; il n'y a pas d'onde progressive transmise : pour un plasma semi-infini non dissipatif, **l'onde incidente est totalement réfléchie**.

### Q13
#### Solution
En incidence normale, la réflexion a lieu au point de retournement où $k=0$, soit $\omega_p(x_c)=\omega$ ou $n_e(x_c)=n_c$. Dans la rampe exponentielle $n_e(x)=n_{\max}e^{x/L}$ ($-3L\le x<0$) :

$$\boxed{x_c=L\ln\frac{n_c}{n_{\max}}}$$

Ce résultat appartient à la rampe si $n_{\max}e^{-3}\le n_c<n_{\max}$ (sachant $n_{\max}>n_c$) ; sinon, le saut de densité en $x=-3L$ suffit à interdire la propagation et la réflexion a lieu dès le bord.

### Q14
#### Solution
Le milieu est invariant par translation selon $y$ : la composante tangentielle du vecteur d'onde se conserve au cours de la propagation (raccordement des phases le long de chaque couche) :

$$k_y=\frac{\omega}{c}\sin\beta=\mathrm{cste}$$

La dispersion locale donne :

$$k_x^2=\frac{\omega^2}{c^2}\left(1-\frac{n_e(x)}{n_c}\right)$$

La réflexion oblique a lieu pour $k_x=0$, soit $n_e(x_r)=n_c\cos^2\beta$. Dans la rampe :

$$\boxed{x_r=x_c+2L\ln(\cos\beta)}$$

Comme $\cos\beta<1$, on a $x_r<x_c$ : la réflexion oblique se fait **plus près de la surface** (à plus faible densité) qu'en incidence normale ; on retrouve $x_c$ pour $\beta=0$.

**II.C — Excitation d'ondes plasma à la surface**

### Q15
#### Solution
Le paquet passe en $x=-3L$ à $t=0$ avec la vitesse $v$ constante :

$$\boxed{t_0(x)=\frac{x+3L}{v}}$$

Pour $t>t_0(x)$, l'oscillateur local, de pulsation $\omega_p(x)$, a démarré avec une phase nulle au passage du paquet :

$$\phi(x,t)=\omega_p(x)\bigl[t-t_0(x)\bigr]$$

Dans la rampe, $\omega_p\propto\sqrt{n_e}$, donc $\omega_p(x)=\omega_{\max}e^{x/(2L)}$, d'où :

$$\boxed{\phi(x,t)=\omega_{\max}e^{x/(2L)}\left(t-\frac{x+3L}{v}\right)}$$

### Q16
#### Solution
Le vecteur d'onde local est $\vec k_p=-\overrightarrow{\mathrm{grad}}\,\phi$, donc à $t$ fixé :

$$k_{p,x}=-\frac{\partial\phi}{\partial x}=\omega_p(x)\left[\frac{1}{v}-\frac{t-t_0(x)}{2L}\right]$$

La condition d'émission $k_{p,x}=0$ (soit $\vec k_p\cdot\vec u_x=0$) donne :

$$\boxed{t-t_0(x)=\frac{2L}{v}}$$

Pour un paquet entrant ($v>0$), cet instant est bien postérieur au passage du paquet : **les oscillations plasma peuvent émettre un rayonnement**. Si le paquet se déplaçait vers les $x<0$ ($v<0$ en algébrique), l'annulation de $k_{p,x}$ exigerait $t<t_0(x)$, c'est-à-dire une émission **avant** l'excitation : c'est impossible, il n'y aurait pas eu d'émission.

### Q17
#### Solution
Le front d'onde laser arrive en $M(-3L,y)$ avec un retard égal à la projection de $\overrightarrow{M_0M}$ sur la direction incidente, divisée par $c$ :

$$\Delta t=\frac{y\sin\beta}{c}$$

Le paquet d'électrons passe donc en $(x,y)$ à l'instant :

$$\boxed{t_0(x,y)=\frac{x+3L}{v}+\frac{y\sin\beta}{c}}$$

La phase vaut $\phi=\omega_p(x)[t-t_0(x,y)]$ ; la condition d'émission de Q16 (dérivation en $x$ à $y$ fixé, où le terme en $y$ disparaît) est inchangée : $t=t_0(x,y)+2L/v$. À $t$ fixé, les points d'émission forment donc la **droite**

$$\boxed{x+\frac{v\sin\beta}{c}\,y=vt-5L}$$

pour $-3L\le x<0$ (zone de gradient), parallèle à la nappe d'électrons ($x=vt-3L$ au même instant), qu'elle suit à la distance $2L$ selon $x$ : c'est le **sillage** du paquet.

**Cohérence** : deux points voisins de la droite, séparés de $\mathrm dy$ selon $y$, émettent avec un retard $\sin\beta\,\mathrm dy/c$ ; dans la direction spéculaire (réfléchie), la différence de trajet optique vaut exactement $\sin\beta\,\mathrm dy$ et compense ce retard : les émissions s'y ajoutent en phase. D'où le nom **« Émission Cohérente de Sillage » (ECS)**.

**Spectre de l'ECS** : le mécanisme se répète à chaque cycle optique ; il n'y a pas ici la symétrie de demi-période de Q10, donc des **harmoniques entières de $\omega_0$, paires et impaires**, avec une coupure $\omega_{\rm coup}\simeq\omega_{\max}$ fixée par la densité la plus élevée.

## Partie III — Interaction d'une impulsion avec une feuille mince

### Q18
#### Solution
Si $d\sim n^{-1/3}$ désigne la distance typique entre particules, l'énergie d'interaction coulombienne typique vaut $e^2/(4\pi\varepsilon_0d)$. Si la température est assez élevée pour que $k_B\theta_e$ domine nettement cette énergie, les interactions ne contribuent pas à l'énergie interne : le plasma peut être modélisé comme un **gaz parfait**.

L'expansion dans le vide est une détente libre : pas de travail des forces de pression extérieures ($P_{\rm ext}=0$), pas d'échange de chaleur, pas d'apport laser supplémentaire. Entre deux états de même énergie cinétique macroscopique, le premier principe donne $\Delta U=0$. Pour un gaz parfait de composition fixée, $U$ ne dépend que de la température, donc :

$$\boxed{\theta_e\ \text{reste inchangée pendant l'expansion}}$$

### Q19
#### Solution
Par unité de surface, la conservation du nombre d'électrons s'écrit (égalité des aires sous les profils de densité) :

$$n_{0,\max}\delta=n_{L,\max}(\delta+2L)$$

$$\boxed{n_{L,\max}=n_{0,\max}\frac{\delta}{\delta+2L}}$$

Comme $\omega_p\propto\sqrt n$ :

$$\boxed{\omega_{L,\max}=\omega_{0,\max}\sqrt{\frac{\delta}{\delta+2L}}=\frac{\omega_{0,\max}}{\sqrt{1+2L/\delta}}}$$

### Q20
#### Solution
Dans ce premier modèle, $\theta_e$ est indépendante de $\delta$, donc $L=c_sT$ l'est aussi (même matériau, même durée d'impulsion $T$). En inversant Q19 avec le rang de coupure $H_\delta=\omega_{L,\max}/\omega_0$ lu sur la figure iv.b et $\omega_{0,\max}\simeq18{,}7\,\omega_0$ :

$$L=\frac{\delta}{2}\left[\left(\frac{18{,}7}{H_\delta}\right)^2-1\right]$$

La relation $L=c_sT$ avec $c_s=\sqrt{Zk_B\theta_e/m_i}$ donne alors :

$$\boxed{\theta_e=\frac{m_i}{Zk_B}\left(\frac{L}{T}\right)^2\simeq9{,}5\times10^4\left(\frac{L}{1\ \mathrm{nm}}\right)^2\ \mathrm K}$$

(carbone : $Z=6$, $m_i=2\times10^{-26}$ kg, $T=50$ fs). **Limite** : les pics de la figure iv.b n'étant pas lisibles dans le texte extrait, aucun rang n'est attribué à une épaisseur donnée ici ; si les dernières raies visibles se situent dans la plage graduée 12–19, on obtient un ordre de grandeur $\theta_e\sim10^6$ K (échelle conditionnelle, voir revue).

### Q21
#### Solution
Dans ce second modèle, l'énergie cinétique totale des électrons, $\frac32Nk_B\theta_e$, est constante ; à surface éclairée fixée, $N\propto\delta$, donc :

$$\boxed{\theta_e(\delta)=\theta_e(\delta_0)\frac{\delta_0}{\delta}}$$

Alors $L(\delta)=c_s(\delta)T=L_0\sqrt{\delta_0/\delta}$ et, d'après Q19 :

$$\boxed{\omega_{L,\max}=\frac{\omega_{0,\max}}{\sqrt{1+\dfrac{2L_0}{\delta_0}\left(\dfrac{\delta_0}{\delta}\right)^{3/2}}}}$$

Les deux modèles prédisent une coupure croissante avec $\delta$, conforme au texte du document iv ; calibrés sur la même feuille $\delta_0=100$ nm, le second prédit en plus une chute **plus prononcée** de la coupure pour les feuilles minces (plasma plus chaud, donc gradient $L$ plus long). Pour trancher, on extrait la longueur $L$ déduite de chaque spectre lu : $L$ à peu près constant → premier modèle ; $L\sqrt{\delta}$ à peu près constant → second modèle. Les spectres iv.b étant illisibles dans l'extraction, aucun des deux modèles n'est retenu ici (voir revue).

## Bilan

- **Partie I (gaz)** : modèle de Bohr ($a_0=\varepsilon_0h^2/(\pi me^2)\simeq5\times10^{-11}$ m, $-W_0\simeq14$ eV) ; champ focalisé $E_f\simeq9\times10^{10}$ V/m $\sim E_c/7$ avec $E_c\simeq6\times10^{11}$ V/m ; ionisation par suppression de barrière au seuil $E_{f,i}=E_c/16\simeq3{,}5\times10^{10}$ V/m, atteint ici ; trajectoire de l'électron libre $x(t)=x_0+b[\cos\omega_0t-\cos\omega_0t_i+\omega_0(t-t_i)\sin\omega_0t_i]$ avec $b=eE_f/(m\omega_0^2)\simeq3$ nm ; énergie de retour maximale $3{,}2U_p$ avec $U_p=e^2E_f^2/(4m\omega_0^2)\simeq60$ eV ; impulsion de durée $\delta T\sim h/(3{,}2U_p+W_0)\simeq20$ as ; sélection des **harmoniques impaires** par la superposition de deux émissions décalées de $T_0/2$.
- **Partie II (miroir plasma)** : pulsation plasma $\omega_p=\sqrt{ne^2/(m\varepsilon_0)}$ ; dispersion $\omega^2=\omega_p^2+c^2k^2$ et conductivité $\underline\sigma=-i\varepsilon_0\omega_p^2/\omega$ ; densité critique $n_c=m\varepsilon_0\omega^2/e^2$, au-delà de laquelle l'onde est évanescente (réflexion totale) ; réflexion à $n_e=n_c$ (incidence normale : $x_c=L\ln(n_c/n_{\max})$ ; oblique : $x_r=x_c+2L\ln\cos\beta$, plus près de la surface) ; condition d'émission $k_{p,x}=0$ soit $t-t_0(x)=2L/v$, satisable seulement pour un paquet entrant ; droite d'émission $x+(v\sin\beta/c)y=vt-5L$ et cohérence dans la direction spéculaire (ECS) ; spectre : harmoniques entières de $\omega_0$ jusqu'à $\omega_{\max}$.
- **Partie III (feuille mince)** : détente libre dans le vide → $\theta_e$ inchangée pour une feuille donnée ; conservation du nombre d'électrons par unité de surface $n_{L,\max}=n_{0,\max}\delta/(\delta+2L)$ ; $\omega_{L,\max}=\omega_{0,\max}/\sqrt{1+2L/\delta}$ ; mesure de $\theta_e$ via $L=c_sT$ et $\theta_e=m_iL^2/(Zk_BT^2)$ ; second modèle $\theta_e\propto1/\delta$ et $\omega_{L,\max}=\omega_{0,\max}/\sqrt{1+(2L_0/\delta_0)(\delta_0/\delta)^{3/2}}$.
- **Limites** : valeur imprimée de $a_0$ (Q3), tableau du document i (Q3) et spectres de la figure iv.b (Q20–Q21) illisibles dans l'extraction → méthodes données, réponses déductibles du texte, aucune valeur inventée (voir revue).
