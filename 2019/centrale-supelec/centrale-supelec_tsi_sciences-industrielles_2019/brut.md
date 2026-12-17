# Centrale-Supélec TSI — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve étudie le déplacement de la lentille mobile d’un objectif autofocus. Il faut transmettre un ordre de déplacement, modéliser le mécanisme et sa machine à courant continu (MCC), puis régler un asservissement de position malgré le frottement sec. La course est de 6 mm. L’épreuve dure 4 h, calculatrice autorisée.

Les valeurs du tableau de la figure 13 sont exploitables. Pour les figures dont l’extraction ne conserve que les légendes et les graduations, on distingue ci-dessous les résultats calculables, les reconstitutions par recoupement et les lectures graphiques impossibles.

## Partie I — Communication entre le boitier et l’objectif photographique

### Q1
#### Solution

Quatre bits distinguent $2^4=16$ zones. Le quantum de position vaut

$$\boxed{q_a=\frac{6}{16}\ \mathrm{mm}=375\ \mu\mathrm m}$$

Si l’on répartit **16 positions ponctuelles**, extrémités comprises, leur espacement est de $6/15=0{,}40$ mm. Dans les deux conventions, le pas dépasse $100\ \mu\mathrm m$. **Le codeur absolu donne une référence à l’initialisation, mais pas la finesse de positionnement exigée en fonctionnement.**

### Q2
#### Solution

Notons $h=30\ \mathrm{mm/tr}$ le pas de l’hélice et $\rho=|\omega_l/\omega_{rc}|$ le rapport entre la lentille et le disque codeur. Pour des déplacements comptés depuis l’initialisation, en orientant l’angle dans le sens de l’avance,

$$\boxed{d_l=\frac{h}{2\pi}\rho\,\theta_{rc}}$$

Un front montant correspond à $2\pi/30$ rad du **codeur**. Il en résulte

$$\boxed{q_i=\frac{h}{30}\rho=(1\ \mathrm{mm})\,\rho}$$

Pour calculer $\rho$, on multiplie les rapports « dents menantes / dents menées » ; une roue de renvoi simple disparaît du produit. Les nombres de dents de la figure 4 subsistent, mais pas les traits identifiant les roues solidaires. En particulier, pour les étages $7\to8$, $9\to10$, $11\to12\to13$, $14\to15$, le facteur commun est

$$P=\frac{Z_7}{Z_8}\frac{Z_9}{Z_{10}}\frac{Z_{11}}{Z_{13}}\frac{Z_{14}}{Z_{15}}.$$

La distinction suivante influe sur le résultat :

| Lecture de l’entrée du train sur la figure 4 | $\rho$ | $q_i$ |
|---|---:|---:|
| $3\to4$, puis $5\to6$, avec 4 et 5 solidaires | $(Z_3/Z_4)(Z_5/Z_6)P=1/350$ | $2{,}86\ \mu\mathrm m$ |
| $3\to4\to5\to6$, avec 4 et 5 en renvoi | $(Z_3/Z_6)P=11/2100$ | $5{,}24\ \mu\mathrm m$ |

La seconde lecture donne $5\ \mu\mathrm m$ à un chiffre significatif ; la valeur adoptée pour la suite ne prouve pas à elle seule la topologie. **Avec le quantum prescrit de $5\ \mu\mathrm m$, la conversion nominale est de $0{,}0239\ \mathrm{mm/rad}$ de codeur, et l’exigence de résolution est satisfaite.**

### Q3
#### Solution

Le nombre d’intervalles est $6000/5=1200$. Pour représenter les comptages de 0 à 1200, il faut $2^n\ge1201$. Comme $2^{10}=1024$ et $2^{11}=2048$, **11 bits suffisent pour la valeur absolue du déplacement**. Pour un ordre algébrique allant de $-1200$ à $+1200$, il en faudrait 12. Le protocole en réserve 16.

### Q4
#### Solution

Il faut échantillonner **MOSI** à chaque front montant de SCK et écrire les bits de gauche à droite, poids fort d’abord. Les niveaux ne sont pas visibles dans l’extraction. On peut néanmoins reconstituer le tableau : Q5 rattache l’ordre à l’essai final, dont l’échelon est de $+1$ mm. À $5\ \mu\mathrm m$ par unité, cet ordre vaut $+200$.

| | Bits, du poids fort au poids faible | Hexadécimal |
|---|---|---|
| Octet 1 | `00000000` | `00` |
| Octet 2 | `11001000` | `C8` |

**Il s’agit d’une reconstitution par la consigne d’essai, non d’une lecture indépendante de la figure A.**

### Q5
#### Solution

Pour deux octets $H,L$, la valeur non signée est $W=256H+L$. En complément à deux, on conserve $W$ si $W<32768$ ; sinon on retranche $65536$. Ici le bit de signe de `00 C8` est nul. L’ordre vaut $128+64+8=200$ impulsions, soit

$$\boxed{d_c=200\times5\ \mu\mathrm m=+1{,}00\ \mathrm{mm}}$$

### Q6
#### Solution

La commande et les deux octets de déplacement occupent **24 périodes**. L’acquittement simultané sur MISO ne double pas la durée. À cadence continue,

$$\boxed{t_{\mathrm{com}}=24T_{\mathrm{SCK}}=\frac{24}{f_{\mathrm{SCK}}}}$$

Il faut donc $f_{\mathrm{SCK}}>48\ \mathrm{kHz}$. La fenêtre de la figure A, de 0 à $280\ \mu\mathrm s$, contient les deux octets. Même en ne comptant que les 15 intervalles entre les 16 fronts montants, on a $15T_{\mathrm{SCK}}\le280\ \mu\mathrm s$. D’où **$t_{\mathrm{com}}\le448\ \mu\mathrm s<0{,}5\ \mathrm{ms}$** pour trois octets à cette cadence sans pause. La borne devient $420\ \mu\mathrm s$ si les 16 cellules entières sont comprises dans la fenêtre. La période exacte n’est pas lisible ; tout temps mort non cadencé serait à ajouter. **L’exigence 1.1 est satisfaite en résolution et, pour l’échange continu, en durée.**

## Partie II — Validation de la structure permettant d’assurer le mouvement de l’optique

### II.A — Détermination du mouvement

### Q7
#### Solution

Sans glissement, les vitesses périphériques des poulies sont égales en norme. Pour la poulie motrice $\phi_1$ et la poulie du codeur $\phi_2$,

$$\left|\frac{\omega_{rc}}{\omega_m}\right|=\frac{\phi_1}{\phi_2}=\frac{2{,}58}{7{,}17}\simeq0{,}360.$$

Par conséquent,

$$\boxed{|k|=\frac{\phi_1}{\phi_2}\rho}$$

Les deux lectures de Q2 donnent respectivement **$1{,}03\times10^{-3}$** et **$1{,}88\times10^{-3}$**. La conversion nominale de $5\ \mu\mathrm m$ donne $|k|_{\mathrm{nom}}\simeq1{,}80\times10^{-3}$. Pour des axes orientés parallèlement et une courroie ouverte, le signe est $(-1)^{n_e}$, où $n_e$ compte les contacts d’engrenages **extérieurs** ; un engrènement intérieur conserve le sens. Seul $k^2$ intervient en Q8.

### Q8
#### Solution

Posons $p_h=h/(2\pi)$, avec $h=0{,}030\ \mathrm m$ pour le calcul en SI. On a $\omega_l=k\omega_m$ et $V_l=p_h k\omega_m$ au signe d’hélice près. L’énergie cinétique est

$$E_c=\tfrac12 I_m\omega_m^2+\tfrac12 I\omega_l^2+\tfrac12 M V_l^2.$$

En identifiant à $\tfrac12 J\omega_m^2$ :

$$\boxed{J=I_m+k^2\left(I+M p_h^2\right)}$$

### Q9
#### Solution

Dans le sens positif étudié, la puissance du moteur est $C_m\omega_m$, celle du frottement sec $-C_0\omega_m$ et celle du frottement fluide $-f\omega_m^2$. Les liaisons idéales ne dissipent pas d’énergie ; la pesanteur est négligée. Le théorème de l’énergie cinétique donne

$$J\omega_m\dot\omega_m=(C_m-C_0-f\omega_m)\omega_m.$$

En mouvement positif,

$$\boxed{C_m-C_0=J\dot\omega_m+f\omega_m}$$

Pour le sens inverse, le couple sec change de signe. À l’arrêt, il faut une loi d’adhérence et non une division par $\omega_m$.

### II.B — Étude des contraintes sur le positionnement

### Q10
#### Solution

Les deux fermetures, réduites au point précisé, sont

$$\left.\left(\{\mathcal V_{1/0}\}+\{\mathcal V_{2/1}\}-\{\mathcal V_{2/0}\}\right)\right|_C=\{0\},$$

$$\left.\left(\{\mathcal V_{2/0}\}+\{\mathcal V_{3/2}\}-\{\mathcal V_{3/0}\}\right)\right|_D=\{0\}.$$

### Q11
#### Solution

Écrivons $\omega_i=\omega_{i/0}$. Au point $C$, situé sur l’axe des deux pivots, les seules lignes non nulles donnent $\omega_1-\omega_2=0$ et $V_1=0$. Au point $D$, la vitesse de 2 vaut $-c\omega_2\vec y_0$ ; celle de 3 par rapport à 0 vaut $-a\omega_3\vec y_0+p\omega_3\vec z_0$. Les six équations sont donc $\omega_x=0$, $\omega_y=0$, $\omega_2-\omega_3+\omega_z=0$, $V_x=0$, $-c\omega_2+a\omega_3=0$ et $V_z-p\omega_3=0$.

Dans l’ordre $X=(\omega_1,V_1,\omega_2,\omega_3,\omega_x,\omega_y,\omega_z,V_x,V_z)^{\mathsf T}$, les douze équations sont $A X=0$, avec

$$A=\begin{pmatrix}
0&0&0&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0&0\\
1&0&-1&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0&0\\
0&1&0&0&0&0&0&0&0\\
0&0&0&0&1&0&0&0&0\\
0&0&0&0&0&1&0&0&0\\
0&0&1&-1&0&0&1&0&0\\
0&0&0&0&0&0&0&1&0\\
0&0&-c&a&0&0&0&0&0\\
0&0&0&-p&0&0&0&0&1
\end{pmatrix}.$$

### Q12
#### Solution

Pour la géométrie non dégénérée ($a\ne0$), le choix de $\omega_2$ fixe $\omega_1$, puis $\omega_3$ par $a\omega_3=c\omega_2$, puis $\omega_z$ et $V_z$. Toutes les autres inconnues sont nulles. Il reste une seule vitesse indépendante parmi neuf :

$$\boxed{\operatorname{rang} A=8,\qquad m=1}$$

### Q13
#### Solution

Deux boucles spatiales fournissent 12 lignes de fermeture, dont 8 indépendantes. Le degré d’hyperstatisme est

$$\boxed{h_s=12-8=4}$$

### Q14
#### Solution

On peut remplacer **le pivot en $C$ par une rotule de centre $C$**, et **le pivot en $E$ par un appui plan de normale $\vec z_0$**. La rotule libère les rotations transversales, l’appui plan les translations transversales. La première fermeture fixe ces quatre nouvelles vitesses sans modifier la mobilité utile. Il y a désormais 13 inconnues cinématiques et 12 équations indépendantes : **$m=1$, $h_s=0$**.

### II.C — Détermination du modèle de la machine à courant continu

### Q15
#### Solution

L’induit est une branche série : résistance $R_m$, inductance $L_m$ et générateur de fcém $e$ opposé à la tension appliquée. En convention moteur,

$$\begin{aligned}
u_m &= R_m i_m+L_m\dot i_m+e,\\
e &= K_e\omega_m,\\
C_m &= K_T i_m,\\
J\dot\omega_m &= C_m-f\omega_m-C_0\operatorname{sgn}(\omega_m)\qquad(\omega_m\ne0).
\end{aligned}$$

### Q16
#### Solution

Rotor bloqué, $e=0$. Pour un échelon $U=1{,}6\ \mathrm V$ à $t_0$ et un courant initial nul,

$$i_m(t)=I_\infty\left(1-e^{-(t-t_0)/\tau_e}\right).$$

On lit le plateau $I_\infty$ et le temps $\tau_e$ écoulé entre le front de tension et $i_m=0{,}632 I_\infty$. Alors

$$\boxed{R_m=\frac{1{,}6\ \mathrm V}{I_\infty}}$$

$$\boxed{L_m=R_m\tau_e}$$

Les graduations de la figure 9 ne donnent ni le plateau ni l’abscisse du franchissement. **Les deux valeurs numériques ne peuvent pas être identifiées sur l’extraction.**

### Q17
#### Solution

En un intervalle $\Delta t$, le codeur parcourt $2\pi/30$ rad. La vitesse moteur, en norme et moyennée sur cet intervalle, vaut

$$\boxed{|\omega_m|=\frac{\phi_2}{\phi_1}\frac{2\pi}{30\Delta t}\simeq\frac{0{,}582}{\Delta t}\ \mathrm{rad\,s^{-1}}}$$

Dans l’application numérique, $\Delta t$ est exprimé en secondes. Un codeur monovoie ne détermine pas seul le signe de la vitesse.

### Q18
#### Solution

**Filtre passe-bas du premier ordre**, de gain statique 1 et de constante de temps $1/\omega_0=5\ \mathrm{ms}$. Son module vaut $1/\sqrt{1+(\omega/\omega_0)^2}$ : la valeur permanente est conservée et les composantes rapides des pics sont atténuées.

### Q19
#### Solution

En notant $x=\omega_m$ et $y=\omega_{mf}$, l’équation est $\dot y=\omega_0(H_0 x-y)$. Une différence arrière au temps $t_i$ donne

$$\boxed{y_i=\frac{y_{i-1}+\omega_0\Delta t_i H_0 x_i}{1+\omega_0\Delta t_i}}$$

Lignes 8 à 10, avec la ligne 11 pour situer l’ajout :

```python
for i in range(1, len(Temps)):
    dt = Temps[i] - Temps[i-1]
    omegam_f = (Omega_m_f[-1] + w0*dt*H0*Omega_m[i]) / (1 + w0*dt)
    Omega_m_f.append(omegam_f)
```

### Q20
#### Solution

En régime permanent, $E=U_m-R_m I_m$. La figure 12 porte $\omega_m$ en ordonnée et $E$ en abscisse : **$K_e$ est l’inverse de la pente**. L’égalité de puissance convertie $e i_m=C_m\omega_m$ donne l’égalité numérique de $K_T$ et $K_e$ en unités SI.

Les points de mesure ne sont pas lisibles ; la valeur nominale cohérente avec celle que fixe la suite est **$K_e=1{,}9\times10^{-3}\ \mathrm{V\,s\,rad^{-1}}$** et **$K_T=1{,}9\times10^{-3}\ \mathrm{N\,m\,A^{-1}}$**. Ce n’est pas une mesure indépendante de la pente.

### II.D — Modélisation du frottement

### Q21
#### Solution

En régime permanent positif, $K_T I_m=C_0+f\omega_\infty$ et $U_m=R_m I_m+K_e\omega_\infty$. Par élimination du courant,

$$\boxed{\omega_\infty=\frac{K_T U_m-R_m C_0}{K_T K_e+R_m f}}$$

La droite est celle de la branche en mouvement ; elle n’est pas à prolonger comme loi de vitesse dans la zone d’arrêt.

### Q22
#### Solution

Points à placer sur le document réponse :

| $U_m$ (V) | 2,27 | 2,91 | 3,45 | 4,13 | 4,84 |
|---|---:|---:|---:|---:|---:|
| $\omega_\infty$ ($\mathrm{rad\,s^{-1}}$) | 480 | 750 | 1050 | 1400 | 1800 |

En ajustant une droite aux cinq vitesses par les moindres carrés non pondérés, on obtient, avec $U_m$ en volts,

$$\boxed{\omega_\infty\simeq517{,}76\,(U_m-1{,}403)\ \mathrm{rad\,s^{-1}}}$$

### Q23
#### Solution

Écrivons la droite sous la forme $U_m=u+s\omega_\infty$. Par Q21,

$$\begin{aligned}
u &= R_m C_0/K_T,\\
s &= K_e+R_m f/K_T.
\end{aligned}$$

L’ajustement donne $u\simeq1{,}403\ \mathrm V$ et $s\simeq1{,}9314\times10^{-3}\ \mathrm{V\,s\,rad^{-1}}$. Posons $r=R_m/(1\ \Omega)$. Avec les constantes nominales de Q20,

$$\boxed{C_0=\frac{K_T u}{R_m}\simeq\frac{2{,}67\times10^{-3}}{r}\ \mathrm{N\,m}}$$

$$\boxed{f=\frac{K_T(s-K_e)}{R_m}\simeq\frac{6{,}0\times10^{-8}}{r}\ \mathrm{N\,m\,s\,rad^{-1}}}$$

Le tableau seul identifie **$R_m C_0$ et $R_m f$**, non les deux frottements indépendamment de $R_m$. La petite différence $s-K_e$ rend $f$ très sensible à la pente choisie.

### Q24
#### Solution

Tracer des **segments verticaux** aux tensions du tableau :

| $U_m$ (V) | Borne basse ($\mathrm{rad\,s^{-1}}$) | Borne haute ($\mathrm{rad\,s^{-1}}$) |
|---:|---:|---:|
| 2,27 | 440 | 520 |
| 2,91 | 700 | 800 |
| 3,45 | 1000 | 1100 |
| 4,13 | 1250 | 1550 |
| 4,84 | 1600 | 2000 |

### Q25
#### Solution

Une droite compatible doit couper **les cinq barres**. En notant leurs extrémités $\omega_i^-,\omega_i^+$, la condition sur son seuil est

$$\max_i(U_i-s\omega_i^+)\le u\le\min_i(U_i-s\omega_i^-).$$

Les extrêmes de $s$ se trouvent en joignant les extrémités contraignantes des barres 1 et 3, puis 1 et 5 :

$$\frac{3{,}45-2{,}27}{1100-440}\le s\le\frac{4{,}84-2{,}27}{1600-520}.$$

Cela donne de $1{,}788\times10^{-3}$ à $2{,}380\times10^{-3}\ \mathrm{V\,s\,rad^{-1}}$ environ. Le frottement passif impose en outre $s\ge K_e=1{,}9\times10^{-3}\ \mathrm{V\,s\,rad^{-1}}$. Sur cet intervalle physique, le seuil minimal vaut environ $1{,}033\ \mathrm V$, le maximal $1{,}434\ \mathrm V$. Avec $r$ défini en Q23, les encadrements numériques arrondis sont

$$\boxed{\frac{1{,}96\times10^{-3}}{r}\lesssim\frac{C_0}{\mathrm{N\,m}}\lesssim\frac{2{,}73\times10^{-3}}{r}}$$

$$\boxed{0\le\frac{f}{\mathrm{N\,m\,s\,rad^{-1}}}\lesssim\frac{9{,}12\times10^{-7}}{r}}$$

**Un frottement visqueux nul reste compatible avec la dispersion indiquée.**

## Partie III — Choix et réglage du correcteur permettant de « gérer le mouvement de l’optique »

### Q26
#### Solution

Algorigramme, pour $U_{ce}\le U_{cs}$ dans les notations de la figure 15 :

```text
Début → Lire E
        E < Uce ?
          oui → S ← E − Uce → Sortie
          non → E > Ucs ?
                  oui → S ← E − Ucs → Sortie
                  non → S ← 0       → Sortie
Sortie → Renvoyer S → Fin
```

### Q27
#### Solution

Avec l’inductance négligée sur le schéma-bloc, le couple accélérateur hors frottement fluide est

$$C_m-C_0=\frac{K_T}{R_m}\left(u_m-K_e\omega_m-\frac{R_m}{K_T}C_0\right).$$

La perturbation reportée à l’entrée est donc une tension :

$$\boxed{K_0=\frac{R_m}{K_T}}$$

$$\boxed{U_{ce}=K_0 C_0=u\simeq1{,}40\ \mathrm V}$$

C’est la **valeur positive du seuil de démarrage** utilisée ensuite. Pour une bande morte symétrique, les bornes algébriques sont $-1{,}4$ et $+1{,}4\ \mathrm V$ ; il ne faut pas confondre le module du seuil et la borne inférieure de la figure 15.

### Q28
#### Solution

Soit $L_0$ la FTBO pour $C=1$, et $g(\omega)=20\log_{10}|L_0(j\omega)|$ le gain **signé** en dB. À la pulsation $\omega_{mp}$ de phase $-135^\circ$, le réglage approché demandé est

$$\boxed{K_p\simeq10^{-g(\omega_{mp})/20}}$$

$$\boxed{K_i=K_p\,\omega_{mp}/10}$$

Dans l’égalité de l’énoncé $20\log_{10}K_p=G_{mp}$, $G_{mp}$ doit désigner le **gain à ajouter**, donc $-g(\omega_{mp})$. La figure 18 extraite ne livre ni $\omega_{mp}$ ni l’ordonnée de gain correspondante.

Ce réglage n’impose pas exactement $45^\circ$. À $\omega_{mp}$, le facteur intégral du PI apporte encore $-\arctan(0{,}1)\simeq-5{,}71^\circ$. Si la coupure est placée là, la marge est d’environ **$39{,}3^\circ$**. Pour une marge exacte de $45^\circ$ en plaçant le zéro une décennie sous la **véritable** coupure $\omega_c$, il faut lire la phase non corrigée $-129{,}29^\circ$, puis prendre

$$\boxed{K_p=\frac{10^{-g(\omega_c)/20}}{\sqrt{1{,}01}}}$$

et $K_i=K_p\omega_c/10$. La marge doit ensuite être vérifiée au passage à 0 dB de la boucle corrigée.

### Q29
#### Solution

Pour un échelon unitaire positif et $K_i>0$, tant que le moteur reste immobile,

$$t_d=\max\left(0,\frac{1{,}4/K_a-K_p}{K_i}\right),$$

sous réserve que la tension disponible permette de franchir le seuil. Il faut donc **augmenter $K_p$** pour diminuer le retard au décollage. Un gain excessif pousse la commande en saturation, réduit la réserve de stabilité et peut provoquer un dépassement ; accroître encore la tension *demandée* n’accroît pas la tension *délivrée* en saturation.

### Q30
#### Solution

- **Communication.** La résolution de travail de $5\ \mu\mathrm m$ est inférieure à $100\ \mu\mathrm m$. Le temps d’échange continu est inférieur à $0{,}5\ \mathrm{ms}$ (Q6).
- **Précision.** Pour le pas de $+1$ mm de 1 à 2 mm, la cote $1{,}994$ mm du volet réel, interprétée comme position finale, donne un défaut de **$6\ \mu\mathrm m$**. Cela représente **$0{,}6\,\%$ de l’échelon**, ou $0{,}3\,\%$ de la position finale demandée. Aucune des deux normalisations ne valide $0{,}1\,\%$ (partie III), ni $0{,}01\,\%$ (figure 6). Le PI idéal en boucle linéaire stable annule en revanche l’erreur permanente due à une perturbation constante.
- **Rapidité et dépassement.** Pour la consigne, la bande à 5 % du pas est $[1{,}95;2{,}05]$ mm. Il faut dater l’entrée **définitive** dans la bande depuis le front de consigne et relever le maximum de la réponse. Si le front et l’établissement sont tous deux dans la fenêtre $[0{,}4;0{,}9]$ s, le temps de réponse est au plus $0{,}5$ s, compatible avec $0{,}6$ s. Les traits manquants ne permettent pas de certifier ces instants ni l’absence de dépassement.
- **Marge de phase.** La cible est $45^\circ$ au minimum dans la partie III. La marge effective est à lire sur la figure 19 pour le modèle linéaire ; ni cette lecture ni une validation harmonique du système non linéaire ne résultent de l’extraction.
- **Hypothèses et écarts.** Courroie sans glissement, mécanisme rigide, pesanteur négligée, inerties limitées à celles indiquées ; frottements ramenés à l’arbre moteur. Le schéma de réglage néglige $L_m$ ; la bande morte et la saturation sont retirées pour le Bode. Les dispersions de frottement, le jeu éventuel, la quantification du codeur et la saturation peuvent éloigner l’essai du modèle.
- **Identification.** Le rotor bloqué donne $R_m,L_m$ ; les régimes permanents donnent $K_e$, puis $K_T$ par conversion de puissance, ainsi que $C_0,f$ en utilisant $R_m$. L’inertie $J$ a été **exprimée** en Q8 ; elle pourrait être identifiée sur un transitoire de vitesse, pas sur les seuls plateaux de la figure 13.

## Bilan

Le codeur absolu sert au repérage initial, le codeur incrémental à la mesure fine. Le mécanisme possède une seule mobilité utile ; quatre contraintes redondantes peuvent être supprimées. Les essais permanents établissent un seuil de commande voisin de **1,4 V** beaucoup plus sûrement qu’ils ne déterminent le frottement visqueux. Le PI doit franchir ce seuil sans saturer durablement ni compromettre la marge de phase. **Un réglage sur le seul Bode linéaire ne valide pas les performances temporelles de l’autofocus réel.**
