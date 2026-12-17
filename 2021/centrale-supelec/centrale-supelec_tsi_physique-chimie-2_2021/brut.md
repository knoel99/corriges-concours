# Centrale-Supélec TSI — Physique-chimie 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c5316fde7fe00b4d8544e59a351a8b24c738a2ff#diff-084158765b63364b5e8c6b50d1ed4c937a673c13073f0f58e8ac0136e97812bd) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 47 questions portent sur l’oléoduc Bakou-Tbilissi-Ceyhan : transport du pétrole et dimensionnement des pompes (Q1 à Q15), corrosion et propagation d’une onde dans la conduite (Q16 à Q31), puis détection gravimétrique d’une nappe de pétrole (Q32 à Q47).

## Partie I — Étude de l’écoulement du pétrole dans l’oléoduc

### I.A – Préliminaires

### Q1
#### Solution

Le volume journalier est de $10^6\times 0{,}159\ \mathrm{m^3}$. Une journée durant $86\,400\ \mathrm{s}$, le débit prévu est

$$\boxed{D_v=\frac{10^6\times 0{,}159}{86\,400}\ \mathrm{m^3\,s^{-1}}\simeq 1{,}84\ \mathrm{m^3\,s^{-1}}.}$$

### Q2
#### Solution

On prend pour diamètre utile le diamètre $d=1{,}070\ \mathrm{m}$ de la majeure partie du parcours. La section vaut $\pi d^2/4$. D’où

$$\boxed{v_m=\frac{4D_v}{\pi d^2}\simeq 2{,}05\ \mathrm{m\,s^{-1}}.}$$

### Q3
#### Solution

Du 10 au 28 mai, il s’est écoulé 18 jours. En assimilant l’avancement du premier remplissage à celui d’un front transporté à la vitesse débitante, on estime la vitesse moyenne sur le trajet :

$$\boxed{v_{\mathrm{rempl}}=\frac{1\,776\,000}{18\times 86\,400}\ \mathrm{m\,s^{-1}}\simeq 1{,}14\ \mathrm{m\,s^{-1}}.}$$

Elle ne représente qu’environ **56 % de la vitesse nominale** de Q2, ce qui est compatible avec une mise en service à débit réduit. Le temps de transit seul ne donne pas la vitesse instantanée dans chaque section.

### I.B – Profil de vitesse et débit volumique dans la conduite

### Q4
#### Solution

Dans le modèle visqueux, le fluide adhère à la paroi solide et sa vitesse au contact est celle de la paroi. Celle-ci étant fixe, **$v(R)=0$**. Pour un fluide parfait, la paroi impose seulement une vitesse normale nulle et le glissement tangentiel reste possible.

### Q5
#### Solution

On oriente $\vec u_z$ de l’amont vers l’aval. Les forces de pression sur les deux bases sont respectivement $P_1\pi r^2\vec u_z$ et $-P_2\pi r^2\vec u_z$. La pression latérale n’a pas de composante axiale. Sur le manteau, le fluide extérieur exerce la force tangentielle

$$\vec F_\eta=2\pi r\ell\,\eta\,\frac{\mathrm dv}{\mathrm dr}\,\vec u_z.$$

Elle est dirigée vers l’amont lorsque la vitesse décroît vers la paroi. Le poids est vertical et les composantes radiales se compensent par symétrie. **La résultante horizontale est la somme de la poussée nette de pression et de $\vec F_\eta$.**

### Q6
#### Solution

Dans le cylindre de contrôle fixe coïncidant avec $\Sigma$, la quantité de mouvement stockée est constante. Le profil est le même sur les deux bases : les flux axiaux $\int \rho_p v^2\,\mathrm dS$ entrant et sortant sont égaux. Aucun fluide ne traverse le manteau. **La résultante axiale est donc nulle** :

$$(P_1-P_2)\pi r^2+2\pi r\ell\eta\,\frac{\mathrm dv}{\mathrm dr}=0.$$

On obtient $\mathrm dv/\mathrm dr=-Kr$, avec

$$\boxed{K=\frac{P_1-P_2}{2\eta\ell}.}$$

### Q7
#### Solution

L’intégration entre $R$ et $r$, avec $v(R)=0$, donne le **profil parabolique**

$$\boxed{v(r)=\frac{P_1-P_2}{4\eta\ell}(R^2-r^2).}$$

La vitesse est maximale sur l’axe.

### Q8
#### Solution

Sur une couronne de rayon $r$ et de largeur $\mathrm dr$, la vitesse est uniforme. Ainsi,

$$\begin{aligned}
D_v&=\int_0^R v(r)\,2\pi r\,\mathrm dr\\
&=\frac{\pi(P_1-P_2)}{2\eta\ell}\int_0^R(R^2-r^2)r\,\mathrm dr\\
&=\frac{\pi R^4}{8\eta\ell}(P_1-P_2).
\end{aligned}$$

La relation $P_1-P_2=R_H D_v$ fait donc intervenir

$$\boxed{R_H=\frac{8\eta\ell}{\pi R^4}.}$$

### Q9
#### Solution

$R_H$ est la **résistance hydraulique** du tronçon : elle donne la chute de pression nécessaire par unité de débit et s’exprime en $\mathrm{Pa\,s\,m^{-3}}$. L’analogue électrique est la **loi d’Ohm**, $U=R_{\mathrm{el}}I$ : la différence de pression joue le rôle de la tension et le débit celui de l’intensité.

### I.C – Diminution de la pression dans l’oléoduc – Compensation par des pompes

### Q10
#### Solution

Avec $D_v=\pi R^2 v_m$, Q8 donne $P(z)-P(z+\ell)=8\eta \ell v_m/R^2$. En divisant par $\ell$ et en prenant la limite locale, il vient

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\frac{8\eta}{R^2}v_m.}$$

### Q11
#### Solution

Il s’agit d’une **perte de charge régulière**, ou répartie, due à la viscosité le long de la conduite. Coudes, vannes, raccords et changements brusques de section produisent aussi des **pertes de charge singulières**. Une montée en altitude peut également abaisser la pression statique, sans constituer en elle-même une dissipation.

### Q12
#### Solution

Avec les valeurs arrondies imposées pour cette question,

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\frac{8\times 0{,}2\times 2}{0{,}5^2}\ \mathrm{Pa\,m^{-1}}=-12{,}8\ \mathrm{Pa\,m^{-1}}.}$$

### Q13
#### Solution

Le gradient étant constant dans le modèle, la diminution sur la longueur $L$ est $P(0)-P(L)=|\mathrm dP/\mathrm dz|L$. Avec $L=1{,}776\times 10^6\ \mathrm m$, cela donne $2{,}27\times 10^7\ \mathrm{Pa}$, soit **environ 227 bar**.

### Q14
#### Solution

La chute admissible sur un tronçon vaut $60-20=40\ \mathrm{bar}$. La première station doit donc être placée au plus à la distance

$$\boxed{L_{\max}=\frac{4{,}0\times10^6}{12{,}8}\ \mathrm m=312{,}5\ \mathrm{km}.}$$

Comme $1\,776/312{,}5\simeq 5{,}68$, il faut **six tronçons, donc cinq stations de relevage intermédiaires**. La pression de départ est donnée. Le modèle ignore notamment les singularités, les montées en altitude et la réduction de diamètre, qui peuvent faire atteindre plus tôt la pression minimale.

### Q15
#### Solution

À section et altitude identiques à l’entrée et à la sortie, le travail minimal fourni à un volume $\mathrm dV$ est $(P_s-P_e)\mathrm dV$. Au débit nominal de Q1,

$$\boxed{\mathcal P_{\min}=(P_s-P_e)D_v\simeq 7{,}4\ \mathrm{MW}.}$$

Si l’on conserve plutôt le débit arrondi $\pi R^2v_m$ de Q12, on trouve $6{,}3\ \mathrm{MW}$. Dans les deux cas, les $40\ \mathrm{bar}$ correspondent à une hauteur de pétrole $\Delta P/(\rho_pg)\simeq 510\ \mathrm m$. La puissance hydraulique d’une station équivaut à celle qu’il faudrait fournir pour élever tout le débit de cette hauteur. La puissance absorbée est supérieure en présence de pertes.

## Partie II — Problèmes liés à l’enfouissement de la conduite

### II.A – Protection contre la corrosion

### Q16
#### Solution

Chaque ion hydroxyde porte la charge $-1$. Par bilan des charges :

| Espèce | Nombre d’oxydation du fer |
|---|---:|
| $\mathrm{Fe(s)}$ | $0$ |
| $\mathrm{Fe^{2+}(aq)}$ | $+\mathrm{II}$ |
| $\mathrm{Fe^{3+}(aq)}$ | $+\mathrm{III}$ |
| $\mathrm{Fe(OH)_2(s)}$ | $+\mathrm{II}$ |
| $\mathrm{Fe(OH)_3(s)}$ | $+\mathrm{III}$ |

### Q17
#### Solution

À pH fixé, les formes les plus oxydées occupent les potentiels les plus élevés. À nombre d’oxydation fixé, une hausse du pH augmente la concentration en ions hydroxyde et favorise la précipitation de $\mathrm{Fe(OH)_2(s)}$ ou de $\mathrm{Fe(OH)_3(s)}$. On en déduit :

| Domaine | Espèce |
|---|---|
| A | $\mathrm{Fe^{3+}(aq)}$ |
| B | $\mathrm{Fe(OH)_3(s)}$ |
| C | $\mathrm{Fe^{2+}(aq)}$ |
| D | $\mathrm{Fe(OH)_2(s)}$ |
| E | $\mathrm{Fe(s)}$ |

### Q18
#### Solution

**Non, dans les conditions du diagramme.** Le domaine de $\mathrm{Fe(s)}$ est au-dessous de la droite $\mathrm{H_2O/H_2}$ : il n’a pas de domaine commun avec celui de stabilité de l’eau. L’oxydation du métal avec réduction de l’eau est thermodynamiquement possible, a fortiori l’oxydation en eau aérée. Cela ne préjuge pas de sa vitesse.

### Q19
#### Solution

Près de la neutralité, la réduction cathodique du dioxygène s’écrit

$$\mathrm{O_2(aq)}+2\mathrm{H_2O}+4\mathrm e^-\longrightarrow 4\mathrm{OH^-}.$$

Avec la dissolution initiale $\mathrm{Fe}\longrightarrow\mathrm{Fe^{2+}}+2\mathrm e^-$, le bilan primaire est

$$2\mathrm{Fe}+\mathrm{O_2(aq)}+2\mathrm{H_2O}\longrightarrow 2\mathrm{Fe^{2+}}+4\mathrm{OH^-}.$$

Si le milieu reste aéré et oxydant, la forme finale du diagramme à pH voisin de 7 est l’hydroxyde de fer(III). Le **bilan global jusqu’au fer(III)** est

$$\boxed{4\mathrm{Fe(s)}+3\mathrm{O_2(aq)}+6\mathrm{H_2O}\longrightarrow 4\mathrm{Fe(OH)_3(s)}.}$$

### Q20
#### Solution

Le générateur fournit des électrons à la conduite par sa borne négative. À l’interface avec le sol, des espèces du milieu **captent ces électrons** : la conduite est le siège d’une réduction, donc **la cathode**.

### Q21
#### Solution

À un pH voisin de la neutralité et avec la référence de potentiel du diagramme, $-0{,}800\ \mathrm V$ place la conduite dans le **domaine d’immunité E du fer métallique**, sous la frontière avec le fer(II). Le métal est ainsi protégé par abaissement de son potentiel.

### Q22
#### Solution

À l’anode inerte, l’eau est oxydée :

$$2\mathrm{H_2O(l)}\longrightarrow\mathrm{O_2(g)}+4\mathrm{H^+}+4\mathrm e^-.$$

À la cathode aérée, le dioxygène peut être réduit :

$$\mathrm{O_2(aq)}+2\mathrm{H_2O(l)}+4\mathrm e^-\longrightarrow 4\mathrm{OH^-}.$$

En notant $a$ et $c$ les deux sites, le bilan est

$$\boxed{\mathrm{O_2(aq)}_{c}+4\mathrm{H_2O(l)}\longrightarrow\mathrm{O_2(g)}_{a}+4\mathrm{H^+}_{a}+4\mathrm{OH^-}_{c}.}$$

**Du dioxygène se dégage à l’anode et du dioxygène dissous est consommé à la cathode. Le fer reste intact.** Si les solutions se mélangent, les ions $\mathrm{H^+}$ et $\mathrm{OH^-}$ reforment de l’eau.

À ce potentiel, la réduction de l’eau est également possible à la cathode, notamment si l’apport en dioxygène est limitant :

$$2\mathrm{H_2O}+2\mathrm e^-\longrightarrow\mathrm{H_2}+2\mathrm{OH^-}.$$

Avec l’oxydation anodique, cette voie donne, après neutralisation, **l’électrolyse de l’eau** :

$$\boxed{2\mathrm{H_2O(l)}\longrightarrow 2\mathrm{H_2(g)}+\mathrm{O_2(g)}.}$$

### Q23
#### Solution

Les pointillés du schéma de principe représentent les **lignes de courant dans l’électrolyte**. Le courant conventionnel y va de l’anode déversoir vers la conduite cathodique ; il est porté par des ions.

### II.B – Risque sismique

### Q24
#### Solution

Sur le tronçon $n$, les composantes des forces des ressorts droit et gauche valent respectivement $K(x_{n+1}-x_n)$ et $-K(x_n-x_{n-1})$. Le poids et la réaction se compensent. La seconde loi de Newton donne

$$m\ddot x_n=K(x_{n+1}+x_{n-1}-2x_n).$$

Ainsi **$\Gamma=K/m$**, en $\mathrm{s^{-2}}$.

### Q25
#### Solution

**$X_0$** est l’amplitude du déplacement longitudinal (m), **$\omega=2\pi/T$** la pulsation temporelle ($\mathrm{rad\,s^{-1}}$) et **$k=2\pi/\lambda$** le nombre d’onde angulaire ($\mathrm{rad\,m^{-1}}$). Le signe de la phase correspond à une propagation vers les $n$ croissants.

### Q26
#### Solution

On utilise $\underline x_n=X_0\exp[i(\omega t-kna)]$, dont la partie réelle est le déplacement. Un décalage à l’indice suivant multiplie le déplacement complexe par $e^{-ika}$ et un décalage à l’indice précédent par $e^{ika}$.

Après division de l’équation du mouvement par $\underline x_n$,

$$-\omega^2=\Gamma(e^{-ika}+e^{ika}-2).$$

L’identité $2-2\cos(ka)=4\sin^2(ka/2)$ donne

$$\boxed{\omega^2=4\Gamma\sin^2(ka/2).}$$

### Q27
#### Solution

Pour $ka\ll 1$, on a $\sin(ka/2)\simeq ka/2$, donc $\omega\simeq a\sqrt{\Gamma}\,k$. La célérité de phase $\omega/k$ est indépendante de $k$ dans cette approximation et vaut

$$\boxed{c=a\sqrt{\Gamma}=a\sqrt{K/m}.}$$

### Q28
#### Solution

La masse moyenne d’un tube de longueur $L=12\ \mathrm m$ est $m_t=(594\,000/150\,000)\ \mathrm t=3\,960\ \mathrm{kg}$. Sa section **d’acier** est donc $S=m_t/(\rho_aL)=0{,}04125\ \mathrm{m^2}$. L’identification de $T=ES\Delta L/L$ à $T=K\Delta L$ donne

$$\boxed{K=\frac{ES}{L}\simeq 6{,}9\times 10^8\ \mathrm{N\,m^{-1}}.}$$

### Q29
#### Solution

Avec $m=4{,}0\times 10^3\ \mathrm{kg}$, on trouve

$$\boxed{c=12\sqrt{\frac{7\times10^8}{4{,}0\times10^3}}\ \mathrm{m\,s^{-1}}\simeq 5{,}0\times10^3\ \mathrm{m\,s^{-1}}.}$$

### Q30
#### Solution

Sur la figure 8, la partie raide du front franchit le niveau $2{,}5\ \mathrm{cm}$ vers les indices 16, 33 et 49 à 40, 80 et 120 ms. Avec un pas $a=12\ \mathrm m$, entre les premier et dernier profils,

$$\boxed{c_{\mathrm{front}}\simeq\frac{(49-16)a}{(120-40)\times10^{-3}\ \mathrm s}\simeq 5{,}0\ \mathrm{km\,s^{-1}}.}$$

Sur le profil à 120 ms, les deux crêtes les plus proches du front sont vers les indices 40 et 46. On lit donc **$\lambda_{\mathrm{loc}}\simeq (46-40)a\simeq 72\ \mathrm m$**.

Sur la figure 9, les deux premiers maxima du déplacement du tronçon 20 se situent vers 56 et 68 ms. Cela donne **$T_{\mathrm{loc}}\simeq 12\ \mathrm{ms}$**. Plus tard, l’écart entre maxima se rapproche de 8 ms.

### Q31
#### Solution

La vitesse du front concorde avec celle de Q29, **$5{,}0\ \mathrm{km\,s^{-1}}$**. Le rapport $\lambda_{\mathrm{loc}}/T_{\mathrm{loc}}\simeq 6\ \mathrm{km\,s^{-1}}$ est du même ordre de grandeur. Le rapport $2\pi a/\lambda_{\mathrm{loc}}\simeq 1$ montre cependant que l’approximation $ka\ll1$ est peu précise pour les crêtes mesurées. L’échelon de déplacement excite plusieurs longueurs d’onde et les espacements entre crêtes varient derrière le front. Le quotient des deux lectures donne donc un ordre de grandeur, car elles ne repèrent pas une même composante monochromatique.

## Partie III — Prospection pétrolière par gravimétrie

### III.A – Estimation de l’anomalie gravitationnelle due à la présence de pétrole

### Q32
#### Solution

Soit $d=AB$ et $\vec u_{BA}=\overrightarrow{BA}/d$, dirigé de la source $B$ vers $A$. Les deux forces subies en $A$ sont

$$\boxed{\vec F_e=\frac{q_A q_B}{4\pi\varepsilon_0d^2}\vec u_{BA}.}$$

$$\boxed{\vec F_g=-\frac{Gm_A m_B}{d^2}\vec u_{BA}.}$$

La gravitation est attractive quels que soient les deux corps massifs.

### Q33
#### Solution

On fait correspondre charge et masse, $\vec E=\vec F_e/q_A$ et $\vec g=\vec F_g/m_A$, et on remplace $1/(4\pi\varepsilon_0)$ par $-G$. Dans la loi de Gauss électrostatique, $Q_i/\varepsilon_0$ devient donc $-4\pi G M_i$. Pour une surface fermée orientée vers l’extérieur :

$$\boxed{\iint_\Sigma \vec g\cdot\mathrm d\vec S=-4\pi GM_i.}$$

### Q34
#### Solution

Les translations parallèles à la couche la laissent inchangée : le champ ne dépend ni de $x$ ni de $y$. Tout plan vertical passant par le point d’observation est un plan de symétrie de la masse ; le champ appartient à chacun de ces plans. Ainsi

$$\boxed{\vec g_c=g_c(z)\vec u_z.}$$

La symétrie par rapport au plan médian impose en outre $g_c(-z)=-g_c(z)$.

### Q35
#### Solution

On choisit un cylindre de Gauss d’axe vertical et de bases d’aire $S$, aux altitudes $\pm h$ avec $h>H/2$.

```text
                         z ↑
       +h          ┌──────────┐     normale ↑   champ ↓
                   │          │
       +H/2    ────┼──────────┼──── haut de la couche
                   │    ρc    │
       −H/2    ────┼──────────┼──── bas de la couche
                   │          │
       −h          └──────────┘     normale ↓   champ ↑
```

Coupe axiale : le rectangle représente la surface de Gauss ; les deux horizontales prolongées délimitent la matière. Le flux latéral est nul. Par Q34, chacune des deux bases contribue pour $Sg_c(h)$ au flux sortant. La masse intérieure vaut $\rho_c SH$, donc $2Sg_c(h)=-4\pi G\rho_cSH$. Pour tout point au-dessus de la couche,

$$\boxed{g_c(h)=-2\pi G\rho_c H.}$$

### Q36
#### Solution

On remplace une couche de sol par une couche de pétrole de même géométrie. Par superposition, le changement de champ est dirigé vers le haut, puisque $\rho_p<\rho_s$. La **diminution de la norme** est

$$\boxed{\Delta g=2\pi GH(\rho_s-\rho_p)\simeq 1{,}7\times10^{-4}\ \mathrm{m\,s^{-2}}.}$$

On a utilisé $H=200\ \mathrm m$ et $\rho_s-\rho_p=2\,000\ \mathrm{kg\,m^{-3}}$.

### III.B – Mesure des variations du champ de pesanteur par un pendule pesant

### Q37
#### Solution

Le centre d’inertie est à la distance $\ell$ du pivot dans le plan perpendiculaire à $\Delta$. La projection de la verticale descendante sur ce plan a pour norme $\sin\alpha$ pour un vecteur unitaire. Avec $O$ comme origine des altitudes, $z_G=-\ell\sin\alpha\cos\theta$. En choisissant l’énergie nulle à l’équilibre,

$$\boxed{E_p=mg\ell\sin\alpha(1-\cos\theta).}$$

### Q38
#### Solution

La liaison parfaite ne travaille pas. Sans frottement, $\tfrac12J\dot\theta^2+E_p$ est constante. Sa dérivée vaut $\dot\theta(J\ddot\theta+mg\ell\sin\alpha\sin\theta)=0$. L’équation du mouvement se prolonge aux points de rebroussement par continuité. Avec $J=4m\ell^2/3$ :

$$\boxed{\ddot\theta+\frac{3g}{4\ell}\sin\alpha\sin\theta=0.}$$

### Q39
#### Solution

Pour $|\theta|\ll1$, la pulsation vérifie $\omega_\alpha^2=3g\sin\alpha/(4\ell)$. Pour $\alpha=90^\circ$, la période vaut $T_0=2\pi\sqrt{4\ell/(3g)}$. Ainsi

$$\boxed{T=\frac{T_0}{\sqrt{\sin\alpha}}.}$$

Un petit angle $\alpha$ allonge la période et augmente sa variation absolue pour une même petite variation de $g$. À $\alpha=0$, il n’y a plus de rappel gravitationnel.

### Q40
#### Solution

À $\ell$ et $\alpha$ constants, $T$ est proportionnelle à $g^{-1/2}$. La sensibilité aux petites variations vaut ainsi

$$\begin{aligned}
S&\simeq\left|\frac{\partial T}{\partial g}\right|\\
&=\frac{T}{2g}\\
&=2\pi\sqrt{\frac{\ell}{3g^3\sin\alpha}}.
\end{aligned}$$

Elle s’exprime en $\mathrm{s^3\,m^{-1}}$.

### Q41
#### Solution

La tige a pour longueur $2\ell=1\ \mathrm m$, donc $\ell=0{,}50\ \mathrm m$. La sensibilité visée est $S=10^{-3}/10^{-4}=10\ \mathrm{s^3\,m^{-1}}$. On en déduit

$$\sin\alpha=\frac{4\pi^2\ell}{3g^3S^2}\simeq 7{,}0\times10^{-5}.$$

D’où **$\alpha\simeq 4{,}0\times10^{-3}\ {}^\circ$**. L’axe doit être presque vertical ; un tel alignement est délicat à stabiliser. La période serait d’environ $196\ \mathrm s$.

### III.C – Méthode interférométrique – Traitement du signal

### Q42
#### Solution

Il faut **superposer sur le détecteur deux faisceaux mutuellement cohérents**. À chemins optiques fixes, les ondes doivent avoir la même fréquence et garder un déphasage stable pendant la mesure. On partage en pratique la lumière d’un même laser et on garde une différence de marche inférieure à sa longueur de cohérence. Les polarisations ne doivent pas être orthogonales. La surface sensible et le temps de réponse ne doivent pas moyenner les franges au point de les effacer. Des intensités comparables améliorent le contraste.

### Q43
#### Solution

Dans le vide, avec un axe descendant, $\ddot z=g$. Les conditions initiales $z(0)=\dot z(0)=0$ donnent

$$\boxed{z(t)=\tfrac12 gt^2.}$$

### Q44
#### Solution

Pour deux faisceaux de même intensité, la formule de Fresnel donne, à une phase constante $\varphi_0$ près,

$$I(t)=2I_0\left[1+\cos\left(\varphi_0+\frac{2\pi g}{\lambda_0}t^2\right)\right].$$

L’intensité oscille entre $0$ et $4I_0$. La fréquence instantanée, égale à $2gt/\lambda_0$, augmente : **les oscillations de tension se resserrent à amplitude constante**, car le réflecteur tombe de plus en plus vite.

### Q45
#### Solution

L’ordre est $p=\Delta\varphi/(2\pi)$. Entre $0$ et $t_f$, sa variation vaut $\Delta p=2z(t_f)/\lambda_0$. Deux maxima successifs correspondent à une unité d’ordre ; on compte les intervalles de frange, en tenant compte des fractions aux extrémités. On en déduit

$$\boxed{g=\frac{\lambda_0\Delta p}{t_f^2}.}$$

Sur la figure 14, on compte **15 intervalles entre maxima** depuis le maximum initial. À $t_f\simeq1{,}00\ \mathrm{ms}$, la tension descend après le dernier maximum et vaut environ $2\ \mathrm V$, sur une plage de $0$ à $8\ \mathrm V$. Le cosinus de la phase vaut alors environ $(2-4)/4=-1/2$. Sur cette branche descendante, la phase a avancé d’environ $2\pi/3$ depuis le dernier maximum, soit un tiers de frange.

On lit donc **$\Delta p\simeq 15{,}3$**. Avec $\lambda_0=638\ \mathrm{nm}$, on obtient **$g\simeq 9{,}8\ \mathrm{m\,s^{-2}}$**.

### Q46
#### Solution

Avec les nouvelles constantes d’intégration et le même axe descendant,

$$\boxed{z(t)=z_0+v_0t+\tfrac12gt^2.}$$

### Q47
#### Solution

À une constante $C$ près contenant notamment $2z_0/\lambda_0$, l’ordre à la date $t_i$ vérifie $p_i=C+(2v_0t_i+gt_i^2)/\lambda_0$. Pour $j=2,3$,

$$\lambda_0\frac{p_j-p_1}{t_j-t_1}=2v_0+g(t_j+t_1).$$

On soustrait l’équation pour $j=2$ de celle pour $j=3$. La vitesse initiale disparaît et il reste, après réduction au même dénominateur,

$$\boxed{g=\lambda_0\frac{(p_3-p_1)(t_2-t_1)-(p_2-p_1)(t_3-t_1)}{(t_3-t_1)(t_2-t_1)(t_3-t_2)}.}$$

## Bilan

Le modèle de conduite cylindrique relie la chute de pression au débit par une résistance en $R^{-4}$. Il conduit à des puissances de pompage de plusieurs mégawatts, mais ne suffit pas à dimensionner le réseau réel. La polarisation cathodique protège le fer en le plaçant dans son domaine d’immunité ; la chaîne élastique prévoit une célérité longitudinale d’environ $5\ \mathrm{km\,s^{-1}}$. Enfin, le contraste de densité recherché produit une anomalie de l’ordre de $10^{-4}\ \mathrm{m\,s^{-2}}$ : le pendule exigerait un réglage angulaire très fin, tandis que l’interféromètre permet d’extraire l’accélération sans connaître les conditions initiales de chute.
