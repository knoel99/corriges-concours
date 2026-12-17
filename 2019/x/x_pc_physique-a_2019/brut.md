# X PC — Physique A 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie la mécanique de l’audition humaine. Ses trois parties indépendantes traitent de la propagation dans le pavillon de l’oreille externe (Q1 à Q16), du transfert acoustique de l’air vers l’eau par l’oreille moyenne (Q17 à Q27), puis de la localisation des vibrations dans la cochlée (Q28 à Q44). Les amplitudes complexes suivent la convention temporelle $e^{-i\omega t}$.

## Partie I — L’oreille externe : un pavillon acoustique

### Q1

#### Solution

Le diamètre des sections doit être très inférieur à la longueur d’onde acoustique $\lambda$. Le modèle retient alors le mode quasi unidimensionnel et représente la pression et la vitesse axiale par des valeurs uniformes sur chaque section, hors des zones où la géométrie ou l’excitation imposent des effets transverses importants.

### Q2

#### Solution

Une transformation **adiabatique et réversible** est isentropique. Les échanges de chaleur sont supposés négligeables pendant une oscillation, de même que la production d’entropie liée aux effets dissipatifs.

### Q3

#### Solution

À entropie massique $s$ constante, la compressibilité isentropique est la diminution relative du volume d’une masse fixée par unité d’augmentation de pression. Comme $\rho V$ est constant, sa valeur à l’équilibre s’écrit

$$\boxed{\chi_0=\left.\frac{1}{\rho_0}\left(\frac{\partial \rho}{\partial P}\right)_s\right|_0}$$

Elle s’exprime en $\mathrm{Pa}^{-1}$.

### Q4

#### Solution

On développe $\rho(P,s)$ au premier ordre autour de la pression d’équilibre $P_0$ sur l’isentrope. La variation de masse volumique est le produit de $p$ par la dérivée évaluée à l’équilibre.

$$\boxed{\rho_a(z,t)=\rho_0\chi_0 p(z,t)}$$

### Q5

#### Solution

Le volume de contrôle fixe occupe la tranche de section $S(z)$ et d’épaisseur $\mathrm dz$. La paroi est imperméable. La variation de masse est le débit massique algébrique entrant par la face amont diminué du débit sortant par la face aval, multiplié par $\mathrm dt$.

$$\mathrm dm=\big[(\rho Sv)(z,t)-(\rho Sv)(z+\mathrm dz,t)\big]\,\mathrm dt$$

La variation locale de la masse de cette tranche vaut aussi

$$\mathrm dm=S(z)\,\partial_t\rho\,\mathrm dz\,\mathrm dt$$

Après développement du débit à l’ordre un en $\mathrm dz$, le bilan devient

$$\partial_t(S\rho)+\partial_z(S\rho v)=0$$

### Q6

#### Solution

Avec $\rho=\rho_0+\rho_a$, le produit $\rho_a v$ est du second ordre. La section et l’état de repos étant indépendants du temps, il vient

$$\boxed{\partial_t\rho_a+\frac{\rho_0}{S}\partial_z(Sv)=0}$$

### Q7

#### Solution

Le bilan de quantité de mouvement axiale de la tranche fixe s’écrit par unité de longueur

$$\partial_t(S\rho v)+\partial_z(S\rho v^2)=\frac{\mathrm dF_z}{\mathrm dz}$$

Sur les deux faces planes, les forces de pression donnent $-\partial_z(PS)\,\mathrm dz$. L’intégrale de la composante axiale de la normale extérieure sur la paroi latérale vaut $-S'(z)\,\mathrm dz$, puisque le flux d’un vecteur constant à travers une surface fermée est nul. L’action de la paroi est donc $+PS'\,\mathrm dz$ à l’ordre considéré. La résultante sur la tranche vaut ainsi

$$\mathrm dF_z=-S\partial_zP\,\mathrm dz$$

En développant le membre de gauche du bilan et en utilisant la conservation de la masse de Q5, on obtient

$$\boxed{\rho\big(\partial_t v+v\partial_z v\big)=-\partial_z P}$$

### Q8

#### Solution

Le terme convectif $v\partial_z v$ et le produit $\rho_a\partial_t v$ sont d’ordre deux. La pression d’équilibre est uniforme. L’équation linéarisée est donc

$$\boxed{\rho_0\partial_t v=-\partial_z p}$$

### Q9

#### Solution

En éliminant $\rho_a$ entre Q4 et Q6, on trouve

$$\partial_t p=-\frac{1}{\chi_0 S}\partial_z(Sv)$$

On dérive Q8 par rapport au temps et on échange les dérivées croisées de $p$.

$$\boxed{\partial_t^2v-c^2\partial_z\!\left(\frac{1}{S}\partial_z(Sv)\right)=0}$$

La célérité acoustique $c$ du fluide homogène vérifie

$$\boxed{c^2=\frac{1}{\rho_0\chi_0}}$$

### Q10

#### Solution

Pour $S(z)=S_0e^{-z/\delta}$, la dérivée logarithmique de $S$ vaut $-1/\delta$. On en déduit

$$\boxed{\partial_t^2v-c^2\partial_z^2v+\frac{c^2}{\delta}\partial_z v=0}$$

### Q11

#### Solution

Le terme spatial du premier ordre, $c^2\partial_z v/\delta$, traduit le changement de section. Dans un fluide homogène en espace libre, une onde plane obéit à l’équation de d’Alembert, avec ce terme nul. Ici la géométrie modifie à la fois l’enveloppe spatiale et la relation entre pulsation et nombre d’onde.

### Q12

#### Solution

Pour la forme proposée, les dérivées temporelles et spatiales reviennent respectivement à multiplier par $-i\omega$ et $ik$. La substitution donne

$$\boxed{k^2+\frac{ik}{\delta}=\frac{\omega^2}{c^2}}$$

En complétant le carré, on obtient les deux branches

$$\boxed{k_\pm=-\frac{i}{2\delta}\pm\sqrt{\frac{\omega^2}{c^2}-\frac{1}{4\delta^2}}}$$

### Q13

#### Solution

Les nombres d’onde sont imaginaires purs lorsque le radicand est négatif ou nul. La fréquence de coupure vaut

$$\boxed{f_c=\frac{c}{4\pi\delta}}$$

Avec les données numériques, $f_c\simeq 5{,}4\,\mathrm{kHz}$. La condition $f\le f_c$ est donc vérifiée sur toute la bande $100\,\mathrm{Hz}$ à $1\,\mathrm{kHz}$.

### Q14

#### Solution

Sous la coupure, l’hypothèse de l’énoncé retient la branche $k=-i\alpha$ qui donne la croissance la plus forte entre l’entrée et le tympan, avec

$$\alpha=\frac{1}{2\delta}+\sqrt{\frac{1}{4\delta^2}-\frac{\omega^2}{c^2}}$$

En notant $z_e$ l’abscisse de l’entrée et $V(z)$ l’amplitude de la vitesse, on a

$$V(0)=V(z_e)e^{\alpha|z_e|}$$

À $1\,\mathrm{kHz}$, $2\delta\omega/c\simeq 0{,}185$, d’où $\alpha\simeq 198\,\mathrm{m}^{-1}$. L’exposant $\alpha|z_e|$ vaut environ $5{,}95$, soit presque $6$. L’amplitude au tympan vaut donc

$$\boxed{V(0)\simeq 2\times 10^{-5}\,\mathrm{m\,s^{-1}}}$$

### Q15

#### Solution

Tous les points oscillent en phase sur la branche retenue. À l’instant $t_*$ d’un maximum positif, la courbe à tracer est

$$v(z,t_*)=V(0)e^{\alpha z}$$

Sur l’axe horizontal, $z$ va de $-30\,\mathrm{mm}$ à $0$. Sur l’axe vertical, $v$ est positif. On trace une **exponentielle croissante et convexe**, presque horizontale à l’entrée ($50\,\mathrm{nm\,s^{-1}}$) et beaucoup plus raide à l’approche du tympan ($\simeq 20\,\mathrm{\mu m\,s^{-1}}$). À l’instant du minimum, le tracé est symétrique par rapport à l’axe horizontal.

```text
v au maximum positif
  ^                             ● tympan
  |                            .
  |                           .
  |                         .´
  |  ●.................__.´
  +--|--------------------------|----> z
   −30 mm                       0
```

### Q16

#### Solution

Le pavillon collecte le signal et son rétrécissement accroît fortement **l’amplitude locale de la vitesse particulaire** pour la branche choisie. Sous la coupure, cette branche a un nombre d’onde sans partie réelle. D’après Q8, son amplitude complexe de pression est $i\rho_0\omega/\alpha$ fois celle de vitesse. Ces grandeurs sont en quadrature et le flux acoustique moyen de cette branche seule est nul. Le calcul porte sur le gain local en vitesse dans le modèle et une transmission effective de puissance demanderait des conditions aux extrémités du conduit.

## Partie II — L’oreille moyenne

### Q17

#### Solution

On oriente $z$ vers le milieu 2 et on note $Z_j=\rho_jc_j$ l’impédance du milieu $j$. À l’interface, les vitesses algébriques des ondes incidente, réfléchie et transmise valent respectivement $p_i/Z_1$, $-p_r/Z_1$ et $p_{\mathrm{tr}}/Z_2$. Les continuités de pression et de vitesse normale imposent

$$p_i+p_r=p_{\mathrm{tr}}$$

$$\frac{p_i-p_r}{Z_1}=\frac{p_{\mathrm{tr}}}{Z_2}$$

En divisant par $p_i$ puis en résolvant, on obtient

$$\boxed{r=\frac{Z_2-Z_1}{Z_1+Z_2}}$$

$$\boxed{\tau=\frac{2Z_2}{Z_1+Z_2}}$$

### Q18

#### Solution

Pour une onde sinusoïdale, l’intensité moyenne algébrique est $\tfrac12\operatorname{Re}(pv^*)$. On compare les flux sur une même aire. La puissance réfléchie est comptée positivement en valeur absolue.

$$R=-\frac{\operatorname{Re}(p_r v_r^*)}{\operatorname{Re}(p_i v_i^*)}$$

$$T=\frac{\operatorname{Re}(p_{\mathrm{tr}}v_{\mathrm{tr}}^*)}{\operatorname{Re}(p_i v_i^*)}$$

Les relations d’impédance de Q17 donnent $R=|r|^2$ et $T=(Z_1/Z_2)|\tau|^2$. Il vient

$$\boxed{R=\left(\frac{Z_2-Z_1}{Z_1+Z_2}\right)^2}$$

$$\boxed{T=\frac{4Z_1Z_2}{(Z_1+Z_2)^2}}$$

La somme $R+T$ vaut $1$, conformément à la conservation de l’énergie.

### Q19

#### Solution

Les données donnent $Z_{\mathrm{air}}=425\,\mathrm{Pa\,s\,m^{-1}}$ et $Z_{\mathrm{eau}}=1{,}5\times10^6\,\mathrm{Pa\,s\,m^{-1}}$. Comme $Z_{\mathrm{air}}/Z_{\mathrm{eau}}\ll1$, on approche $T$ par $4Z_{\mathrm{air}}/Z_{\mathrm{eau}}$.

$$\boxed{\frac{I_{\mathrm{tr}}}{I_i}\simeq 1{,}1\times10^{-3}}$$

L’intensité transmise vaut **environ $0{,}11\,\%$ de l’intensité incidente**. Une valeur en $\mathrm{W\,m^{-2}}$ exige l’intensité incidente.

### Q20

#### Solution

On appelle $m$ la masse mobile équivalente et $K$ la raideur. On compte $x$ positivement de l’air vers le liquide. Les pressions acoustiques exercent les efforts algébriques $S_t p_t$ et $-S_c p_c$ sur les deux pistons solidaires. L’effort du ressort vaut $-Kx$.

$$\boxed{m\ddot x+Kx=S_t p_t-S_c p_c}$$

### Q21

#### Solution

La vitesse normale du piston de sortie est $\dot x$ dans le sens d’émission dans le liquide. L’impédance acoustique spécifique réelle $Z_0$ est le rapport entre pression et vitesse à cette interface. La relation, valable aussi aux zéros de la vitesse, est

$$\boxed{p_c(t)=Z_0\dot x(t)}$$

Dans le modèle, $Z_0=\rho_{\mathrm{eau}}c_{\mathrm{eau}}$.

### Q22

#### Solution

Dans cette question, les pressions sans argument temporel désignent leurs amplitudes complexes. On a $p_c=-i\omega Z_0 x_0$ et, par Q20,

$$(K-m\omega^2-i\omega Z_0 S_c)x_0=S_t p_t$$

Le rapport des pressions est donc

$$\boxed{G(\omega)=\frac{-i\omega Z_0 S_t}{K-m\omega^2-i\omega Z_0 S_c}}$$

### Q23

#### Solution

Pour $\omega>0$, la courbe demandée est celle de

$$G_{\mathrm{dB}}(\omega)=20\log_{10}\!\left(\frac{Z_0 S_t\omega}{\sqrt{(K-m\omega^2)^2+(\omega Z_0 S_c)^2}}\right)$$

En divisant le dénominateur du module par $\omega Z_0 S_c$, on voit que le maximum est atteint lorsque $K-m\omega^2=0$. En abscisse logarithmique, le tracé monte avec une asymptote de pente $+20\,\mathrm{dB}$ par décade, atteint le sommet à $\sqrt{K/m}$, puis descend avec une asymptote de pente $-20\,\mathrm{dB}$ par décade.

```text
Gain (dB)
  ^                  maximum
  |                     *
  |                  .´   `.
  |               .´         `.
  |            .´               `.
  +---------------------|----------------> log de la pulsation
                        ω₀
```

### Q24

#### Solution

Le gain est celui d’un **filtre passe-bande du deuxième ordre**. En divisant numérateur et dénominateur de Q22 par $-i\omega Z_0 S_c$, on trouve la forme canonique

$$G(\omega)=\frac{S_t/S_c}{1+iQ(\omega_0/\omega-\omega/\omega_0)}$$

$$\boxed{\omega_0=\sqrt{\frac{K}{m}}}$$

$$\boxed{Q=\frac{m\omega_0}{Z_0 S_c}}$$

Les limites d’équivalence sont

$$|G(\omega)|\underset{\omega\to0^+}{\sim}\frac{Z_0S_t}{K}\omega$$

$$|G(\omega)|\underset{\omega\to+\infty}{\sim}\frac{Z_0S_t}{m\omega}$$

### Q25

#### Solution

À $\omega_0$, les contributions de l’inertie et du ressort s’annulent dans l’équation harmonique. Les forces de pression se compensent alors. Le gain maximal est

$$\boxed{|G|_{\max}=\frac{S_t}{S_c}}$$

Le quotient $70/3{,}3$ donne **environ $21$ en pression**, soit $20\log_{10}(70/3{,}3)\simeq 26{,}5\,\mathrm{dB}$.

### Q26

#### Solution

Notons $T_{12}$ le facteur de Q19 pour l’interface nue. Pour une même amplitude incidente et à la résonance, on assimile en première approximation la pression totale $p_t$ sur le tympan à la pression transmise à l’interface nue. Elles valent toutes deux environ $2p_i$ du fait de la forte désadaptation avec l’air. L’intensité rayonnée côté eau est alors multipliée par $|G|_{\max}^2$ par rapport à celle de l’interface nue.

$$\frac{I_c}{I_i}\simeq |G|_{\max}^2T_{12}$$

Ce rapport d’intensités vaut environ $0{,}51$. En rapportant la puissance de sortie sur $S_c$ à la puissance de l’onde plane incidente sur $S_t$, on obtient

$$\mathcal T_{\mathrm{oreille}}=\frac{S_c I_c}{S_t I_i}$$

$$\boxed{\mathcal T_{\mathrm{oreille}}\simeq\frac{S_t}{S_c}T_{12}}$$

La transmission de puissance entre ces deux surfaces vaut **environ $2{,}4\,\%$**. Pour vérifier l’approximation, on raccorde au tympan l’onde incidente et l’onde réfléchie de Q17. À la résonance, le tympan présente l’impédance effective $Z_{\mathrm{eff}}=Z_0S_c/S_t$, encore très supérieure à $Z_{\mathrm{air}}$. Le résultat exact de ce raccordement plan est

$$\mathcal T_{\mathrm{oreille}}=\frac{4Z_{\mathrm{air}}Z_{\mathrm{eff}}}{(Z_{\mathrm{air}}+Z_{\mathrm{eff}})^2}$$

### Q27

#### Solution

Chez l’humain, l’onde arrive par l’air et doit mettre en mouvement le liquide de l’oreille interne. La forte différence d’impédance entre ces milieux entraîne une réflexion presque totale à une interface nue. L’oreille moyenne améliore le couplage. Pour de nombreux poissons, le milieu extérieur et les tissus ou liquides qui véhiculent la vibration jusqu’aux récepteurs ont des impédances du même ordre. Le problème de transmission à une interface air-eau se pose donc principalement dans le cas de l’audition aérienne.

## Partie III — La cochlée : un spectromètre acoustique

### Q28

#### Solution

Pour une corde de tension $\mathcal F$ et de masse linéique $\mu$, la célérité des ondes transversales est $u=\sqrt{\mathcal F/\mu}$. À la pulsation $\omega$, le déplacement harmonique le long de l’abscisse $s$ est une combinaison d’un sinus et d’un cosinus de nombre d’onde $k=\omega/u$. La condition en $s=0$ élimine le cosinus. Celle en $s=L$ impose $kL=n\pi$ pour un mode non nul, avec $n\ge1$. Les fréquences propres et les profils modaux sont donc

$$\boxed{\nu_n=\frac{nu}{2L}}$$

$$\boxed{U_n(s)\propto\sin\!\left(\frac{n\pi s}{L}\right)}$$

### Q29

#### Solution

En régime forcé, les cordes qui répondent fortement sont celles qui ont un mode propre de pulsation proche de $\omega$ et auquel l’excitation se couple. Pour une corde de longueur $L_n$ et de célérité $u_n$, la condition de résonance idéale est

$$\boxed{\omega=\frac{j\pi u_n}{L_n}}$$

Ici $j$ est le rang du mode. Hors résonance, un déplacement forcé plus faible reste possible.

### Q30

#### Solution

Les cordes qui dépassent le seuil déclenchent un signal à leurs emplacements dans la cochlée. Ces emplacements renseignent sur les fréquences présentes dans l’excitation car les longueurs des cordes déterminent leurs résonances. Pour des célérités identiques et un même rang de mode, les fréquences élevées excitent préférentiellement les cordes courtes et les fréquences basses les cordes longues. C’est en ce sens que **la cochlée sépare spatialement les composantes fréquentielles** dans ce modèle.

### Q31

#### Solution

Pour chaque fréquence, on relève l’abscisse du maximum de l’enveloppe $|h(x)|$ et l’étendue de la zone où la membrane vibre sensiblement. Un déplacement du maximum lorsque la fréquence change constitue la signature commune au modèle de Helmholtz et à une membrane à réponse localisée. Le modèle des cordes décrit cette sélection par des résonances locales, tandis que la mesure suit la vibration d’une membrane continue excitée en $x=0$. Les tracés de la figure 5 sont nécessaires pour préciser la position et la largeur des zones observées.

### Q32

#### Solution

À excitation de fréquence fixée, on compare le retard de phase de chaque point à celui de l’entrée, en déroulant la phase si nécessaire. Un retard qui s’accumule à mesure que l’on s’éloigne de $x=0$ montre que les points éloignés sont atteints après les points proches. **Cette progression de la phase indique une propagation le long de la membrane.** Une localisation d’amplitude, à elle seule, caractériserait surtout la sélection fréquentielle.

### Q33

#### Solution

Dans l’air homogène, l’onde plane progressive vers les $x$ croissants porte le facteur $e^{i(\omega x/c_{\mathrm{air}}-\omega t)}$. Le retard de phase déroulé par rapport à $x=0$ serait donc

$$\boxed{\Phi_{\mathrm{air}}(x)=\frac{\omega}{c_{\mathrm{air}}}x}$$

C’est une **droite passant par l’origine**, de pente constante. Le retard temporel associé vaut $x/c_{\mathrm{air}}$. Une pente qui varie avec $x$ révèle une vitesse de phase locale variable.

### Q34

#### Solution

Les termes $\partial_x^2(c^2h)$ et $\partial_t^2h$ ont la même dimension. En simplifiant la dimension de $h$, on obtient $[c]^2=\mathsf L^2\mathsf T^{-2}$. **$c$ a la dimension d’une vitesse.**

### Q35

#### Solution

À pulsation fixée, posons $D(x)=c^2(x)$ et notons $H_m(x)$ l’amplitude complexe de $h$. On a $A_m=D H_m$. L’équation (1) devient

$$A_m''+\omega^2 H_m=0$$

Après multiplication par $D$, on trouve

$$D A_m''+\omega^2 A_m=0$$

Partout où $D\ne0$, l’équation demandée s’écrit

$$\boxed{A_m''+\frac{\omega^2}{D}A_m=0}$$

### Q36

#### Solution

Pour $c$ réel positif constant, l’équation de Q35 a pour solutions

$$\boxed{A_m(x)=A_+e^{i\omega x/c}+A_-e^{-i\omega x/c}}$$

Les deux termes correspondent à des ondes progressives en sens opposés. Si l’on prend une valeur constante $D<0$ dans l’équation de Q35, les solutions sont des exponentielles spatiales réelle croissante et décroissante, de taux $\omega/\sqrt{-D}$.

### Q37

#### Solution

La dérivée de $e^{i\omega g}$ vaut $i\omega g'e^{i\omega g}$. La règle du produit donne

$$\boxed{A_m'=(f'+i\omega g'f)e^{i\omega g}}$$

$$\boxed{A_m''=\big[f''-\omega^2(g')^2 f+i\omega(2f'g'+fg'')\big]e^{i\omega g}}$$

### Q38

#### Solution

On substitue Q37 dans Q35, on divise par l’exponentielle puis on sépare les parties réelle et imaginaire ($\omega>0$).

$$\boxed{f''+\omega^2\left(\frac{1}{D}-(g')^2\right)f=0}$$

$$\boxed{2f'g'+fg''=0}$$

### Q39

#### Solution

L’approximation permet de négliger $f''$ devant $\omega^2(g')^2f$. Pour une amplitude non nulle, on a $(g')^2=1/D$ et la croissance de $g$ sélectionne le signe positif.

$$\boxed{g'(x)=\frac{1}{d\sqrt{\omega_b^2e^{-x/L}-\omega^2}}}$$

On prend $d>0$ comme longueur caractéristique. La formule vaut dans le domaine propagatif, pour $D>0$ et loin du point où l’approximation cesse d’être valide. Le zéro de $D$ est à l’abscisse

$$\boxed{x_*=2L\ln\!\left(\frac{\omega_b}{\omega}\right)}$$

### Q40

#### Solution

À une phase constante près, le déplacement dépend du temps par la phase $\omega(g(x)-t)$. Le retard de phase relatif à l’entrée est donc

$$\Phi(x)=\omega\big[g(x)-g(0)\big]$$

Pour $0\le x<x_*$, $D$ diminue avec $x$. Ainsi $\Phi'=\omega/\sqrt D$ est positive et croissante. Comme $D\sim d^2\omega^2(x_*-x)/L$, le retard formel tend vers une limite finie avec une tangente verticale dans le modèle approché.

```text
Retard Φ
  ^                         ●
  |                        .│
  |                     .´  │
  |                 .´      │
  |           __..´         │
  |    __..´                │
  +---●---------------------|------> x
      0                     x*
```

La prédiction à vérifier sur la figure 5 est **un retard cumulatif dont la pente augmente** à l’approche de la zone caractéristique de la fréquence. Le caractère cumulatif rend compte de la propagation de Q32. La comparaison de courbure et de pente demande les tracés de la figure.

### Q41

#### Solution

En multipliant la partie imaginaire de Q38 par $f$, on reconnaît une dérivée de produit.

$$\frac{\mathrm d}{\mathrm dx}(f^2g')=0$$

Ainsi $f$ est proportionnelle à $(g')^{-1/2}$. Avec Q39, dans la région où $D>0$, on trouve

$$\boxed{f(x)=C D(x)^{1/4}}$$

### Q42

#### Solution

Puisque $H_m=A_m/D$ et que $|e^{i\omega g}|=1$, l’amplitude du déplacement dans la région propagative est

$$\boxed{|H_m(x)|=|C|c(x)^{-3/2}}$$

Ici $c(x)=\sqrt{D(x)}>0$ et $|H_m|$ est l’amplitude notée $|h|$ dans cette question.

### Q43

#### Solution

La courbe de l’amplitude approchée est donnée par

$$|H_m(x)|=\frac{|C|}{d^{3/2}\big(\omega_b^2e^{-x/L}-\omega^2\big)^{3/4}}$$

Pour une excitation non nulle, elle part d’une valeur finie en $x=0$ et croît avec $x$. Le prolongement formel de cette loi diverge à gauche de $x_*$ comme $(x_*-x)^{-3/4}$. Sur le tracé, on représente donc une **branche croissante qui se redresse, avec asymptote verticale formelle en $x_*$**. Au-delà de $x_*$, $D<0$ et l’équation est de type évanescent. La branche propagative approchée ne fournit pas le tracé dans cette région.

```text
Amplitude
  ^                       . ┆
  |                      .  ┆
  |                    .´   ┆ asymptote formelle
  |                 .´      ┆
  |  ●__________..´         ┆
  +--|----------------------|------> x
     0                      x*
```

### Q44

#### Solution

Le modèle donne une zone de forte réponse vers $x_*(\omega)$. Comme $x_*$ décroît avec $\omega$, les fréquences élevées sont localisées plus près de l’entrée et les fréquences basses plus loin. C’est la tendance spatiale à confronter aux maxima des courbes expérimentales. Les hauteurs et les formes de ces maxima exigent la figure 5.

La divergence de Q43 est un artefact de l’approximation. Près de $x_*$, en notant $y=x_*-x$, on a $f\propto y^{1/4}$ et $\omega^2(g')^2\sim L/(d^2y)$. On en déduit

$$\frac{|f''|}{\omega^2(g')^2|f|}\underset{y\to0^+}{\sim}\frac{3d^2}{16Ly}$$

Ce rapport diverge, alors que l’hypothèse de Q39 l’exige petit. Le modèle approché rend compte de **la localisation et de la croissance en amont**. Décrire un pic fini et la décroissance en aval demande un traitement de la zone de transition, avec une modélisation des pertes pour une réponse physique régulière.

## Bilan

Les bilans sur une tranche de conduit relient la géométrie à l’amplitude de vibration. Le calcul à l’interface air-eau met en évidence une forte réflexion, et le modèle à deux pistons montre comment la différence de surfaces améliore le transfert à la résonance. Dans la cochlée, la variation spatiale du coefficient de l’équation d’onde explique la sélection de position en fonction de la fréquence. Le voisinage du point où ce coefficient s’annule fixe la limite de l’approximation utilisée.
