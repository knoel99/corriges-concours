# Centrale-Supélec TSI — Physique-chimie 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Ses 66 questions se répartissent en trois parties indépendantes : traitement du signal d'une guitare (Q1–Q36), bilan thermique d'une voiture de TGV (Q37–Q52) et effet Hall (Q53–Q66). Dans l'extraction fournie, plusieurs tracés de la partie I ont disparu : on distingue ci-dessous les résultats calculables des valeurs qui nécessiteraient une lecture graphique.

## Partie I — Accordeur de guitare

**I.A — Le signal**

### Q1
#### Solution
Sur une période $T$, la moyenne vaut
$$\overline{u_e}=\frac{1}{T}\int_{t_0}^{t_0+T}u_e(t)\,\mathrm dt.$$
C'est l'ordonnée de la droite horizontale qui équilibre les aires du signal au-dessus et au-dessous d'elle. **La trace manque sur la figure 2 extraite** : les graduations en mV ne suffisent pas à chiffrer la composante continue.

### Q2
#### Solution
Si deux points homologues du motif, séparés de $N$ périodes, ont pour abscisses $t_1$ et $t_2$ en secondes, alors
$$\boxed{f_{co}\simeq\frac{N}{t_2-t_1}}$$
La fenêtre de 10 ms est indiquée, mais pas le nombre de motifs qu'elle contient. **La fréquence mesurée ne peut pas être lue.**

### Q3
#### Solution
Il faut retenir la corde dont $f_{ac}$ est la plus proche de la fréquence de Q2. **Le Mi aigu**, sélectionné dans la suite, correspond à $329{,}6\,\mathrm{Hz}$, soit une période voisine de $3{,}03\,\mathrm{ms}$. C'est l'identification attendue si l'exemple initial est celui repris ensuite ; elle n'est pas vérifiable sur la figure 2 extraite.

### Q4
#### Solution
**Oui, pour un motif de corde non sinusoïdal** : sa décomposition de Fourier contient, outre la fondamentale, des composantes à des fréquences $k f_{co}$ pour des entiers $k\geq 2$. Une moyenne non nulle donne en plus une raie à fréquence nulle, qui n'est pas un harmonique supérieur.

**I.B — Premier filtre**

### Q5
#### Solution
En régime sinusoïdal, $H_1$ est le rapport des amplitudes complexes de sortie et d'entrée. La sortie est prise sur $R_1$ dans le dipôle série $C_1,R_1$. Le diviseur de tension donne
$$H_1(j\omega)=\frac{R_1}{R_1+1/(j\omega C_1)}.$$
Ainsi
$$\boxed{H_1(j\omega)=\frac{j\omega R_1C_1}{1+j\omega R_1C_1}}$$

### Q6
#### Solution
C'est un **passe-haut du premier ordre** : son module tend vers zéro à basse fréquence et vers un à haute fréquence. Sa pulsation de coupure est
$$\boxed{\omega_1=\frac{1}{R_1C_1}}$$
À cette pulsation le module vaut $1/\sqrt{2}$, soit un gain de $-3\,\mathrm{dB}$ par rapport au plateau.

### Q7
#### Solution
En abscisse logarithmique, le gain asymptotique est constitué des deux demi-droites suivantes :

| Domaine | Gain asymptotique | Pente |
|---|---:|---:|
| $\omega<\omega_1$ | $20\log_{10}(\omega/\omega_1)$ en dB | $+20\,\mathrm{dB/décade}$ |
| $\omega>\omega_1$ | $0\,\mathrm{dB}$ | nulle |

**Les asymptotes se rejoignent en $(\omega_1,0\,\mathrm{dB})$.**

### Q8
#### Solution
$$\boxed{f_1=\frac{1}{2\pi R_1C_1}\simeq 15{,}9\,\mathrm{Hz}}$$
Cette coupure est inférieure même aux $82{,}4\,\mathrm{Hz}$ du Mi grave. Le filtre **supprime la composante continue du signal du micro**, atténue les variations très lentes et conserve pratiquement les fréquences des cordes.

**I.C — Deuxième filtre · I.C.1 — Préambule**

### Q9
#### Solution
L'ALI idéal en régime linéaire impose $V^-=V^+=\underline e$ et ne prélève aucun courant. L'impédance $Z'$ relie la sortie à l'entrée inverseuse et $Z$ relie cette entrée à la masse. Ainsi $\underline e=\underline s\,Z/(Z+Z')$, d'où
$$\boxed{H=\frac{\underline s}{\underline e}=1+\frac{Z'}{Z}}$$

### Q10
#### Solution
$$\boxed{H=1+\frac{R'}{R}}$$
C'est un **amplificateur non inverseur** de gain réglé par le rapport des résistances, indépendant de la fréquence dans le modèle idéal. L'entrée ne charge pas la source.

**I.C.2 — Amplification (légèrement) sélective**

### Q11
#### Solution
Les admittances s'ajoutent en parallèle : $1/Z_{\mathrm{eq}}=1/R_2+j\omega C_2$. Donc
$$\boxed{Z_{\mathrm{eq}}=\frac{R_2}{1+j\omega R_2C_2}}$$

### Q12
#### Solution
En Q9, on prend $Z=R_3$ et $Z'=Z_{\mathrm{eq}}$ :
$$\boxed{H_2(j\omega)=1+\frac{R_2/R_3}{1+j\omega R_2C_2}}$$

### Q13
#### Solution
L'identification avec $1+G_0/(1+j\omega/\omega_2)$ donne
$$\boxed{G_0=\frac{R_2}{R_3}}$$
$$\boxed{\omega_2=\frac{1}{R_2C_2}}$$

### Q14
#### Solution
**À basse fréquence**, $|H_2|\to 1+G_0$. **À haute fréquence**, $|H_2|\to 1$ : seul le terme d'amplification supplémentaire disparaît.

### Q15
#### Solution
$$\boxed{f_2=\frac{1}{2\pi R_2C_2}\simeq 498\,\mathrm{Hz}}$$
$$\boxed{G_0=\frac{680}{6}\simeq 113}$$
Le gain de tension du plateau bas est donc voisin de 114. Les fondamentales des six cordes sont en dessous de $f_2$ : **elles sont fortement amplifiées, davantage que leurs harmoniques élevés**. Cet étage ne suffit pas à isoler la fondamentale.

**I.D — Filtrage (très) sélectif commandé · I.D.1 — Diagramme de Bode**

### Q16
#### Solution
Le filtre doit transmettre une bande étroite autour de la note choisie et atténuer aussi bien les fréquences inférieures que supérieures : c'est un **passe-bande**. Le maximum attendu pour le Mi aigu est à
$$\boxed{f_0\simeq f_{ac}=329{,}6\,\mathrm{Hz}}$$
Ce centre est déduit de la commande ; la courbe de la figure 5 n'est pas lisible dans l'extraction.

### Q17
#### Solution
Soit $G_{\max}$ le gain maximal en dB. La bande passante est l'intervalle $[f_-,f_+]$ sur lequel le gain reste supérieur ou égal à $G_{\max}-3\,\mathrm{dB}$. Sa largeur vaut
$$\boxed{\Delta f=f_+-f_-}$$
Les deux intersections de la courbe avec ce niveau manquent : **pas d'estimation numérique fiable**.

### Q18
#### Solution
Avec $G_{315}$ le gain en dB lu à $315\,\mathrm{Hz}$, le rapport des amplitudes de la fondamentale vaut
$$\boxed{\frac{A_{\mathrm{sortie}}}{A_{\mathrm{entrée}}}=10^{G_{315}/20}}$$
Pour un gain négatif, l'amplitude est donc **divisée par** $10^{-G_{315}/20}$. Pour une comparaison avec la transmission au centre de la bande, il faut remplacer $G_{315}$ par $G_{315}-G_{\max}$. L'ordonnée à 315 Hz n'est pas fournie par le texte.

**I.D.2 — Analyse spectrale**

### Q19
#### Solution
Le spectre d'amplitude doit présenter **une raie en zéro pour la moyenne et des raies aux multiples de $1/T$ pour le motif périodique non sinusoïdal**. La position de la fondamentale doit concorder avec la période mesurée sur la figure 2. Les hauteurs et abscisses de la figure 6 ne sont pas restituées ; la comparaison graphique ne peut être achevée.

### Q20
#### Solution
Le filtre $F_a$ annule la raie en zéro. Pour les fréquences de la corde, très supérieures à $f_1$ dans le cas du Mi aigu, son module est voisin de 1. Il faut donc choisir **le spectre sans continu dont les autres raies ont quasiment les mêmes hauteurs et exactement les mêmes fréquences qu'à l'entrée**. La lettre correspondante n'est pas lisible sur la figure 7.

### Q21
#### Solution
La sortie de $F_b$ n'a toujours pas de continu. La hauteur de la raie de rang $k$ en sortie de $F_a$ est multipliée par $|H_2(j2\pi k f_{co})|$. Avec $x=f/f_2$,
$$|H_2|=\sqrt{\frac{(1+G_0)^2+x^2}{1+x^2}}.$$
Ce module décroît avec $f$. On cherche **les mêmes raies, avec une fondamentale fortement amplifiée et des harmoniques élevés moins importants relativement à celle-ci**. Les échelles verticales doivent être prises en compte ; la lettre ne peut pas être établie sur l'extrait.

### Q22
#### Solution
Dans le spectre unilatéral, on trace **une raie principale en $f_{co}$**, un niveau nul en zéro et des harmoniques négligeables. Le filtre ne déplace pas la raie en $f_{ac}$. Le signal temporel correspondant est
$$\boxed{u_3(t)\simeq A_3\sin(2\pi f_{co}t+\varphi)}$$
C'est une sinusoïde centrée sur zéro, de période $1/f_{co}$ et d'amplitude de l'ordre du volt dans le fonctionnement décrit.

**I.E — Mise en forme**

### Q23
#### Solution
La sortie est réinjectée sur l'entrée **non inverseuse** ; il n'y a pas de contre-réaction sur l'entrée inverseuse. La réaction positive rend l'équilibre linéaire instable. Pour l'ALI idéal, les deux courants d'entrée sont nuls. Hors basculement, **$u_s=+U_{\mathrm{sat}}$ si $\epsilon>0$, et $u_s=-U_{\mathrm{sat}}$ si $\epsilon<0$**, où $\epsilon=V^+-V^-$.

### Q24
#### Solution
Le pont comporte $R_5$ côté sortie et $R_4$ côté masse. En posant $\beta=R_4/(R_4+R_5)$, on obtient
$$\boxed{V^+=\beta u_s}$$
Comme $V^-=u_3$,
$$\boxed{\epsilon=\beta u_s-u_3}$$

### Q25
#### Solution
À $u_s$ fixé, **$\epsilon$ décroît avec $u_3$**, avec une pente $-1$.

### Q26
#### Solution
Initialement $u_s=+U_{\mathrm{sat}}$. À la montée de $u_3$, $\epsilon$ s'annule puis change de signe au franchissement de
$$\boxed{U_{\mathrm{seuil}}=\beta U_{\mathrm{sat}}}$$
La sortie passe à $-U_{\mathrm{sat}}$. Dès lors, **$\epsilon=-U_{\mathrm{seuil}}-u_3$**.

### Q27
#### Solution
Sur cette nouvelle branche, quand $u_3$ décroît, $\epsilon$ augmente. Au franchissement descendant de **$-U_{\mathrm{seuil}}$**, la sortie repasse à $+U_{\mathrm{sat}}$ et $\epsilon=U_{\mathrm{seuil}}-u_3$.

### Q28
#### Solution
Cycle du comparateur inverseur, les flèches indiquant le sens de parcours :

```text
u_s
+U_sat ──────────┬────────→────────┐
                 ↑                 ↓
−U_sat           └────────←────────┴─────────
              −U_seuil          +U_seuil       u_3 →
```

Entre les deux seuils, **la sortie conserve son état précédent**.

### Q29
#### Solution
Les niveaux de sortie sont $\pm5\,\mathrm V$ et les seuils $\pm 5/11\,\mathrm V$, soit **$\pm0{,}455\,\mathrm V$**. Pour chaque chronogramme, tracer un front descendant au franchissement montant de $+0{,}455\,\mathrm V$, un front montant au franchissement descendant de $-0{,}455\,\mathrm V$ et prolonger le palier entre deux fronts.

Pour la sinusoïde d'amplitude $A=1\,\mathrm V$, en comptant le temps depuis un passage montant de $u_3$ par zéro et en régime périodique, le premier front descendant se situe à la fraction $\arcsin(U_{\mathrm{seuil}}/A)/(2\pi)\simeq 0{,}075$ de la période ; le front montant est à $0{,}575$ période. Si aucun seuil n'est franchi, la sortie ne commute pas. **Les deux courbes particulières du document réponse sont absentes.**

### Q30
#### Solution
Si $f_{co}$ est trop éloignée du centre, la fondamentale est fortement atténuée. L'amplitude de $u_3$ peut devenir inférieure au seuil : **la sortie reste bloquée en saturation au lieu de produire le créneau attendu**. Un harmonique tombant dans la bande pourrait également donner une mesure erronée.

**I.F — Retour sur le filtre sélectif commandé · I.F.1 — Capacité commutée**

### Q31
#### Solution
Conventions pour les armatures $P$ et $N$ :

```text
P, potentiel V_P ── (+q) | | (−q) ── N, potentiel V_N
                     ←── u_C ──
```

Avec $u_C=V_P-V_N$, la charge algébrique portée par $P$ est **$q=C u_C$** ; celle sur $N$ est opposée. À partir d'un état quelconque, la charge supplémentaire reçue par $P$ est $C\,\Delta u_C$.

### Q32
#### Solution
On compte la charge de l'armature **reliée en permanence à $B$** ; $X$ désigne l'autre armature. Cette charge est $C_k(V_B-V_X)$.

- $K_A$ fermé : $X$ est au potentiel $V_A$, donc **$q_1=C_k(V_B-V_A)$**.
- $K_B$ fermé : le condensateur est court-circuité, $V_X=V_B$, donc **$q_2=0$**.

Avec le sens de transfert de l'énoncé,
$$\boxed{\delta q=q_2-q_1=C_k(V_A-V_B)}$$

### Q33
#### Solution
Pour des tensions constantes et $t\gg T_k$, il y a environ $t/T_k$ transferts :
$$\boxed{Q\simeq\frac{t}{T_k}C_k(V_A-V_B)}$$
L'égalité est exacte pour un nombre entier de périodes complètes.

### Q34
#### Solution
En orientant le courant de $A$ vers $B$, le transfert par unité de temps est
$$\boxed{I_m=f_k C_k(V_A-V_B)}$$

### Q35
#### Solution
La relation entre courant moyen et tension est la loi d'Ohm $V_A-V_B=R_k I_m$, avec
$$\boxed{R_k=\frac{1}{f_k C_k}}$$
Il s'agit d'une équivalence **en moyenne**, pour des tensions variant lentement à l'échelle de $T_k$.

**I.F.2 — Filtre à capacité commutée**

### Q36
#### Solution
On remplace les résistances qui fixent les constantes de temps d'un filtre actif par des capacités commutées. Avec une capacité fixe $C_f$, une fréquence caractéristique en $1/(2\pi R_k C_f)$ devient $f_k C_k/(2\pi C_f)$. On peut ainsi **accorder un passe-bande sélectif** en commandant ses résistances par une même horloge et en choisissant les rapports de capacités pour que le centre suive $f_{ac}$. Une horloge multiple de la référence permet de garder la commutation rapide devant le signal.

## Partie II — Dimensionnement du chauffage d'une voiture de TGV

**II.A — Équation de la diffusion thermique dans une paroi solide**

### Q37
#### Solution
Le transfert thermique net reçu par la tranche est l'apport en $x$ moins la sortie en $x+\mathrm dx$ :
$$\delta Q_{\mathrm{in}}=[j(x,t)-j(x+\mathrm dx,t)]S\,\mathrm dt.$$
Au premier ordre,
$$\boxed{\delta Q_{\mathrm{in}}=-\frac{\partial j}{\partial x}S\,\mathrm dx\,\mathrm dt}$$

### Q38
#### Solution
La masse de la tranche est $\rho S\,\mathrm dx$. Pour le solide,
$$\boxed{\mathrm dU=\rho c S\,\mathrm dx\,\mathrm dT}$$
Ici $\mathrm dT=(\partial T/\partial t)\,\mathrm dt$ à position fixée.

### Q39
#### Solution
D'après le premier principe, la variation d'énergie interne de cette tranche immobile, sans travail ni source interne, est égale à la chaleur nette reçue. L'égalité des expressions de Q37 et Q38 donne
$$\boxed{\rho c\,\frac{\partial T}{\partial t}=-\frac{\partial j}{\partial x}}$$

### Q40
#### Solution
En une dimension, la loi de Fourier s'écrit
$$\boxed{\vec j=-\lambda\frac{\partial T}{\partial x}\,\vec u_x}$$
Le flux diffusif est dirigé vers les températures décroissantes.

### Q41
#### Solution
Pour $\lambda$ uniforme, la substitution de Q40 dans Q39 donne $\rho c\,\partial_tT=\lambda\,\partial_x^2T$. La diffusivité est donc
$$\boxed{D=\frac{\lambda}{\rho c}}$$
Elle s'exprime en $\mathrm{m^2\,s^{-1}}$.

**II.B — Régime stationnaire**

### Q42
#### Solution
En régime stationnaire, $\mathrm d^2T/\mathrm dx^2=0$. La solution affine satisfaisant les deux températures imposées est
$$\boxed{T(x)=T_1+\frac{x}{e}(T_2-T_1)}$$

### Q43
#### Solution
La loi de Fourier et l'intégration sur la section orientée vers $+x$ donnent
$$\boxed{j(x)=\lambda\frac{T_1-T_2}{e}}$$
$$\boxed{\mathcal P_{\mathrm{th}}=\lambda S\frac{T_1-T_2}{e}}$$
Le champ $\vec j$ est **uniforme** : la même puissance traverse toutes les sections.

### Q44
#### Solution
La résistance thermique est le coefficient reliant la chute de température à la puissance : $T_1-T_2=R_{\mathrm{th}}\mathcal P_{\mathrm{th}}$. Ainsi
$$\boxed{R_{\mathrm{th}}=\frac{e}{\lambda S}}$$
Son unité est le $\mathrm{K\,W^{-1}}$.

**Loi de Newton**

### Q45
#### Solution
La puissance orientée de la paroi vers le fluide est l'intégrale du flux surfacique de Newton :
$$\boxed{\mathcal P_{\mathrm{cc}}=hS(T_{2,p}-T_{2,f})}$$

### Q46
#### Solution
À l'interface, $T_{2,p}-T_{2,f}=R_{\mathrm{cc}}\mathcal P_{\mathrm{cc}}$, d'où
$$\boxed{R_{\mathrm{cc}}=\frac{1}{hS}}$$
En régime stationnaire la puissance est la même dans la paroi et à l'interface ; les deux chutes de température s'ajoutent. Les résistances sont donc en série.

**II.C — Chauffage d'une voiture de TGV**

### Q47
#### Solution
Le coefficient dépend des conditions d'écoulement. L'air extérieur balaie le train en mouvement ; le brassage près du verre est généralement plus intense qu'à l'intérieur. Cela explique **$h_e>h_i$**, conformément aux valeurs fournies.

### Q48
#### Solution
Chaque kilogramme d'air neuf doit recevoir à pression constante une enthalpie $c_p(T_{\mathrm{int}}-T_{\mathrm{ext}})$ par unité de masse. La masse traitée par seconde est $D_m=\rho_{\mathrm{air}}D_V$. En négligeant les variations d'énergies cinétique et potentielle,
$$\boxed{\mathcal P_{\mathrm{air\ neuf}}=D_m c_p(T_{\mathrm{int}}-T_{\mathrm{ext}})}$$

### Q49
#### Solution
À débit d'air et températures fixés, les pertes sont indépendantes de l'occupation alors que les passagers dégagent de la chaleur. **La voiture vide est la plus défavorable.**

### Q50
#### Solution
On compte d'abord les deux grands flancs, le sol et le toit, les abouts donnant sur les voitures voisines étant supposés sans perte. Les surfaces vitrées et opaques sont respectivement
$$\begin{aligned}
S_v&=12L_vH_v=20{,}16\,\mathrm{m^2},\\
S_p&=2L(h+\ell)-S_v=199{,}44\,\mathrm{m^2}.
\end{aligned}$$

Pour une branche de surface $S$, notons $r=RS$ sa résistance thermique surfacique. Les couches d'une même branche sont en série. On ajoute les résistances de convection sur les vitres uniquement, suivant le modèle du sujet :
$$\begin{aligned}
r_v&=\frac{1}{h_i}+\frac{e_{vi}+e_{ve}}{\lambda_v}
       +\frac{e_{\mathrm{air}}}{\lambda_{\mathrm{air}}}+\frac{1}{h_e}\\
   &\simeq 0{,}572\,\mathrm{m^2\,K\,W^{-1}},\\
r_p&=\frac{e_{\mathrm{st}}}{\lambda_{\mathrm{st}}}
      +\frac{e_{\mathrm{lv}}}{\lambda_{\mathrm{lv}}}
      +\frac{e_{\mathrm{Al}}}{\lambda_{\mathrm{Al}}}\\
   &\simeq 0{,}475\,\mathrm{m^2\,K\,W^{-1}}.
\end{aligned}$$

Les vitres et les parois opaques subissent le même écart de température. Leurs conductances, environ $35{,}2$ et $420\,\mathrm{W\,K^{-1}}$, s'ajoutent :
$$\boxed{R_{\mathrm{tot}}=\left(\frac{S_v}{r_v}+\frac{S_p}{r_p}\right)^{-1}\simeq 2{,}20\times10^{-3}\,\mathrm{K\,W^{-1}}}$$
C'est la résistance de l'enveloppe, hors renouvellement d'air. **Variante géométrique :** si l'on expose aussi les deux abouts à l'extérieur, il faut ajouter $2\ell h=11{,}68\,\mathrm{m^2}$ à $S_p$ ; on obtient $R_{\mathrm{tot}}\simeq 2{,}08\times10^{-3}\,\mathrm{K\,W^{-1}}$.

### Q51
#### Solution
L'écart de température est $\Delta T=24\,\mathrm K$. La perte par l'enveloppe est $\Delta T/R_{\mathrm{tot}}\simeq 10{,}9\,\mathrm{kW}$. Pour l'air neuf :
$$\begin{aligned}
D_m&=1{,}2\,\frac{2100}{3600}=0{,}700\,\mathrm{kg\,s^{-1}},\\
\mathcal P_{\mathrm{air\ neuf}}&=D_mc_p\Delta T=16{,}8\,\mathrm{kW}.
\end{aligned}$$
À température constante, le chauffage de la voiture vide compense ces deux pertes :
$$\boxed{\mathcal P_{\mathrm{ch,vide}}=\frac{\Delta T}{R_{\mathrm{tot}}}+D_mc_p\Delta T\simeq 27{,}7\,\mathrm{kW}}$$
Avec les deux abouts exposés, l'estimation devient $28{,}3\,\mathrm{kW}$.

### Q52
#### Solution
Les 50 passagers apportent $50\mathcal P_{\mathrm{pass}}=3{,}0\,\mathrm{kW}$. À renouvellement d'air inchangé,
$$\boxed{\mathcal P_{\mathrm{ch,pleine}}=\mathcal P_{\mathrm{ch,vide}}-50\mathcal P_{\mathrm{pass}}\simeq 24{,}7\,\mathrm{kW}}$$
La variante avec abouts exposés donne $25{,}3\,\mathrm{kW}$.

## Partie III — Transferts de charges par effet Hall

**III.A — Courant dans le conducteur**

On explicite le sens des schémas : courant conventionnel dirigé vers $+x$, base directe, section normale au courant $bh$. Si le courant est inversé, les polarités de Hall le sont aussi.

### Q53
#### Solution
Pour une population de densité $n$, de charge individuelle $q$ et de vitesse de dérive $\vec v$,
$$\boxed{\vec j=nq\vec v}$$

**III.B — Approche qualitative de l'effet Hall**

### Q54
#### Solution
Le courant fixe $\vec j$ vers $+x$. Pour $q=-e$, **$\vec v$ est dirigée vers $-x$**, puisque $nq<0$.

### Q55
#### Solution
Pour $q=+e$, **$\vec j$ et $\vec v$ sont toutes deux dirigées vers $+x$**.

### Q56
#### Solution
La force magnétique sur un porteur est $\vec F_m=(\vec j/n)\wedge\vec B$. Avec $\vec B=B_0\vec u_y$, elle est dirigée **vers $+z$ quel que soit le signe de $q$**. Des porteurs s'accumulent sur la face $z=h$ et font défaut sur la face $z=0$. La séparation des charges crée un champ transversal et une tension entre ces faces.

### Q57
#### Solution
Les deux répartitions de charge nette sont :

| Position | Porteurs $-e$ | Porteurs $+e$ |
|---|---|---|
| Face haute $z=h$ (accumulation) | $-\;-\;-$ | $+\;+\;+$ |
| Déviation magnétique | vers le haut | vers le haut |
| Face basse $z=0$ (déficit) | $+\;+\;+$ | $-\;-\;-$ |

### Q58
#### Solution
Brancher la borne V du voltmètre en $z=h$ et COM en $z=0$, à sens de courant et de champ connus. La face chargée positivement est au potentiel le plus élevé : **lecture négative pour des électrons, positive pour des porteurs positifs**, dans les orientations retenues.

**III.C — Approche quantitative de l'effet Hall (cas des électrons porteurs)**

### Q59
#### Solution
Le champ va de la face $z=0$, positive, vers la face $z=h$, négative : **$\vec E_H$ est dirigé vers $+z$.**

### Q60
#### Solution
En régime permanent l'accélération transversale est nulle. Les forces magnétique et électrique transversales se compensent : $q(\vec E_H+\vec v_e\wedge\vec B)=\vec 0$. Ainsi
$$\boxed{\vec E_H=-\vec v_e\wedge\vec B}$$

### Q61
#### Solution
Notons $v_e$ la norme de la vitesse, donc $\vec v_e=-v_e\vec u_x$. On a $E_{H,z}=v_eB_0$. Or $I=n_e e v_e b h$, d'où
$$\boxed{E_{H,z}=\frac{I B_0}{n_e e b h}}$$

### Q62
#### Solution
Le champ étant uniforme, la différence de potentiel de la face haute à la face basse, dans l'ordre demandé, est $U_H=-hE_{H,z}$. Ainsi
$$\boxed{U_H=V(h)-V(0)=-\frac{I B_0}{n_e e b}}$$

**III.D — Cas de porteurs positifs**

### Q63
#### Solution
Pour des trous, $\vec v_p=v_p\vec u_x$ avec $v_p=I/(n_p e b h)$. La force magnétique est vers $+z$. À l'équilibre, le champ de Hall est vers $-z$ :

```text
z = h       + + +   excès de trous
              ↑     force magnétique
              ↓     champ de Hall
z = 0       − − −   déficit de trous
```

Ainsi $E_{H,z}=-v_p B_0$. La tension change de signe par rapport au cas électronique :
$$\boxed{U_H=-hE_{H,z}=+\frac{I B_0}{n_p e b}}$$

**III.E — Applications numériques**

### Q64
#### Solution
Un électron par atome donne
$$n_e=\frac{\mu_{\mathrm{Cu}}\mathcal N_a}{M_{\mathrm{Cu}}}\simeq 8{,}44\times10^{28}\,\mathrm{m^{-3}},$$
avec $M_{\mathrm{Cu}}=0{,}0635\,\mathrm{kg\,mol^{-1}}$. Pour $b=2{,}0\times10^{-4}\,\mathrm m$,
$$\boxed{U_H=-\frac{I B_0M_{\mathrm{Cu}}}{e b\mu_{\mathrm{Cu}}\mathcal N_a}\simeq-3{,}7\times10^{-9}\,\mathrm V}$$

### Q65
#### Solution
**Quelques nanovolts** constituent une tension très faible, difficile à mesurer directement avec un voltmètre ordinaire. La grande densité électronique du cuivre rend la vitesse de dérive et donc le champ de Hall faibles à courant imposé.

### Q66
#### Solution
Pour le germanium dopé N, le signe reste celui des électrons :
$$\boxed{U_H=-\frac{I B_0}{n_e e b}\simeq-4{,}5\times10^{-3}\,\mathrm V}$$
La densité étant environ $1{,}2\times10^6$ fois plus petite que dans le cuivre, la tension est autant de fois plus grande en module. **Un semi-conducteur permet ici une mesure de Hall à l'échelle du millivolt.**

## Bilan

L'accordeur retire le continu, amplifie le signal puis isole la fondamentale avant une conversion en créneau à seuils. Le chauffage doit fournir environ **28 kW à vide**, dont **16,8 kW pour l'air neuf**, et environ **25 kW en charge**. Enfin, à courant et champ fixés, le signe de $U_H$ distingue les deux types de porteurs et son module varie en raison inverse de leur densité.
