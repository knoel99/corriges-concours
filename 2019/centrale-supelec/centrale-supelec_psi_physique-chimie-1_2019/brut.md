# Centrale-Supélec PSI — Physique-chimie 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures, calculatrices autorisées, comporte 42 questions. Elle étudie successivement le mélange de deux arrivées d'eau, l'humidité de l'air et sa mesure, la formation de buée sur un miroir, puis la conversion d'énergie dans une station de charge par induction. Les valeurs de pression de vapeur saturante utilisées ci-dessous sont les valeurs usuelles arrondies pour l'eau ; le tracé de la figure 3 n'est pas conservé dans l'extraction.

## Partie I — Arrivée d'eau

### Q1
#### Solution

Un litre d'eau a une masse voisine de $1\,\mathrm{kg}$. Les quatre propositions correspondent respectivement à $0{,}12$, $1{,}2$, $12$ et $120\,\mathrm{L\,min^{-1}}$. **Réponse c : $D_s=2{,}0\times10^2\,\mathrm{g\,s^{-1}}$.** On remplit alors un récipient d'un litre en cinq secondes, contre cinquante secondes pour la proposition b et une demi-seconde pour la proposition d.

### Q2
#### Solution

La masse d'eau contenue dans le mitigeur est constante en régime stationnaire. La conservation de la masse donne

$$\boxed{D_s=D_C+D_F}$$

### Q3
#### Solution

La faible surface d'échange du corps du mitigeur avec l'air et le renouvellement rapide de l'eau rendent l'échange avec l'air négligeable devant les puissances thermiques mises en jeu par le mélange. En particulier, à débit normal, $D_sc_e$ est de l'ordre de $840\,\mathrm{W\,K^{-1}}$. **On traite le mélangeur comme adiabatique**, sans supposer l'air et l'eau à la même température.

### Q4
#### Solution

On prend pour volume de contrôle l'intérieur du mitigeur. Le premier principe en régime stationnaire égalise la différence des flux sortant et entrant d'enthalpie totale à la somme de la puissance thermique reçue et de la puissance mécanique utile reçue. La première est négligée ; la seconde est nulle, faute d'organe moteur. Les travaux des forces de pression aux ouvertures sont inclus dans l'enthalpie.

Les variations d'énergie cinétique et d'énergie potentielle massiques étant négligeables, le flux sortant est $D_sh_s$ et les deux flux entrants sont $D_Ch_C$ et $D_Fh_F$. Ainsi,

$$\boxed{D_sh_s=D_Ch_C+D_Fh_F}$$

### Q5
#### Solution

Pour l'eau liquide, en négligeant l'effet des différences de pression sur l'enthalpie, $h=h_*+c_e(T-T_*)$. Les termes de référence s'éliminent par le bilan de masse. Il reste

$$\boxed{T_s=\frac{D_CT_C+D_FT_F}{D_C+D_F}}$$

### Q6
#### Solution

La fraction massique d'eau chaude du réglage initial est

$$\frac{D_C}{D_s}=\frac{42-18}{50-18}=0{,}75.$$

Cette fraction ne change pas si l'on relève simplement la manette. Lorsque l'eau à $70\,^\circ\mathrm C$ atteint le mitigeur, la température de sortie vaut

$$\boxed{T_s=0{,}75\times70+0{,}25\times18=57\,^\circ\mathrm C}$$

**Oui, il y a un risque de brûlure**, notamment pour un enfant. Les données ne fixent pas un temps de brûlure précis à $57\,^\circ\mathrm C$.

### Q7
#### Solution

Une hausse de la température du mélange dilate la cire. Pour que la régulation s'oppose à cette hausse, le tiroir doit alors **réduire la section de passage de l'eau chaude** et augmenter la proportion d'eau froide. L'entrée chaude est donc celle que le mouvement de dilatation tend à obturer. Les sièges et le tiroir ne sont pas visibles dans le texte de la figure 2 : les seuls repères 1 et 2 ne permettent pas d'attribuer le numéro.

## Partie II — L'air humide

### II.A — Grandeurs caractérisant un air humide

### Q8
#### Solution

Pour chaque constituant du mélange idéal, $m_j=M_jp_jV/(RT)$. La pression partielle de l'air sec est $p-p_v$. Le quotient des masses donne

$$\boxed{x=d\,\frac{p_v}{p-p_v}}$$

où $d=M_e/M_{\rm as}\simeq0{,}621$.

### Q9
#### Solution

À température fixée, $x$ croît avec $p_v$ et atteint sa valeur maximale à saturation. Avec $p_{\rm sat}(20\,^\circ\mathrm C)\simeq2{,}34\,\mathrm{kPa}$ et $p=101{,}3\,\mathrm{kPa}$,

$$\boxed{x_{\rm sat}(20\,^\circ\mathrm C)=d\,\frac{p_{\rm sat}}{p-p_{\rm sat}}\simeq 14{,}7\,\mathrm{g\,kg^{-1}}\ \text{d'air sec}}$$

### Q10
#### Solution

À $18\,^\circ\mathrm C$, $p_{\rm sat}\simeq2{,}06\,\mathrm{kPa}$. La masse initiale de vapeur est

$$m_{v,i}=\frac{0{,}50\,p_{\rm sat}(18\,^\circ\mathrm C)VM_e}{R(291{,}15\,\mathrm K)}\simeq0{,}307\,\mathrm{kg}.$$

À $16\,^\circ\mathrm C$, $p_{\rm sat}\simeq1{,}82\,\mathrm{kPa}$ ; les $40\,\mathrm{m^3}$ ne peuvent contenir à l'état de vapeur que

$$m_{v,\max}=\frac{p_{\rm sat}(16\,^\circ\mathrm C)VM_e}{R(289{,}15\,\mathrm K)}\simeq0{,}545\,\mathrm{kg}.$$

La marge est donc d'environ $0{,}24\,\mathrm{kg}$. En dix heures, même au débit minimal de $30\,\mathrm{g\,h^{-1}}$, l'occupant produit $0{,}30\,\mathrm{kg}$ d'eau. **Il y a condensation** : dans ce modèle sans renouvellement d'air, il y a au moins environ $60\,\mathrm g$ d'eau en excès au lever.

### Q11
#### Solution

L'air introduit est saturé à $10\,^\circ\mathrm C$. Son réchauffement sans apport d'eau conserve sa composition ; à pression totale constante, sa pression partielle de vapeur reste donc $p_{\rm sat}(10\,^\circ\mathrm C)$. D'où

$$\boxed{HR_f=\frac{p_{\rm sat}(10\,^\circ\mathrm C)}{p_{\rm sat}(20\,^\circ\mathrm C)}\simeq\frac{1{,}23}{2{,}34}\simeq53\,\%}$$

**L'aération est efficace même quand l'air extérieur froid est saturé.**

### II.B — Étude d'un hygromètre : le psychromètre

**II.B.1) Étude du thermomètre humide**

### Q12
#### Solution

Posons $D=D_{m,\rm as}$ et $x_2=x_{\rm sat}(T_h)$. À $t$, le système fermé occupe le volume de contrôle. À $t+\mathrm dt$, il comprend le contenu de ce volume, moins la tranche entrée, plus la tranche sortie. La masse de vapeur dans le volume de contrôle est stationnaire. Dans le système fermé, sa variation est donc $D(x_2-x_1)\,\mathrm dt$. Cette augmentation est l'opposé de la variation de masse liquide du tissu :

$$\boxed{\dot m_{\rm ev}=D_{m,\rm as}\big[x_{\rm sat}(T_h)-x_1\big]}$$

### Q13
#### Solution

Le système fermé évolue à pression uniforme et constante, sans autre travail que celui de pression, sans transfert thermique et à variations d'énergies cinétique et potentielle négligeables. Son enthalpie est donc conservée. Le gaz dans le volume de contrôle est stationnaire, mais la réserve de liquide à $T_h$ diminue. En divisant le bilan d'enthalpie par $D\,\mathrm dt$, on obtient

$$0=h_{\rm as}(T_h)-h_{\rm as}(T_1)+x_2h_v(T_h)-x_1h_v(T_1)-(x_2-x_1)h_\ell(T_h).$$

La différence $h_v(T_h)-h_\ell(T_h)$ vaut $L_v(T_h)$. Les différences d'enthalpie d'un même gaz sont données par sa capacité thermique à pression constante. Il vient

$$(c_{p,\rm as}+x_1c_{p,v})(T_1-T_h)=(x_2-x_1)L_v(T_h),$$

puis

$$\boxed{x_1=\frac{x_{\rm sat}(T_h)L_v(T_h)+c_{p,\rm as}(T_h-T_1)}{L_v(T_h)+c_{p,v}(T_1-T_h)}}$$

### Q14
#### Solution

Pour un écart de quelques kelvins, $c_{p,v}(T_1-T_h)$ est de l'ordre de $10^4\,\mathrm{J\,kg^{-1}}$, contre environ $2{,}5\times10^6\,\mathrm{J\,kg^{-1}}$ pour $L_v$. On néglige le premier terme devant le second au dénominateur. Au numérateur, $L_v$ est multiplié par une humidité de l'ordre de $10^{-2}$ : il faut garder les deux termes. Ainsi,

$$\boxed{x_1\simeq x_{\rm sat}(T_h)-A(T_1-T_h)}$$

avec

$$\boxed{A=\frac{c_{p,\rm as}}{L_v(T_h)}\simeq4{,}1\times10^{-4}\,\mathrm{K^{-1}}}$$

### Q15
#### Solution

À $T_h=288{,}15\,\mathrm K$, la loi fournie donne $L_v\simeq2{,}47\times10^6\,\mathrm{J\,kg^{-1}}$. On en déduit

$$\gamma=\frac{c_{p,\rm as}p}{dL_v(T_h)}\simeq66\,\mathrm{Pa\,K^{-1}}.$$

Avec $p_{\rm sat}(15\,^\circ\mathrm C)\simeq1{,}70\,\mathrm{kPa}$,

$$\boxed{HR=\frac{p_{\rm sat}(T_h)-\gamma(T_1-T_h)}{p_{\rm sat}(T_1)}\simeq0{,}59}$$

L'humidité relative est d'environ **59 %**.

### Q16
#### Solution

Sur la figure A, tracer la verticale de température sèche $20\,^\circ\mathrm C$. Depuis le point saturé à $15\,^\circ\mathrm C$, suivre la droite de température humide $15\,^\circ\mathrm C$ jusqu'à cette verticale. Marquer l'intersection : son ordonnée attendue est environ $8{,}5\,\mathrm g$ de vapeur par kilogramme d'air sec. **Le point doit se situer près de la courbe $60\,\%$, du côté des humidités inférieures**, ce qui est compatible avec Q15. L'extraction ne permet pas une lecture indépendante des courbes.

## Partie III — Miroir antibuée

### Q17
#### Solution

On se place en régime stationnaire de conduction plane, sans source interne ni effets de bord. Le profil de température est affine. En orientant la puissance de l'intérieur vers l'extérieur et en posant $\delta T=T_{\rm paroi,int}-T_{\rm paroi,ext}$, la loi de Fourier donne

$$\boxed{P_{\rm th}=\lambda_1 LH\,\frac{\delta T}{e_1}}$$

### Q18
#### Solution

La surface traversée normalement est $S_1=LH=6{,}0\,\mathrm{m^2}$. Par définition, $\delta T=R_{c,1}P_{\rm th}$, donc

$$\boxed{R_{c,1}=\frac{e_1}{\lambda_1S_1}\simeq4{,}9\times10^{-2}\,\mathrm{K\,W^{-1}}}$$

### Q19
#### Solution

À l'extérieur, le vent renouvelle l'air au contact du mur et amincit la couche limite thermique. À écart de température identique, le flux échangé est alors plus important que dans l'air intérieur généralement plus calme. **Cela explique $h_e>h_i$.**

### Q20
#### Solution

La loi de Newton donne une puissance $hS_1\Delta T$ dans le sens chaud-froid. Ainsi,

$$\boxed{R_i=\frac{1}{h_iS_1}\simeq0{,}033\,\mathrm{K\,W^{-1}}}$$

$$\boxed{R_e=\frac{1}{h_eS_1}\simeq0{,}0083\,\mathrm{K\,W^{-1}}}$$

### Q21
#### Solution

Le même débit thermique traverse les trois résistances en série :

$$P_{\rm th}=\frac{T_i-T_e}{R_i+R_{c,1}+R_e}.$$

Entre l'air extérieur et la surface intérieure, l'écart de température est $(R_e+R_{c,1})P_{\rm th}$. Il en résulte

$$\boxed{T_{s,i}=T_e+\alpha(T_i-T_e)}$$

avec

$$\boxed{\alpha=\frac{e_1/\lambda_1+1/h_e}{1/h_i+e_1/\lambda_1+1/h_e}}$$

### Q22
#### Solution

Le rapport précédent vaut $\alpha\simeq0{,}632$. Par conséquent,

$$\boxed{T_{s,i}\simeq5{,}0+0{,}632(20-5{,}0)\simeq14{,}5\,^\circ\mathrm C}$$

### Q23
#### Solution

Dans la zone du miroir, on ajoute la résistance de conduction de l'épaisseur $e_2$. En négligeant la résistance de contact, la température de la face visible est

$$T_s=T_i-(T_i-T_e)\frac{1/h_i}{1/h_i+e_2/\lambda_2+e_1/\lambda_1+1/h_e}\simeq14{,}5\,^\circ\mathrm C.$$

La pression partielle initiale est $0{,}50\,p_{\rm sat}(20\,^\circ\mathrm C)\simeq1{,}17\,\mathrm{kPa}$, inférieure à $p_{\rm sat}(T_s)\simeq1{,}65\,\mathrm{kPa}$. Autrement dit, le point de rosée est d'environ $9{,}3\,^\circ\mathrm C$, inférieur à $T_s$. **Il n'y a pas de buée avant la douche.**

### Q24
#### Solution

On suppose l'air homogène, à $T_i$ constant, la température du miroir inchangée et la vapeur produite retenue dans la pièce, sans autre puits avant le seuil. La buée commence lorsque $p_v=p_{\rm sat}(T_s)$, soit vers $71\,\%$ d'humidité relative dans la pièce. La masse de vapeur à ajouter est

$$\Delta m_v=\frac{M_eV}{RT_i}\big[p_{\rm sat}(T_s)-0{,}50\,p_{\rm sat}(T_i)\big]\simeq53\,\mathrm g,$$

où $T_i=293{,}15\,\mathrm K$ dans la loi des gaz parfaits. La durée est $\Delta m_v/\dot m_v$, soit environ $64\,\mathrm s$ à $3000\,\mathrm{g\,h^{-1}}$ et $128\,\mathrm s$ à $1500\,\mathrm{g\,h^{-1}}$. **La buée peut apparaître dès une minute environ ; le seuil est atteint même au débit minimal après environ $2{,}1$ minutes.**

### Q25
#### Solution

Le bon schéma est celui qui **injecte un courant thermique au nœud de la face arrière** du miroir. En notant $T_f$ la température du film, il se recopie ainsi :

```text
Te ── Ra ── ● Tf ── Rb ── Ts ── Rc ── Ti
            ↑
            P0
```

La puissance injectée se partage entre l'extérieur et la pièce. En conduction plane sur $S_m=0{,}25\,\mathrm{m^2}$, on a

$$\boxed{R_a=\frac{1}{S_m}\left(\frac{e_1}{\lambda_1}+\frac{1}{h_e}\right)}$$

$$\boxed{R_b=\frac{e_2}{\lambda_2S_m}}$$

$$\boxed{R_c=\frac{1}{h_iS_m}}$$

La topologie détermine le choix, même si les symboles permettant de lire la lettre de la figure 7 ont disparu de l'extraction.

### Q26
#### Solution

Le point de rosée maximal est $T_i$, atteint à $HR=100\,\%$. À la limite $T_s=T_i$, il n'y a aucune puissance échangée avec l'air intérieur. Le flux dans le miroir est donc nul et $T_f=T_s$. Toute la puissance du film part vers l'extérieur, d'où

$$\boxed{\mathcal P_{0,\min}=\frac{T_i-T_e}{R_a}=\frac{S_m(T_i-T_e)}{e_1/\lambda_1+1/h_e}\simeq11\,\mathrm W}$$

### Q27
#### Solution

**Oui, en régime stationnaire** : les $50\,\mathrm W$ annoncés sur la surface du miroir dépassent les $11\,\mathrm W$ requis, pour les températures et coefficients d'échange considérés.

### Q28
#### Solution

Le câblage suggéré par les trois collecteurs utilise les deux barres de demi-longueur comme bornes et la barre entière comme liaison commune. On a alors deux groupes en série, chacun de 19 bandes identiques en parallèle. Si $R_p$ est la résistance d'une piste,

$$R_{\rm eq}=\frac{2R_p}{19}.$$

Or $R_{\rm eq}=U_{\rm eff}^2/\mathcal P\simeq1{,}06\,\mathrm{k\Omega}$, donc $R_p\simeq10{,}1\,\mathrm{k\Omega}$. La conduction suivant la longueur $L$ donne

$$\boxed{\sigma_{\rm encre}=\frac{L}{R_p\ell e}\simeq5{,}0\times10^1\,\mathrm{S\,m^{-1}}}$$

C'est environ **un million de fois moins que pour le cuivre** ($6\times10^7\,\mathrm{S\,m^{-1}}$). L'identification des deux bornes aux demi-barres est la connexion à vérifier sur le zoom original.

### Q29
#### Solution

À géométrie inchangée, une conductivité supérieure diminuerait $R_{\rm eq}$. À tension imposée, le courant et la puissance $U_{\rm eff}^2/R_{\rm eq}$ **augmenteraient excessivement**. Il faudrait, pour conserver $50\,\mathrm W$, des pistes beaucoup plus longues ou de section beaucoup plus faible, ou une autre tension d'alimentation.

## Partie IV — Station de charge d'une brosse à dents électrique

### IV.A — Conversion alternatif BF-continu

### Q30
#### Solution

Pour une tension sinusoïdale,

$$\boxed{E=\sqrt{2}\,U_{\rm eff}=230\sqrt{2}\,\mathrm V\simeq325\,\mathrm V}$$

### Q31
#### Solution

Soient $A,B$ les bornes alternatives, $P$ le pôle positif de $s_1$, $N$ son pôle négatif. **Les cathodes des deux diodes venant de $A,B$ se rejoignent en $P$ ; les anodes des deux autres se rejoignent en $N$.** Voici le placement, avec le bras de $A$ repéré $D_1,D_3$ et celui de $B$ repéré $D_2,D_4$ :

| Diode | Anode | Cathode |
|---|---|---|
| $D_1$ | $A$ | $P$ |
| $D_2$ | $B$ | $P$ |
| $D_3$ | $N$ | $A$ |
| $D_4$ | $N$ | $B$ |

Quand $V_A>V_B$, le courant emprunte $D_1$ puis, après la charge, $D_4$ ; dans l'autre alternance, il emprunte $D_2$ et $D_3$. Ainsi $\boxed{s_1(t)=|e(t)|}$ dans le modèle du signal redressé.

### Q32
#### Solution

Sur une demi-période du secteur, en posant $\theta=\omega t$, le signal vaut $E\sin\theta$. Il faut ajouter à l'abscisse $f/f_1=0$ une raie de hauteur

$$\boxed{\langle s_1\rangle=\frac{1}{\pi}\int_0^\pi E\sin\theta\,\mathrm d\theta=\frac{2E}{\pi}\simeq207\,\mathrm V}$$

### Q33
#### Solution

Les deux alternances redressées sont identiques. La période est divisée par deux, d'où

$$\boxed{f_1=2f_{\rm secteur}=100\,\mathrm{Hz}}$$

### Q34
#### Solution

On étudie la réponse périodique forcée de la cellule idéale $L$ série, $C$ en dérivation, attaquée par $s_1$, sans charge spécifiée. Son gain complexe est $H(j\Omega)=1/(1-LC\Omega^2)$. Posons $k=LC(2\pi f_1)^2>1$. La moyenne est conservée. Le fondamental du signal redressé a pour amplitude $b_1=4E/(3\pi)$ ; en ne retenant que lui dans l'ondulation, on trouve

$$\tau_o\simeq\frac{2b_1}{(k-1)\langle s_1\rangle}=\frac{4}{3(k-1)}.$$

Le dimensionnement au premier harmonique donne donc

$$C>\frac{1+4/(3\times0{,}05)}{L(2\pi f_1)^2}\simeq0{,}70\,\mathrm{mF}.$$

On prend une marge. En effet, les amplitudes d'entrée $b_n=4E/[\pi(4n^2-1)]$ pour $n\ge2$ ont pour somme $\langle s_1\rangle/3$, et leurs gains sont au plus $1/(4k-1)$. Par majoration du crête à crête,

$$\tau_o\leq\frac{4}{3(k-1)}+\frac{2}{3(4k-1)}.$$

**Par exemple, $C=820\,\mathrm{\mu F}$ convient** : avec $L=100\,\mathrm{mH}$, $k\simeq32{,}4$ et ce majorant vaut $4{,}8\,\%$.

### IV.B — Conversion continu-alternatif HF

### Q35
#### Solution

On prend le rail supérieur au potentiel positif et $u_1=V_{\rm gauche}-V_{\rm droite}$ aux bornes de la charge. La tension continue du pont est notée $E_0$ comme sur la figure D.

| Intervalle | $K_1$ | $K_2$ | $K_3$ | $K_4$ | $u_1$ |
|---|---|---|---|---|---|
| $0<t<T_0/2$ | fermé | ouvert | ouvert | fermé | $+E_0$ |
| $T_0/2<t<T_0$ | ouvert | fermé | fermé | ouvert | $-E_0$ |

**Les deux diagonales conduisent alternativement**, sans fermer simultanément les deux interrupteurs d'un même bras.

### Q36
#### Solution

Avec le courant orienté de gauche à droite, la loi des mailles dans la charge série donne

$$\boxed{L\frac{\mathrm di}{\mathrm dt}+ri=u_1(t)}$$

Le second membre vaut $+E_0$ durant la première demi-période, $-E_0$ durant la seconde. Le courant est continu aux commutations.

### Q37
#### Solution

En régime périodique établi, l'antisymétrie de la commande entraîne $i(t+T_0/2)=-i(t)$. Le courant part de $-i_{\max}$ et atteint $+i_{\max}$ après la première demi-période. La solution de Q36 donne, avec $\alpha=\exp[-rT_0/(2L)]$,

$$i_{\max}=\frac{E_0}{r}+\left(-i_{\max}-\frac{E_0}{r}\right)\alpha.$$

Ainsi, en notant $E=E_0$ la tension continue désignée dans cette question,

$$\boxed{i_{\max}=\frac{E}{r}\,\frac{1-\alpha}{1+\alpha}}$$

### Q38
#### Solution

Posons $\theta=t/T_0$, $j=ri/E_0$ et $a=(1-e^{-2})/(1+e^{-2})\simeq0{,}762$. Pour $L/r=T_0/4$, la tension normalisée est un créneau de niveaux $+1,-1$. Le courant normalisé est périodique, avec

$$j(\theta)=\begin{cases}
1-(1+a)e^{-4\theta} & 0\leq\theta<1/2,\\
-1+(1+a)e^{-4(\theta-1/2)} & 1/2\leq\theta<1.
\end{cases}$$

Tracé commun : trait pour $u_1/E_0$, points pour $ri/E_0$.

```text
 1,00 ┌───────────────┐               ┌
 0,75 │            ••••               │
 0,50 │        ••••   │•              │
 0,25 │     •••       │ ••            │
 0,00 │   ••          │   ••          │
-0,25 │ ••            │     •••       │
-0,50 │•              │        ••••   │
-0,75 •               │            ••••
-1,00 ┘               └───────────────┘
      0              1/2              1   t/T0
```

### Q39
#### Solution

Le transfert tension-courant est celui d'un passe-bas de pulsation de coupure $r/L$. Si la coupure est très au-dessus du fondamental, le courant reste proche d'un créneau. Très au-dessous, le fondamental lui-même est fortement atténué par rapport au gain statique. Un compromis est

$$\boxed{\frac rL\ \text{de l'ordre de}\ 2\pi f_0}$$

Le fondamental est alors transmis avec une atténuation modérée et les harmoniques impairs à partir du rang 3 sont davantage atténués.

### IV.C — Couplage par induction

### Q40
#### Solution

La charge stockée est $\eta I_{\rm ch}t$. Pour stocker $2{,}0\,\mathrm{Ah}$, il faut donc

$$\boxed{t=\frac{2{,}0\,\mathrm{Ah}}{0{,}70\times0{,}200\,\mathrm A}\simeq14\,\mathrm h}$$

### Q41
#### Solution

Si $n$ périodes du signal occupent $m$ divisions horizontales, la base de temps donne

$$\boxed{f_0=\frac{n}{m\times25\,\mathrm{\mu s}}=\frac{n}{m}\,40\,\mathrm{kHz}}$$

Le tracé de la figure 10 n'est pas visible ; le rapport $n/m$, et donc la fréquence numérique mesurée, ne peuvent être lus. D'après la loi de Faraday, à amplitude de flux et nombre de spires donnés, **augmenter la fréquence augmente la tension induite**. On peut ainsi obtenir une tension utile avec des bobines compactes, sans contact électrique.

### Q42
#### Solution

À $f=1\,\mathrm{MHz}$, dans le cuivre,

$$\boxed{\delta=\frac{1}{\sqrt{\mu_0\sigma\pi f}}\simeq6{,}5\times10^{-5}\,\mathrm m=65\,\mathrm{\mu m}}$$

Le rayon du fil vaut $110\,\mathrm{\mu m}$ : l'épaisseur de peau lui est inférieure. Le courant utilise moins uniformément la section du fil. **La résistance en alternatif et les pertes Joule à courant efficace donné augmentent** ; il n'est donc pas avantageux d'augmenter indéfiniment la fréquence.

## Bilan

Le débit total et le débit d'enthalpie déterminent la température du mélange. Pour la buée, c'est la comparaison entre la pression de vapeur de la pièce et la pression de saturation **à la température de surface** qui est décisive : le film doit fournir environ $11\,\mathrm W$ dans les conditions étudiées. Enfin, le redresseur double la fréquence de l'ondulation, tandis que l'onduleur fixe une nouvelle fréquence dont le choix concilie tension induite, forme du courant et pertes dans les conducteurs.
