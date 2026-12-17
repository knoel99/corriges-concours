# Mines-Ponts MP — Chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

En **1 h 30, sans calculatrice**, on suit l’éthanol depuis sa production jusqu’à deux utilisations de son pouvoir réducteur : un dosage au laboratoire et la fourniture d’énergie électrique par une pile. Le sujet se prête à cinq regroupements :

- **Q1 à Q6 :** expliquer une miscibilité, équilibrer la fermentation et comparer deux déterminations d’une chaleur de combustion ;
- **Q7 à Q11 :** attribuer les domaines d’un diagramme potentiel-pH et retrouver leurs frontières à partir d’équilibres ;
- **Q12 à Q17 :** passer de la préparation des solutions au bilan de matière d’un titrage en retour ;
- **Q18 à Q21 :** relier les flux dans une pile à ses demi-équations, puis à sa tension standard ;
- **Q22 et Q23 :** localiser le rhodium dans la classification et exploiter sa masse volumique à l’échelle atomique.

**Gestion du temps.** Une répartition possible est de consacrer 20 minutes à chacun des trois premiers ensembles, 15 minutes à la pile et 10 minutes au rhodium, pour garder 5 minutes de vérification. Les questions de structure, de dilution et de classification sont accessibles indépendamment des calculs précédents. Les vérifications les plus utiles portent sur l’état physique de l’eau, le volume auquel correspond chaque quantité dosée et le nombre d’électrons échangés.

## Le bioéthanol — Fermentation et combustion

L’enthalpie est une fonction d’état : on peut comparer deux chemins chimiques à condition qu’ils aient **les mêmes états initial et final**, phases comprises. Dans une bombe calorimétrique, il faut en outre identifier la grandeur effectivement mesurée avant de la comparer à une enthalpie tabulée.

### Q1
> [!INDICATION]
> Placer d’abord le groupe caractéristique de l’alcool. Quels sites de ce groupe peuvent interagir avec une molécule d’eau ?

> [!INDICATION]
> Distinguer deux systèmes : le mélange binaire eau-éthanol et le carburant, qui contient aussi des hydrocarbures.

#### Solution

Chaque carbone forme quatre liaisons simples ; l’hydrogène en forme une. L’oxygène relie le second carbone à l’hydrogène du groupe hydroxyle et complète son octet par deux doublets non liants :

```text
    H   H
    |   |   ..
H — C — C — O — H
    |   |   ..
    H   H
```

L’hydrogène de la liaison polarisée $\mathrm{O-H}$ de l’éthanol peut former une liaison hydrogène avec l’oxygène de l’eau. Inversement, l’oxygène de l’éthanol peut accepter une liaison hydrogène venant de l’eau. Ces interactions, pour une molécule n’ayant que deux carbones, expliquent la **miscibilité de l’éthanol avec l’eau en toutes proportions**.

Cela ne rend pas les hydrocarbures de l’essence miscibles avec l’eau. L’éthanol permet au carburant d’incorporer une certaine quantité d’eau ; au-delà d’un seuil, une phase riche en eau apparaît et y entraîne une partie de l’éthanol. **Une entrée d’eau peut donc modifier la composition du carburant alimentant le moteur.**

### Q2
> [!INDICATION]
> Partir d’une seule mole de glucose. Lequel des deux produits emporte tout l’hydrogène ?

#### Solution

Les douze hydrogènes du glucose passent dans l’éthanol, qui en contient six par molécule. Deux molécules d’éthanol utilisent quatre des six carbones. Il reste donc deux carbones pour le dioxyde de carbone :

$$\boxed{\mathrm{C_6H_{12}O_6(s)}\longrightarrow2\,\mathrm{C_2H_5OH(l)}+2\,\mathrm{CO_2(g)}}$$

On retrouve à droite six oxygènes : deux dans les molécules d’éthanol et quatre dans le dioxyde de carbone. Aucun apport de dioxygène n’est nécessaire, conformément au caractère anaérobie de la fermentation.

### Q3
> [!INDICATION]
> Imaginer que l’on brûle les produits combustibles de la fermentation. Comparer ce chemin à la combustion directe du glucose.

> [!INDICATION]
> Avant la soustraction des enthalpies, vérifier sous quelle forme l’eau apparaît dans la donnée concernant le glucose.

#### Solution

Prenons d’un côté le glucose et six moles de dioxygène ; de l’autre, six moles de $\mathrm{CO_2(g)}$ et six moles de $\mathrm{H_2O(g)}$, comme dans l’annexe.

- Par le chemin direct, la variation d’enthalpie est la donnée $-2816\,\mathrm{kJ}$ pour une mole de glucose.
- Par le second chemin, on effectue la fermentation, puis on brûle **deux** moles d’éthanol liquide. Les deux moles de $\mathrm{CO_2}$ déjà produites par fermentation sont conservées.

Pour la combustion d’une mole d’éthanol vers l’eau vapeur, la somme « produits moins réactifs » des enthalpies standard de formation vaut :

$$\begin{aligned}
\Delta_\mathrm{c}H^\circ_{\text{éthanol, eau vapeur}}
&=2\Delta_\mathrm{f}H^\circ(\mathrm{CO_2(g)})+3\Delta_\mathrm{f}H^\circ(\mathrm{H_2O(g)})-\Delta_\mathrm{f}H^\circ(\mathrm{C_2H_5OH(l)})\\
&=[2(-394)+3(-242)-(-277)]\,\mathrm{kJ\,mol^{-1}}\\
&=-1237\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

L’égalité des deux chemins donne :

$$\begin{aligned}
\Delta_\mathrm{r}H_1^\circ
&=\Delta_\mathrm{c}H^\circ_{\text{glucose}}-2\Delta_\mathrm{c}H^\circ_{\text{éthanol, eau vapeur}}\\
&=[-2816-2(-1237)]\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{\Delta_\mathrm{r}H_1^\circ(298\,\mathrm K)=-342\,\mathrm{kJ\,mol^{-1}}}$$

Le signe négatif traduit une fermentation **exothermique**. La comparaison avec la combustion directe montre aussi que l’essentiel de la chaleur potentiellement récupérable ne l’a pas encore été : l’éthanol produit peut encore être oxydé.

> [!PIEGE]
> Utiliser ici l’enthalpie de combustion de l’éthanol vers l’eau liquide sans modifier la donnée du glucose reviendrait à comparer deux chemins qui diffèrent par la condensation de six moles d’eau.

### Q4
> [!INDICATION]
> Équilibrer successivement C, H, puis O. Pour discuter le terme « propre », élargir le bilan de carbone au-delà du moteur.

#### Solution

Une mole d’éthanol fournit deux moles de $\mathrm{CO_2}$ et trois moles d’eau. Il faut sept atomes d’oxygène dans les produits ; l’un est déjà dans l’alcool, les six autres proviennent de trois molécules de dioxygène. Pour la combustion standard à 298 K, on choisit l’eau liquide :

$$\boxed{\mathrm{C_2H_5OH(l)}+3\,\mathrm{O_2(g)}\longrightarrow2\,\mathrm{CO_2(g)}+3\,\mathrm{H_2O(l)}}$$

Le diazote apporté par l’air est spectateur. À la combustion, l’éthanol d’origine végétale émet bien autant de $\mathrm{CO_2}$ que la même quantité d’éthanol d’origine fossile. La différence tient à **l’origine du carbone** : celui de la biomasse a été fixé récemment par photosynthèse. L’avantage climatique doit donc s’évaluer sur le cycle de vie, en tenant compte notamment de la culture ou de la collecte, de l’énergie de fabrication et du transport. Le qualificatif « propre » ne signifie pas « sans émissions ».

### Q5
> [!INDICATION]
> Séparer dans le bilan le bain d’eau qui s’échauffe et le milieu réactionnel qui lui fournit de l’énergie. Le tableau donne une capacité calorifique **molaire**.

> [!INDICATION]
> Une bombe est rigide. Identifier d’abord la fonction d’état accessible à volume constant, puis compter les moles gazeuses de la réaction de Q4.

#### Solution

**Chaleur reçue par le bain.** Avec la masse volumique usuelle de l’eau assimilée à $1\,\mathrm{kg\,L^{-1}}$, le bain contient environ $1000/18$ moles d’eau. On assimile ses capacités calorifiques à pression et à volume constants, comme pour un liquide peu compressible. L’élévation de température est de $20{,}0\,\mathrm K$ :

$$\begin{aligned}
Q_{\text{bain}}
&\simeq \frac{\rho_{\text{eau}}V_{\text{eau}}}{M_{\text{eau}}}C_{p,m}^\circ(\mathrm{H_2O(l)})(T_f-T_i)\\
&\simeq \frac{1000}{18}\times75\times20{,}0\,\mathrm J\\
&\simeq 8{,}33\times10^4\,\mathrm J.
\end{aligned}$$

**Passage à une mole d’alcool.** La masse molaire de l’éthanol est $46\,\mathrm{g\,mol^{-1}}$ ; on en a brûlé environ $0{,}0652\,\mathrm{mol}$. Dans le modèle où seul l’échauffement du bain est retenu, le bilan à volume constant s’écrit $n\Delta_\mathrm{r}U_2^\circ(298\,\mathrm K)+Q_{\text{bain}}\simeq0$. On estime ainsi :

$$\begin{aligned}
\Delta_\mathrm{r}U^\circ_{2,\mathrm{exp}}
&\simeq-\frac{Q_{\text{bain}}}{n}\\
&\simeq-1278\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Le signe est opposé à celui de la chaleur reçue par le bain.

**Passage à l’enthalpie.** De $H=U+pV$, pour les gaz parfaits et en négligeant le volume des espèces condensées, on tire :

$$\Delta_\mathrm{r}H^\circ\simeq\Delta_\mathrm{r}U^\circ+\Delta\nu_gRT.$$

Trois moles de $\mathrm{O_2(g)}$ disparaissent, deux de $\mathrm{CO_2(g)}$ se forment ; le diazote ne change pas le bilan. La correction est donc $-RT$, soit environ $-2{,}5\,\mathrm{kJ\,mol^{-1}}$ à 298 K :

$$\boxed{\Delta_\mathrm{r}H^\circ_{2,\mathrm{exp}}(298\,\mathrm K)\simeq-1{,}28\times10^3\,\mathrm{kJ\,mol^{-1}}}$$

> [!METHODE]
> Dans un bilan calorimétrique non isotherme, imaginer la réaction à la température initiale, puis l’échauffement jusqu’à la température finale. Ici, on garde le terme d’échauffement dominant, celui du litre d’eau. Une correction précise pour l’échauffement de tous les gaz demanderait de connaître la charge en air.

### Q6
> [!INDICATION]
> Reprendre exactement les coefficients et les phases de Q4. Quelle donnée du tableau change par rapport au cycle de Q3 ?

#### Solution

La loi de Hess donne l’enthalpie de réaction sans faire intervenir la mesure du calorimètre :

$$\begin{aligned}
\Delta_\mathrm{r}H_2^\circ
&=2\Delta_\mathrm{f}H^\circ(\mathrm{CO_2(g)})+3\Delta_\mathrm{f}H^\circ(\mathrm{H_2O(l)})-\Delta_\mathrm{f}H^\circ(\mathrm{C_2H_5OH(l)})\\
&=[2(-394)+3(-286)-(-277)]\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{\Delta_\mathrm{r}H_2^\circ(298\,\mathrm K)=-1369\,\mathrm{kJ\,mol^{-1}}}$$

On peut contrôler le résultat à partir de Q3 : la condensation d’une mole d’eau a pour enthalpie $[-286-(-242)]\,\mathrm{kJ\,mol^{-1}}$, soit $-44\,\mathrm{kJ\,mol^{-1}}$. La condensation des trois moles d’eau rend donc le bilan plus exothermique de $132\,\mathrm{kJ}$ par mole d’éthanol.

La valeur mesurée est moins négative d’environ $89\,\mathrm{kJ\,mol^{-1}}$, soit un écart relatif d’environ **6,5 %**. La correction de volume constant à pression constante est beaucoup trop petite pour expliquer cet écart. En revanche, négliger une capacité calorifique qui s’échauffe en même temps que le bain, ou perdre de la chaleur vers l’extérieur, conduit bien à sous-estimer la chaleur libérée. Si une fraction de l’eau de combustion reste vapeur, sa chaleur de condensation n’est pas non plus récupérée.

## Diagrammes potentiel-pH du manganèse et de l’éthanol

Un tel diagramme répond à deux questions distinctes : quelle forme est favorisée à un pH et un potentiel fixés, et quel équilibre impose une frontière ? Une verticale ne fait pas intervenir les électrons ; pour une frontière rédox, c’est la demi-équation qui fixe la pente.

### Q7
> [!INDICATION]
> Classer d’abord les espèces par degré d’oxydation, sans chercher à leur donner un numéro de domaine.

> [!INDICATION]
> Pour les deux espèces au même degré d’oxydation, se demander ce que provoque un ajout d’ions hydroxyde.

#### Solution

Dans $\mathrm{MnO_4^-}$, par exemple, la somme des degrés d’oxydation est $-1$ ; les quatre oxygènes contribuent pour $-8$, donc Mn est au degré $+\mathrm{VII}$. La même opération appliquée à $\mathrm{MnO_4^{2-}}$ donne $+\mathrm{VI}$. Plus le potentiel est élevé, plus c’est la forme oxydée qui est favorisée.

| Domaine à identifier | Espèce | Degré de Mn |
|---|---|---:|
| Domaine supérieur | Ion permanganate $\mathrm{MnO_4^-}$ | $+\mathrm{VII}$ |
| Domaine de hauts potentiels en milieu très basique, sous le permanganate | Ion manganate $\mathrm{MnO_4^{2-}}$ | $+\mathrm{VI}$ |
| Domaine intermédiaire sous les oxyanions | Dioxyde $\mathrm{MnO_2(s)}$ | $+\mathrm{IV}$ |
| Domaine du manganèse(II), côté acide de la frontière verticale | $\mathrm{Mn^{2+}}$ dissous | $+\mathrm{II}$ |
| Domaine du manganèse(II), côté basique de la même frontière | Hydroxyde $\mathrm{Mn(OH)_2(s)}$ | $+\mathrm{II}$ |
| Domaine inférieur | Métal $\mathrm{Mn(s)}$ | $0$ |

Pour passer de $\mathrm{Mn^{2+}}$ à $\mathrm{Mn(OH)_2(s)}$, il faut augmenter la concentration des ions $\mathrm{OH^-}$ sans changer le degré d’oxydation de Mn. C’est ce qui permet d’identifier la **paire de domaines 4–5** de la question suivante. La position chimique des espèces peut ainsi être précisée sans attribuer arbitrairement des numéros que l’extraction du graphique ne montre pas.

### Q8
> [!INDICATION]
> Traduire la frontière solide-solution par une condition de saturation. Quelle est la concentration du manganèse dissous au moment où apparaît le tout premier solide ?

#### Solution

La dissolution du solide s’écrit :

$$\mathrm{Mn(OH)_2(s)}\rightleftharpoons\mathrm{Mn^{2+}}+2\,\mathrm{OH^-}.$$

À la limite d’apparition du précipité, le produit ionique est égal à $K_s$. Le manganèse est encore à la concentration dissoute $C$, soit une activité approchée de $10^{-2}$. L’activité du solide pur vaut un :

$$\begin{aligned}
a_{\mathrm{OH^-}}^2&=\frac{K_s}{C/c^\circ}\\
&=\frac{10^{-12{,}7}}{10^{-2}}\\
&=10^{-10{,}7}.
\end{aligned}$$

On en déduit $\mathrm{pOH}=5{,}35$. À 25 °C, le passage au pH se fait à l’aide du produit ionique de l’eau :

$$\boxed{\mathrm{pH}=\mathrm{p}K_e-\mathrm{pOH}=8{,}65}$$

Le potentiel n’apparaît nulle part, ce qui justifie la verticalité. À concentration de manganèse initialement fixée, augmenter le pH au-delà de ce seuil provoque la précipitation.

> [!PIEGE]
> La convention d’égalité des concentrations vaut entre **deux espèces dissoutes**. Elle n’impose pas de diviser $C$ par deux à l’apparition d’un solide.

### Q9
> [!INDICATION]
> Comparer les deux frontières demandées : laquelle relève d’un transfert de proton, laquelle exige un échange d’électrons ?

> [!INDICATION]
> Pour la frontière oblique, écrire la demi-équation dans le sens réduction, puis appliquer la convention de concentrations à la relation de Nernst.

#### Solution

Pour $\mathrm{CH_3COOH/CH_3COO^-}$, la loi d’action de masse s’écrit :

$$\mathrm{pH}=\mathrm{p}K_a+\log_{10}\!\left(\frac{a_{\mathrm{CH_3COO^-}}}{a_{\mathrm{CH_3COOH}}}\right).$$

Lorsque les concentrations des formes acide et basique sont égales, le logarithme s’annule. La frontière, dans la région où ces formes oxydées sont stables, est donc :

$$\boxed{\mathrm{pH}=4{,}8}$$

Pour $\mathrm{CH_3COOH/CH_3CH_2OH}$, la transformation ne se réduit pas à un échange de proton. En milieu acide :

$$\mathrm{CH_3COOH}+4\,\mathrm{H^+}+4\,e^-\rightleftharpoons\mathrm{CH_3CH_2OH}+\mathrm{H_2O}.$$

L’activité de l’eau solvant est prise égale à un. À 298 K :

$$E=E^\circ+\frac{0{,}060\,\mathrm V}{4}\log_{10}\!\left(\frac{a_{\mathrm{CH_3COOH}}a_{\mathrm{H^+}}^4}{a_{\mathrm{CH_3CH_2OH}}}\right).$$

À la frontière, les activités de l’acide et de l’alcool se compensent. Il reste :

$$\boxed{E=(0{,}037-0{,}060\,\mathrm{pH})\,\mathrm V}$$

La pente est négative : diminuer l’acidité défavorise la réduction qui consomme des protons. Cette équation décrit la séparation avec **l’acide** éthanoïque, donc le segment situé du côté $\mathrm{pH}\leq4{,}8$, et non toute la limite supérieure du domaine de l’alcool.

### Q10
> [!INDICATION]
> Utiliser la frontière entre l’oxyde solide et l’ion dissous. Même à pH nul, vérifier si toutes les activités y ont leur valeur standard.

#### Solution

Le passage de Mn(IV) à Mn(II) consomme deux électrons. On équilibre les deux oxygènes de l’oxyde à l’aide de l’eau :

$$\mathrm{MnO_2(s)}+4\,\mathrm{H^+}+2\,e^-\rightleftharpoons\mathrm{Mn^{2+}}+2\,\mathrm{H_2O(l)}.$$

L’oxyde solide et l’eau n’introduisent pas de facteur variable dans la relation de Nernst. En revanche, l’activité de $\mathrm{Mn^{2+}}$ à la frontière vaut $C/c^\circ=10^{-2}$, et non un :

$$\begin{aligned}
E_b
&=E^\circ+\frac{0{,}060\,\mathrm V}{2}\left(4\log_{10}a_{\mathrm{H^+}}-\log_{10}a_{\mathrm{Mn^{2+}}}\right)\\
&=E^\circ+(0{,}060-0{,}120\,\mathrm{pH})\,\mathrm V.
\end{aligned}$$

Sur un original lisible, on peut choisir **n’importe quel point** $P$ de cette droite :

$$\boxed{E^\circ=E_P+(0{,}120\,\mathrm{pH}_P-0{,}060)\,\mathrm V}$$

Le plus simple est de lire l’ordonnée à pH nul et de lui retrancher $0{,}060\,\mathrm V$. **La valeur numérique manque faute de trait lisible dans le graphique fourni.** Le potentiel de $1{,}23\,\mathrm V$ donné dans l’annexe concerne le couple dioxygène/eau ; ce n’est pas une donnée sur le manganèse.

### Q11
> [!INDICATION]
> Écrire la configuration du métal neutre avant d’enlever les électrons. Ne pas confondre ordre de remplissage et ordre d’ionisation.

#### Solution

Les 18 premiers électrons forment le cœur $[\mathrm{Ar}]$. Il reste sept électrons dans l’atome neutre : le remplissage donne deux électrons $4s$ et cinq électrons $3d$, soit $[\mathrm{Ar}]\,3d^5\,4s^2$. Pour le cation, on enlève en premier les électrons de la couche occupée de plus grand nombre quantique principal, ici $n=4$ :

$$\boxed{\mathrm{Mn^{2+}}:\ [\mathrm{Ar}]\,3d^5}$$

On compte bien 23 électrons. Pour l’ion libre dans son état fondamental, les cinq orbitales $3d$ sont chacune occupées par un électron, conformément à la règle de Hund.

## Dosage de l’éthanol par oxydation et titrage en retour

L’extraction exploite l’affinité de l’éthanol pour l’eau. Le dosage qui suit ne mesure pas directement l’alcool : il mesure ce qui **reste** d’un réactif ajouté en excès. Il faut donc conserver séparément les données des deux réactions d’oxydoréduction.

### Q12
> [!INDICATION]
> Dans une dilution, quelle quantité est identique dans la prise de solution mère et dans la fiole de solution fille ?

#### Solution

La prise de solution mère apporte toute la quantité d’éthanol de la fiole, puisque l’on ajoute ensuite uniquement de l’eau. On a $C_1V_1=C_2V_f$, d’où :

$$\begin{aligned}
V_1&=\frac{C_2}{C_1}V_f\\
&=\frac{50}{10}\,\mathrm{mL}\\
&=5\,\mathrm{mL}.
\end{aligned}$$

Il faut donc une **pipette jaugée de 5 mL**, une propipette et une **fiole jaugée de 50 mL**.

1. Verser un peu de $S_1$ dans un bécher propre. Conditionner la pipette avec cette solution, puis ajuster le prélèvement au trait de jauge avec la propipette.
2. Laisser s’écouler le volume étalonné dans la fiole jaugée propre. Celle-ci peut être humide d’eau distillée.
3. Ajouter de l’eau distillée, mélanger puis approcher du trait. Ajuster goutte à goutte, l’œil au niveau du bas du ménisque.
4. Boucher et homogénéiser par retournements.

> [!PIEGE]
> C’est le **volume final** qui doit être de 50 mL. Mesurer séparément un volume d’eau à ajouter n’est pas la procédure d’une dilution jaugée.

### Q13
> [!INDICATION]
> Identifier le produit organique à partir du diagramme de l’éthanol en milieu acide. Équilibrer séparément l’oxydation de l’alcool et la réduction de l’oxydant.

> [!INDICATION]
> Avant d’additionner, chercher un multiple commun des nombres d’électrons. Simplifier les protons et l’eau seulement après l’addition.

#### Solution

Le produit organique retenu pour le dosage est l’acide éthanoïque, et non le dioxyde de carbone de la combustion. En retournant la demi-équation organique de Q9 :

$$\mathrm{CH_3CH_2OH}+\mathrm{H_2O}\longrightarrow\mathrm{CH_3COOH}+4\,\mathrm{H^+}+4\,e^-.$$

Le manganèse passe du degré $+\mathrm{VII}$ au degré $+\mathrm{II}$, d’où la capture de cinq électrons :

$$\mathrm{MnO_4^-}+8\,\mathrm{H^+}+5\,e^-\longrightarrow\mathrm{Mn^{2+}}+4\,\mathrm{H_2O}.$$

On multiplie la première demi-équation par cinq et la seconde par quatre. Vingt électrons s’éliminent. Sur les 32 protons requis par la réduction, 20 sont fournis par l’oxydation :

$$\boxed{5\,\mathrm{CH_3CH_2OH}+4\,\mathrm{MnO_4^-}+12\,\mathrm{H^+}\longrightarrow5\,\mathrm{CH_3COOH}+4\,\mathrm{Mn^{2+}}+11\,\mathrm{H_2O}}$$

La charge totale vaut $+8$ de chaque côté. Pour le bilan de matière, on retiendra que **quatre moles de permanganate oxydent cinq moles d’éthanol**.

### Q14
> [!INDICATION]
> La réduction du permanganate est la même qu’en Q13. Déterminer combien d’ions fer(II) peuvent lui fournir les électrons nécessaires.

#### Solution

Chaque ion fer(II) cède un électron selon $\mathrm{Fe^{2+}}\longrightarrow\mathrm{Fe^{3+}}+e^-$. Il en faut donc cinq pour un ion permanganate :

$$\boxed{\mathrm{MnO_4^-}+5\,\mathrm{Fe^{2+}}+8\,\mathrm{H^+}\longrightarrow\mathrm{Mn^{2+}}+5\,\mathrm{Fe^{3+}}+4\,\mathrm{H_2O}}$$

Ce bilan vaut pour la réduction **menée jusqu’à $\mathrm{Mn^{2+}}$**. Le précipité brun de $\mathrm{MnO_2}$ signalé est un intermédiaire possible ; il ne doit pas être compté comme produit final de la réaction de titrage.

### Q15
> [!INDICATION]
> Que suggèrent la durée de l’étape d’oxydation et l’emploi d’un bain chaud sur la possibilité de repérer une équivalence goutte à goutte ?

#### Solution

Pour un titrage direct, la réaction doit être assez rapide pour que chaque ajout de titrant ait réagi avant que l’on décide si l’équivalence est atteinte. L’oxydation de l’éthanol est **lente** : une coloration violette pourrait persister alors qu’il reste de l’alcool.

On dissocie donc les deux opérations. Un excès connu de permanganate réagit à chaud avec tout l’alcool pendant la durée prévue. Le permanganate restant est ensuite dosé par une réaction avec le fer(II) plus adaptée au titrage. **C’est un titrage en retour**, qui évite de demander à l’oxydation lente de fournir elle-même le signal d’équivalence.

### Q16
> [!INDICATION]
> Commencer par l’équivalence du dernier titrage. Le volume $V_E$ renseigne-t-il sur le permanganate introduit, consommé ou restant ?

> [!INDICATION]
> Faire le bilan dans l’erlenmeyer avant de revenir aux fioles. Seuls 2,00 mL des 50 mL de $S_2$ ont participé à l’oxydation.

#### Solution

Avec des concentrations en $\mathrm{mol\,L^{-1}}$ et des volumes en mL, les produits $CV$ se lisent directement en mmol.

**1. Permanganate restant.** Les ions fer(II) versés représentent $C_4V_E$, soit $2{,}0\,\mathrm{mmol}$. D’après Q14, il y a cinq ions fer(II) par ion permanganate. L’erlenmeyer contenait donc, juste avant ce titrage :

$$n_{\text{restant}}(\mathrm{MnO_4^-})=\frac{C_4V_E}{5}=0{,}40\,\mathrm{mmol}.$$

**2. Permanganate consommé par l’alcool.** L’apport initial est $C_3V_3$, soit $1{,}0\,\mathrm{mmol}$. La différence entre apport et reste est donc $0{,}60\,\mathrm{mmol}$. D’après Q13, la quantité d’alcool dans l’erlenmeyer est :

$$\begin{aligned}
n_{2,\text{prise}}
&=\frac54\left(C_3V_3-\frac{C_4V_E}{5}\right)\\
&=\frac54(1{,}0-0{,}40)\,\mathrm{mmol}.
\end{aligned}$$

$$\boxed{n_{2,\text{prise}}=7{,}5\times10^{-4}\,\mathrm{mol}\quad\text{dans les 2,00 mL prélevés}}$$

**3. Retour aux solutions.** La division par le volume prélevé donne la concentration commune à la prise et à toute la fiole :

$$\begin{aligned}
C_2&=\frac{n_{2,\text{prise}}}{V_2}\\
&=\frac{0{,}75}{2{,}00}\,\mathrm{mol\,L^{-1}}\\
&=0{,}375\,\mathrm{mol\,L^{-1}}\quad\text{(valeur nominale)}.
\end{aligned}$$

Si $n_2$ désigne la quantité dans **l’ensemble de la solution $S_2$**, il faut multiplier celle de la prise par $50/2$, soit 25 :

$$\boxed{n_{2,\text{total}}=C_2V_f\simeq1{,}9\times10^{-2}\,\mathrm{mol}}$$

Enfin $S_2$ est dix fois moins concentrée que $S_1$, d’où une concentration nominale de $3{,}75\,\mathrm{mol\,L^{-1}}$ pour $S_1$ :

$$\boxed{C_1\simeq3{,}8\,\mathrm{mol\,L^{-1}}}$$

> [!METHODE]
> Étiqueter chaque quantité à la fois par **l’espèce** et par **l’opération** : « permanganate restant », « permanganate consommé », « éthanol de la prise ». Les deux facteurs stœchiométriques et le facteur de dilution ont alors chacun une place déterminée.

### Q17
> [!INDICATION]
> Examiner le côté où figurent les protons dans le bilan de Q13. Puis, à un même pH acide, comparer les domaines de l’oxydant et du réducteur introduits.

#### Solution

Le bilan de Q13 consomme des protons. Sans réserve d’acide, le pH pourrait monter pendant l’oxydation et la réduction du permanganate ne suivrait pas nécessairement le bilan choisi. En apportant assez d’acide sulfurique dans un faible volume, on maintient un milieu dans lequel la réduction jusqu’à **$\mathrm{Mn^{2+}}$ dissous** est favorisée ; on évite de compter sur une réduction qui s’arrêterait au dioxyde solide. Côté organique, c’est alors la forme acide qui est favorisée par rapport à l’éthanoate.

Pour exploiter la superposition des diagrammes, on raisonne sur **une verticale de pH fixé**. Le permanganate est dans la région des potentiels élevés, au-dessus du domaine de l’éthanol : aucun potentiel commun ne stabilise les deux réactifs dans les conditions du tracé. En revanche, les produits $\mathrm{Mn^{2+}}$ et $\mathrm{CH_3COOH}$ ont un domaine de coexistence en milieu acide. L’échange d’électrons dans le sens de Q13 est donc thermodynamiquement favorisé.

> [!PIEGE]
> La comparaison des domaines ne donne pas un temps de réaction. Il n’y a aucune contradiction entre une oxydation thermodynamiquement favorisée et la nécessité de chauffer puis d’attendre.

## Pile à combustible à éthanol

La pile sépare spatialement l’oxydation et la réduction. La contrainte déterminante de l’énoncé est ici la **combustion complète** : la demi-équation d’oxydation du dosage ne doit pas être reprise telle quelle.

### Q18
> [!INDICATION]
> Localiser l’arrivée du combustible et celle du comburant. Distinguer le trajet qui peut alimenter un appareil électrique du trajet des porteurs de charge dans l’électrolyte.

> [!INDICATION]
> Dans le modèle à électrolyte protonique, rechercher à quelle électrode des protons sont produits et à quelle électrode ils sont consommés.

#### Solution

Le combustible entre à l’**anode**. Son carbone en sort sous forme de dioxyde de carbone. L’équilibrage avec de l’eau à cette électrode fournit des protons et des électrons. Le dioxygène entre à la **cathode**, où sa réduction consomme ces protons et ces électrons pour produire de l’eau.

```text
                          e⁻ dans le circuit extérieur
                anode (−) ───→ récepteur ───→ cathode (+)

CH₃CH₂OH, H₂O → anode                         cathode ← O₂
                anode → CO₂                   cathode → H₂O

                anode ──→ H⁺ dans l’électrolyte ──→ cathode
```

Les électrons et les protons vont donc tous deux **de l’anode vers la cathode**, mais ne traversent pas la même partie de la pile. L’eau est consommée à l’anode et produite en plus grande quantité à la cathode : il y a bien production nette d’eau.

### Q19
> [!INDICATION]
> Distinguer la facilité d’approvisionnement en combustible, les performances de conversion et les conséquences environnementales.

#### Solution

- **Approvisionnement.** L’éthanol est liquide dans les conditions usuelles : son stockage et son ravitaillement sont plus simples que ceux d’un combustible gazeux tel que le dihydrogène. Il est moins toxique que le méthanol et peut être issu de biomasse. Il reste néanmoins inflammable.
- **Conversion.** La pile utilise le dioxygène de l’air et convertit directement l’énergie chimique en énergie électrique, sans moteur thermique intermédiaire. En pratique, l’oxydation complète de l’éthanol est difficile : la lenteur des réactions impose des électrocatalyseurs et entraîne des pertes de tension. Si l’oxydation reste partielle, toute l’énergie disponible n’est pas récupérée.
- **Environnement.** La possibilité d’utiliser du carbone renouvelable est un atout. En revanche, il y a bien un rejet local de $\mathrm{CO_2}$ ; l’avantage climatique dépend de la filière de production.

### Q20
> [!INDICATION]
> Commencer à l’anode par les atomes de carbone. Équilibrer ensuite O par l’eau, H par les protons et enfin la charge par les électrons.

#### Solution

Une molécule d’éthanol conduit à deux molécules de $\mathrm{CO_2}$. Il manque trois oxygènes du côté de l’alcool : on y ajoute trois molécules d’eau. Il y a alors douze hydrogènes à gauche. Douze protons apparaissent à droite et la conservation de la charge impose que douze électrons soient libérés :

$$\boxed{\text{Anode : }\ \mathrm{C_2H_5OH}+3\,\mathrm{H_2O}\longrightarrow2\,\mathrm{CO_2}+12\,\mathrm{H^+}+12\,e^-}$$

À la cathode, une molécule de dioxygène consomme quatre électrons pour devenir deux molécules d’eau. En prenant trois fois cette demi-équation :

$$\boxed{\text{Cathode : }\ 3\,\mathrm{O_2}+12\,\mathrm{H^+}+12\,e^-\longrightarrow6\,\mathrm{H_2O}}$$

À l’addition, tous les électrons et tous les protons s’éliminent, ainsi que trois molécules d’eau. Il reste bien l’équation de combustion de Q4. Ce contrôle fixe aussi le nombre d’électrons à utiliser dans le calcul énergétique.

### Q21
> [!INDICATION]
> Le potentiel standard du couple qui produit du dioxyde de carbone à partir de l’éthanol n’est pas fourni. Quelle fonction d’état de la réaction globale permet de calculer le travail électrique réversible ?

> [!INDICATION]
> Utiliser les entropies molaires standard et l’enthalpie tabulée calculée en Q6. Vérifier l’homogénéité des unités avant d’introduire la constante de Faraday.

#### Solution

Pour une pile réversible dans les conditions standard, $\Delta_\mathrm{r}G^\circ=-zFU^\circ_{\text{vide}}$, où $z$ est le nombre d’électrons échangés pour la réaction telle qu’elle est écrite. Ici, une mole d’éthanol correspond à $z=12$.

Calculons d’abord l’entropie de réaction pour les mêmes phases qu’en Q4 et Q6 :

$$\begin{aligned}
\Delta_\mathrm{r}S_2^\circ
&=2S_m^\circ(\mathrm{CO_2(g)})+3S_m^\circ(\mathrm{H_2O(l)})-S_m^\circ(\mathrm{C_2H_5OH(l)})-3S_m^\circ(\mathrm{O_2(g)})\\
&=[2\times214+3\times70-161-3\times205]\,\mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-138\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}$$

L’entropie diminue ; c’est cohérent avec la diminution de la quantité de gaz. Contrairement à son enthalpie standard de formation, **l’entropie molaire standard du dioxygène à 298 K n’est pas nulle**.

En kilojoules par mole, le terme entropique vaut environ $-41{,}1$. Ainsi :

$$\begin{aligned}
\Delta_\mathrm{r}G_2^\circ
&=\Delta_\mathrm{r}H_2^\circ-T\Delta_\mathrm{r}S_2^\circ\\
&=[-1369-298(-0{,}138)]\,\mathrm{kJ\,mol^{-1}}\\
&\simeq-1328\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Il faut convertir cette dernière valeur en joules pour diviser par une charge en coulombs :

$$\boxed{U^\circ_{\text{vide}}=\frac{1328\times10^3}{12\times96500}\,\mathrm V\simeq1{,}15\,\mathrm V}$$

> [!PIEGE]
> Soustraire les deux potentiels standard donnés en annexe calculerait la tension d’une autre pile : son produit d’oxydation serait l’acide éthanoïque et non le dioxyde de carbone.

## Le rhodium, catalyseur du reformage

Ces deux questions sont indépendantes du fonctionnement de la pile. Pour le calcul cristallographique, on déterminera d’abord le volume disponible par maille, puis la distance entre plus proches voisins.

### Q22
> [!INDICATION]
> Se repérer par rapport au gaz noble qui précède Rh. Compter les cases de la nouvelle période, en commençant par le bloc $s$.

#### Solution

Le gaz noble qui précède le rhodium est le krypton, de numéro atomique 36, à la fin de la quatrième période. La période suivante commence par deux cases du bloc $s$, puis vient la série de transition $4d$. Avec $Z=45$, Rh occupe la neuvième case après Kr : deux colonnes du bloc $s$, puis sept colonnes dans le bloc $d$.

**Le rhodium se trouve en cinquième période, groupe 9**, dans la colonne du cobalt. Il n’est pas nécessaire de connaître le détail de la répartition des neuf électrons au-delà du cœur krypton entre les sous-couches $4d$ et $5s$ pour localiser cette case.

### Q23
> [!INDICATION]
> Calculer la population de la maille en tenant compte du partage des atomes. Relier ensuite la masse d’une maille à celle d’une mole d’atomes.

> [!INDICATION]
> Sur une face du cube, suivre une diagonale d’un sommet au sommet opposé en passant par l’atome central de la face. Combien de rayons parcourt-on au contact ?

#### Solution

**Masse et volume d’une maille.** Chacun des huit atomes de sommet compte pour un huitième ; chacun des six atomes de face compte pour une moitié. La maille contient donc l’équivalent de quatre atomes. Pour une arête $a$ :

$$\rho=\frac{4M(\mathrm{Rh})}{N_Aa^3}.$$

Le choix le plus simple est de conserver les grammes et les centimètres de l’énoncé. Avec $M$ en $\mathrm{g\,mol^{-1}}$ et $\rho$ en $\mathrm{g\,cm^{-3}}$, on obtient :

$$\begin{aligned}
a^3&=\frac{4M(\mathrm{Rh})}{\rho N_A}\\
&\simeq\frac{412}{12{,}4\times6{,}0\times10^{23}}\,\mathrm{cm^3}\\
&\simeq5{,}54\times10^{-23}\,\mathrm{cm^3}.
\end{aligned}$$

Pour extraire la racine sans calculatrice, on peut lire ce volume comme $55{,}4\times10^{-24}\,\mathrm{cm^3}$. Comme $3{,}8^3$ est proche de 55, l’arête vaut environ $3{,}8\times10^{-8}\,\mathrm{cm}$.

**Géométrie du contact.** Sur la diagonale d’une face, la distance du centre d’un atome de sommet au centre de l’atome de face est $2r$. La diagonale entière vaut donc $4r$, mais aussi $a\sqrt2$. Finalement :

$$\boxed{r_{\mathrm{Rh}}=\frac{a\sqrt2}{4}\simeq1{,}35\times10^{-10}\,\mathrm m\simeq135\,\mathrm{pm}}$$

> [!PIEGE]
> Les atomes ne sont pas tangents le long d’une arête dans la structure cubique à faces centrées. Utiliser $a=2r$ donnerait une distance incompatible avec le contact sommet–centre de face.

## Bilan

Trois contrôles permettent de retrouver les résultats importants sans les mémoriser :

- **Écrire la réaction avec ses phases.** La combustion du glucose est donnée vers l’eau vapeur ; la combustion standard de Q4 et le fonctionnement de la pile sont ici écrits vers l’eau liquide. La différence est une chaleur de changement d’état, pas une différence de stœchiométrie.
- **Suivre les électrons jusqu’au véritable produit.** L’éthanol cède quatre électrons dans le dosage et douze dans la pile. Ce choix commande aussi bien la relation d’équivalence que la valeur de la tension.
- **Identifier ce qui est mesuré.** Le bain mesure un échauffement ; la burette mesure un excès de permanganate par l’intermédiaire du fer(II) ; la masse volumique mesure une masse par volume de maille, et non directement un rayon. C’est le bilan physique ou chimique intermédiaire qui transforme chacune de ces mesures en la grandeur demandée.
