# X-ENS MP — Physique 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Le sujet de **Physique MPI 10.02M**, commun aux ENS de Paris, Lyon et Cachan, étudie un miroir déposé sur un microrésonateur. Le miroir vibre sous l’effet des chocs moléculaires et recule sous l’effet de la lumière réfléchie. L’épreuve dure cinq heures, sans calculatrice.

Les **56 questions** se répartissent en quatre parties indépendantes. On réduit d’abord l’agitation thermique du miroir (Q1 à Q11). On mesure ensuite son déplacement avec un interféromètre de Michelson (Q12 à Q22) et deux photodiodes (Q23 à Q32). Enfin, on étudie les fluctuations du nombre de photons émis par un laser et leur réduction par réflexion sur le miroir mobile (Q33 à Q56).

## Partie 1 — Refroidissement d’un résonateur mécanique

### Q1

#### Solution

Le ressort exerce la force de rappel $-Kx$. L’équation $m\ddot x+Kx=0$ donne

$$\boxed{\omega_0=\sqrt{\frac Km}}$$

À la fréquence $f_0=1\,\mathrm{MHz}$, on a $\omega_0=2\pi f_0$, soit environ $6{,}3\times10^6\,\mathrm{rad\,s^{-1}}$.

### Q2

#### Solution

Avec le frottement visqueux, l’équation libre devient

$$\ddot x+\gamma\dot x+\omega_0^2x=0.$$

Pour définir la **résonance en déplacement**, ajoutons au second membre une excitation sinusoïdale d’amplitude constante et de pulsation $\Omega$. Le carré de l’amplitude de la réponse est inversement proportionnel à

$$D(\Omega)=(\omega_0^2-\Omega^2)^2+\gamma^2\Omega^2.$$

Ce trinôme en $\Omega^2$ est minimal pour $\Omega^2=\omega_0^2-\gamma^2/2$. Cette valeur est positive en régime faiblement amorti. Ainsi, pour un amortissement non nul,

$$\boxed{\omega=\sqrt{\omega_0^2-\frac{\gamma^2}{2}}}$$

$$\omega=\omega_0\left[1-\frac14\left(\frac{\gamma}{\omega_0}\right)^2+O\left(\left(\frac{\gamma}{\omega_0}\right)^4\right)\right].$$

Pour les **oscillations libres** de Q3, les racines de l’équation caractéristique sont $-\gamma/2\pm i\omega_a$, avec

$$\boxed{\omega_a=\sqrt{\omega_0^2-\frac{\gamma^2}{4}}}$$

Sans amortissement, $\omega_0$ est la pulsation de résonance par passage à la limite. Les deux pulsations valent $\omega_0$ au premier ordre en $\gamma/\omega_0$. La mention $\lambda/\omega_0$ dans la question est une coquille, puisque $\lambda$ désigne une longueur.

### Q3

#### Solution

La solution libre est une combinaison de sinus et de cosinus multipliée par $e^{-\gamma t/2}$. Les conditions $x(0)=x_0$ et $\dot x(0)=0$ fixent les deux coefficients.

$$\boxed{x(t)=x_0e^{-\gamma t/2}\left(\cos(\omega_a t)+\frac{\gamma}{2\omega_a}\sin(\omega_a t)\right)}$$

Pour $x_0>0$, le tracé part avec une tangente horizontale et une courbure négative. Les extrema successifs, espacés de $\pi/\omega_a$, alternent de signe et décroissent en valeur absolue suivant une exponentielle. Voici l’allure pour un amortissement non nul.

```text
       x(t)
  x₀  ●─•
      │  •                 •
      │   •              •• ••
      │                 •     •              •••••                 •
      │    •                   •            •     •              ••
      │                •                   •       •           ••
   0  ┼─────•─────────•─────────•─────────•─────────•─────────•─────→ t
      │      •                   •       •           •       •
      │              •            •     •             ••   ••
      │       •     •              •   •                •••
      │        •   •                •••
      │         •••
      │
```

Pour $x_0<0$, le tracé est symétrique par rapport à l’axe des temps. Si $\gamma=0$, l’amplitude reste constante.

### Q4

#### Solution

En prenant pour zéro de l’énergie potentielle la configuration de repos du ressort, on obtient

$$\boxed{E_c(t)=\frac12m\dot x(t)^2}$$

$$\boxed{E_p(t)=\frac12Kx(t)^2}$$

$$\boxed{E_m(t)=\frac12m\left(\dot x(t)^2+\omega_0^2x(t)^2\right)}$$

Dans le mouvement libre amorti, la multiplication de l’équation du mouvement par $m\dot x$ donne $\dot E_m=-m\gamma\dot x^2$.

### Q5

#### Solution

À l’équilibre, les chocs sur les deux faces du miroir n’ont pas de sens privilégié. Une fois le frottement moyen isolé, la force fluctuante est centrée. Dans le modèle périodique adopté, les moyennes sur une période de $x$, $\dot x$ et $\ddot x$ s’annulent. L’équation du mouvement donne alors

$$\langle F_T\rangle=m\langle\ddot x\rangle+m\gamma\langle\dot x\rangle+K\langle x\rangle.$$

$$\boxed{\langle F_T\rangle=0}$$

Dans une réalisation aléatoire réelle, une moyenne sur une seule période peut fluctuer autour de zéro.

### Q6

#### Solution

Avec $x(t)=x_T\cos(\omega_0t)$, la moyenne du carré du cosinus vaut $1/2$. L’énergie potentielle moyenne vaut donc $Kx_T^2/4$. En l’identifiant à $k_BT/2$, on trouve

$$\boxed{x_T=\sqrt{\frac{2k_BT}{m\omega_0^2}}}$$

### Q7

#### Solution

À température ambiante, on prend $T\simeq 300\,\mathrm K$. La masse de $100\,\mathrm{\mu g}$ vaut $10^{-7}\,\mathrm{kg}$. Avec $K=m(2\pi f_0)^2$, on obtient

$$K\simeq 4{,}0\times10^6\,\mathrm{N\,m^{-1}}.$$

La formule de Q6 donne

$$\boxed{x_T\simeq 4{,}6\times10^{-14}\,\mathrm m}$$

L’amplitude est de l’ordre de **quelques dizaines de femtomètres**.

### Q8

#### Solution

Le bilan instantané des puissances s’écrit

$$\frac{\mathrm dE_m}{\mathrm dt}=F_Tv_x-m\gamma v_x^2.$$

En régime stationnaire, l’énergie mécanique n’a pas de variation moyenne. La puissance moyenne apportée par les chocs compense donc $m\gamma\langle v_x^2\rangle$. Or l’équipartition donne $m\langle v_x^2\rangle=k_BT$. Il vient

$$\boxed{\mathcal P_{F_T}=\gamma k_BT}$$

La corrélation entre $F_T$ et la vitesse permet une puissance moyenne positive malgré la nullité de la force moyenne.

### Q9

#### Solution

Avec $F_{\mathrm{cr}}=-gm\gamma v_x$, le coefficient de frottement total devient $m\gamma(1+g)$, tandis que la puissance injectée par le gaz reste celle de Q8. Le mouvement demeurant quasi sinusoïdal, $\langle v_x^2\rangle=\omega_0^2x_{\mathrm{cr}}^2/2$. À l’état stationnaire,

$$\frac12m\gamma(1+g)\omega_0^2x_{\mathrm{cr}}^2=\gamma k_BT.$$

Pour un couplage non nul au gaz et sous l’hypothèse $(1+g)\gamma\ll\omega_0$, il vient

$$\boxed{x_{\mathrm{cr}}=\frac{x_T}{\sqrt{1+g}}}$$

### Q10

#### Solution

L’énergie du mouvement sinusoïdal d’amplitude $x_{\mathrm{cr}}$ vaut $Kx_{\mathrm{cr}}^2/2$. D’après Q9,

$$\boxed{E_{m,\mathrm{cr}}=\frac{k_BT}{1+g}}$$

L’identification à l’énergie moyenne $k_BT'$ d’un oscillateur à l’équilibre définit la température effective du mode mécanique.

$$\boxed{T'=\frac{T}{1+g}}$$

Le gaz reste à la température $T$.

### Q11

#### Solution

À température fixée, augmenter la pression augmente la fréquence des chocs. La dissipation visqueuse et la puissance des fluctuations de Langevin augmentent ensemble, toutes deux proportionnellement à $\gamma$ dans le bilan de Q8. L’équipartition impose toujours $\langle x^2\rangle=k_BT/K$. **L’amplitude thermique à l’équilibre reste inchangée.**

## Partie 2 — Mesure de petits déplacements

### Q12

#### Solution

Notons $L_j=OM_j$ et $u_j=\exp(4i\pi L_j/\lambda)$ le facteur de phase de l’aller-retour dans le bras $j$. Les réflexions sur les miroirs donnent un facteur commun. La figure 6 attribue à la séparatrice les coefficients de réflexion $r$ et $-r$ selon la face.

Vers $Ph_1$, les deux trajets ont pour coefficients $rt$ et $-tr$. Vers le circulateur, qui dirige le retour sur $Ph_2$, ils ont pour coefficients $r^2$ et $t^2$. Les deux coefficients $r$ et $t$ valent $1/\sqrt2$. Les amplitudes rapportées à l’amplitude incidente sont donc $(u_1-u_2)/2$ et $(u_1+u_2)/2$.

Posons $q=4\pi/\lambda$. En prenant les modules au carré et en utilisant $L_2-L_1=\Delta L_0+x(t)$, on trouve

$$\boxed{I_1(t)=\frac{I_0}{2}\left[1-\cos\left(q(\Delta L_0+x(t))\right)\right]}$$

$$\boxed{I_2(t)=\frac{I_0}{2}\left[1+\cos\left(q(\Delta L_0+x(t))\right)\right]}$$

La somme des intensités vaut $I_0$. À bras égaux, toute la lumière revient sur $Ph_2$.

### Q13

#### Solution

La différence des intensités donne

$$s(t)=\eta I_0\cos\left(q\Delta L_0+qx(t)\right).$$

Pour $|qx(t)|\ll 1$, le développement à l’ordre un donne $s(t)\simeq s_0+\alpha x(t)$ avec

$$\boxed{s_0=\eta I_0\cos(q\Delta L_0)}$$

$$\boxed{\alpha=-q\eta I_0\sin(q\Delta L_0)}$$

### Q14

#### Solution

Le maximum positif exige $\sin(q\Delta L_0)=-1$. Pour tout entier $p$, le réglage correspondant est

$$\boxed{\Delta L_0=-\frac{\lambda}{8}+p\frac{\lambda}{2}}$$

Le cosinus est nul et les photorécepteurs reçoivent la même intensité. On obtient

$$\boxed{s_0=0}$$

$$\boxed{\alpha_{\max}=\frac{4\pi\eta I_0}{\lambda}}$$

### Q15

#### Solution

Au réglage de Q14, la tension en présence de la dérive est $s=\eta I_0\sin(q(D+x))$. La pente locale en $x=0$ vaut

$$\alpha'(t)=\alpha_{\max}\cos(qD(t)).$$

Une dérive de module $\lambda/8$ introduit un déphasage de module $\pi/2$. **La sensibilité s’annule** et change de signe si la dérive franchit cette valeur.

### Q16

#### Solution

On conserve la dépendance exacte en $D(t)$ et on développe seulement en $x(t)$. Avec $D(t)=\lambda t/t_d$, on obtient

$$s(t)\simeq s'_0(t)+\alpha'(t)x(t),$$

$$\boxed{s'_0(t)=\eta I_0\sin\left(\frac{4\pi t}{t_d}\right)}$$

$$\boxed{\alpha'(t)=\alpha_{\max}\cos\left(\frac{4\pi t}{t_d}\right)}$$

Le premier zéro de la sensibilité survient à $t_d/8$, soit environ $1{,}25\,\mathrm s$ pour $t_d=10\,\mathrm s$. Il faut travailler bien en deçà de cette durée. Pour une perte relative de pente admissible $\varepsilon$ comprise entre 0 et 1, la première atteinte du seuil fixe

$$\boxed{t_{\mathrm{exp}}=\frac{t_d}{4\pi}\arccos(1-\varepsilon)}$$

Sans tolérance donnée, il n’existe pas de durée maximale précise. À titre d’exemple, une tolérance de $1\,\%$ donne environ $0{,}11\,\mathrm s$.

### Q17

#### Solution

La période mécanique vaut $1/f_0$, soit $1\,\mathrm{\mu s}$. Le nombre de périodes observées vaut $f_0t_{\mathrm{exp}}$, déjà de l’ordre de $10^5$ dans l’exemple de Q16. **La durée suffit pour observer les oscillations**, mais la dérive empêche de prolonger indéfiniment un moyennage à sensibilité constante.

### Q18

#### Solution

Dans le domaine linéaire, le déplacement de $M_1$ allonge le bras de référence, d’où

$$s(t)=\alpha_{\max}\left[D(t)+x(t)-\beta s(t)\right].$$

En posant $G=\beta\alpha_{\max}$, on trouve

$$\boxed{s(t)=\frac{\alpha_{\max}}{1+G}\left[D(t)+x(t)\right]}$$

### Q19

#### Solution

L’écart résiduel de longueur est $s/\alpha_{\max}$. En négligeant le très petit déplacement vibratoire devant la dérive au seuil, cet écart vaut $\lambda t/[(1+G)t_d]$. Pour une limite choisie $a\ll\lambda/8$ du domaine linéaire,

$$\boxed{t_{\max}(a)\simeq(1+G)\frac{a}{\lambda}t_d}$$

La durée est multipliée par $1+G$ à critère fixé. En prenant $\lambda/8$ comme échelle de sortie du domaine, l’extrapolation linéaire donne

$$t_{\mathrm{lim}}\sim(1+G)\frac{t_d}{8}.$$

Avec $G\simeq 10^3$ et $t_d\simeq 10\,\mathrm s$, cette échelle vaut **environ $1{,}3\times10^3\,\mathrm s$**, soit une vingtaine de minutes. Une exigence stricte de linéarité réduit la durée utile.

### Q20

#### Solution

À dérive fixée, le coefficient de $x$ dans la tension de Q18 est

$$\boxed{\alpha_{\mathrm{ass}}=\frac{\alpha_{\max}}{1+\beta\alpha_{\max}}}$$

La sensibilité est **divisée par $1+G$**. La platine corrige aussi le mouvement que l’on cherche à mesurer.

### Q21

#### Solution

Le module de la fonction de transfert est

$$|H(\omega)|=\frac{1}{\sqrt{1+(\omega/\omega_c)^2}}.$$

Il s’agit d’un **passe-bas du premier ordre**. Pour transmettre à la platine la variation lente tout en atténuant l’oscillation, on place la coupure bien au-dessus de l’échelle de pulsation de la dérive et bien au-dessous de la pulsation mécanique.

$$\boxed{\frac{1}{t_d}\ll\omega_c}$$

$$\boxed{\omega_c\ll\omega_0}$$

On peut aussi prendre comme repère lent la pulsation $4\pi/t_d$ de défilement des franges en boucle ouverte.

### Q22

#### Solution

La commande de la platine vaut désormais $u_C(\omega)=H(\omega)s(\omega)$. La relation de Q18 se généralise en

$$\boxed{s(\omega)=\frac{\alpha_{\max}}{1+G H(\omega)}\left[D(\omega)+x(\omega)\right]}$$

Aux basses fréquences, $H\simeq 1$. On retrouve la réduction de la dérive d’un facteur $1+G$, donc une durée du même ordre que $t_{\max}$.

À la pulsation mécanique, on veut $G|H(\omega_0)|\ll 1$. Pour un gain élevé, il suffit de renforcer la seconde condition de Q21 en imposant

$$\boxed{\omega_c\ll\frac{\omega_0}{G}}$$

Par exemple, $\omega_c=100\,\mathrm{rad\,s^{-1}}$ dépasse largement $4\pi/t_d$. Ce choix donne $G|H(\omega_0)|\simeq 0{,}016$ pour $G=10^3$. La composante de sortie due à l’oscillation vérifie alors

$$\boxed{s_x(\omega_0)\simeq\alpha_{\max}x(\omega_0)}$$

## Partie 3 — Le photodétecteur

### Q23

#### Solution

Chaque photon transporte l’énergie $E_{\mathrm{ph}}=hc/\lambda$. La puissance entièrement reçue par la diode est le produit du flux de photons par cette énergie. Ainsi

$$\boxed{\Phi=\frac{P\lambda}{hc}}$$

Le flux s’exprime en photons par seconde.

### Q24

#### Solution

Un photon reçu fournit une charge de module $e$ au circuit. Avec la convention de courant inverse positif, $i_D=e\Phi$. En identifiant à $\kappa P$, on trouve

$$\boxed{\kappa=\frac{e\lambda}{hc}}$$

### Q25

#### Solution

Pour $\lambda=630\,\mathrm{nm}$, l’énergie d’un photon vaut environ $3{,}14\times10^{-19}\,\mathrm J$. En divisant la charge élémentaire par cette énergie, on obtient

$$\boxed{\kappa\simeq 0{,}51\,\mathrm{A\,W^{-1}}}$$

### Q26

#### Solution

L’amplificateur de la figure 10 est monté en suiveur. Le nœud commun aux photodiodes est au potentiel $s$ et l’entrée non inverseuse n’absorbe aucun courant. La diode supérieure y injecte $\kappa P_2$ et la diode inférieure en extrait $\kappa P_1$. Le courant restant traverse $R$ vers la masse, d’où

$$\boxed{s=\kappa R(P_2-P_1)}$$

### Q27

#### Solution

Les tensions inverses des deux photodiodes sont

$$u_{D1}=V_{cc}+s,$$

$$u_{D2}=V_{cc}-s.$$

Les deux doivent rester au moins égales à $10\,\mathrm V$. Avec $V_{cc}=15\,\mathrm V$, il faut $|s|\le 5\,\mathrm V$. L’écart maximal de puissance est $P_{\max}=10\,\mathrm{mW}$. Il est atteint quand une seule diode est éclairée à pleine puissance. Le gain $\kappa R$ croît avec $R$, donc

$$\boxed{R_{\max}=\frac{V_{cc}-10\,\mathrm V}{\kappa P_{\max}}}$$

Avec les constantes du sujet et la valeur non arrondie de $\kappa$, la borne vaut environ $982\,\Omega$. **On peut prendre $R=980\,\Omega$**. Une résistance de $1\,\mathrm{k}\Omega$ dépasserait légèrement la borne.

### Q28

#### Solution

Les alimentations ont des potentiels constants. Chaque capacité de la figure 11 prélève donc au nœud commun un courant $C\dot s$. La loi des nœuds donne

$$2C\dot s+\frac{s}{R}=\kappa(P_2-P_1).$$

En introduisant les puissances modulées, on obtient

$$2RC\dot s+s=2\kappa RP_0\xi\cos(\omega t).$$

L’amplitude complexe en régime permanent est

$$\underline S=\frac{2\kappa RP_0\xi}{1+2iRC\omega}.$$

Il vient pour la tension réelle

$$\boxed{s(t)=\frac{2\kappa RP_0\xi}{\sqrt{1+(2RC\omega)^2}}\cos\left(\omega t-\arctan(2RC\omega)\right)}$$

### Q29

#### Solution

La fréquence de coupure à $-3\,\mathrm{dB}$ correspond à une amplitude divisée par $\sqrt2$ par rapport à la limite de basse fréquence. La condition $2RC\omega_c=1$ donne

$$\boxed{f_c=\frac{1}{4\pi RC}}$$

### Q30

#### Solution

Avec $R\simeq 980\,\Omega$ et $C\simeq 1\,\mathrm{nF}$ par diode, la fréquence de coupure vaut environ $81\,\mathrm{kHz}$. À $f_0=1\,\mathrm{MHz}$, le rapport d’amplitude à sa valeur de basse fréquence est

$$\mathcal A=\frac{1}{\sqrt{1+(f_0/f_c)^2}}.$$

On trouve $\mathcal A\simeq 0{,}081$ et un déphasage d’environ $-85^\circ$. Pour $P_0=5\,\mathrm{mW}$, l’amplitude $2\kappa RP_0\xi\,\mathcal A$ vaut environ $0{,}40\,\xi\,\mathrm V$, contre $5{,}0\,\xi\,\mathrm V$ à basse fréquence. **Le montage est mal adapté à une mesure sensible à cette fréquence.**

### Q31

#### Solution

Dans les étages 1 et 2 de la figure 12, l’entrée non inverseuse est à la masse. La rétroaction par $R'$ impose un potentiel nul à l’entrée inverseuse de chaque amplificateur idéal en régime linéaire. L’autre borne de la diode est à $-V_{cc}$, donc chaque capacité est soumise à la tension constante $V_{cc}$. Le courant capacitif vaut $C\,\mathrm du_D/\mathrm dt$, d’où

$$\boxed{i_C=0}$$

**Tout le photocourant passe par la résistance de rétroaction.**

### Q32

#### Solution

Notons $v_j$ la tension de sortie de l’étage $j$ pour $j$ valant 1 ou 2. Le courant de la diode quitte la masse virtuelle vers $-V_{cc}$. Le courant qui arrive par $R'$ vaut donc $\kappa P_j$, d’où

$$v_j=\kappa R'P_j.$$

Avec les quatre résistances $R$ égales, le pont diviseur à l’entrée non inverseuse et la loi des nœuds à l’entrée inverseuse de l’étage 3 donnent respectivement

$$v_+=\frac{v_2}{2},$$

$$v_-=\frac{v_1+s}{2}.$$

En régime linéaire, $v_+=v_-$ impose $s=v_2-v_1$. Ainsi

$$\boxed{s=\kappa R'(P_2-P_1)}$$

## Partie 4 — Fluctuations d’intensité d’un laser

## 4.1 — Le laser

### Q33

#### Solution

**LASER** signifie *Light Amplification by Stimulated Emission of Radiation*, soit « amplification de la lumière par émission stimulée de rayonnement ».

### Q34

#### Solution

**En 1960**, Theodore Maiman a réalisé le premier laser opérationnel, à rubis.

### Q35

#### Solution

Un laser usuel produit un faisceau **très directif**, de spectre **étroit**, présentant une forte **cohérence spatiale et temporelle**. Il peut concentrer une puissance importante dans une faible étendue géométrique. Le filament incandescent d’une ampoule est une source thermique étendue, à spectre large, qui rayonne dans de nombreuses directions avec peu de cohérence.

### Q36

#### Solution

Deux facteurs interviennent, la fraction de puissance qui entre dans l’œil et l’aire sur laquelle l’œil la concentre.

À titre d’estimation, assimilons l’ampoule à une source isotrope de puissance rayonnée $P_a$, à une distance $r$ d’une pupille de diamètre $D_p$. La puissance interceptée est

$$P_{\mathrm{pup}}=P_a\frac{\pi D_p^2/4}{4\pi r^2}.$$

Prenons $r=1\,\mathrm m$ et $D_p=3\,\mathrm{mm}$. Même en comptant les $100\,\mathrm W$ comme entièrement rayonnés, on obtient seulement $5{,}6\times10^{-5}\,\mathrm W$. Une partie seulement de ce rayonnement atteint la rétine.

Un faisceau laser fin peut faire entrer presque ses $10\,\mathrm{mW}$ dans la pupille, soit près de 200 fois plus dans cette estimation. L’œil peut concentrer ce faisceau presque parallèle sur une tache de rayon $a$ de l’ordre de $\lambda f'/D_p$. Pour une focale oculaire $f'$ de $17\,\mathrm{mm}$, ce rayon vaut quelques micromètres. L’éclairement énergétique $P/(\pi a^2)$ atteint, pour $a\simeq 5\,\mathrm{\mu m}$,

$$\boxed{\mathcal E_{\mathrm{laser}}\sim 10^8\,\mathrm{W\,m^{-2}}}$$

Le filament forme une image étendue. Une dimension de $1\,\mathrm{cm}$ à un mètre donne une image d’environ $0{,}17\,\mathrm{mm}$ dans cette direction. **La concentration de puissance sur la rétine explique le danger du faisceau direct.**

### Q37

#### Solution

Les rencontres successives avec le miroir avant sont espacées de $2L/c$. Soit $M$ le nombre moyen de rencontres jusqu’à la sortie, rencontre réussie comprise. Après le premier essai, il reste en moyenne $M$ essais avec probabilité $1-T$, d’où

$$M=1+(1-T)M.$$

Le photon effectue donc en moyenne $1/T$ essais. Pour $T\ll 1$, l’incertitude sur le trajet entre la création et le premier essai est négligeable devant la durée de vie moyenne.

$$\boxed{t_{\mathrm{vie}}\simeq\frac{2L}{cT}}$$

### Q38

#### Solution

La puissance émise est la fraction $T$ de la puissance incidente sur le miroir avant, donc

$$P_{\mathrm{in}}=\frac{P}{T}.$$

Pour $T=0{,}05$ et $P=10\,\mathrm{mW}$, on trouve

$$\boxed{P_{\mathrm{in}}=0{,}20\,\mathrm W}$$

Avec $L=0{,}20\,\mathrm m$, la durée de vie donnée par Q37 est

$$\boxed{t_{\mathrm{vie}}\simeq 2{,}7\times10^{-8}\,\mathrm s}$$

## 4.2 — Statistique des photons émis par un laser

### Q39

#### Solution

L’énergie incidente pendant $\tau$ est $P_{\mathrm{in}}\tau$. On la divise par $hc/\lambda$ et on utilise $P_{\mathrm{in}}=\overline P/T$ pour obtenir le nombre d’incidences

$$\boxed{N=\frac{\overline P\,\tau\lambda}{Thc}}$$

### Q40

#### Solution

Les $N$ essais indépendants ont chacun une probabilité $T$ de transmission. Pour un choix donné des $k$ succès, la probabilité est $T^k(1-T)^{N-k}$. En comptant les choix possibles, on obtient la **loi binomiale**, pour $k$ entier de 0 à $N$.

$$\boxed{p_k=\binom Nk T^k(1-T)^{N-k}}$$

### Q41

#### Solution

À $k$ fixé, remplaçons $T$ par $\mu/N$ et développons le quotient de factorielles en un produit de $k$ facteurs. Notons $J_k$ l’ensemble des entiers naturels strictement inférieurs à $k$.

$$p_k=\frac{\mu^k}{k!}\left[\prod_{j\in J_k}\left(1-\frac jN\right)\right]\left(1-\frac{\mu}{N}\right)^N\left(1-\frac{\mu}{N}\right)^{-k}.$$

Le produit fini, vide si $k=0$, tend vers 1, de même que le dernier facteur. Comme $N\ln(1-\mu/N)$ tend vers $-\mu$, il reste la **loi de Poisson**.

$$\boxed{\lim_{N\to\infty}p_k=e^{-\mu}\frac{\mu^k}{k!}}$$

### Q42

#### Solution

En décalant l’indice de la série d’une unité, on trouve

$$\overline k=\mu e^{-\mu}\sum_{j\in\mathbb N}\frac{\mu^j}{j!}.$$

La série vaut $e^\mu$, donc

$$\boxed{\overline k=\mu}$$

Or $\mu=NT$. On retrouve la fraction transmise du nombre d’incidences, en accord avec le bilan énergétique

$$\boxed{\overline k=\frac{\overline P\,\tau\lambda}{hc}}$$

### Q43

#### Solution

Un décalage de deux indices donne cette fois

$$\overline{k(k-1)}=\mu^2 e^{-\mu}\sum_{j\in\mathbb N}\frac{\mu^j}{j!}.$$

Ainsi $\overline{k^2}=\mu^2+\mu$. En retranchant le carré de la moyenne, on obtient une variance égale à $\mu$, d’où

$$\boxed{\sigma(k)=\sqrt{\mu}}$$

La puissance mesurée pendant $\tau$ est $P_\tau=khc/(\lambda\tau)$. Son écart-type relatif est donc le même que celui de $k$, soit $1/\sqrt{\mu}$.

$$\boxed{\frac{\sigma(P_\tau)}{\overline P}=\sqrt{\frac{hc}{\overline P\,\tau\lambda}}}$$

### Q44

#### Solution

Le flux moyen $\overline P\lambda/(hc)$ vaut environ $3{,}2\times10^{16}\,\mathrm{s^{-1}}$. Pour chaque durée, le produit du flux par $\tau$ donne $\mu$, puis Q43 donne l’incertitude relative.

| Durée de mesure | Nombre moyen de photons | Incertitude relative |
|---|---:|---:|
| $1\,\mathrm s$ | $3{,}2\times10^{16}$ | **$5{,}6\times10^{-9}$** |
| $1\,\mathrm{ns}$ | $3{,}2\times10^7$ | **$1{,}8\times10^{-4}$** |

## 4.3 — Réduction des fluctuations d’intensité

### Q45

#### Solution

On oriente $Ox$ dans le sens de propagation du faisceau incident. À la réflexion normale, chaque photon cède au miroir la quantité de mouvement $2h/\lambda$ suivant $Ox$. Pendant $\mathrm dt$, le nombre moyen de photons incidents est $\overline P\lambda\,\mathrm dt/(hc)$. L’impulsion totale moyenne vaut donc

$$\mathrm d\overline p_x=\frac{2\overline P}{c}\,\mathrm dt.$$

La force moyenne $2\overline P/c$ est compensée par le rappel $-K\overline x$, ce qui donne

$$\boxed{\overline x=\frac{2\overline P}{Kc}}$$

### Q46

#### Solution

Les $k_n$ photons sont uniformément répartis sur la longueur $c\tau$ du paquet incident. La densité linéique est donc

$$\boxed{d_n=\frac{k_n}{c\tau}}$$

### Q47

#### Solution

À $t_n$, le premier photon du paquet suivant est à l’abscisse $x_n-c\tau$. Il rejoint le miroir en $x_{n+1}$. En posant $\Delta x_n=x_{n+1}-x_n$, la distance qu’il parcourt est $c\tau+\Delta x_n$. Par conséquent,

$$\boxed{t_{n+1}-t_n=\tau+\frac{x_{n+1}-x_n}{c}}$$

### Q48

#### Solution

À $t_{n+1}$, le premier photon réfléchi du paquet $n$ est en $x_n-c(t_{n+1}-t_n)$. L’arrière du paquet est alors en $x_{n+1}$. La longueur réfléchie vaut $\Delta x_n+c(t_{n+1}-t_n)$, soit

$$\boxed{\ell'_n=c\tau+2(x_{n+1}-x_n)}$$

La réflexion conserve les $k_n$ photons. La densité moyenne sur le paquet réfléchi est donc

$$\boxed{d'_n=\frac{k_n}{c\tau+2(x_{n+1}-x_n)}}$$

### Q49

#### Solution

Plaçons-nous au départ à la position moyenne, comme le précisera l’hypothèse de Q50. Un paquet plus dense apporte davantage de quantité de mouvement par unité de temps. Le miroir recule, donc $\Delta x_n>0$. Le paquet réfléchi s’allonge et **sa densité diminue**. Un paquet moins dense mais non vide laisse le ressort ramener le miroir vers la source. Le paquet se raccourcit et **sa densité augmente**.

Un paquet vide reste vide. Le mouvement tend ainsi à lisser les petites fluctuations. Si la position initiale est quelconque, c’est le signe de $\Delta x_n$ qui décide de la variation de densité.

### Q50

#### Solution

On prend désormais $x_n=\overline x$. Les $k_n$ réflexions communiquent au miroir une impulsion totale dirigée suivant $Ox$ de valeur

$$\boxed{\Delta p_{x,n}=\frac{2hk_n}{\lambda}}$$

La force moyenne sur l’intervalle d’interaction s’obtient en divisant cette impulsion par la durée de Q47.

$$\boxed{F_n=\frac{2hck_n}{\lambda(c\tau+x_{n+1}-\overline x)}}$$

### Q51

#### Solution

D’après l’hypothèse du sujet, la force à l’instant $t_{n+1}$ est $F_n$. L’inertie étant négligée, l’équilibre instantané s’écrit $Kx_{n+1}=F_n$. En multipliant par le dénominateur de Q50, puis en divisant par $\lambda K$, on trouve

$$\boxed{x_{n+1}^2-(\overline x-c\tau)x_{n+1}-\frac{2hc}{\lambda K}k_n=0}$$

La racine physique est non négative, le faisceau repoussant le miroir dans le sens de $Ox$.

### Q52

#### Solution

En combinant $\overline k=\overline P\tau\lambda/(hc)$ et la position moyenne de Q45, on obtient

$$\frac{2hc}{\lambda K}=\frac{\overline x\,c\tau}{\overline k}.$$

L’équation du second degré s’écrit donc

$$\boxed{x_{n+1}^2-(\overline x-c\tau)x_{n+1}-\overline x\,c\tau\frac{k_n}{\overline k}=0}$$

### Q53

#### Solution

Divisons par $c\tau$ et regroupons les termes qui contiennent $x_{n+1}$.

$$x_{n+1}\left(1+\frac{x_{n+1}-\overline x}{c\tau}\right)=\overline x\frac{k_n}{\overline k}.$$

Les deux positions étant petites devant $c\tau$, la parenthèse est proche de 1. Au premier ordre en recul relatif,

$$\boxed{x_{n+1}\simeq\overline x\frac{k_n}{\overline k}}$$

### Q54

#### Solution

Notons $\overline d=\overline k/(c\tau)$ et introduisons la fluctuation relative $\delta_n=(d_n-\overline d)/\overline d$. Le rapport $k_n/\overline k$ vaut $1+\delta_n$. D’après Q53,

$$x_{n+1}-x_n\simeq\overline x\,\delta_n.$$

En divisant par $c\tau$ le numérateur et le dénominateur de Q48, on obtient

$$\boxed{d'_n\simeq\frac{d_n}{1+A(d_n-\overline d)/\overline d}}$$

$$\boxed{A=\frac{2\overline x}{c\tau}}$$

Le coefficient $A$ est positif et très petit devant 1.

### Q55

#### Solution

À une section fixe, une densité linéique $d$ donne un flux $cd$ et donc une puissance $hc^2d/\lambda$. Comme il n’y a ni perte de photons ni variation de leur énergie dans le modèle, l’égalité des puissances moyennes en régime stationnaire entraîne

$$\boxed{\langle d'\rangle_{\mathrm{temps}}=\overline d}$$

Cette moyenne pondère chaque paquet par sa durée de passage $\ell'_n/c$. Pour la moyenne statistique donnant le même poids à chaque paquet, la formule de Q54 donne, au premier ordre en $\delta_n$,

$$d'_n\simeq\overline d\left[1+(1-A)\delta_n\right].$$

Comme $\overline{\delta_n}=0$, on a également **$\overline{d'_n}\simeq\overline d$ à l’ordre étudié**. La conservation de la puissance moyenne ne garantit pas l’égalité exacte des moyennes par paquet.

### Q56

#### Solution

Dans l’expression de Q54, on soustrait 1 à la densité normalisée avant de développer.

$$\frac{d'_n-\overline d}{\overline d}\simeq\frac{(1-A)\delta_n}{1+A\delta_n}.$$

Le dénominateur apporte à cette fluctuation une correction d’ordre $A\delta_n^2$, négligeable devant $A\delta_n$ puisque l’écart-type de $\delta_n$ vaut $1/\sqrt{\overline k}$. On conserve donc

$$d'_n-\overline d\simeq(1-A)(d_n-\overline d).$$

En prenant l’écart-type et en utilisant $1-A>0$, on trouve à l’ordre demandé

$$\boxed{\sigma(d'_n)\simeq(1-A)\sigma(d_n)}$$

La loi de Poisson donne $\sigma(d_n)=\sqrt{\overline k}/(c\tau)$. La baisse relative de l’écart-type vaut donc **$2\overline x/(c\tau)$** au premier ordre.

## Bilan

À température ambiante, le miroir oscille avec une amplitude d’environ $46\,\mathrm{fm}$. Une contre-réaction proportionnelle à la vitesse divise cette amplitude par $\sqrt{1+g}$. La mesure conserve sa sensibilité au mégahertz si l’asservissement corrige surtout les dérives lentes et si les photodiodes travaillent à tension constante.

Le bruit relatif de comptage varie comme $\tau^{-1/2}$. Dans le modèle des paquets, le recul du miroir étire les paquets denses et comprime les paquets dilués autour de la position moyenne. La réduction des fluctuations reste très faible, car le recul moyen est petit devant la longueur d’un paquet.
