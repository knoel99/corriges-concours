# Agro-Véto TB — Physique-chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Édition partielle. Les parties A, B et D sont traitées en entier. La partie C couvre C5, C6, C8, C9, C11 à C15 et C19. Elle donne des éléments de compréhension pour C1 à C4, C7, C10 et C18. Les calculs de production du gaz demandés en C16, C17 et C20 restent ouverts.

Dans cette épreuve de trois heures, les quatre parties sont indépendantes. Le jury relève que de nombreuses copies avaient peu de temps à consacrer à la diffusion. Cette partie mobilise un bilan de particules et les conditions aux limites, indépendamment de la chimie organique.

## A — Spectrométrie à temps de vol et chlore naturel

### A1 à A4 — Accélération de l’ion

> [!INDICATION]
> Placez les points I, O et F sur le schéma. L’ion de charge positive accélère dans le sens du champ, mais le sens du champ se lit d’abord sur les potentiels. Pour contrôler le travail, le produit d’une charge par une tension doit avoir la dimension d’une énergie.

**A1.** Dans un référentiel galiléen, un système dont la résultante des forces extérieures est nulle conserve une vitesse vectorielle constante. Il reste au repos ou décrit un mouvement rectiligne uniforme. Un référentiel galiléen est un référentiel dans lequel ce principe d’inertie est vérifié.

**A2.** Sur la figure 1, le potentiel diminue de $I$ vers $O$, dans le sens positif de l’axe. Le champ uniforme est donc $\vec E=(U/d)\,\vec u_x$.

**A3.** La force qui s’exerce sur l’ion positif vaut $\vec F_e=q\vec E$. Son travail de $I$ à $O$ est $W_{I\to O}=\vec F_e\cdot\overrightarrow{IO}=(qU/d)d=qU>0$.

**A4.** Dans le référentiel galiléen du spectromètre, la variation d’énergie cinétique est égale à la somme des travaux des forces extérieures. La particule part du repos et son poids est négligé. D’où $mv_O^2/2=qU$, puis $v_O=\sqrt{2qU/m}$.

### A5 à A7 — Zone de vol

> [!INDICATION]
> Le temps commence au point O. Entre O et F, quelle force reste-t-il dans le modèle ? Écrivez les conditions initiales avant d’intégrer. Testez votre expression du temps de vol en doublant la masse à charge inchangée.

**A5.** Dans cette seconde zone, la résultante est nulle. La deuxième loi de Newton donne $m\,\mathrm{d}\vec v/\mathrm{d}t=\vec 0$. Avec $x(0)=0$ et $v_x(0)=v_O$, on obtient $v_x(t)=v_O$ et $x(t)=v_Ot$.

**A6.** Au détecteur $x=L$, soit $t_f=L/v_O=L\sqrt{m/(2qU)}$. La distance $d$ entre les armatures disparaît du résultat puisque leur différence de potentiel fixe le travail reçu. Le chronomètre mesure le trajet de longueur $L$.

**A7.** À charge et tension identiques, le temps de vol croît comme la racine carrée de la masse. Les ions formés à partir des isotopes plus lourds arrivent plus tard. Des pics à des instants distincts permettent ainsi d’identifier plusieurs masses après étalonnage. L’intensité du signal est liée à l’effectif collecté.

### A8 à A11 — Lecture du spectre

> [!INDICATION]
> Écrivez les deux isotopes de chaque molécule sous les trois pics. Combien d’atomes de chlore 35 apporte une molécule du pic central ? Multipliez les effectifs par le nombre d’atomes, puis normalisez sur tous les atomes.

**A8.** Les deux noyaux contiennent 17 protons. Le chlore 35 contient $35-17=18$ neutrons et le chlore 37 en contient 20.

**A9.** Pour un ion moléculaire portant une charge élémentaire, les associations 35–35, 35–37 et 37–37 donnent trois pics, aux masses nominales 70, 72 et 74. L’ordre 37–35 conduit au même pic que 35–37.

**A10.** Les hauteurs relatives 100, 63 et 10 représentent, à un facteur commun près, 173 molécules ionisées et donc 346 atomes. Le décompte en chlore 35 est $2\times100+63=263$, et celui en chlore 37 est $63+2\times10=83$. On obtient environ **76,0 % de chlore 35 et 24,0 % de chlore 37**, en supposant une même réponse instrumentale pour les trois espèces.

**A11.** La moyenne pondérée par ces fractions vaut $0{,}760\times35{,}0+0{,}240\times37{,}0=35{,}48\ \mathrm{g\,mol^{-1}}$, soit $35{,}5\ \mathrm{g\,mol^{-1}}$ au dixième.

## B — Datation d’un zircon

### B1 à B3 — Structure de l’ion silicate

> [!INDICATION]
> Dans la configuration de l’atome, relevez le plus grand nombre quantique principal et les électrons externes. Dans l’ion silicate, ajoutez quatre électrons pour la charge globale négative. Ne placez pas de cinquième doublet sur le silicium.

**B1.** La configuration externe du zirconium est $4d^2 5s^2$. Le plus grand nombre quantique principal vaut 5, ce qui situe l’élément en cinquième période. C’est un élément du bloc $d$ de groupe 4. La perte des quatre électrons externes conduit à la configuration fermée du krypton pour $\mathrm{Zr}^{4+}$, ce qui explique la stabilité de l’état d’oxydation +IV.

**B2.** Comme le carbone, le silicium a quatre électrons de valence. Pour $\mathrm{SiO}_4^{4-}$, on dénombre $4+4\times 6+4=32$ électrons de valence. Quatre liaisons simples Si–O en mobilisent huit. Chacun des quatre oxygènes porte trois doublets libres et une charge formelle $-1$. Le silicium a une charge formelle nulle.

**B3.** Quatre doublets liants entourent le silicium, sans doublet libre central. Le type VSEPR $\mathrm{AX}_4$ donne un tétraèdre dont les angles O–Si–O valent idéalement $109{,}5^\circ$. Le coin plein représente une liaison dirigée vers l’observateur, le coin hachuré une liaison dirigée vers l’arrière.

![Figure 1 — Représentation de Cram de l’ion silicate](figures/silicate.svg)

### B4 à B7 — Cinétique de disparition

> [!INDICATION]
> Justifiez l’ordre un par le caractère élémentaire et unimoléculaire. Contrôlez la solution intégrée en prenant t = 0. Une demi-vie plus courte doit correspondre à une constante de désintégration plus grande.

**B4.** Pour l’acte élémentaire unimoléculaire, $v_{\mathrm{disp}}(A)=-\mathrm{d}[A]/\mathrm{d}t=k[A]$.

**B5.** L’intégration entre $0$ et $t$ de $\mathrm{d}[A]/[A]=-k\,\mathrm{d}t$ donne $\ln([A]/[A]_0)=-kt$, puis $[A]=[A]_0e^{-kt}$.

**B6.** À la demi-vie, $[A]=[A]_0/2$, soit $e^{-kt_{1/2}}=1/2$. Ainsi $t_{1/2}=\ln(2)/k$.

**B7.** Exprimées en années, les deux demi-vies donnent $k_{235}=\ln(2)/(704\times10^6)=9{,}85\times10^{-10}\ \mathrm{an^{-1}}$ et $k_{238}=\ln(2)/(4{,}47\times10^9)=1{,}55\times10^{-10}\ \mathrm{an^{-1}}$.

### B8 à B10 — Comparer les chronomètres

> [!INDICATION]
> Notez séparément les noyaux parents qui restent et ceux qui ont fourni un descendant stable. Après division par la quantité actuelle de parent, la concentration initiale disparaît. Pour le diagnostic de concordance, comparez les deux âges d’une même roche.

**B8.** On tire $t=\ln([A]_0/[A])/k$. La seule mesure de la concentration actuelle ne donne pas la concentration au moment de la cristallisation.

**B9.** Si le plomb initial est négligeable, ou si l’on mesure uniquement le plomb radiogénique, chaque noyau parent disparu fournit un noyau fils stable dans le modèle. En système fermé vis-à-vis du parent et du fils, $[B]=[A]_0-[A]$, d’où $[B]/[A]=e^{kt}-1$. Les constantes demandées sont $a=k$ et $b=1$. L’estimation $t=\ln(1+[B]/[A])/k$ utilise ainsi un rapport actuel et ne requiert plus $[A]_0$.

**B10.** On associe le plomb 206 à l’uranium 238 et le plomb 207 à l’uranium 235.

| Échantillon | Âge issu de Pb 206/U 238 | Âge issu de Pb 207/U 235 |
| --- | --- | --- |
| Zircon 1 | $\ln(1+0{,}965)/k_{238}=4{,}36$ Ga | $\ln(1+71{,}9)/k_{235}=4{,}36$ Ga |
| Zircon 2 | $\ln(1+0{,}797)/k_{238}=3{,}78$ Ga | $\ln(1+58{,}8)/k_{235}=4{,}16$ Ga |

Les chronomètres s’accordent pour le **zircon 1, d’âge voisin de 4,36 milliards d’années**. Leur désaccord pour le zircon 2 est incompatible avec les hypothèses du modèle fermé retenu.

## C — Carbone 11 et thermochimie

### C1 à C4 — Lecture du schéma de marquage (éléments de réponse)

> [!INDICATION]
> Repérez le carbone enrichi sur la dernière structure de la page 7 et suivez le groupe carbonyle. La polarité d’une liaison carbone–métal explique pourquoi l’eau modifie l’espèce organique. N’attribuez pas un groupe alcool au carbone qui reçoit simplement un proton.

Le composé 1 est un organomagnésien vinylique. Dans sa liaison carbone–magnésium, le carbone porte une charge partielle négative. Cette polarité rend compte de son caractère basique et nucléophile. *Anhydre* signifie dépourvu d’eau, alors qu’*aprotique* qualifie un milieu qui ne fournit pas de proton labile. L’eau protonerait ce carbone et donnerait la liaison C–H correspondante. Dans le produit 2, le carbone marqué devient celui du groupe carboxyle, ce que représente $\mathrm{CH_2{=}CH{-}{}^{11}C(=O)OH}$. Sa double liaison carbone–carbone est conservée.

### C5 à C11 — Fonction amide et réactivité

> [!INDICATION]
> Pour identifier la fonction créée, suivez la liaison du carbone carbonylé à son voisin. Pour l’équilibre acido-basique, comparez l’acide réactif et l’acide conjugué de la base. Vérifiez le sens du calcul en vous demandant lequel des deux acides a le plus petit pKa.

**C5.** La fonction formée est une **amide**. Le carbone du carbonyle est directement lié à un azote.

**C6.** L’acide carboxylique et l’amine libres échangent d’abord un proton. Le carboxylate et l’ammonium formés constituent un sel. Le premier est peu électrophile et le second ne dispose plus du doublet libre nécessaire à l’attaque.

**C7 et C10, éléments de réponse.** Le schéma fait intervenir un dérivé activé de l’acide. Le remplacement de son groupe partant se comprend par une addition de l’azote sur le carbone carbonylé, suivie d’une élimination qui rétablit le carbonyle. La liaison formée relie ainsi l’azote de la pipéridine au carbone marqué.

**C8.** En notant $\mathrm{B}$ la DIPEA, l’équilibre acido-basique s’écrit $\mathrm{RCOOH+B\rightleftharpoons RCOO^-+BH^+}$. Sa constante vaut $K=10^{\mathrm{p}K_a(\mathrm{BH^+})-\mathrm{p}K_a(\mathrm{RCOOH})}=10^{10{,}0-4{,}5}\simeq3{,}2\times10^5$. L’équilibre favorise les ions.

**C9.** Dans le dérivé 5, le groupe lié au carbonyle est un meilleur groupe partant. Le carbone acyle devient ainsi plus réactif vis-à-vis de l’amine.

**C11.** Les deux amines peuvent capter un proton et peuvent en principe se comporter comme nucléophiles vis-à-vis du dérivé activé. La DIPEA est une base encombrée. Elle accepte un proton tout en étant moins apte que la pipéridine à attaquer le carbone du carbonyle. Cette différence distingue les rôles de base et de partenaire de couplage.

### C12 à C15 — Grandeurs thermodynamiques standard

> [!INDICATION]
> La loi de Hess utilise les coefficients stœchiométriques aussi bien pour les espèces gazeuses que pour les solides. L’enthalpie standard de formation d’un élément dans son état de référence vaut zéro. Son entropie molaire standard à 298 K ne vaut généralement pas zéro. Convertissez les joules et les kilojoules avant de calculer l’énergie libre.

**C12.** En appliquant la loi de Hess aux données à 298 K, la somme des enthalpies standard de formation des produits moins celle des réactifs vaut $[2(-110{,}5)-588{,}9]-[2(-393{,}5)+0]=-22{,}9\ \mathrm{kJ\,mol^{-1}}$. La réaction telle qu’écrite est exothermique.

**C13.** La même combinaison stœchiométrique des entropies molaires donne $\Delta_r S^\circ=2(197{,}7)+46{,}3-[2(213{,}8)+28{,}7]=-14{,}6\ \mathrm{J\,K^{-1}\,mol^{-1}}$.

**C14.** Dans l’approximation d’Ellingham, $\Delta_r H^\circ$ et $\Delta_r S^\circ$ sont considérées constantes dans l’intervalle de température, en l’absence de changement d’état. À $T=1123\ \mathrm K$, on trouve $\Delta_r G^\circ(T)=\Delta_r H^\circ-T\Delta_r S^\circ=-22{,}9+1123\times0{,}0146=-6{,}50\ \mathrm{kJ\,mol^{-1}}$. La grandeur $\Delta_r G^\circ$ varie donc avec $T$.

**C15.** La relation $\Delta_r G^\circ=-RT\ln K_1^\circ$ conduit à $K_1^\circ=\exp(6504/(8{,}31\times1123))\simeq2{,}01$, sans unité.

### C18 et C19 — Température et pression

> [!INDICATION]
> Pour la dépendance en température, dérivez le logarithme de la constante. Pour une variation de pression à température constante, examinez au contraire le quotient réactionnel et comptez les quantités de gaz de part et d’autre.

**C18, relation générale.** La loi de Van’t Hoff s’écrit $\mathrm d\ln K^\circ/\mathrm dT=\Delta_r H^\circ/(RT^2)$, où $T$ s’exprime en kelvins.

**C19.** Dans le modèle des gaz parfaits avec solides purs, une compression à température constante multiplie les pressions partielles gazeuses par le même facteur. Comme la somme des coefficients stœchiométriques des gaz vaut autant du côté des produits que de celui des réactifs, ces facteurs se compensent dans le quotient réactionnel. La pression totale seule ne déplace donc pas cet équilibre.

## D — Diffusion dans l’argile

### D1 à D5 — Bilan de particules

> [!INDICATION]
> Dessinez les deux faces de la tranche et une flèche vers le haut à chaque face. La variation de population dans la tranche est une entrée moins une sortie. Pour conclure que les flux sont égaux, utilisez explicitement le régime stationnaire et l’absence de terme de disparition dans le bilan demandé.

**D1.** Les mouvements microscopiques aléatoires se produisent dans toutes les directions. Si la densité est supérieure en profondeur, davantage de particules peuvent traverser une section depuis le côté le plus peuplé. Il en résulte un flux net vers la surface, opposé au gradient de densité.

**D2.** Le nombre d’entités est un comptage. La densité $n$ est en $\mathrm{m^{-3}}$ et le flux total $\Phi$ en $\mathrm{s^{-1}}$. Dans $\Phi=-DS\,\partial n/\partial z$, le produit d’une surface et d’un gradient de densité est en $\mathrm{m^{-2}}$. On obtient donc $[D]=\mathrm{m^2\,s^{-1}}$.

**D3.** La quantité entrant par la face du bas pendant $\mathrm dt$ est $\delta_eN=\Phi(z,t)\,\mathrm dt$.

**D4.** La quantité sortant par la face du haut est $\delta_sN=\Phi(z+\mathrm dz,t)\,\mathrm dt$.

**D5.** Dans le modèle de transport du sujet, sans création ni disparition dans la tranche, la variation de son stock vaut $[\Phi(z,t)-\Phi(z+\mathrm dz,t)]\mathrm dt$. En régime stationnaire, cette variation vaut zéro. Ainsi $\partial\Phi/\partial z=0$ et le flux est uniforme.

### D6 à D10 — Profil, flux et temps caractéristique

> [!INDICATION]
> Un flux uniforme impose une pente constante du profil. Vérifiez les deux conditions aux limites sur la fonction trouvée. Pour interpréter le rapport stock/débit, pensez au temps de renouvellement d’une quantité donnée.

**D6.** La loi de Fick à $D$ et $S$ constants impose une dérivée $\mathrm dn/\mathrm dz=-\Phi/(DS)$ constante. La densité est affine. Sa valeur nulle à $z=0$ annule le terme constant. Sa valeur $n_0$ à $z=-H$ fixe la pente à $-n_0/H$, donc $n(z)=-n_0z/H$.

**D7.** La dérivée du profil vaut $-n_0/H$. En la reportant dans la loi de Fick, on obtient $\Phi=DSn_0/H>0$, orienté vers les $z$ croissants.

**D8.** Le rapport $\tau=N/\Phi$ est en secondes.

**D9.** Au débit stationnaire, il faudrait une durée $\tau$ pour qu’un nombre d’entités égal au stock présent dans la couche franchisse une section. C’est un temps caractéristique du modèle, qui ne fixe pas le temps de parcours de chaque particule.

**D10.** En divisant le stock $N=n_0SH/2$ par le flux $DSn_0/H$, on trouve $\tau=H^2/(2D)$. Ce temps croît comme le carré de la distance.

### D11 à D13 — Ordres de grandeur et limites

> [!INDICATION]
> Passez des secondes aux années avant de comparer aux demi-vies du document 1. Multiplier la profondeur par dix doit multiplier le temps de diffusion par cent. Cherchez ensuite ce qui manque au bilan de particules lorsque les noyaux se désintègrent dans la couche.

**D11.** Avec $D=10^{-11}\ \mathrm{m^2\,s^{-1}}$ et une année d’environ $3{,}16\times10^7\ \mathrm s$, le temps caractéristique est $1{,}25\times10^{14}\ \mathrm s\simeq4{,}0\times10^6$ ans à 50 m. À 500 m, il vaut cent fois plus, soit $1{,}25\times10^{16}\ \mathrm s\simeq4{,}0\times10^8$ ans.

**D12.** Pour les déchets dits à vie courte, le document évoque des demi-vies d’au plus 31 ans et une forte décroissance en environ 300 ans. Ce délai est très inférieur au premier temps de diffusion estimé. Pour les déchets à vie longue, le document indique qu’ils concentrent 99,9 % de l’activité du stock considéré. Une couche plus épaisse allonge le temps caractéristique et laisse ainsi davantage de temps à la décroissance. Un temps caractéristique de diffusion ne constitue pas à lui seul une garantie de confinement pour tous les radionucléides.

**D13.** Un stock réel est fini. La décroissance radioactive et la migration peuvent faire baisser la densité à la profondeur de stockage. Un dépôt récent ne présente pas immédiatement un profil stationnaire. Si la décroissance était intégrée au bilan pendant la traversée, le nombre d’entités de l’isotope étudié diminuerait dans chaque tranche et le flux ne serait plus uniforme, même en régime stationnaire.
