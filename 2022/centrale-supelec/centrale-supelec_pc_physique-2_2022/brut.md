# Centrale-Supélec PC — Physique 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c11f079218117a9998d6b60e93cb73829fafd5a#diff-ef6c3157fe5ba3b4ac33ed567d9bddff5cff699a1d28967c15f68ebc32178aaf) |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Les Q1 à Q21 déterminent la trajectoire, le calendrier et le coût en vitesse d'un transfert Terre–Mars. Les Q22 à Q46 confrontent les performances annoncées du moteur NERVA aux bilans de quantité de mouvement, de masse et d'énergie. On note $\mu_S=GM_S$ le paramètre gravitationnel solaire et $\omega_i=2\pi/T_i$ la vitesse angulaire de la planète $i$. Les angles sont orientés dans le sens du mouvement orbital.

## Partie I — Le voyage entre la Terre et Mars

### I.A — Vitesse de la Terre et de Mars dans le référentiel héliocentrique

### Q1
#### Solution

La loi $F=GM_Sm/r^2$ donne $[G]=L^3M^{-1}T^{-2}$. L'unité SI est le **mètre cube par kilogramme et par seconde carrée**, $\mathrm{m^3\,kg^{-1}\,s^{-2}}$.

### Q2
#### Solution

Dans le référentiel héliocentrique galiléen, la force solaire est colinéaire au rayon vecteur $\vec r$. Le théorème du moment cinétique au point fixe $O$ donne

$$\frac{\mathrm d\vec L_O}{\mathrm dt}=\vec r\times\vec F=\vec 0.$$

**Le vecteur $\vec L_O$ est constant.**

### Q3
#### Solution

Le vecteur $\vec r$ est perpendiculaire à $\vec L_O=\vec r\times m\vec v$. Pour $\vec L_O\ne\vec 0$, le mouvement appartient donc au plan fixe passant par $O$ et normal à $\vec e_z$. Dans ce plan, $L_O=mr^2\dot\theta$, d'où

$$\boxed{C=\frac{L_O}{m}}$$

C'est la **constante des aires** : l'aire balayée par unité de temps vaut $C/2$.

### Q4
#### Solution

La projection radiale du principe fondamental de la dynamique donne $mV^2/R=GM_Sm/R^2$. La vitesse est indépendante de $m$ :

$$\boxed{V=\sqrt{\frac{GM_S}{R}}}$$

Avec $\mu_S=1{,}334\times10^{20}\ \mathrm{m^3\,s^{-2}}$, on trouve **$V_T=29{,}8\ \mathrm{km\,s^{-1}}$** et **$V_M=24{,}2\ \mathrm{km\,s^{-1}}$**.

### I.B — Aspect énergétique et troisième loi de Kepler

### Q5
#### Solution

En substituant $V^2=GM_S/R$ (Q4) dans $E_c=mV^2/2$, il vient

$$\boxed{E_c=\frac{GM_Sm}{2R}}$$

En prenant l'énergie potentielle nulle à l'infini, $E_p=-GM_Sm/R$. Ainsi,

$$\boxed{E_{\text{méc}}=-\frac{GM_Sm}{2R}}$$

### Q6
#### Solution

La vitesse est constante et la distance parcourue en une révolution vaut $2\pi R$. La période $T=2\pi R/V$ vérifie donc

$$\boxed{T=2\pi\sqrt{\frac{R^3}{GM_S}}}$$

Le rapport $T^2/R^3$ est le même pour tous les objets en orbite circulaire autour du Soleil.

### I.C — Voyage aller Terre–Mars, orbite de transfert

### Q7
#### Solution

Sur la figure A, prendre l'axe $Ox$ du Soleil vers la Terre au départ et le demi-axe $Oy$ dans le sens de $\vec V_T$. Tracer une **ellipse de foyer $O$**, de périhélie $(a_T,0)$ et d'aphélie $(-a_M,0)$. Elle est tangente aux deux cercles en ces points.

Flécher la demi-ellipse aller du côté $y>0$. Son demi-grand axe vaut $a_H=(a_T+a_M)/2$. Voir la figure A complétée en Q10.

### Q8
#### Solution

Au périhélie, l'énergie de l'ellipse donne

$$\frac{m{V_T'}^2}{2}-\frac{\mu_Sm}{a_T}=-\frac{\mu_Sm}{2a_H}.$$

En utilisant $V_T^2=\mu_S/a_T$, il vient

$$\boxed{V_T'=V_T\sqrt{\frac{2a_M}{a_T+a_M}}}$$

Les vitesses étant tangentes et de même sens, l'incrément est

$$\boxed{\Delta V_T=V_T\left(\sqrt{\frac{2a_M}{a_T+a_M}}-1\right)\simeq2{,}93\ \mathrm{km\,s^{-1}}}$$

### Q9
#### Solution

Le grand axe partage l'ellipse en deux aires égales. Par la loi des aires, le trajet entre les deux extrémités du grand axe dure donc une demi-période. La troisième loi de Kepler donne

$$\boxed{\Delta t=\pi\sqrt{\frac{a_H^3}{\mu_S}}\simeq2{,}23\times10^7\ \mathrm{s}\simeq259\ \mathrm{jours}}$$

On conserve $\Delta t\simeq258{,}7$ jours dans les calculs de phase.

### Q10
#### Solution

Mars doit avoir pour longitude $\pi$ à l'arrivée, donc $\alpha_0+\omega_M\Delta t=\pi$ modulo $2\pi$. Ainsi,

$$\boxed{\alpha_0=\pi-\omega_M\Delta t\simeq44{,}5^\circ}$$

Sur la figure A, placer **Mars sur le cercle extérieur, en avance de $44{,}5^\circ$ sur la Terre** au lancement.

**Figure A complétée.**

```text
                           ↑ y
                           │
                  ...................
              .....        │        .....
            ... *******←********        ...
          ..*****          :   ****       .M.
        ..***       ::::::::::::::****      ...
       .***      :::       │       ::**       ..
      .**      :::         │         :***      ..
     .**      ::           │           :**      ..
     **      ::            │            :*       .
    **      ::             │             **      ..
    *       :              │              *       .
 ───B───────:──────────────S──────────────T───────.───→ x
    ·       :              │              ·       .
    ··      ::             │             ··      ..
     ··      ::            │            :·       .
     .··      ::           │           :··      ..
      .··      :::         │         :···      ..
       .···      :::       │       ::··       ..
        ..···       ::::::::::::::····      ...
          ..·····          :   ····       ...
            ... ················        ...
              .....        │        .....
                  ...................
                           │

S Soleil · T Terre au départ · M Mars au départ
B arrivée sur l’orbite de Mars
: orbite terrestre    . orbite martienne
* trajet aller        · prolongement de l’ellipse
```

### Q11
#### Solution

Au bout de $2\Delta t$, le vaisseau revient au périhélie, de longitude nulle. La Terre, elle, a tourné de $2\omega_T\Delta t\simeq510^\circ$. Sa longitude est donc **environ $150^\circ$ modulo $360^\circ$**. Le vaisseau recoupe l'orbite terrestre, mais **ne retrouve pas la Terre** à l'issue de cette révolution.

### I.D — Durée de la mission

### Q12
#### Solution

Au départ du retour, on conserve la convention $\alpha_1=\theta_M-\theta_T$. L'arrivée du vaisseau a lieu à la longitude $\theta_M+\pi$, et celle de la Terre à $\theta_T+\omega_T\Delta t$. Le rendez-vous impose

$$\boxed{\alpha_1=\omega_T\Delta t-\pi\simeq75{,}1^\circ\pmod{360^\circ}}$$

Au départ de Mars, **la Terre doit être en retard de $75{,}1^\circ$ sur Mars**.

### Q13
#### Solution

À l'arrivée de l'aller, la phase Mars moins Terre vaut $\pi-\omega_T\Delta t=-\alpha_1$. Pendant le séjour de durée $\tau$, elle décroît à la vitesse $\omega_M-\omega_T$. La première phase de retour accessible est $\alpha_1-2\pi$, d'où

$$-\alpha_1-(\omega_T-\omega_M)\tau=\alpha_1-2\pi.$$

On obtient les durées suivantes :

- **Séjour minimal sur Mars :** $\tau=(2\pi-2\alpha_1)/(\omega_T-\omega_M)\simeq454$ jours.
- **Mission complète :** $2\Delta t+\tau\simeq971$ jours.
- **Entre deux fenêtres de lancement :** la Terre doit gagner un tour sur Mars, soit $T_{\rm syn}=2\pi/(\omega_T-\omega_M)\simeq779$ jours.

### Q14
#### Solution

Dans le repère de Q7, placer sur la figure B le point du cercle martien à **$135^\circ$** de la direction de départ, dans le sens de $\vec V_T$. Ses coordonnées sont $(-a_M/\sqrt{2},a_M/\sqrt{2})$. Voir la figure B complétée en Q16.

### Q15
#### Solution

La conique donnée a son rayon minimal à $\theta=0$, où $1+e\cos\theta$ est maximal. Or le vaisseau se trouve à cette longitude au départ, sur le cercle terrestre. Ainsi,

$$\boxed{r_P=r(0)=a_T}$$

La tangente en ce point est bien la direction de la vitesse après l'impulsion.

### Q16
#### Solution

Au départ, $p=a_T(1+e)$. Au point d'arrivée, $\cos(3\pi/4)=-1/\sqrt 2$, donc $p=a_M(1-e/\sqrt 2)$. En égalant les deux expressions,

$$\boxed{e=\frac{a_M-a_T}{a_T+a_M/\sqrt 2}\simeq0{,}251}$$

Sur la figure B, tracer **une ellipse** de foyer solaire, tangente au cercle terrestre au départ, puis coupant le cercle martien au point de Q14. Prolongée au-delà, elle atteint son aphélie sur le demi-axe $x<0$, **à l'extérieur de l'orbite martienne**.

**Figure B complétée.**

```text
                           ↑ y
                           │
                  ...................
              ....****←****│        .....
            *******       *******       ...
         ··M*              :    ****      ...
       ···.         :::::::::::::::***      ...
      ··.        :::       │       ::**       ..
    ··..       :::         │         :***      ..
   ··..       ::           │           :**      ..
   · .       ::            │            :*       .
  ··..      ::             │             **      ..
  · .       :              │              *       .
 ─H─.───────:──────────────S──────────────T───────.───→ x
  · .       :              │              ·       .
  ··..      ::             │             ··      ..
   · .       ::            │            :·       .
   ··..       ::           │           :··      ..
    ··..       :::         │         :···      ..
      ··.        :::       │       ::··       ..
       ···.         :::::::::::::::···      ...
         ····              :    ····      ...
            ·······       ·······       ...
              ....·········│        .....
                  ...................
                           │

S Soleil · T Terre au départ · M Mars à l’arrivée
H aphélie du prolongement de l’ellipse
: orbite terrestre    . orbite martienne
* trajet aller        · prolongement de l’ellipse
```

### Q17
#### Solution

Les deux rayons extrêmes sont $p/(1+e)$ et $p/(1-e)$. Leur demi-somme, le demi-grand axe, vaut $a'=a_T/(1-e)$. Par la formule de l'énergie d'une ellipse,

$$\boxed{E_M=-\frac{\mu_Sm}{2a'}=-\frac12 mV_T^2(1-e)}$$

### Q18
#### Solution

Au départ, $E_M=m{V_T''}^2/2-mV_T^2$. L'identification avec Q17 donne

$$\boxed{V_T''=V_T\sqrt{1+e}}$$

### Q19
#### Solution

L'impulsion est dans le sens de la vitesse terrestre :

$$\boxed{\Delta V_T'=V_T\bigl(\sqrt{1+e}-1\bigr)\simeq3{,}53\ \mathrm{km\,s^{-1}}}$$

Elle excède celle du transfert de Hohmann d'environ $0{,}60\ \mathrm{km\,s^{-1}}$.

### Q20
#### Solution

Au périhélie, la vitesse est orthoradiale, donc $a_T\dot\theta(0)=V_T''$. Par conservation du moment cinétique,

$$\boxed{C=a_TV_T''}$$

### Q21
#### Solution

La loi des aires donne $\mathrm dt=r^2\,\mathrm d\theta/C$. Il faut intégrer jusqu'à l'intersection avec le cercle martien :

$$\Delta t'=\frac{p^2}{a_TV_T''}\int_0^{3\pi/4}\frac{\mathrm d\theta}{(1+e\cos\theta)^2}.$$

Avec l'intégrale fournie et $p=a_T(1+e)$, il vient

$$\boxed{\Delta t'=2{,}15\,\frac{a_T}{V_T}(1+e)^{3/2}\simeq1{,}51\times10^7\ \mathrm{s}\simeq175\ \mathrm{jours}}$$

## Partie II — Le projet NERVA (Nuclear Engine for Rocket Vehicle Application)

### II.A — Étude dynamique

### Q22
#### Solution

À $t$, la quantité de mouvement du système fermé est $m\vec v$. À $t+\mathrm dt$, le vaisseau a la masse $m-D\,\mathrm dt$ et la vitesse $\vec v+\mathrm d\vec v$.

La masse éjectée $D\,\mathrm dt$ a pour vitesse héliocentrique $\vec v+\vec v_1$ à l'ordre utile. Les forces extérieures étant négligées, le bilan de quantité de mouvement s'écrit, au premier ordre,

$$(m-D\,\mathrm dt)(\vec v+\mathrm d\vec v)+D\,\mathrm dt(\vec v+\vec v_1)=m\vec v.$$

En développant et en négligeant le produit $\mathrm dt\,\mathrm d\vec v$, il reste

$$m\,\mathrm d\vec v+D\vec v_1\,\mathrm dt=\vec 0.$$

L'équation du vaisseau s'écrit donc, avec la poussée $\vec F=-D\vec v_1$,

$$\boxed{m(t)\frac{\mathrm d\vec v}{\mathrm dt}=\vec F}$$

### Q23
#### Solution

Une masse d'ergol $m_i$ épuisée à débit constant fournit une impulsion $m_i v_1$. Selon la définition de l'impulsion spécifique, cette impulsion vaut aussi $m_i g I_{\rm sp}$. Ainsi,

$$\boxed{I_{\rm sp}=\frac{v_1}{g}}$$

**Vitesse d'éjection :** $v_1=gI_{\rm sp}=8{,}09\ \mathrm{km\,s^{-1}}$.

### Q24
#### Solution

La projection de Q22 donne $\mathrm dv=-v_1\,\mathrm dm/m$. Pour une masse finale $m_f=m_0-m_c$, on obtient $\Delta V=v_1\ln(m_0/m_f)$. Avec l'incrément **depuis l'orbite basse**, $3{,}70\ \mathrm{km\,s^{-1}}$,

$$\boxed{m_c=m_0\bigl(1-\exp(-\Delta V/v_1)\bigr)\simeq1{,}32\times10^5\ \mathrm{kg}}$$

Ces **132 t** représentent environ 37 % de la masse initiale. Le liquide occupe $m_c/\mu_{\rm LH2}\simeq1{,}86\times10^3\ \mathrm{m^3}$, soit une longueur de **24 m** à pleine section cylindrique de diamètre 10 m. Sur la figure 1, l'échelle de 96,7 m donne un ordre de grandeur de 45 m pour la longueur cumulée des réservoirs (2) et (3). Le volume requis est plausible à cette échelle. La capacité utile dépend de leurs dimensions intérieures.

### Q25
#### Solution

Modélisons les deux injections par une impulsion tangentielle depuis la même orbite terrestre circulaire, où la vitesse est $w$. On assimile les gains héliocentriques $u$ de Q8 et $u'$ de Q19 aux vitesses relatives à la Terre en fin d'échappement, orientées dans le sens du mouvement terrestre. Près de la Terre, on ne retient que son attraction. Le potentiel gravitationnel massique au départ vaut $-w^2$, d'après la condition d'orbite circulaire. Pour l'incrément $b$ de Q24, la conservation de l'énergie après l'impulsion donne

$$\frac{(w+b)^2}{2}-w^2=\frac{u^2}{2}.$$

Avec $b=3{,}70\ \mathrm{km\,s^{-1}}$ et $u\simeq2{,}93\ \mathrm{km\,s^{-1}}$, la racine positive donne $w\simeq8{,}03\ \mathrm{km\,s^{-1}}$ dans ce modèle. L'injection rapide demande alors $b'=\sqrt{2w^2+{u'}^2}-w\simeq3{,}86\ \mathrm{km\,s^{-1}}$. La différence des consommations de Q24 vaut

$$\boxed{\delta m=m_0e^{-b/v_1}\bigl(1-e^{-(b'-b)/v_1}\bigr)\simeq4{,}5\ \mathrm{t}}$$

La consommation totale pour l'injection rapide est d'environ **137 t** sous ces hypothèses.

### II.B — Approche thermodynamique

### Q26
#### Solution

Pour un cœur en régime permanent, sans travail utile ni variation appréciable d'énergie cinétique ou potentielle, $P_{\rm th}=D_m(h_0-h_{\text{entrée}})$. Le saut d'enthalpie massique comprend la vaporisation, puis le réchauffement du gaz parfait :

$$h_0-h_{\text{entrée}}=\frac{\Delta H_{\rm vap}}{M_{\rm H_2}}+c_p(T_0-T_{\rm vap}).$$

Avec $c_p=\gamma R/[(\gamma-1)M_{\rm H_2}]$, il vient, **par moteur**,

$$\boxed{D_m=\frac{P_{\rm th}M_{\rm H_2}}{\Delta H_{\rm vap}+\dfrac{\gamma R}{\gamma-1}(T_0-T_{\rm vap})}}$$

### Q27
#### Solution

À partir de la poussée unitaire annoncée, le débit nécessaire vaut $F/v_1\simeq27{,}2\ \mathrm{kg\,s^{-1}}$. Le débit thermique donné, $27{,}4\ \mathrm{kg\,s^{-1}}$, correspond à **222 kN par moteur**, contre 220 kN annoncés. **L'accord est de l'ordre de 1 %.**

### Q28
#### Solution

Le gaz parfait sort du cœur avec la masse volumique $\mu_0=P_0/(rT_0)$. La conservation du débit $D_m=\mu_0 S_0v_0$ donne

$$\boxed{v_0=\frac{D_mrT_0}{P_0S_0}\simeq1{,}45\times10^2\ \mathrm{m\,s^{-1}}}$$

La vitesse d'éjection requise de $8{,}09\ \mathrm{km\,s^{-1}}$ est environ 56 fois plus grande. **La tuyère est indispensable à la performance annoncée** : elle convertit l'enthalpie du gaz chaud en énergie cinétique dirigée.

### II.C — La tuyère

**II.C.1 — La forme de la tuyère**

### Q29
#### Solution

Pour la détente accélératrice recherchée, alimentée par le gaz presque au repos dans le cœur, **la pression amont doit être supérieure à la pression aval : $P_0>P_1$**.

### Q30
#### Solution

En régime stationnaire, $\partial_t\vec v=\vec 0$. Comme $\vec v=v(x)\vec e_x$, l'opérateur $\vec v\cdot\vec\nabla$ se réduit à $v\,\mathrm d/\mathrm dx$. Le gradient de pression a pour seule composante $\mathrm dP/\mathrm dx$ selon $x$. La projection de l'équation d'Euler donne

$$\boxed{\mu v\frac{\mathrm dv}{\mathrm dx}=-\frac{\mathrm dP}{\mathrm dx}}$$

La constante demandée est **$K=-1$**.

### Q31
#### Solution

Pour une évolution isentropique du gaz parfait à $\gamma$ constant, $P/\mu^\gamma$ est constant. Ainsi,

$$\boxed{\mu(x)=\mu_0\left(\frac{P(x)}{P_0}\right)^{1/\gamma}}$$

### Q32
#### Solution

Avec $\alpha=P/P_0$, l'intégration de $v\,\mathrm dv=-\mathrm dP/\mu$ donne

$$\frac{v^2-v_0^2}{2}=-\frac{P_0}{\mu_0}\int_1^\alpha u^{-1/\gamma}\,\mathrm du.$$

Il en résulte

$$\boxed{v^2-v_0^2=C_1\bigl(1-\alpha^{(\gamma-1)/\gamma}\bigr)}$$

avec $C_1=2\gamma P_0/[(\gamma-1)\mu_0]$.

### Q33
#### Solution

On utilise $D_m=S\mu v$, la masse volumique de Q31 et la racine positive de la vitesse au carré de Q32, en négligeant $v_0^2$. On obtient $D_m=C_2S(x)f(\alpha)$, avec

$$\boxed{C_2=\sqrt{\frac{2\gamma}{\gamma-1}P_0\mu_0}}$$

$$\boxed{f(\alpha)=\alpha^{1/\gamma}\sqrt{1-\alpha^{(\gamma-1)/\gamma}}}$$

### Q34
#### Solution

La pression est positive ou nulle et la racine de Q33 doit être réelle : $0\leqslant\alpha\leqslant1$. La fonction $f$ est positive à l'intérieur de cet intervalle et tend vers zéro aux deux extrémités. Or

$$\frac{\mathrm d f^2}{\mathrm d\alpha}=\frac{\alpha^{2/\gamma-1}}{\gamma}\left[2-(\gamma+1)\alpha^{(\gamma-1)/\gamma}\right].$$

Donc **$f$ croît jusqu'à $\alpha_M$ puis décroît**, avec un maximum unique en

$$\boxed{\alpha_M=\left(\frac{2}{\gamma+1}\right)^{\gamma/(\gamma-1)}\simeq0{,}528}$$

À débit fixé, ce maximum correspond à la **section minimale**.

### Q35
#### Solution

Pendant la détente, $\alpha$ décroît depuis une valeur proche de 1. À débit fixé, $S$ varie comme $1/f$.

- Si $\alpha_M<P_1/P_0<1$, $f$ augmente tout au long du trajet : la tuyère est **convergente (3)**. Pour $P_1/P_0=\alpha_M$, la section critique est atteinte juste à la sortie.
- Si $0<P_1/P_0<\alpha_M$, $f$ augmente puis diminue : il faut une **convergente-divergente (2)**.

La divergente seule (1) et la divergente-convergente (4) ne conviennent pas au départ considéré.

### Q36
#### Solution

Dans l'espace, une pression de sortie proche de la pression extérieure exige un rapport $P_1/P_0$ très inférieur à $0{,}528$. **La tuyère de Laval est le bon choix.** Une sortie exactement à pression nulle exigerait toutefois une section infinie, puisque $f(\alpha)$ tend vers zéro avec $\alpha$ à débit non nul.

**II.C.2 — La vitesse des gaz dans la tuyère**

### Q37
#### Solution

L'approximation acoustique est la **linéarisation autour d'un état d'équilibre** : $|p|\ll P_0$, $|\tilde\mu|\ll\mu_0$ et la vitesse particulaire est petite devant la célérité du son. Dans l'air, une conversation donne typiquement une pression acoustique efficace de l'ordre de **$10^{-2}\ \mathrm{Pa}$**. Selon le niveau sonore, elle va d'environ $2\times10^{-5}\ \mathrm{Pa}$ au seuil d'audition à quelques dizaines de pascals pour un son très intense.

### Q38
#### Solution

Pour une vitesse particulaire $u$, les équations locales sont la continuité $\partial_t\mu+\partial_x(\mu u)=0$ et l'équation d'Euler $\mu(\partial_tu+u\partial_xu)=-\partial_xP$. Au premier ordre autour du repos, elles deviennent

$$\partial_t\tilde\mu+\mu_0\partial_xu=0,$$

$$\mu_0\partial_tu=-\partial_xp.$$

La définition $\chi_s=\mu_0^{-1}(\partial\mu/\partial P)_{s,0}$ donne $\tilde\mu=\mu_0\chi_s p$. En dérivant la continuité par rapport au temps et en éliminant $u$ avec Euler, on trouve

$$\boxed{\partial_x^2p-\mu_0\chi_s\,\partial_t^2p=0}$$

La célérité est **$c=1/\sqrt{\mu_0\chi_s}$**.

### Q39
#### Solution

Sur une isentrope du gaz parfait, $\mathrm dP/P=\gamma\,\mathrm d\mu/\mu$, donc $\chi_s=1/(\gamma P)$. L'équation d'état donne alors

$$\boxed{c(T)=\sqrt{\gamma rT}}$$

À $T_0=2500\ \mathrm K$, **$c_0\simeq3{,}82\ \mathrm{km\,s^{-1}}$**.

### Q40
#### Solution

En sortie de cœur, $M_0=v_0/c_0\simeq0{,}038$. **L'écoulement est subsonique.**

### Q41
#### Solution

La loi isentropique donne $T/T_0=(P/P_0)^{(\gamma-1)/\gamma}$. En remplaçant ce rapport dans Q32 et en utilisant $P_0/\mu_0=rT_0$, on obtient

$$v^2-v_0^2=2c_p(T_0-T).$$

C'est le premier principe en régime permanent pour la tuyère adiabatique, sans travail utile ni variation d'énergie potentielle. Il traduit la **conservation de l'enthalpie totale** $h+v^2/2$. Par différentiation,

$$\boxed{\mathrm dT=-\frac{\gamma-1}{\gamma r}\,v^2\frac{\mathrm dv}{v}}$$

### Q42
#### Solution

La vitesse de sortie est celle déduite de l'impulsion spécifique. Par Q41,

$$\boxed{T_1=T_0-\frac{v_1^2-v_0^2}{2c_p}\simeq2{,}5\times10^2\ \mathrm K}$$

On obtient $c_1=\sqrt{\gamma rT_1}\simeq1{,}21\ \mathrm{km\,s^{-1}}$, puis **$M_1\simeq6{,}7$ : la sortie est supersonique**.

### Q43
#### Solution

Pour $\mathrm dv>0$, la relation d'Hugoniot impose $\mathrm dS<0$ tant que $M<1$, puis $\mathrm dS>0$ lorsque $M>1$. Il faut donc un convergent suivi d'un divergent. Le passage continu entre les deux régimes a lieu au minimum de section :

$$\boxed{M_c=1}$$

### II.C.3 — Les dimensions de la tuyère

### Q44
#### Solution

En remplaçant $v^2$ par $M^2\gamma rT$ dans la conservation de l'enthalpie totale, on obtient

$$T\left(1+\frac{\gamma-1}{2}M^2\right)=T_0+\frac{v_0^2}{2c_p}.$$

La correction de vitesse à l'entrée est inférieure à $1\ \mathrm K$. Dans l'approximation du sujet, **$C_3=(\gamma-1)/2$ et $C_4\simeq T_0$**. Sans cette approximation, $C_4$ est la température totale d'entrée, non la température statique $T_0$.

### Q45
#### Solution

À chaque section $i$, on utilise $\mu_i=\mu_0(T_i/T_0)^{1/(\gamma-1)}$, puis $S_i=D_m/(\mu_i v_i)$ et $d_i=\sqrt{4S_i/\pi}$.

- **Col :** $M_c=1$ donne $T_c\simeq2T_0/(\gamma+1)\simeq2080\ \mathrm K$, puis $v_c\simeq3{,}48\ \mathrm{km\,s^{-1}}$. Avec $\mu_c\simeq0{,}427\ \mathrm{kg\,m^{-3}}$, on trouve $S_c\simeq0{,}0184\ \mathrm{m^2}$ et **$d_c\simeq0{,}153\ \mathrm m$**.
- **Sortie :** à environ $250\ \mathrm K$, $\mu_1\simeq2{,}1\times10^{-3}\ \mathrm{kg\,m^{-3}}$. Ainsi $S_1\simeq1{,}6\ \mathrm{m^2}$ et **$d_1\simeq1{,}4\ \mathrm m$**.

Le col mesure environ un quart du diamètre du cœur de $0{,}60\ \mathrm m$ et la sortie un peu plus du double. Les largeurs intérieures visibles sur le plan de la figure 2 donnent des proportions du même ordre.

### Q46
#### Solution

La loi isentropique fournit

$$\boxed{P_1=P_0\left(\frac{T_1}{T_0}\right)^{\gamma/(\gamma-1)}\simeq2{,}2\times10^3\ \mathrm{Pa}}$$

Le rapport $P_1/P_0$ est d'environ $3{,}2\times10^{-4}$ : la détente est très importante, mais $P_1$ reste **bien supérieure à la pression du vide spatial**. L'adaptation n'est pas exacte ; le jet continue à se détendre après la sortie. Sur le diagramme de phases fourni, la courbe de coexistence liquide–gaz s'arrête au point critique, vers $-240\,^\circ\mathrm C$. À environ $-23\,^\circ\mathrm C$ et $0{,}022\ \mathrm{atm}$ en sortie, **le dihydrogène reste gazeux**.

## Bilan

Le transfert de Hohmann impose environ **259 jours par trajet et 454 jours d'attente** pour le premier retour de même type. Un supplément de vitesse héliocentrique de $0{,}60\ \mathrm{km\,s^{-1}}$ ramène l'aller à **175 jours**. Côté propulsion, le débit thermique et la poussée annoncée concordent : avec **$27{,}4\ \mathrm{kg\,s^{-1}}$ par moteur**, une détente subsonique puis supersonique rend compte de la vitesse d'éjection de **$8{,}09\ \mathrm{km\,s^{-1}}$**.
