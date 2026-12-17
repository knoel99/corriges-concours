# Mines-Ponts PSI — Physique 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c36605382ec750243199fc4c3f53e51e2ee96067#diff-19438b097a011c23943fa9196dc09ce675fdb25ea8c2089b52a4ff2d0b4f551e) |

## Présentation du sujet

L'épreuve comporte 24 questions en 3 heures, sans calculatrice. La première partie étudie le transport d'un signal électrique sur une ligne, ses pertes et sa réflexion sur une charge. La seconde explique comment une onde radio peut atteindre un récepteur situé au-delà de l'horizon, puis établit la loi de dispersion du plasma ionosphérique.

On adopte la convention temporelle $e^{i\omega t}$, avec $i^2=-1$. Les grandeurs complexes sont soulignées ; les tensions et champs réels en sont les parties réelles.

## Partie I — Le fil du télégraphe

### Q1
#### Solution

Avec $b$ symboles binaires par caractère, on dispose de $2^b$ mots différents. Les 32 lettres épuisent déjà les mots de 5 bits. Avec les 10 chiffres, l'espace et quelques signes de ponctuation, le nombre de caractères est supérieur à 32 et ne dépasse pas 64. Il faut donc **6 bits par caractère en codage de longueur fixe**.

Estimons une page à 40 lignes de 60 caractères en moyenne, espaces compris, soit $N\simeq 2\,400$ caractères. À 3 symboles par seconde, la durée est

$$T=\frac{6N}{3\,\mathrm{s^{-1}}}\simeq 4{,}8\times10^3\,\mathrm{s}.$$

Il faut **environ 1 h 20 min**. C'est une estimation pour le codage proposé, non un calcul de durée en Morse réel, dont les mots sont de longueurs variables.

## I.A — Transmission par une ligne bifilaire

### Q2
#### Solution

Dans la convention de la figure 1, $ui$ est la puissance transportée vers $+z$. Les équations du sujet s'écrivent

$$\begin{aligned}
-\partial_z u&=\frac{R_0}{\chi_0}\partial_t i+\frac{R_0}{\ell_0}i,\\
-\partial_z i&=\frac{1}{R_0\chi_0}\partial_t u.
\end{aligned}$$

Les deux dérivées temporelles fixent les unités des coefficients $l=R_0/\chi_0$ et $c_\ell=1/(R_0\chi_0)$. Ce sont respectivement des $\mathrm{H\,m^{-1}}$ et des $\mathrm{F\,m^{-1}}$. Le terme proportionnel au courant impose que $r=R_0/\ell_0$ soit en $\Omega\,\mathrm{m^{-1}}$.

Les trois relations donnent

$$\begin{aligned}
R_0&=\sqrt{l/c_\ell},\\
\chi_0&=\frac{1}{\sqrt{lc_\ell}},\\
\ell_0&=\frac{R_0}{r}.
\end{aligned}$$

On utilise les relations $\mathrm{H/F}=\Omega^2$ et $\mathrm{H\,F}=\mathrm{s^2}$. Les unités usuelles sont **l'ohm pour $R_0$, le mètre par seconde pour $\chi_0$ et le mètre pour $\ell_0$**.

### Q3
#### Solution

**Oui, comme modèle effectif fil-terre.** Le fil assure l'aller du courant ; les prises de terre aux deux extrémités permettent le retour par le sol. La terre sert de référence à la tension du fil. La géométrie et les paramètres linéiques ne sont pas ceux de deux fils métalliques identiques, mais le circuit est bien fermé.

### Q4
#### Solution

On dérive la première équation par rapport à $z$ et on élimine $\partial_z i$ par la seconde :

$$\boxed{\partial_z^2 u=\frac{1}{\chi_0^2}\partial_t^2 u+\frac{1}{\chi_0\ell_0}\partial_t u.}$$

Pour une onde proportionnelle à $e^{i(\omega t-\underline k z)}$, de vecteur d'onde $\underline k\,\vec e_z$, la relation de dispersion est

$$\boxed{\underline k^2=\frac{\omega^2}{\chi_0^2}-i\frac{\omega}{\chi_0\ell_0}.}$$

### Q5
#### Solution

Le paramètre de faibles pertes est $\eta=\chi_0/(\omega\ell_0)\ll1$. Pour la propagation vers $+z$, on choisit la racine de partie réelle positive :

$$\begin{aligned}
\underline k&=\frac{\omega}{\chi_0}\sqrt{1-i\eta}\\
&\simeq\frac{\omega}{\chi_0}-\frac{i}{2\ell_0}.
\end{aligned}$$

Le courant a le même nombre d'onde que la tension, d'après les équations couplées. Leur vitesse de phase est donc

$$\boxed{v_\varphi=\frac{\omega}{\operatorname{Re}\underline k}\simeq \chi_0.}$$

**Il n'y a pas de dispersion au premier ordre** : cette vitesse est indépendante de la pulsation.

### Q6
#### Solution

L'amplitude complexe de tension est $\underline U(z)=U_0 e^{-i\underline k z}$ ; son module décroît comme $e^{-z/(2\ell_0)}$. La seconde équation de ligne donne

$$\underline I(z)=\frac{\omega}{R_0\chi_0\underline k}\,\underline U(z).$$

Au premier ordre, le rapport $\underline I/\underline U$ vaut $(1+i\eta/2)/R_0$. En prenant la moyenne du produit des grandeurs réelles, on obtient

$$\begin{aligned}
P_m(z)&=\frac12\operatorname{Re}\!\left(\underline U(z)\underline I(z)^*\right)\\
&\simeq\frac{U_0^2}{2R_0}e^{-z/\ell_0}.
\end{aligned}$$

**La longueur caractéristique d'atténuation de la puissance est $\ell_0$**, contre $2\ell_0$ pour l'amplitude.

## I.B — Câble coaxial

### Q7
#### Solution

La tranche comporte une inductance de boucle $l_u\,dz$ en série et une capacité $c_u\,dz$ entre l'âme et la tresse :

```text
âme     o────[ l_u dz ]────o────o
                           │
                       [ c_u dz ]
                           │
tresse  o──────────────────o────o
        z                    z + dz
```

La chute de tension est la tension inductive ; la différence entre courant entrant et courant sortant charge le condensateur. Après division par $dz$ et passage à la limite :

$$\begin{aligned}
-\partial_z u&=l_u\partial_t i,\\
-\partial_z i&=c_u\partial_t u.
\end{aligned}$$

En éliminant successivement le courant et la tension, on obtient la même équation pour $f=u$ et pour $f=i$.

$$\boxed{\partial_z^2 f=l_uc_u\,\partial_t^2 f.}$$

### Q8
#### Solution

La célérité est la vitesse de translation d'un profil d'onde sur la ligne sans pertes. Par identification à l'équation de d'Alembert :

$$\boxed{v=\frac{1}{\sqrt{l_uc_u}}\simeq 2{,}4\times10^8\,\mathrm{m\,s^{-1}}.}$$

Le temps de parcours par unité de longueur est

$$\frac{1}{v}=\sqrt{(0{,}32\times10^{-6})(53\times10^{-12})}\,\mathrm{s\,m^{-1}}\simeq4{,}1\,\mathrm{ns\,m^{-1}}.$$

La célérité est d'environ $0{,}81c$, inférieure à celle dans le vide, comme attendu pour un câble à isolant diélectrique. **Le résultat est proche du délai nominal de $4{,}0\,\mathrm{ns\,m^{-1}}$.**

### Q9
#### Solution

L'impédance caractéristique est le rapport tension sur courant d'une **onde progressive seule**, orientée vers $+z$. La loi de maille donne $k\underline U_+=\omega l_u\underline I_+$. Avec $k=\omega\sqrt{l_uc_u}$ :

$$\boxed{Z_0=\sqrt{\frac{l_u}{c_u}}\simeq78\,\Omega.}$$

Les $75\,\Omega$ annoncés diffèrent de cette valeur de quelques pour cent. **Les données nominales sont compatibles en bonne approximation, mais ne vérifient pas exactement le modèle idéal.**

### Q10
#### Solution

Pour $\underline u_+=\underline U_+e^{i(\omega t-kz)}$, l'onde de courant incidente est

$$\boxed{\underline i_+(z,t)=\frac{\underline U_+}{Z_0}e^{i(\omega t-kz)}.}$$

L'onde réfléchie se propage vers $-z$ ; sa dépendance spatiale est $e^{ikz}$ et son rapport courant sur tension vaut $-1/Z_0$. En $z=0$, la loi de la charge porte sur les sommes des tensions et des courants :

$$\underline U_++\underline U_-=\frac{\underline Z_e}{Z_0}(\underline U_+-\underline U_-).$$

En posant $\underline\Gamma=(\underline Z_e-Z_0)/(\underline Z_e+Z_0)$, on en déduit

$$\begin{aligned}
\underline u_-(z,t)&=\underline\Gamma\,\underline U_+e^{i(\omega t+kz)},\\
\underline i_-(z,t)&=-\frac{\underline\Gamma\,\underline U_+}{Z_0}e^{i(\omega t+kz)}.
\end{aligned}$$

### Q11
#### Solution

Pour une charge passive, posons $a=|\underline U_+|$ et $b=|\underline U_-|\le a$. Dans la décomposition usuelle par les extrema de tension, on prélève sur l'incidente, en phase avec elle, une onde d'amplitude $b$. Associée à la réfléchie, elle forme une onde stationnaire d'amplitude $U_s=2b$. Il reste une onde progressive d'amplitude $U_p=a-b$, minimum de l'enveloppe de tension. Ainsi,

$$\boxed{\rho=\frac{2|\underline Z_e-Z_0|}{|\underline Z_e+Z_0|-|\underline Z_e-Z_0|}.}$$

Ce rapport vaut $2|\underline\Gamma|/(1-|\underline\Gamma|)$, et non $|\underline\Gamma|$. Le choix de décomposition importe : si l'on fixait arbitrairement un nœud de la partie stationnaire en $z=0$, on obtiendrait plutôt $2|\underline\Gamma|/|1+\underline\Gamma|$. Dans tous les cas, **l'adaptation, $\rho=0$, équivaut à $\underline Z_e=Z_0$**. En réflexion totale, l'onde est entièrement stationnaire dans la décomposition usuelle.

### Q12
#### Solution

On ajoute au schéma de Q7 une résistance $r_u\,dz$ sur l'âme et une résistance $r'_u\,dz$ sur le retour par la tresse.

```text
âme     o──[ r_u dz ]──[ l_u dz ]──o────o
                                   │
                               [ c_u dz ]
                                   │
tresse  o───────[ r'_u dz ]────────o────o
        z                               z + dz
```

Le courant de boucle traverse les deux ; posons $r=r_u+r'_u$. La loi de maille devient $-\partial_z u=l_u\partial_t i+ri$ et la loi des nœuds est inchangée. Il vient

$$\boxed{\partial_z^2u=l_uc_u\partial_t^2u+rc_u\partial_tu.}$$

Pour $r/(\omega l_u)\ll1$, le nombre d'onde vers $+z$ vérifie

$$\begin{aligned}
\underline k^2&=\omega^2l_uc_u-i\omega rc_u,\\
\underline k&\simeq\omega\sqrt{l_uc_u}-i\frac{r}{2Z_0}.
\end{aligned}$$

Le module de la tension est multiplié par $e^{-z/L_A}$, où la distance de décroissance d'un facteur $e$ de l'**amplitude** vaut

$$\boxed{L_A=\frac{2Z_0}{r_u+r'_u}.}$$

### Q13
#### Solution

Avec l'impédance nominale et les résistances de la fiche :

$$L_A=\frac{2\times75}{8{,}5+3{,}6}\,\mathrm{km}\simeq12\,\mathrm{km}.$$

**Les pertes ainsi estimées sont faibles sur une liaison domestique.** Cette valeur ne s'extrapole pas au GHz : l'effet de peau réduit la section effectivement parcourue par le courant et augmente la résistance linéique. Les pertes dans le diélectrique peuvent aussi devenir importantes. C'est la longueur de liaison utilisable qui diminue ; il n'y a pas de coupure universelle du coaxial à 1 GHz.

### Q14
#### Solution

Les deux décodeurs étant adaptés, aucune onde ne revient de leurs extrémités. En revanche, au raccord, deux câbles de même impédance $Z_0$ en parallèle présentent $Z_0/2$ au câble amont. D'où le coefficient de réflexion en tension :

$$\Gamma_T=\frac{Z_0/2-Z_0}{Z_0/2+Z_0}=-\frac13.$$

L'onde réfléchie est donc

$$\boxed{u_r(z,t)=-\frac{U_0}{3}\cos(\omega t+kz).}$$

Son amplitude en module est $|U_0|/3$, avec inversion de signe au raccord. La continuité de la tension donne **$U'_0=2U_0/3$ dans chaque branche**. Si le second câble avait une autre impédance caractéristique $Z'_0$, il faudrait remplacer $Z_0/2$ par $Z_0Z'_0/(Z_0+Z'_0)$.

### Q15
#### Solution

**La position de la mesure est décisive.** En amont du raccord, $|\Gamma_T|=1/3$ donne $\rho=1$ dans la convention des extrema, au lieu de zéro. Entre le raccord et D, il n'y a pas d'onde réfléchie : **une mesure de $\rho$ côté D ne révèle rien**.

En revanche, pour une même onde incidente, la tension en D est multipliée par $2/3$ et la puissance reçue par $4/9$. **La baisse de niveau, d'environ $3{,}5\,\mathrm{dB}$, est détectable par comparaison à un niveau de référence.**

## Partie II — La télégraphie sans fil

## II.A — Échos ionosphériques

### Q16
#### Solution

Soit T le centre de la Terre. À la limite de visibilité, ER est tangent à la surface en R, donc perpendiculaire à TR.

```text
                    E
                  ╱ │
       .--------╱.  │
     .'       ╱   '.│ ER
    /       ╱       │
   |       T────────R
    \              /
     '.          .'
       '--------'
```

Comme $\mathrm{TE}=R_T+h$, le théorème de Pythagore donne

$$\boxed{d_{\max}=\sqrt{(R_T+h)^2-R_T^2}\simeq\sqrt{2R_T h}.}$$

Le trajet est dégagé pour $d<d_{\max}$, l'égalité correspondant au rayon rasant. Avec $h=0{,}18\,\mathrm{km}$, **$d_{\max}\simeq48\,\mathrm{km}$** : la liaison de $3\,500\,\mathrm{km}$ ne peut pas être directe.

### Q17
#### Solution

Prenons $+x$ dans le sens de la projection horizontale du rayon incident. Dans le vide, le vecteur d'onde a pour norme $\omega/c$ et fait l'angle $\theta$ avec $+z$. Le champ polarisé selon $y$, de phase nulle en O à $t=0$, est

$$\boxed{\underline{\vec E}_i(x,z,t)=E_0\vec e_y\exp\!\left[i\left(\omega t-\frac{\omega}{c}(x\sin\theta+z\cos\theta)\right)\right].}$$

### Q18
#### Solution

À l'interface fixe $z=H$, les champs doivent se raccorder pour tout $t$ et pour tout point $(x,y)$. Les facteurs de phase temporels et spatiaux tangentiels des ondes incidente, réfléchie et transmise sont donc les mêmes :

$$\begin{aligned}
\omega'&=\omega,\\
k'_x&=\frac{\omega}{c}\sin\theta,\\
k'_y&=0.
\end{aligned}$$

### Q19
#### Solution

La dispersion du plasma donne $c^2(k_z'^2+k_x'^2)=\omega^2-\omega_p^2$, d'où

$$\boxed{k_z'^2=\frac{\omega^2\cos^2\theta-\omega_p^2}{c^2}.}$$

Pour une incidence montante, $\cos\theta>0$. Si $\omega<\omega_\ell$, avec

$$\boxed{\omega_\ell=\frac{\omega_p}{\cos\theta},}$$

$k'_z$ est imaginaire pur. Le champ physique décroît avec $z$ dans le plasma : **il est évanescent, sans propagation dans la direction normale à l'interface**.

### Q20
#### Solution

Dans le modèle plan à un écho, on néglige l'altitude de l'émetteur devant $H$. L'égalité des angles avec la normale place la réflexion à mi-distance des deux stations.

```text
                point d'écho
                      ●
                    ╱ │ ╲
                  ╱   │ H ╲
                ╱     │     ╲
               E──────┴──────R  sol
                  d/2    d/2
```

On obtient alors

$$\cos\theta=\frac{H}{\sqrt{H^2+(d/2)^2}}\simeq0{,}10.$$

Avec $f_p\simeq1\,\mathrm{MHz}$, il vient

$$\boxed{f_\ell=\frac{f_p}{\cos\theta}\simeq10\,\mathrm{MHz}.}$$

**Un écho ionosphérique peut assurer la liaison transatlantique aux fréquences inférieures à cette limite**, malgré l'absence de visibilité directe. Au-dessus du seuil, une onde peut se propager dans le plasma : la réflexion n'est plus nécessairement totale.

## II.B — L'ionosphère

### Q21
#### Solution

Les ions sont supposés immobiles et les collisions négligées. En l'absence de champ magnétique imposé, la vitesse d'oscillation et le champ magnétique de l'onde sont tous deux du premier ordre en amplitude. La force magnétique est donc négligeable dans l'équation linéarisée non relativiste :

$$m_e\partial_t\vec v=-e\vec E.$$

En régime harmonique, $i\omega m_e\underline{\vec v}=-e\underline{\vec E}$. Comme $\underline{\vec J}=-ne\underline{\vec v}$, on obtient $\underline{\vec J}=\underline\gamma(\omega)\underline{\vec E}$ avec

$$\boxed{\underline\gamma(\omega)=-i\frac{ne^2}{m_e\omega}.}$$

C'est la **conductivité électrique complexe**, en $\mathrm{S\,m^{-1}}$, de dimension $M^{-1}L^{-3}T^3I^2$.

### Q22
#### Solution

Pour l'onde plane, $\partial_t$ équivaut à la multiplication par $i\omega$ et le rotationnel à $-i\vec k\times$. La neutralité et Maxwell-Gauss donnent $\vec k\cdot\underline{\vec E}=0$. Les équations de Maxwell-Faraday et de Maxwell-Ampère donnent

$$\begin{aligned}
\vec k\times\underline{\vec E}&=\omega\underline{\vec B},\\
-i\vec k\times\underline{\vec B}&=\mu_0\underline{\vec J}+\frac{i\omega}{c^2}\underline{\vec E}.
\end{aligned}$$

On remplace $\underline{\vec B}$ par son expression et $\underline{\vec J}$ par le résultat de Q21. Il vient

$$\vec k\times(\vec k\times\underline{\vec E})
=\left(\frac{\mu_0ne^2}{m_e}-\frac{\omega^2}{c^2}\right)\underline{\vec E}.$$

Dans un repère où $\vec k=k\vec e_z$, le champ transverse est dans le plan $xy$. Deux produits successifs par $k\vec e_z$ multiplient donc le champ par $-k^2$. On obtient

$$\boxed{\omega^2=\omega_p^2+c^2\vec k\cdot\vec k,}$$

avec la pulsation plasma électronique

$$\boxed{\omega_p=\sqrt{\frac{ne^2}{m_e\varepsilon_0}}.}$$

### Q23
#### Solution

La puissance moyenne fournie par le champ aux charges par unité de volume est

$$\begin{aligned}
\left\langle\vec J\cdot\vec E\right\rangle
&=\frac12\operatorname{Re}(\underline\gamma)\,|\underline{\vec E}|^2\\
&=0.
\end{aligned}$$

**Il n'y a pas de dissipation moyenne** : les électrons restituent sur une période l'énergie reçue. Dans le cas de l'écho, Maxwell-Faraday donne $\underline B_x=-k'_z\underline E_y/\omega$. Comme $k'_z$ est imaginaire pur, le flux moyen normal dans le plasma s'annule.

$$\begin{aligned}
\left\langle\Pi_z\right\rangle
&=-\frac{1}{2\mu_0}\operatorname{Re}(\underline E_y\underline B_x^*)\\
&=0.
\end{aligned}$$

Par conservation de l'énergie, **toute la puissance incidente sur l'interface est réfléchie** dans le modèle sans pertes.

### Q24
#### Solution

La radio FM utilise des fréquences de l'ordre de **$10^8\,\mathrm{Hz}$** ; la télévision hertzienne en UHF, quelques **$10^8\,\mathrm{Hz}$**. La télévision par satellite utilise aussi des fréquences de l'ordre de $10^{10}\,\mathrm{Hz}$.

À bande relative donnée, une porteuse plus élevée offre une bande passante absolue plus grande, favorable au débit. La longueur d'onde plus courte permet des antennes résonantes plus petites et, à ouverture fixée, des faisceaux plus directifs. La traversée de l'ionosphère facilite les liaisons avec les satellites.

**La contrepartie terrestre est une portée généralement limitée par la visibilité** : aux incidences considérées, on ne bénéficie plus de l'écho total, et les obstacles de grande taille devant la longueur d'onde sont moins bien contournés par diffraction. Des relais peuvent être nécessaires.

## Bilan

Sur une ligne, la résistance répartie fait décroître la puissance transportée, tandis qu'une désadaptation la redistribue entre ondes transmise et réfléchie, même en l'absence de pertes. Dans le plasma idéal, l'écho est lui aussi une réflexion sans dissipation : c'est le signe de $k_z'^2$, et non la seule comparaison de $\omega$ à $\omega_p$ à incidence oblique, qui décide de la propagation en profondeur.
