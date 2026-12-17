# Centrale-Supélec MP — Physique-chimie 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de quatre heures, porte sur quatre expériences ou procédés liés au ruban adhésif : le pelage, le décapage préalable du support, la mesure de biréfringence et l’exfoliation du graphite. Les quatre parties sont indépendantes. Les repères Q1 à Q60 distinguent les sous-questions ; le numéro d’origine est rappelé dans chaque solution.

## Partie I — Pelage d’un ruban adhésif collé sur un substrat plan

**I.A — Principe de l’essai de pelage**

### Q1
#### Solution

**I.A.1)** Une **liaison covalente**, formée par mise en commun d’électrons, demande en général beaucoup plus d’énergie pour être rompue qu’une interaction de van der Waals entre deux molécules.

### Q2
#### Solution

**I.A.2) a)** La composante de la force suivant le vecteur unitaire dirigé vers les $r$ croissants est
$$F_r=-\frac{\mathrm dE_{LJ}}{\mathrm dr}
=\frac{12\alpha}{r^{13}}-\frac{6\beta}{r^7}.$$
Le terme d’énergie en $+\alpha/r^{12}$ est **répulsif** ; le terme en $-\beta/r^6$ est **attractif**.

### Q3
#### Solution

**I.A.2) b)** Le potentiel s’annule à $r_z=(\alpha/\beta)^{1/6}$. Sa dérivée s’annule et change de signe à $r_m=(2\alpha/\beta)^{1/6}$. Le tracé est donc celui d’un puits :

| $r$ | $0^+$ | $r_z$ | $r_m$ | $+\infty$ |
|---|---:|---:|---:|---:|
| $E_{LJ}$ | $+\infty$ | $\searrow 0$ | $\searrow -\beta^2/(4\alpha)$ | $\nearrow 0^-$ |

L’énergie à fournir pour dissocier la paire à partir de l’équilibre est la hauteur entre le fond du puits et l’asymptote $E=0$ :
$$\boxed{D=\frac{\beta^2}{4\alpha}}.$$

### Q4
#### Solution

**I.A.2) c)** Les interactions ont une courte portée. Sur une interface homogène, le nombre de contacts moléculaires à rompre est proportionnel à l’aire réelle de contact. À énergie moyenne de séparation par contact fixée et effets de bord négligés, **$W_{\rm adh}=\gamma A$**, avec $\gamma$ en $\mathrm{J\,m^{-2}}$.

### Q5
#### Solution

**I.A.3) a)** Soit $\vec t$ le vecteur unitaire de $L$ vers $I$, de même direction et de même sens que $\vec F_p$. L’inextensibilité impose $\mathrm d(LI)=\mathrm dx_L$. L’angle étant constant, $\mathrm d\vec t=\vec 0$. Par dérivation de $\overrightarrow{OI}=\overrightarrow{OL}+LI\,\vec t$,
$$\mathrm d\vec\ell_I=(\vec u_x+\vec t)\,\mathrm dx_L.$$
En comptant $\theta$ depuis le support du côté déjà pelé, $\vec t=-\cos\theta\,\vec u_x+\sin\theta\,\vec u_y$. Ainsi,
$$\boxed{\mathrm d\vec\ell_I=\big[(1-\cos\theta)\vec u_x+\sin\theta\,\vec u_y\big]\,\mathrm dx_L}.$$
Par produit scalaire avec $F_p\vec t$,
$$\boxed{\delta W_p=F_p(1-\cos\theta)\,\mathrm dx_L}.$$

### Q6
#### Solution

**I.A.3) b)** L’aire décollée est $b\,\mathrm dx_L$. Le travail quasi-statique est entièrement consacré à la séparation :
$$\boxed{F_p=\frac{\gamma b}{1-\cos\theta}}.$$
L’écriture indépendante de la convention d’angle est $F_p=\gamma b/(1+\vec t\cdot\vec u_x)$ : si l’on cote l’angle supplémentaire depuis $+\vec u_x$, le dénominateur s’écrit $1+\cos\theta_+$.

### Q7
#### Solution

**I.A.4) a)** À angle et rayon d’enroulement constants, la tangente au cylindre et son intersection $L$ avec le plan du support sont fixes dans le laboratoire. Le support se déplace vers les $x$ décroissants. Dans le repère lié au support,
$$\boxed{x_L(t)=x_L(0)+\|\vec V_0\|t}.$$

### Q8
#### Solution

**I.A.4) b)** La longueur du brin libre est constante. La longueur enroulée par seconde doit être égale à celle libérée au front. Sans glissement, à rayon effectif $r_0$,
$$\boxed{r_0|\Omega|=\|\vec V_0\|},$$
le sens de rotation étant celui de l’enroulement.

### Q9
#### Solution

**I.A.4) c)** À $90^\circ$, le brin libre est à l’aplomb du front et la force est normale au support. **$F_p=\gamma b$** : la mesure de la force donne directement l’énergie d’adhésion par unité d’aire après division par la largeur. Ce réglage initial ne dispense pas de synchroniser les vitesses.

**I.B — Modélisation du comportement dynamique du ruban au cours de l’essai**

### Q10
#### Solution

**I.B.1)** **Oui**, à l’approximation où le laboratoire est galiléen : le référentiel du support est en translation rectiligne uniforme par rapport à lui.

### Q11
#### Solution

**I.B.2)** L’extrémité entraînée est à l’abscisse $\ell_0+V_pt$. La longueur du ressort est la différence des abscisses de ses extrémités :
$$\boxed{\ell(t)=\ell_0+V_pt-x_L(t)}.$$

### Q12
#### Solution

**I.B.3)** Initialement, la masse est au repos et la force du ressort est nulle. L’adhérence peut ensuite maintenir $x_L=0$ avec un frottement $f=-kV_pt$, jusqu’à $kV_pt=F_p$. Il y a donc d’abord **stick**, de durée
$$\boxed{t_0=\frac{F_p}{kV_p}}.$$

### Q13
#### Solution

**I.B.4)** Dès le glissement vers $+x$, le frottement vaut $-(1-\varepsilon)F_p$ en projection. La loi de Newton donne
$$m\ddot x_L=k(V_pt-x_L)-(1-\varepsilon)F_p.$$
C’est l’équation d’un oscillateur forcé, de pulsation propre
$$\boxed{\omega_0=\sqrt{k/m}}.$$

### Q14
#### Solution

**I.B.5)** Posons $d=F_p/k$ et $h=\varepsilon d$. Avec $t'=t-t_0$, le second membre de l’équation ramenée au coefficient un devant $\ddot x_L$ est $\omega_0^2(V_pt'+h)$. D’où $C_3=h$. La continuité de la position et de la vitesse donne $C_1+C_3=0$ et $\omega_0 C_2+V_p=0$. Ainsi,
$$\begin{aligned}
C_1&=-\varepsilon F_p/k,\\
C_2&=-V_p/\omega_0,\\
C_3&=\varepsilon F_p/k.
\end{aligned}$$

### Q15
#### Solution

**I.B.6) a)** Notons $u=\omega_0t'$, $s=\ell-\ell_0$, $s_c=d-h$ et $B=V_p/\omega_0$. La solution donne
$$\begin{aligned}
s&=s_c+h\cos u+B\sin u,\\
v_L&=V_p(1-\cos u)+\omega_0h\sin u.
\end{aligned}$$
Sur les deux portraits, placer le départ en **$(1{,}0\,\mathrm{mm},0)$**. L’ellipse est centrée en $(s_c,V_p)$. Au départ $\dot s=V_p>0$ et $\dot v_L=\omega_0^2h>0$ : la flèche va vers la droite et le haut, dans le **sens trigonométrique**.

### Q16
#### Solution

**I.B.6) b)** Le premier retour sur l’axe $v_L=0$ après le départ correspond à une tangente horizontale sur $x_L(t')$. En factorisant $v_L$ par $2\sin(u/2)$, on obtient pour ce retour
$$u_1=2\pi-2\arctan\!\left(\frac{\omega_0h}{V_p}\right).$$
C’est la deuxième intersection de l’ellipse avec l’axe horizontal, à $s_1=s_c-h=0{,}70\,\mathrm{mm}$. Le frottement statique peut équilibrer $ks_1<F_p$.

| Figure | $V_p$ ($\mathrm{m\,s^{-1}}$) | $\omega_0t'_1$ | $t'_1$ | Minimum de $v_L$ sur l’ellipse mathématique ($\mathrm{m\,s^{-1}}$) |
|---|---:|---:|---:|---:|
| A | 2,0 | $5{,}00$ | $0{,}50\,\mathrm{ms}$ | $-0{,}50$ |
| B | 20 | $6{,}13$ | $0{,}61\,\mathrm{ms}$ | $-0{,}056$ |

**Le slip cesse dans les deux cas.** Sur B, le passage de la solution prolongée sous l’axe est trop faible pour être distingué sûrement à l’échelle du dessin ; le minimum calculé vaut $V_p-\sqrt{V_p^2+(\omega_0h)^2}$.

### Q17
#### Solution

**I.B.6) c)** Conserver sur chaque figure la branche de slip jusqu’à $t'_1$. Tracer ensuite un palier de $x_L$ à la cote $x_1=V_pt'_1+2h$, soit environ **$1{,}30\,\mathrm{mm}$ sur A** et **$12{,}6\,\mathrm{mm}$ sur B**. Pendant ce palier, le portrait suit l’axe $v_L=0$ de $s_1=0{,}70\,\mathrm{mm}$ vers $d=1{,}0\,\mathrm{mm}$. Le temps d’arrêt vaut
$$\boxed{\Delta t_{\rm stick}=\frac{2h}{V_p}}$$
soit respectivement $0{,}15\,\mathrm{ms}$ et $0{,}015\,\mathrm{ms}$. Répéter le même arc et le même segment sur le portrait ; sur le graphe temporel, répéter la montée et le palier par translation, sans jamais faire décroître $x_L$.

## Partie II — Préparation du substrat préalablement à l’essai de pelage

**II.A — Comparaison de différents acides minéraux**

### Q18
#### Solution

**II.A.1)** Dans **$\mathrm{H{-}Cl}$**, Cl porte trois doublets non liants. Une structure de Lewis sans charges formelles pour l’acide sulfurique est **$\mathrm{HO{-}S(=O)_2{-}OH}$**. Chaque oxygène porte deux doublets non liants ; S, de la troisième période, ne porte pas de doublet libre dans cette représentation.

### Q19
#### Solution

**II.A.2)** Pour oxyder Cu en $\mathrm{Cu^{2+}}$, il faut un oxydant suffisamment fort. Le potentiel standard du couple $\mathrm{H^+/H_2}$ est $0\,\mathrm V$, inférieur à $0{,}34\,\mathrm V$ pour $\mathrm{Cu^{2+}/Cu}$. **Ni l’acide chlorhydrique ni l’acide sulfurique** ne conviennent par leur seule action dans le modèle donné : chlorure et sulfate y sont électro-inactifs.

**L’acide nitrique convient** : le couple $\mathrm{NO_3^-/NO}$ a pour potentiel standard $0{,}96\,\mathrm V$. La réaction favorisée est
$$3\,\mathrm{Cu}+2\,\mathrm{NO_3^-}+8\,\mathrm{H^+}
\longrightarrow 3\,\mathrm{Cu^{2+}}+2\,\mathrm{NO}+4\,\mathrm{H_2O}.$$
Cette comparaison ne suppose pas l’intervention d’un oxydant extérieur, tel le dioxygène dissous.

**II.B — Étude d’une étape de la synthèse de l’acide sulfurique**

### Q20
#### Solution

**II.B.1)** Les trois figures favorisent les **basses températures** pour la conversion à l’équilibre. La figure 4 favorise les **pressions élevées** à composition initiale fixée. Sur la figure 5, à fraction de diazote fixée, la courbe I, la plus riche en dioxygène relativement à $\mathrm{SO_2}$, donne la meilleure conversion. Sur la figure 6, à fraction de $\mathrm{SO_2}$ fixée, remplacer du diazote par du dioxygène améliore la conversion. On choisira donc le côté froid du domaine étudié (vers $400\,^\circ\mathrm C$), une pression élevée (par exemple $8$ bar sur la figure 4) et **du dioxygène en excès, peu dilué**.

### Q21
#### Solution

**II.B.2) a)** Avec $\Delta_rG^\circ=-RT\ln K$ et $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ$,
$$\boxed{\ln K=\frac{\Delta_rS^\circ}{R}-\frac{\Delta_rH^\circ}{RT}}.$$
Dans l’approximation d’Ellingham, c’est bien $k_1+k_2/T$ avec $k_1=\Delta_rS^\circ/R$ et $k_2=-\Delta_rH^\circ/R$.

### Q22
#### Solution

**II.B.2) b)** Pour la réaction telle qu’écrite, les différences « produits moins réactifs » donnent
$$\begin{aligned}
\Delta_rH^\circ&=(-396+297)\,\mathrm{kJ\,mol^{-1}},\\
\Delta_rS^\circ&=(257-248-205/2)\,\mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}$$
Ainsi $\Delta_rH^\circ=-99\,\mathrm{kJ\,mol^{-1}}$ et $\Delta_rS^\circ=-93{,}5\,\mathrm{J\,mol^{-1}\,K^{-1}}$. On obtient **$k_1\simeq-11{,}25$** et **$k_2\simeq1{,}19\times10^4\,\mathrm K$**.

### Q23
#### Solution

**II.B.2) c)** Comme $k_2>0$, $\ln K$ décroît quand $T$ augmente. **Abaisser $T$ favorise le produit** de cette réaction exothermique, en accord avec les figures. L’expression de $K(T)$ seule ne détermine pas l’effet de la pression ni la vitesse de production.

### Q24
#### Solution

**II.B.3) a)** Pour des gaz parfaits, à l’équilibre,
$$K=\frac{P_{\mathrm{SO_3}}}{P_{\mathrm{SO_2}}}
\sqrt{\frac{P^\circ}{P_{\mathrm{O_2}}}}.$$
Le rapport des pressions des oxydes vaut celui de leurs quantités, soit $\alpha/(1-\alpha)$. D’où
$$\boxed{\alpha=\frac{K\sqrt{P_{\mathrm{O_2}}/P^\circ}}{1+K\sqrt{P_{\mathrm{O_2}}/P^\circ}}}.$$

### Q25
#### Solution

**II.B.3) b)** La conversion augmente avec $K$ et avec la pression partielle de dioxygène. Ceci rend compte de l’intérêt du refroidissement et de l’enrichissement en $\mathrm{O_2}$. Une compression isotherme du mélange initialement à l’équilibre augmente les pressions partielles et diminue le quotient de réaction : elle favorise aussi **la formation de $\mathrm{SO_3}$**.

### Q26
#### Solution

**II.B.4) a)** Notons $n_2,n_3,n_O$ les quantités à l’équilibre de $\mathrm{SO_2,SO_3,O_2}$, et $n$ la quantité **totale** initiale à l’équilibre. Juste après l’ajout, les quantités réactives sont inchangées, mais la quantité totale est $n+\mathrm dn_{\mathrm{N_2}}$. Avec $P_i=P n_i/(n+\mathrm dn_{\mathrm{N_2}})$,
$$\boxed{Q=\frac{n_3}{n_2}\sqrt{\frac{P^\circ(n+\mathrm dn_{\mathrm{N_2}})}{P n_O}}}.$$

### Q27
#### Solution

**II.B.4) b)** À $T,P$ fixés,
$$\frac QK=\sqrt{1+\frac{\mathrm dn_{\mathrm{N_2}}}{n}}>1.$$
L’évolution est donc **inverse**, vers $\mathrm{SO_2}$ et $\mathrm{O_2}$. Le diazote défavorise la conversion par dilution, en accord avec l’intérêt d’une alimentation enrichie en dioxygène.

### Q28
#### Solution

**II.B.4) c)** L’air est disponible directement, alors que la séparation et la purification du dioxygène coûtent de l’énergie et de l’argent. **Le maximum de conversion à l’équilibre n’est pas nécessairement l’optimum économique.**

## Partie III — Mesure de la biréfringence d’un ruban adhésif

**III.A — Préambule : mesure d’une différence d’indice optique à l’aide d’un interféromètre de Mach-Zehnder**

### Q29
#### Solution

**III.A.1)** **L’interféromètre de Michelson**, mis au point vers **1881**, est à division d’amplitude.

### Q30
#### Solution

**III.A.2)** Pour la sortie étudiée, chaque trajet comporte une transmission par une lame semi-réfléchissante et une réflexion par l’autre. Avec des lames identiques disposées symétriquement, les traversées de verre se compensent. **Aucune compensatrice supplémentaire n’est nécessaire.**

### Q31
#### Solution

**III.A.3)** Les chemins géométriques dans l’interféromètre équilibré sont égaux. À incidence normale, la lame d’essai remplace une épaisseur $e$ d’air et ajoute $(n_e-1)e$ au chemin optique ; la référence ajoute $(n_0-1)e$. En comptant essai moins référence :
$$\boxed{\delta=e\Delta n}.$$

### Q32
#### Solution

**III.A.4)** Les deux contributions cohérentes ont chacune l’intensité $I_0$. Pour la sortie constructive à différence de marche nulle, la formule des interférences donne
$$\boxed{I=2I_0\left[1+\cos\!\left(\frac{2\pi e\Delta n}{\lambda}\right)\right]}.$$
La différence de marche est uniforme sur le champ de recouvrement : on observe **une teinte plate**, sans franges spatiales.

### Q33
#### Solution

**III.A.5)** Le maximum $4I_0$ correspond à une différence de marche entière en unités de longueur d’onde :
$$\boxed{\lambda_p=\frac{e\Delta n}{p}},\qquad p\in\mathbb N^*.$$

### Q34
#### Solution

**III.A.6)** Éclairer en lumière blanche et analyser la sortie par un spectromètre étalonné. Normaliser si nécessaire par le spectre obtenu avec un seul bras. Relever deux maxima séparés de $q$ intervalles entre maxima ; l’écart en nombre d’onde $\sigma=1/\lambda$ vaut $q/(e\Delta n)$. Ainsi,
$$\boxed{\Delta n=\frac{q}{e\,|\sigma_2-\sigma_1|}}.$$
La mesure suppose des maxima résolus et une dispersion de $\Delta n$ négligeable sur l’intervalle choisi.

**III.B — Propagation d’une onde polarisée à travers un morceau de Scotch®**

### Q35
#### Solution

**III.B.1) a)** L’onde incidente se propage dans le vide vers $+z$ :
$$\boxed{\vec k=k_0\vec u_z},\qquad k_0=\omega/c=2\pi/\lambda.$$

### Q36
#### Solution

**III.B.1) b)** En l’absence de charge, $\operatorname{div}\vec E=0$. Avec la dépendance spatiale $\exp(-j\vec k\cdot\overrightarrow{OM})$, il vient **$\vec k\cdot\vec E_0=0$** : l’onde incidente est transverse.

### Q37
#### Solution

**III.B.2)** La polarisation $x$ acquiert dans le ruban la phase de propagation $-k_0n_0e$. Au-delà, la propagation reprend avec le nombre d’onde $k_0$ :
$$\begin{aligned}
\underline{\vec E}(e,t)&=E_0 e^{j(\omega t-k_0n_0e)}\vec u_x,\\
\underline{\vec E}(z,t)&=E_0 e^{j\{\omega t-k_0[n_0e+(z-e)]\}}\vec u_x,\qquad z>e .
\end{aligned}$$

### Q38
#### Solution

**III.B.3) a)** Par superposition des deux polarisations propres, en posant $\Phi=k_0e\Delta n$ :
$$\boxed{\underline{\vec E}(z,t)=\frac{E_0}{\sqrt2}\,e^{j\{\omega t-k_0[z+(n_0-1)e]\}}
\left(\vec u_x+e^{-j\Phi}\vec u_y\right)}.$$

### Q39
#### Solution

**III.B.3) b)** **Non, en général la polarisation est elliptique.** Elle est rectiligne si $\Phi$ est un multiple de $\pi$. Pour ces amplitudes égales, elle est circulaire si $\Phi=\pi/2\bmod\pi$.

### Q40
#### Solution

**III.B.3) c)** Si $e\Delta n=p\lambda$, alors $\Phi=2\pi p$. Les deux composantes sortent en phase et égales en amplitude. **La direction est de nouveau celle de $\vec u_x+\vec u_y$.**

**III.C — Analyse d’une expérience**

### Q41
#### Solution

**III.C.1) a)** Sans ruban entre les polariseurs, éclairer le premier et tourner l’analyseur jusqu’à **l’extinction** de la lumière transmise (minimum en pratique). Les deux axes de transmission sont alors croisés.

### Q42
#### Solution

**III.C.1) b)** Insérer la plaque portant le ruban entre les polariseurs croisés, sous incidence normale. En lumière blanche, la tourner autour du faisceau jusqu’à une extinction de tout le champ étudié : une ligne neutre est parallèle au polariseur. **Tourner ensuite la plaque de $45^\circ$.**

### Q43
#### Solution

**III.C.2) a)** À incidence normale, à l’ordre 1, $\sin i=\lambda/a$. La pente d’étalonnage vaut environ $6{,}0\times10^{-4}\,\mathrm{nm^{-1}}$. Par exemple, la raie du mercure à $546{,}1\,\mathrm{nm}$ donne $a=546{,}1\,\mathrm{nm}/0{,}328$. Ainsi,
$$\boxed{a\simeq1{,}67\,\mu\mathrm m},$$
soit environ **600 traits par millimètre**.

### Q44
#### Solution

**III.C.2) b)** Les principales incertitudes proviennent du **repérage du zéro**, du réglage de l’incidence normale, du pointage du centre de la raie (largeur de fente et mise au point) et de la lecture angulaire. S’y ajoutent les arrondis et l’incertitude de la pente ajustée ; les longueurs d’onde tabulées sont en général mieux connues.

### Q45
#### Solution

**III.C.3) a)** Pour $N$ couches de lignes neutres alignées, la polarisation initiale est retrouvée lorsque
$$\boxed{Ne\Delta n=p\lambda},\qquad p\in\mathbb N^*.$$
L’analyseur croisé bloque alors la lumière. Les raies sombres sont **des extinctions par interférence après projection**, non des raies d’absorption du ruban.

### Q46
#### Solution

**III.C.3) b)** Notons $[\lambda_v,\lambda_r]$ la bande détectable. Si la première raie vue est l’ordre 1 qui entre dans le visible par le violet, on a $2e\Delta n<\lambda_v\leq 3e\Delta n$. Cette interprétation est imposée pour un visible idéal couvrant une octave, car les intervalles $[p\lambda_v,p\lambda_r]$ se rejoignent. Avec les repères usuels $400$–$800\,\mathrm{nm}$,
$$\boxed{\Delta n_{\max}\ \text{estimé}\simeq\frac{\lambda_v}{2e}\simeq7{,}1\times10^{-3}}$$
(borne supérieure, avec une borne inférieure d’environ $4{,}8\times10^{-3}$).

**Cette estimation est conditionnelle.** La bande de détection n’est pas donnée. Par exemple, pour une bande effective $400$–$700\,\mathrm{nm}$, un autre cas est possible : $700\,\mathrm{nm}<2e\Delta n<800\,\mathrm{nm}$. Aucune raie n’est alors visible à deux couches, mais l’ordre 2 est visible à trois. L’estimation haute dans ce cas est $\lambda_v/e\simeq1{,}4\times10^{-2}$.

### Q47
#### Solution

**III.C.3) c)** Pour dix couches, notons $D=10e\Delta n$. Si les quatre raies sont consécutives et $\Delta n$ approximativement constant, $D/\lambda$ augmente de trois unités du rouge au violet :
$$D\simeq\frac{3}{1/(433{,}4\,\mathrm{nm})-1/(680{,}0\,\mathrm{nm})}.$$
On trouve $D\simeq3{,}59\,\mu\mathrm m$, donc
$$\boxed{\Delta n\simeq1{,}28\times10^{-2}}.$$
C’est environ **8 % de moins** que $0{,}0139$ dans l’annexe. Les espacements en $1/\lambda$ ne sont pas tout à fait égaux. Ordres, dispersion et incertitudes expérimentales limitent la précision ; fixer $n_0=1$ n’est pas nécessaire. Cette valeur dépasse la borne d’ordre 1 de Q46 : à deux couches elle prédit une raie vers $717\,\mathrm{nm}$, dont la détection dans le rouge n’est pas établie.

### Q48
#### Solution

**III.C.4) a)** Les deux « bras » sont les **composantes polarisées suivant les deux lignes neutres**, de chemins optiques différents mais de même trajet géométrique. Le polariseur prépare une onde cohérente ; à l’entrée de la lame, sa décomposition sur les deux axes propres réalise la division d’amplitude. **L’analyseur recombine** les composantes par projection sur un axe commun.

### Q49
#### Solution

**III.C.4) b)** Soit $\psi$ l’angle du polariseur avec la ligne neutre $x$. Sur l’analyseur croisé, l’amplitude est proportionnelle à $\sin\psi\cos\psi(e^{-j\Phi}-1)$, où $\Phi=2\pi Ne\Delta n/\lambda$. Pour une intensité $I_P$ après le polariseur,
$$I_A=I_P\sin^2(2\psi)\sin^2(\Phi/2).$$
**L’écart d’intensité entre maximum et minimum est maximal à $45^\circ$** modulo $90^\circ$. C’est en ce sens que les cannelures sont les plus contrastées. Au sens strict, la visibilité normalisée idéale est déjà égale à un dès que la modulation est non nulle, puisque le minimum est nul.

## Partie IV — Obtention de graphène par le procédé d’exfoliation « au Scotch® »

**IV.A — Diagramme de phases du carbone**

### Q50
#### Solution

**IV.A.1)** Le point $T\simeq273\,\mathrm K$, $P=10^5\,\mathrm{Pa}$ est dans le domaine du **graphite**.

### Q51
#### Solution

**IV.A.2)** Dans le domaine solide, il faut dépasser la pression de la frontière graphite–diamant à la température considérée : **pressions de l’ordre de plusieurs gigapascals**, échelle $10^9$ à $10^{10}\,\mathrm{Pa}$. Elles existent en profondeur dans le manteau terrestre et sont accessibles dans des presses à haute pression.

### Q52
#### Solution

**IV.A.3)** À pression ordinaire, le diamant est **métastable**. Sa transformation en graphite exige une réorganisation des liaisons covalentes et se heurte à une grande barrière d’activation. Elle est négligeablement lente aux températures usuelles.

**IV.B — Structure cristallographique du diamant**

### Q53
#### Solution

**IV.B.1)** Voici une projection sur la face $(x,y)$, en coordonnées réduites. A désigne **deux** atomes superposés, en $z=0$ et $1$ ; B, C, D désignent respectivement les niveaux $z=1/4,1/2,3/4$.

```text
 y
 1      A   ·   C   ·   A
 3/4    ·   D   ·   B   ·
 1/2    C   ·   A   ·   C
 1/4    ·   B   ·   D   ·
 0      A   ·   C   ·   A
        0  1/4 1/2 3/4  1   x
```

Aux sommets et aux centres des faces du cube s’ajoutent **quatre sites tétraédriques internes**, les deux B et les deux D.

### Q54
#### Solution

**IV.B.2)** La maille contient $8/8+6/2+4=8$ atomes en propre. Pour une arête $a_d$, la distance du sommet au site $(1/4,1/4,1/4)$ est $a_d\sqrt3/4=2R$, où $R$ est le rayon atomique. La compacité vaut
$$\boxed{\mathcal C=\frac{8(4\pi R^3/3)}{a_d^3}=\frac{\pi\sqrt3}{16}\simeq0{,}340}.$$

### Q55
#### Solution

**IV.B.3)** La masse de la maille vaut $8M_{\rm C}/\mathcal N_A$. Ainsi $a_d=(8M_{\rm C}/(\rho_d\mathcal N_A))^{1/3}\simeq356\,\mathrm{pm}$. La distance entre plus proches voisins est
$$\boxed{d_{\rm CC}=\frac{\sqrt3}{4}\left(\frac{8M_{\rm C}}{\rho_d\mathcal N_A}\right)^{1/3}\simeq154\,\mathrm{pm}}.$$

**IV.C — Structure cristallographique du graphite et comparaison**

### Q56
#### Solution

**IV.C.1)** L’aire d’un cycle hexagonal correspond, dans un feuillet, à $6/3=2$ carbones en propre, car chaque sommet appartient à trois cycles. Une période AB contient deux feuillets. **La maille de base d’aire un cycle et de hauteur une période contient donc quatre atomes.**

### Q57
#### Solution

**IV.C.2)** Soit $l=141\,\mathrm{pm}$. L’aire basale par deux atomes est $S=3\sqrt3\,l^2/2$. Si $H$ est l’espacement entre feuillets, le volume par quatre atomes est $2HS$. Donc
$$H=\frac{2M_{\rm C}}{\rho_g\mathcal N_A S}.$$
Avec $\rho_g$ compris entre $2{,}09\times10^3$ et $2{,}23\times10^3\,\mathrm{kg\,m^{-3}}$, la plus grande densité donnant le plus petit $H$ :
$$\boxed{346\,\mathrm{pm}\ \lesssim H\lesssim 369\,\mathrm{pm}}.$$

### Q58
#### Solution

**IV.C.3)** À $154\,\mathrm{pm}$, le diamant présente des **liaisons covalentes simples** dans un réseau tridimensionnel tétraédrique. À $141\,\mathrm{pm}$, les liaisons covalentes du feuillet graphitique sont plus courtes, avec une contribution $\pi$ délocalisée. L’espacement de l’ordre de $350\,\mathrm{pm}$ entre feuillets correspond à des **interactions de van der Waals**, bien plus faibles. Le graphite peut se cliver en feuillets, contrairement au diamant.

**IV.D — Du graphite au graphène**

### Q59
#### Solution

**IV.D.1)** L’adhésion du ruban à la surface du graphite peut l’emporter sur la cohésion entre deux feuillets. Le pelage sépare alors des plans sans rompre leur réseau covalent. Des contacts et séparations successifs avec d’autres morceaux d’adhésif amincissent les fragments ; certains atteignent la monocouche. Le dernier contact avec un substrat lisse d’adhésion convenable permet d’y laisser **un feuillet de graphène**.

### Q60
#### Solution

**IV.D.2)** Chaque carbone engage trois de ses quatre électrons de valence dans les liaisons $\sigma$ du réseau plan. Les orbitales perpendiculaires au plan portent des électrons $\pi$ délocalisés sur le feuillet. **Ces électrons peuvent transporter le courant dans le plan du graphène.**

## Bilan

Le travail d’adhésion se mesure par une force rapportée à une largeur, à condition de tenir compte de la géométrie du pelage. Le modèle dynamique ajoute un seuil de frottement, qui impose de raccorder des phases et non de prolonger une sinusoïde. En chimie, la température agit sur $K$, la composition sur le quotient de réaction. En optique, la mesure porte sur le retard $Ne\Delta n$, non sur les deux indices séparément. Enfin, c’est le contraste entre cohésion dans un feuillet et cohésion entre feuillets qui permet l’exfoliation.
