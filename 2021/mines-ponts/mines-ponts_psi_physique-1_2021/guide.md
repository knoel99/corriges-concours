# Mines-Ponts PSI — Physique 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c36605382ec750243199fc4c3f53e51e2ee96067#diff-63718599c1d1140d20a7f72c4111c4c5b4f348afdfbb39fc6124890dd6e82a51) |

## Présentation du sujet

Comment distinguer un signal qui s'affaiblit parce que de l'énergie est dissipée d'un signal qui s'affaiblit parce que l'énergie est partie dans une autre direction ? Cette distinction sert deux fois : pour un câble de télévision muni d'une dérivation, puis pour une onde radio incidente sur l'ionosphère.

- **Partie I, Q1 à Q15.** Après une estimation de débit, on passe des lois de Kirchhoff à une équation d'onde. Les difficultés sont le développement de faibles pertes, le signe du courant réfléchi et la distinction entre deux rapports : coefficient de réflexion et proportion d'onde stationnaire.
- **Partie II, Q16 à Q24.** On commence par deux constructions géométriques : l'horizon et le trajet avec écho. Le raccord des phases à une interface fournit la condition d'écho ; la dynamique de l'électron et les équations de Maxwell en donnent ensuite l'origine physique.

Pour les 3 heures sans calculatrice, une répartition possible est 1 h 40 pour la partie I, 1 h 05 pour la partie II et 15 min de vérification. Les estimations de Q1, Q8, Q16 et Q20 ne demandent pas de longs calculs. En particulier, la dispersion du plasma est **donnée** pour Q17 à Q20 : il n'est pas nécessaire de savoir déjà la démontrer pour traiter l'écho.

On utilise $e^{i\omega t}$. Dans la notation $\underline u(z,t)=\underline U(z)e^{i\omega t}$, $\underline U(z)$ contient l'amplitude et la phase spatiale ; la tension mesurée est la partie réelle de $\underline u$.

## Partie I — Le fil du télégraphe

La première estimation concerne le contenu du message. Les équations de ligne qui suivent concernent son support physique : le temps de composition d'une page et le temps de propagation le long du fil ne sont pas le même délai.

### Q1
> [!INDICATION]
> Compter les mots binaires disponibles à longueur fixée. Pour estimer une durée, choisir deux nombres qu'on pourrait vérifier à l'œil sur une page imprimée.

#### Solution

Chaque position d'un mot de $b$ bits offre deux choix indépendants, d'où $2^b$ mots. Avec 5 bits, les 32 lettres occuperaient tous les mots : il ne resterait rien pour les chiffres. Avec 6 bits, on dispose de 64 mots, soit encore 22 après codage des lettres et des dix chiffres. Cela suffit pour l'espace et quelques signes de ponctuation. **La longueur fixe minimale est 6 bits.**

Prenons par exemple 40 lignes contenant en moyenne 60 caractères, espaces compris. La chaîne de conversion est alors

$$\begin{aligned}
N_{\mathrm{car}}&\simeq40\times60,\\
N_{\mathrm{bits}}&=6N_{\mathrm{car}},\\
T&=\frac{N_{\mathrm{bits}}}{3\,\mathrm{s^{-1}}}.
\end{aligned}$$

On trouve **$4{,}8\times10^3\,\mathrm{s}$, soit environ 80 min**. Le nombre de caractères par ligne n'est pas une donnée du sujet : annoncer l'hypothèse fait partie de la réponse.

> [!PIEGE]
> Le point et le trait illustrent un alphabet de deux symboles. Le véritable Morse utilise aussi des durées et des séparations ; sa durée moyenne de transmission ne se déduit pas du seul nombre de caractères de l'alphabet.

## I.A — Transmission par une ligne bifilaire

Une ligne répartie possède une tension et un courant qui dépendent de la position. Avec les orientations de la figure 1, $ui>0$ correspond à un transport de puissance vers $+z$.

### Q2
> [!INDICATION]
> Examiner les deux coefficients de dérivée temporelle. Dans leur produit, quelle constante s'élimine ? Et dans leur quotient ?

#### Solution

Avec l'orientation choisie, les lois de ligne sont

$$\begin{aligned}
-\partial_z u&=\frac{R_0}{\chi_0}\partial_t i+\frac{R_0}{\ell_0}i,\\
-\partial_z i&=\frac{1}{R_0\chi_0}\partial_t u.
\end{aligned}$$

Le coefficient $l=R_0/\chi_0$ convertit des ampères par seconde en volts par mètre. C'est une inductance linéique, en $\mathrm{H\,m^{-1}}$.

De même, $c_\ell=1/(R_0\chi_0)$ convertit des volts par seconde en ampères par mètre. C'est une capacité linéique, en $\mathrm{F\,m^{-1}}$.

Enfin, $r=R_0/\ell_0$ convertit des ampères en volts par mètre. C'est une résistance linéique, en $\Omega\,\mathrm{m^{-1}}$.

Le quotient et le produit de $l$ et $c_\ell$ permettent de résoudre le système.

$$\begin{aligned}
R_0&=\sqrt{l/c_\ell},\\
\chi_0&=\frac{1}{\sqrt{lc_\ell}},\\
\ell_0&=\frac{R_0}{r}.
\end{aligned}$$

Le produit d'un henry et d'un farad donne des secondes au carré. Leur quotient donne des ohms au carré. **$R_0$ se mesure en $\Omega$, $\chi_0$ en $\mathrm{m\,s^{-1}}$ et $\ell_0$ en $\mathrm m$.**

### Q3
> [!INDICATION]
> Suivre un courant depuis une borne du générateur jusqu'à son retour à l'autre borne. Chercher le conducteur qui n'est pas suspendu aux poteaux.

#### Solution

À la station de réception, le circuit relie le fil à une prise de terre ; une autre prise de terre ferme le circuit au niveau de l'émission. **Le sol assure la fonction de conducteur de retour et sert de référence à la tension du fil.** Il n'est pas nécessaire que l'aller et le retour aient la même forme pour décrire la ligne par un courant et une tension entre les deux conducteurs. Cela ne signifie pas que la résistance du sol est nulle : les valeurs des paramètres répartis doivent représenter cette installation.

### Q4
> [!INDICATION]
> La seconde loi donne une dérivée de $i$, pas $i$ lui-même. Quelle dérivation de la première loi fera apparaître exactement la quantité qu'on sait remplacer ?

> [!INDICATION]
> Une fois l'équation obtenue, appliquer séparément les opérateurs de dérivation en temps et en espace à une exponentielle de phase $\omega t-\underline k z$.

#### Solution

La dérivation spatiale de la loi de tension donne

$$\partial_z^2u=-\frac{R_0}{\chi_0}\partial_t(\partial_z i)-\frac{R_0}{\ell_0}\partial_z i.$$

On peut commuter les dérivées en $t$ et $z$ pour les signaux étudiés. Il reste à substituer la loi de courant. Les deux signes moins se compensent dans chaque terme :

$$\boxed{\partial_z^2u=\frac{1}{\chi_0^2}\partial_t^2u+\frac{1}{\chi_0\ell_0}\partial_tu.}$$

Le premier terme est celui d'une équation d'onde sans pertes ; le second provient de la résistance. Pour une solution proportionnelle à $e^{i(\omega t-\underline k z)}$, les dérivées secondes fournissent respectivement $-\underline k^2$ et $-\omega^2$, tandis que la dérivée temporelle première fournit $i\omega$. Après simplification :

$$\boxed{\underline k^2=\frac{\omega^2}{\chi_0^2}-i\frac{\omega}{\chi_0\ell_0}.}$$

Le vecteur d'onde est $\underline k\,\vec e_z$. Le nombre d'onde n'a pas à être réel, puisque la tension peut s'atténuer dans l'espace à fréquence imposée.

### Q5
> [!INDICATION]
> Factoriser le terme de propagation sans pertes dans $\underline k^2$. Développer ensuite la racine, et distinguer la partie qui déplace une crête de celle qui en change la hauteur.

#### Solution

Le rapport du terme résistif au terme inductif dans la loi de tension, en module, est $\eta=\chi_0/(\omega\ell_0)$. L'hypothèse perturbative est $\eta\ll1$. Pour la racine correspondant à la propagation vers $+z$, le développement de $\sqrt{1+x}$ donne

$$\begin{aligned}
\underline k&=\frac{\omega}{\chi_0}\sqrt{1-i\eta}\\
&\simeq\frac{\omega}{\chi_0}\left(1-\frac{i\eta}{2}\right).
\end{aligned}$$

La phase réelle est $\omega t-(\operatorname{Re}\underline k)z$. Suivre un point de phase constante fournit sa vitesse. Le courant, relié à la tension par une équation linéaire de même pulsation et de même nombre d'onde, a la même vitesse de phase :

$$\boxed{v_\varphi=\frac{\omega}{\operatorname{Re}\underline k}\simeq \chi_0.}$$

**Pas de dispersion au premier ordre.** Il y a pourtant une correction du premier ordre à $\underline k$ : elle est imaginaire et décrit une atténuation.

> [!METHODE]
> Avec la convention $e^{i(\omega t-\underline k z)}$, écrire $\underline k=\beta-i\alpha$. Le facteur spatial est alors $e^{-i\beta z}e^{-\alpha z}$. Sur une ligne passive, la branche allant vers $+z$ doit avoir $\alpha>0$.

### Q6
> [!INDICATION]
> Passer de la tension au courant avec la seconde équation de ligne. Pour moyenner le produit de deux sinusoïdes éventuellement déphasées, quel produit d'amplitudes complexes utilise-t-on ?

#### Solution

La condition à l'origine fixe $\underline U(0)=U_0$. Le signe de la partie imaginaire trouvé en Q5 donne

$$\underline U(z)\simeq U_0 e^{-z/(2\ell_0)}e^{-i\omega z/\chi_0}.$$

La loi de courant, appliquée à l'onde progressive, s'écrit $-i\underline k\,\underline I=-i\omega\underline U/(R_0\chi_0)$. Ainsi,

$$\frac{\underline I}{\underline U}\simeq\frac{1}{R_0}\left(1+\frac{i\eta}{2}\right).$$

La petite correction de phase n'intervient pas au premier ordre dans la puissance moyenne, qui fait intervenir la partie réelle :

$$\begin{aligned}
P_m(z)&=\frac12\operatorname{Re}\!\left(\underline U(z)\underline I(z)^*\right)\\
&\simeq\frac{|\underline U(z)|^2}{2R_0}\\
&\simeq\frac{U_0^2}{2R_0}\exp\!\left(-\frac{z}{\ell_0}\right).
\end{aligned}$$

La puissance est divisée par $e$ au bout de **$\ell_0$**. La tension, elle, n'est divisée par $e$ qu'au bout de **$2\ell_0$**.

> [!PIEGE]
> On développe le nombre d'onde en faibles pertes, pas nécessairement l'exponentielle en $z/\ell_0$. Une très petite perte par longueur d'onde peut devenir importante sur la longueur de la liaison.

## I.B — Câble coaxial

Le modèle du coaxial se construit à partir de deux stockages d'énergie : magnétique autour du courant, électrique entre l'âme et la tresse. On commence par un câble idéal ; les résistances ne sont introduites qu'en Q12.

### Q7
> [!INDICATION]
> Où placer le dipôle dont la tension dépend de la variation du courant de ligne ? Entre quels conducteurs faut-il placer le dipôle qui emmagasine des charges opposées ?

> [!INDICATION]
> Comparer les tensions d'entrée et de sortie d'une tranche, puis les courants d'entrée et de sortie. Ne passer à la limite qu'après avoir écrit ces deux bilans.

#### Solution

Sur une tranche $dz$, l'inductance totale de boucle est $l_u\,dz$. On peut la représenter en série sur l'âme. La capacité $c_u\,dz$ est transversale :

```text
                courant vers +z
âme     o────[ l_u dz ]────o────o
                           │
                       [ c_u dz ]
                           │
tresse  o──────────────────o────o
        z                    z + dz
```

La tension $u$ est celle de l'âme par rapport à la tresse. À l'ordre un en $dz$, la loi de maille et la loi des nœuds donnent

$$\begin{aligned}
u(z,t)-u(z+dz,t)&=l_u\,dz\,\partial_t i,\\
i(z,t)-i(z+dz,t)&=c_u\,dz\,\partial_t u.
\end{aligned}$$

On divise par $dz$, puis on passe à la limite.

$$\begin{aligned}
-\partial_z u&=l_u\partial_t i,\\
-\partial_z i&=c_u\partial_t u.
\end{aligned}$$

Pour obtenir l'équation de tension, on dérive la première en $z$ et on utilise la seconde. Dans l'ordre inverse on obtient l'équation de courant. Le résultat est le même pour $f=u$ et pour $f=i$.

$$\boxed{\partial_z^2 f=l_uc_u\,\partial_t^2 f.}$$

Aucun terme de dérivée temporelle première n'apparaît ici : ni une inductance idéale ni une capacité idéale ne dissipe d'énergie.

### Q8
> [!INDICATION]
> Identifier le coefficient de l'équation de d'Alembert. Avant de comparer à la fiche, regarder si le « délai » est donné pour tout le câble ou par unité de longueur.

#### Solution

Dans une équation de d'Alembert, un profil de la forme $F(t-z/v)$ se retrouve à la distance $z$ avec le retard $z/v$. La comparaison des coefficients donne

$$\boxed{v=\frac{1}{\sqrt{l_uc_u}}.}$$

Le plus commode sans calculatrice est de commencer par l'inverse de la célérité. Avec les préfixes micro et pico, sous la racine le facteur de puissance de dix est $10^{-18}$ :

$$\begin{aligned}
\frac1v&=\sqrt{0{,}32\times53}\times10^{-9}\,\mathrm{s\,m^{-1}}\\
&\simeq4{,}1\,\mathrm{ns\,m^{-1}}.
\end{aligned}$$

La fiche donne $4{,}0\,\mathrm{ns\,m^{-1}}$, soit un écart de quelques pour cent. On en déduit **$v\simeq2{,}4\times10^8\,\mathrm{m\,s^{-1}}$**, environ $81\,\%$ de la célérité dans le vide. Le stockage d'énergie électrique dans l'isolant intervient dans $c_u$ ; il n'y a pas lieu d'imposer $v=c$ à ce câble.

### Q9
> [!INDICATION]
> Appliquer une loi de ligne à une seule onde allant vers la charge. Il faut une relation entre ses amplitudes de tension et de courant, sans dérivée restante.

#### Solution

Pour une onde en $e^{i(\omega t-kz)}$, la loi $-\partial_z u=l_u\partial_t i$ donne $k\underline U_+=\omega l_u\underline I_+$. On définit $Z_0$ comme le rapport $\underline U_+/\underline I_+$ pour cette onde. La dispersion sans pertes fixe $k=\omega\sqrt{l_uc_u}$, d'où

$$\boxed{Z_0=\sqrt{\frac{l_u}{c_u}}.}$$

Numériquement, $Z_0^2$ est proche de $6{,}0\times10^3\,\Omega^2$, donc **$Z_0\simeq78\,\Omega$**. Les valeurs d'inductance et de capacité nominales rendent bien compte de l'ordre de grandeur et sont à quelques pour cent des $75\,\Omega$ annoncés ; on ne doit pas conclure à une égalité numérique exacte.

> [!PIEGE]
> L'impédance caractéristique n'est ni la résistance ohmique du cuivre ni, en présence d'une onde réfléchie, le quotient de la tension totale par le courant total en n'importe quel point.

### Q10
> [!INDICATION]
> Changer le signe de la dépendance en $z$ pour l'onde réfléchie, mais conserver le même sens de référence du courant pour les deux ondes.

> [!INDICATION]
> La condition imposée par le récepteur porte-t-elle sur chaque onde séparément ou sur les grandeurs totales à son entrée ?

#### Solution

Posons $\underline u_+=\underline U_+e^{i(\omega t-kz)}$. La définition de Q9 fournit directement

$$\underline i_+=\frac{\underline U_+}{Z_0}e^{i(\omega t-kz)}.$$

Pour le retour, écrivons $\underline u_-=\underline U_-e^{i(\omega t+kz)}$. La dérivée en $z$ ayant changé de signe, la loi inductive donne maintenant $\underline i_-=-\underline u_-/Z_0$. Cette relation conserve le signe physique de la puissance : une onde réfléchie seule transporte de l'énergie vers les $z$ décroissants.

À la charge, les facteurs spatiaux valent 1. La tension et le courant totaux s'écrivent

$$\begin{aligned}
\underline u(0,t)&=(\underline U_++\underline U_-)e^{i\omega t},\\
\underline i(0,t)&=\frac{\underline U_+-\underline U_-}{Z_0}e^{i\omega t}.
\end{aligned}$$

En écrivant $\underline u(0,t)=\underline Z_e\,\underline i(0,t)$, on obtient le coefficient de réflexion en tension.

$$\boxed{\begin{aligned}
\underline\Gamma&=\frac{\underline U_-}{\underline U_+}\\
&=\frac{\underline Z_e-Z_0}{\underline Z_e+Z_0}.
\end{aligned}}$$

Les réponses pour les ondes réfléchies sont donc

$$\begin{aligned}
\underline u_-(z,t)&=\underline U_+\frac{\underline Z_e-Z_0}{\underline Z_e+Z_0}e^{i(\omega t+kz)},\\
\underline i_-(z,t)&=-\frac{\underline U_+}{Z_0}\frac{\underline Z_e-Z_0}{\underline Z_e+Z_0}e^{i(\omega t+kz)}.
\end{aligned}$$

Contrôle : pour un court-circuit, $\underline\Gamma=-1$ ; c'est bien la **tension totale** qui s'annule à la charge.

### Q11
> [!INDICATION]
> Pour former une onde stationnaire, associer deux ondes de même amplitude allant en sens contraires. Quelle part de l'incidente peut-on apparier à toute la réfléchie ?

> [!INDICATION]
> Relier l'amplitude progressive restante au minimum de l'enveloppe mesurée en parcourant le câble.

#### Solution

Notons $a$ et $b$ les modules des amplitudes incidente et réfléchie. Pour le récepteur passif envisagé, $b\le a$.

Décomposons l'incidente en deux ondes **en phase avec elle**, d'amplitudes $b$ et $a-b$. Les deux ondes opposées d'amplitude $b$ forment une onde stationnaire : le déphasage règle la position de ses nœuds et son amplitude à un ventre vaut $2b$. La seconde portion de l'incidente reste progressive.

Cette décomposition a une définition expérimentale simple. Le module de la tension totale varie entre $U_{\min}=a-b$ et $U_{\max}=a+b$, selon que les ondes sont en opposition ou en phase. On a donc

$$\begin{aligned}
U_p&=U_{\min},\\
U_s&=U_{\max}-U_{\min}.
\end{aligned}$$

Avec $b/a=|\underline\Gamma|$, le rapport demandé est

$$\begin{aligned}
\rho&=\frac{2|\underline\Gamma|}{1-|\underline\Gamma|}\\
&=\frac{2|\underline Z_e-Z_0|}{|\underline Z_e+Z_0|-|\underline Z_e-Z_0|}.
\end{aligned}$$

**L'adaptation est obtenue pour $\underline Z_e=Z_0$** : la composante réfléchie et la modulation spatiale de l'enveloppe disparaissent. À l'opposé, pour $b=a$, les nœuds sont de vrais zéros, il n'y a plus de composante progressive résiduelle et le rapport diverge.

> [!METHODE]
> Distinguer trois mesures : $|\underline\Gamma|$ compare la réfléchie à l'incidente ; le rapport d'ondes stationnaires usuel compare $U_{\max}$ à $U_{\min}$ ; le $\rho$ de cette décomposition est ce dernier rapport **moins un**.

**Précision sur la décomposition.** La seule écriture « progressive + stationnaire » ne fixe pas mathématiquement le partage si la position d'un nœud de la partie stationnaire est libre. En imposant ce nœud à la phase spatiale $kz=\psi_s$, l'identité

$$e^{ikz}=e^{2i\psi_s}e^{-ikz}+2i e^{i\psi_s}\sin(kz-\psi_s)$$

donnerait $U_p=|\underline U_++e^{2i\psi_s}\underline U_-|$, toujours avec $U_s=2b$. Par exemple, un nœud imposé à la charge donnerait $\rho=2|\underline\Gamma|/|1+\underline\Gamma|$. Le choix par les extrema fait disparaître cet arbitraire ; le critère d'accord, lui, n'en dépend pas.

### Q12
> [!INDICATION]
> Suivre le courant sur un circuit aller-retour. Quelles résistances contribuent à la différence de tension entre les deux sections ?

> [!INDICATION]
> Reprendre le développement de Q5, mais identifier cette fois la longueur recherchée dans le module de la tension, et non dans la puissance.

#### Solution

On conserve la capacité entre âme et tresse. On place $r_u\,dz$ en série avec l'inductance sur l'âme et $r'_u\,dz$ sur la branche de retour.

```text
âme     o──[ r_u dz ]──[ l_u dz ]──o────o
                                   │
                               [ c_u dz ]
                                   │
tresse  o───────[ r'_u dz ]────────o────o
        z                               z + dz
```

Les deux chutes de tension **s'ajoutent dans la maille**. En posant $r=r_u+r'_u$, les deux lois deviennent

$$\begin{aligned}
-\partial_z u&=l_u\partial_t i+ri,\\
-\partial_z i&=c_u\partial_t u.
\end{aligned}$$

En dérivant la première en $z$, on élimine de nouveau le courant :

$$\boxed{\partial_z^2u=l_uc_u\partial_t^2u+rc_u\partial_tu.}$$

Pour l'onde aller, le petit paramètre est $r/(\omega l_u)$ : on compare la résistance série à la réactance inductive pour une même longueur de câble. À l'ordre demandé,

$$\begin{aligned}
\underline k&=\omega\sqrt{l_uc_u}\sqrt{1-i\frac{r}{\omega l_u}}\\
&\simeq\omega\sqrt{l_uc_u}-i\frac{r}{2}\sqrt{\frac{c_u}{l_u}}.
\end{aligned}$$

Le coefficient devant $-i$ est l'atténuation de l'amplitude par unité de longueur. En gardant le nombre d'onde au premier ordre, l'amplitude suit la loi

$$|\underline U(z)|\simeq|\underline U(0)|e^{-z/L_A}.$$

Comme $\sqrt{l_u/c_u}=Z_0$, la longueur d'atténuation vaut

$$\boxed{L_A=\frac{2Z_0}{r_u+r'_u}.}$$

La longueur est d'autant plus grande que les conducteurs sont peu résistifs. Elle a bien la dimension du quotient d'une impédance par une résistance linéique.

### Q13
> [!INDICATION]
> Choisir l'unité de longueur qui évite une conversion. Puis se demander si la section du conducteur parcourue par le courant est la même à basse fréquence et au GHz.

#### Solution

Utilisons les ohms par kilomètre de la fiche. La résistance de boucle vaut $12{,}1\,\Omega\,\mathrm{km^{-1}}$. Avec $Z_0=75\,\Omega$, il vient

$$L_A=\frac{2\times75\,\Omega}{12{,}1\,\Omega\,\mathrm{km^{-1}}}\simeq12\,\mathrm{km}.$$

L'emploi des $78\,\Omega$ calculés conduirait à environ $13\,\mathrm{km}$ : l'interprétation est la même. Dans ce modèle à résistances constantes, un câble de bâtiment est très court devant $L_A$.

À haute fréquence, le courant est confiné près de la surface des conducteurs. L'épaisseur de peau décroît comme $1/\sqrt{\omega}$ ; la section conductrice utile diminue et les pertes Joule pour un même courant augmentent. Le diélectrique réel contribue lui aussi à l'atténuation. **C'est l'estimation kilométrique à partir des résistances nominales qu'il faut abandonner**, et non la possibilité physique de propager une onde au GHz dans un coaxial court.

### Q14
> [!INDICATION]
> Se placer d'abord à chacun des deux décodeurs, puis au point de vue d'une onde arrivant au raccord. Voit-elle la même impédance dans les deux situations ?

#### Solution

Chacune des lignes aval est terminée par son impédance caractéristique. À son extrémité, le coefficient de réflexion est donc nul. Aucun signal n'en revient : dans chaque branche aval, il n'existe que l'onde allant vers le décodeur.

En revanche, l'onde amont arrive sur **deux entrées de ligne en parallèle**. Dans le modèle de câbles de même $Z_0$, chacune absorbe un courant $\underline U_t/Z_0$ à tension commune $\underline U_t$. La charge équivalente est $Z_0/2$, différente de $Z_0$. On peut retrouver les amplitudes sans mémoriser de formule de réflexion. Au nœud, en notant $U_r$ l'amplitude algébrique réfléchie :

$$\begin{aligned}
U_0+U_r&=U'_0,\\
\frac{U_0-U_r}{Z_0}&=2\frac{U'_0}{Z_0}.
\end{aligned}$$

La première égalité est la continuité de la tension, la seconde la loi des nœuds. Elles donnent

$$\begin{aligned}
U_r&=-\frac{U_0}{3},\\
U'_0&=\frac{2U_0}{3}.
\end{aligned}$$

Ainsi **l'onde de retour est $-(U_0/3)\cos(\omega t+kz)$**. Le signe négatif indique un déphasage de $\pi$ au raccord ; le module de l'amplitude n'est pas négatif.

Si l'on ne suppose pas les câbles identiques, la continuité de tension subsiste mais les deux courants transmis diffèrent. Pour un câble ajouté d'impédance $Z'_0$, le calcul avec les deux impédances en parallèle donne $\Gamma_T=-Z_0/(Z_0+2Z'_0)$, qui redonne bien $-1/3$ pour $Z'_0=Z_0$.

### Q15
> [!INDICATION]
> Imaginer que l'on déplace une sonde de tension d'abord entre l'antenne et le raccord, puis entre le raccord et D. Distinguer variation spatiale de l'enveloppe et baisse globale du niveau reçu.

#### Solution

**En amont**, il y a interférence entre l'incidente et l'onde de retour. Leur rapport d'amplitudes est $1/3$. Le maximum de l'enveloppe vaut $4|U_0|/3$ et le minimum $2|U_0|/3$. Avec la définition par les extrema de Q11, on mesure $\rho=1$, au lieu de $\rho=0$ avant dérivation.

**En aval, notamment côté D**, l'onde est strictement progressive : l'enveloppe est constante le long du câble sans pertes. Son niveau est plus bas, mais son rapport $\rho$ reste nul. À onde incidente identique côté antenne, on a

$$\begin{aligned}
\frac{|U_D|}{|U_{D,\mathrm{avant}}|}&=\frac23,\\
\frac{P_D}{P_{D,\mathrm{avant}}}&=\frac49.
\end{aligned}$$

La baisse est donc décelable **en D par une mesure de niveau avec référence**, d'environ $3{,}5\,\mathrm{dB}$, mais pas par une mesure locale de désadaptation de la branche D.

> [!METHODE]
> Vérifier le bilan de puissance lorsqu'un raccord est supposé sans pertes. Ici, $1/9$ de la puissance incidente repart vers l'amont et $4/9$ part vers chaque décodeur : il ne manque aucune puissance. La baisse du niveau en D ne prouve donc pas une dissipation.

## Partie II — La télégraphie sans fil

On quitte la propagation guidée. Il faut maintenant distinguer trois directions : celle du champ électrique, celle du vecteur d'onde et la normale à l'ionosphère. La portée du signal dépend de la direction de propagation, pas de celle de polarisation.

## II.A — Échos ionosphériques

### Q16
> [!INDICATION]
> Dessiner la Terre en coupe. Pour le dernier point du sol encore visible, quelle est la position de la droite de visée par rapport au cercle ?

#### Solution

Notons T le centre de la Terre. L'émetteur E est à la distance $R_T+h$ de T. Un récepteur proche voit E ; si l'on éloigne R le long du sol, le segment ER finit par rencontrer la Terre avant d'atteindre R. La limite est le contact tangent :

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

Le triangle TER est rectangle en R, et non en E. On en tire

$$\begin{aligned}
d_{\max}^2&=(R_T+h)^2-R_T^2\\
&=2R_T h+h^2.
\end{aligned}$$

La portée en ligne droite dégagée vérifie $d<d_{\max}$, avec égalité à l'horizon. Comme $h\ll R_T$, négliger $h^2$ donne, en kilomètres,

$$d_{\max}\simeq\sqrt{2\times6\,400\times0{,}18}\,\mathrm{km}\simeq48\,\mathrm{km}.$$

**L'horizon est beaucoup trop proche pour expliquer les $3\,500\,\mathrm{km}$ par propagation rectiligne directe.** La distance demandée est le segment ER ; la longueur de l'arc au sol n'est pas son expression exacte.

### Q17
> [!INDICATION]
> Construire d'abord le vecteur d'onde par ses projections. L'angle connu est-il mesuré depuis l'horizontale ou depuis la verticale ?

#### Solution

Choisissons $z$ vers le haut et $x$ dans le sens de la composante horizontale du mouvement de phase. L'onde est dans le vide, donc

$$\vec k_i=\frac{\omega}{c}\big(\sin\theta\,\vec e_x+\cos\theta\,\vec e_z\big).$$

La polarisation impose la direction du **champ**, ici $\vec e_y$, perpendiculaire au plan d'incidence. L'origine de phase étant O, aucun terme de phase constante n'est à ajouter à $\omega t-\vec k_i\cdot\vec r$. Il vient

$$\boxed{\underline{\vec E}_i=E_0\vec e_y\exp\!\left[i\left(\omega t-\frac{\omega}{c}(x\sin\theta+z\cos\theta)\right)\right].}$$

Comme contrôle, à incidence normale ($\theta=0$) la phase spatiale ne dépend plus que de $z$. Inverser le choix de l'axe horizontal ne changerait que le signe du terme en $x$.

### Q18
> [!INDICATION]
> Écrire la phase d'une onde sur $z=H$. Parmi $t,x,y,z$, quelles variables peut-on encore faire varier indépendamment dans la condition de raccord ?

#### Solution

Sur l'interface, la phase transmise contient $\omega't-k'_xx-k'_yy-k'_zH$. Le dernier terme ne dépend ni de l'instant ni du point parcouru sur l'interface. Pour que le raccord à l'onde incidente et à l'onde réfléchie reste valable **partout et à tout instant**, les dépendances en $t$, $x$ et $y$ doivent coïncider. On en déduit

$$\begin{aligned}
\omega'&=\omega,\\
k'_x&=k_{ix}=\frac{\omega}{c}\sin\theta,\\
k'_y&=k_{iy}=0.
\end{aligned}$$

> [!PIEGE]
> La continuité du champ n'impose pas la continuité du vecteur d'onde entier. La composante normale ne multiplie sur l'interface qu'une altitude fixée : il faut la dispersion du second milieu pour la déterminer.

### Q19
> [!INDICATION]
> Introduire les composantes déjà connues dans la dispersion du plasma. Quel signe doit avoir le carré de la composante manquante pour qu'une phase se propage vers le haut ?

#### Solution

La fréquence est inchangée, et la part tangentielle du carré du vecteur d'onde est déjà fixée. Isolons la part normale :

$$\begin{aligned}
k_z'^2&=\frac{\omega^2-\omega_p^2}{c^2}-k_x'^2\\
&=\frac{\omega^2\cos^2\theta-\omega_p^2}{c^2}.
\end{aligned}$$

Pour $\omega\cos\theta>\omega_p$, il existe une racine $k'_z$ réelle positive : le plasma peut porter une onde allant vers le haut. Au seuil, $k'_z=0$. Au-dessous du seuil

$$\boxed{\omega_\ell=\frac{\omega_p}{\cos\theta},}$$

les racines sont imaginaires. En écrivant $\kappa=\sqrt{\omega_p^2-\omega^2\cos^2\theta}/c$, il faut choisir $k'_z=-i\kappa$ : le facteur spatial relatif à l'interface vaut alors $e^{-\kappa(z-H)}$, et non une exponentielle croissante dans le demi-espace.

**L'onde est évanescente en profondeur.** Il peut rester une phase variable le long de l'interface. À incidence oblique, la condition d'écho ne se réduit donc pas à $\omega<\omega_p$.

### Q20
> [!INDICATION]
> Remplacer le trajet réfléchi par deux triangles rectangles symétriques. Quelle distance horizontale correspond à une ascension jusqu'à l'altitude $H$ ?

#### Solution

Dans la géométrie plane demandée, l'égalité des angles d'incidence et de réflexion place le point de réflexion au-dessus du milieu de la liaison, en négligeant l'altitude de l'émetteur devant $H$.

```text
                point d'écho
                      ●
                    ╱ │ ╲
                  ╱   │ H ╲
                ╱     │     ╲
               E──────┴──────R  sol
                  d/2    d/2
```

La verticale a pour longueur $175\,\mathrm{km}$ et la demi-portée horizontale $1\,750\,\mathrm{km}$. L'angle est mesuré **par rapport à la verticale**, si bien que

$$\begin{aligned}
\tan\theta&=\frac{d}{2H},\\
\cos\theta&=\frac{1}{\sqrt{1+\left(\frac{d}{2H}\right)^2}}.
\end{aligned}$$

Ici $d/(2H)\simeq10$. On a donc $\cos\theta\simeq1/\sqrt{101}\simeq0{,}10$ et

$$\boxed{f_\ell=\frac{f_p}{\cos\theta}\simeq10\,\mathrm{MHz}.}$$

Une fréquence inférieure à cette valeur permet un retour vers le sol dans le modèle : c'est un mécanisme possible pour franchir l'Atlantique. La valeur calculée est **un seuil pour cette géométrie**, pas la fréquence mesurée de l'émission historique. Au-dessus du seuil, une onde transmise propagative est permise ; cela n'interdit pas toute réflexion partielle.

## II.B — L'ionosphère

La dispersion utilisée précédemment doit à présent être démontrée. Le lien entre mécanique et électromagnétisme est la densité de courant : on calcule la vitesse des porteurs dans le champ de l'onde, puis on réintroduit leur courant dans Maxwell-Ampère.

### Q21
> [!INDICATION]
> Partir de la force de Lorentz sur un seul électron. En l'absence de champ magnétique imposé, comparer les ordres en amplitude de ses termes autour d'un état au repos.

> [!INDICATION]
> Pour passer de la vitesse au courant volumique, conserver le signe algébrique de la charge du porteur.

#### Solution

La masse des ions permet de négliger leur mouvement à la pulsation de l'onde. Pour les électrons, on adopte le modèle dilué sans collisions ni champ statique imposé. Dans le régime non relativiste, la quantité de mouvement est $m_e\vec v$. À partir de l'état de repos, $\vec v$ est induite par l'onde ; le terme $\vec v\times\vec B$ contient donc le produit de deux grandeurs du premier ordre. On le néglige devant $\vec E$. Au même ordre, on évalue le champ à la position d'équilibre de l'électron. L'équation locale est alors

$$m_e\partial_t\vec v=-e\vec E.$$

La dérivation temporelle devient $i\omega$ en régime sinusoïdal. Il faut employer la charge de l'électron **deux fois**, d'abord dans la force, puis dans le courant :

$$\begin{aligned}
\underline{\vec v}&=-\frac{e}{i\omega m_e}\underline{\vec E},\\
\underline{\vec J}&=-ne\,\underline{\vec v}.
\end{aligned}$$

D'où la loi de réponse $\underline{\vec J}=\underline\gamma(\omega)\,\underline{\vec E}$, avec

$$\boxed{\underline\gamma(\omega)=-i\frac{ne^2}{m_e\omega}.}$$

C'est la **conductivité électrique complexe**. Le rapport d'une densité de courant à un champ électrique a l'unité $(\mathrm{A\,m^{-2}})/(\mathrm{V\,m^{-1}})$, soit $\mathrm{S\,m^{-1}}$, et la dimension $I^2T^3M^{-1}L^{-3}$. À la différence de la conductivité d'un conducteur ohmique ordinaire en régime continu, elle est ici purement imaginaire.

### Q22
> [!INDICATION]
> Traduire les équations de Maxwell pour une onde plane harmonique. Que donne Maxwell-Gauss sur la direction du champ électrique ? Exprimer ensuite le champ magnétique à l'aide de Maxwell-Faraday.

#### Solution

Pour la dépendance $e^{i(\omega t-\vec k\cdot\vec r)}$, une dérivée temporelle multiplie le champ par $i\omega$. Un rotationnel correspond au produit vectoriel par $-i\vec k$. Comme le plasma reste neutre, Maxwell-Gauss impose $\vec k\cdot\underline{\vec E}=0$. Le champ électrique est transverse.

On écrit les deux équations de Maxwell qui relient les champs au courant.

$$\begin{aligned}
\vec k\times\underline{\vec E}&=\omega\underline{\vec B},\\
-i\vec k\times\underline{\vec B}&=\mu_0\underline{\vec J}+\frac{i\omega}{c^2}\underline{\vec E}.
\end{aligned}$$

En éliminant $\underline{\vec B}$ et en remplaçant $\underline{\vec J}$ par le résultat de Q21, on obtient

$$\vec k\times(\vec k\times\underline{\vec E})
=\left(\frac{\mu_0ne^2}{m_e}-\frac{\omega^2}{c^2}\right)\underline{\vec E}.$$

On peut évaluer le membre de gauche dans des axes où $\vec k=k\vec e_z$. Dans le plan transverse, $\vec e_z\times\vec e_x=\vec e_y$ et $\vec e_z\times\vec e_y=-\vec e_x$. Deux produits vectoriels successifs par $\vec k$ donnent donc $-k^2\underline{\vec E}$.

En utilisant $\mu_0\varepsilon_0c^2=1$, on identifie

$$\boxed{\omega_p=\sqrt{\frac{ne^2}{\varepsilon_0m_e}}.}$$

La dispersion est bien **$\omega^2=\omega_p^2+c^2\vec k\cdot\vec k$**. Une densité électronique plus grande élève le seuil. Dans la limite $n\to0$, le courant disparaît et on retrouve la dispersion du vide.

### Q23
> [!INDICATION]
> Quelle partie d'une conductivité complexe intervient dans le travail moyen du champ ? Distinguer ensuite énergie présente près de l'interface et flux d'énergie vers la profondeur.

#### Solution

La puissance par unité de volume fournie à la matière est $\vec J\cdot\vec E$. En notation complexe, sa moyenne vaut

$$\begin{aligned}
\left\langle\vec J\cdot\vec E\right\rangle
&=\frac12\operatorname{Re}\!\left(\underline{\vec J}\cdot\underline{\vec E}^{\,*}\right)\\
&=\frac12|\underline{\vec E}|^2\operatorname{Re}(\underline\gamma)\\
&=0.
\end{aligned}$$

Le champ et le courant sont en quadrature. Au cours du cycle, le champ fournit puis reprend de l'énergie cinétique aux électrons. **Le plasma idéal ne dissipe donc pas de puissance en moyenne.**

Dans le cas d'un écho, Maxwell-Faraday donne $\underline B_x=-k'_z\underline E_y/\omega$. Le flux moyen normal à l'interface est donné par

$$\left\langle\Pi_z\right\rangle
=-\frac{1}{2\mu_0}\operatorname{Re}(\underline E_y\underline B_x^*).$$

Comme $k'_z$ est imaginaire pur, $\underline B_x$ est en quadrature avec $\underline E_y$ et ce flux est nul. Le bilan de puissance à travers l'interface impose donc **un flux normal réfléchi égal en valeur absolue au flux normal incident**. La réflexion est totale.

> [!PIEGE]
> Une amplitude qui décroît exponentiellement avec la profondeur ne signe pas à elle seule une absorption. En Q12, la résistance transforme de l'énergie en chaleur ; ici, le champ évanescent est compatible avec une dissipation moyenne nulle.

### Q24
> [!INDICATION]
> Partir d'une station FM et d'un canal de télévision terrestre. Examiner séparément les effets de la fréquence sur la longueur d'onde, la bande disponible à bande relative fixée et le franchissement de l'ionosphère.

#### Solution

La bande FM se situe autour de $100\,\mathrm{MHz}$, soit **$10^8\,\mathrm{Hz}$**. La télévision terrestre en UHF utilise typiquement plusieurs centaines de mégahertz, de l'ordre de **$5\times10^8\,\mathrm{Hz}$**. Pour la télévision par satellite, l'ordre de grandeur peut atteindre **$10\,\mathrm{GHz}$**. Ces exemples relèvent bien du régime $f\gg f_p$ visé ici.

**Avantages.** La diminution de $\lambda=c/f$ ramène les dimensions d'une antenne résonante, par exemple une demi-onde, à des tailles commodes. À taille d'ouverture donnée, elle facilite la directivité. Si l'on peut exploiter une même largeur de bande *relative*, la bande absolue augmente avec la fréquence : on peut transporter un signal occupant davantage de spectre, comme un programme de télévision. Enfin, pour les angles où $\omega\cos\theta\gg\omega_p$, l'ionosphère est traversée presque comme le vide, ce qui permet les liaisons avec les satellites.

**Inconvénients.** Ce dernier avantage devient un handicap pour une liaison terrestre au-delà de l'horizon : l'onde ne revient plus par l'écho total étudié. Une longueur d'onde plus courte contourne aussi moins bien par diffraction un obstacle de taille fixée. D'où le besoin d'antennes en hauteur, de relais ou d'un satellite pour étendre la couverture. Monter la seule fréquence porteuse, sans élargir la bande effectivement disponible, n'augmente pas en soi le débit.

## Bilan

Trois vérifications permettent de transposer ce sujet à d'autres problèmes d'ondes :

1. **Identifier ce que multiplie une exponentielle.** Pour une même ligne, la puissance met en jeu le carré du module de l'amplitude. Sa longueur d'atténuation vaut donc la moitié de celle de l'amplitude. La Q6 suit la puissance et la Q12 suit l'amplitude.
2. **Écrire la condition au bon endroit.** Sur une ligne, la charge impose une relation entre tension et courant *totaux*. À l'interface d'un plasma, le raccord impose la même dépendance en temps et en coordonnées *tangentielles*, pas le même vecteur d'onde entier.
3. **Fermer le bilan d'énergie.** Une résistance dissipe ; une dérivation idéale répartit ; un plasma sans collisions sous le seuil réfléchit. Une simple baisse de tension ou de champ ne permet pas de choisir entre ces mécanismes.
