# Bac technologique STI2D — Bac STI2D 2I2D AC 2025 - Station de traitement des eaux usées 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e887175a9f1c167164255445c3680534202e3e12#diff-dc0c70616a1c288c3a16326bf7f5d97099cfc0a8d87ba9696f00da432d653429) |

## Présentation du sujet

Cette épreuve d'ingénierie, innovation et développement durable (25-2D2IDACME3) dure 4 heures. Elle prend pour support la station d'épuration de la Feyssine, qui dépollue les eaux et valorise les boues par méthanisation. Le sujet fait travailler la lecture de documents techniques, les conversions d'unités et la vérification de critères à partir d'un calcul.

- **Partie commune, 12 points et 2 h 30 indicatives.** Q1.1 à Q5.4 couvrent le dimensionnement d'une station, les flux et le bilan carbone, le réseau de surveillance, la chaîne de puissance de la centrifugeuse et la compression du sol sous la torchère.
- **Partie spécifique Architecture et construction, 8 points et 1 h 30 indicative.** QA.1 à QC.4 mobilisent l'isolation acoustique, le cheminement des charges, la flexion et le bilan thermique d'une paroi multicouche.

Les deux parties sont indépendantes et demandent des copies séparées. Profiter des questions de lecture ou de conversion comme Q1.3, Q3.1 et QA.2 pour avancer régulièrement. Prévoir du temps pour annoter le DRS1 et relire les comparaisons de seuils. Tous les documents-réponses doivent être rendus. Pour s'entraîner, essayer chaque question, ouvrir une indication si nécessaire, puis reprendre le calcul avant de lire la solution.

## Partie commune

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

Le diagnostic de saturation précède le choix d'implantation et de procédé. Les unités par équivalent-habitant ou par kilogramme de DBO5 éliminée permettent de passer des valeurs unitaires du DT4 au dimensionnement de la station.

### Q1.1

> [!INDICATION]
> Repérer ce que représentent la ligne horizontale et les barres du DT1. Comparer la hauteur des barres à la ligne pour les années précédant la mise en service de la Feyssine.

> [!INDICATION]
> Relier l'écart observé à la capacité de traitement de Saint-Fons, puis exploiter la tendance de la population donnée dans la mise en situation.

#### Solution

De 2006 à 2010, les barres de DBO5 entrante dépassent la charge nominale du DT1. **La station de Saint-Fons était saturée.** La station de la Feyssine permet de prendre en charge une partie des effluents, de délester Saint-Fons et d'accompagner l'augmentation de la population tout en contribuant au respect de la directive sur les eaux résiduaires urbaines. Dès 2011, les charges représentées pour Saint-Fons sont sous la valeur nominale.

> [!METHODE]
> La DBO5, ou demande biochimique en oxygène sur cinq jours, sert à exprimer la pollution entrante. Comparer la DBO5 entrante à la DBO5 nominale, qui correspond à la capacité de traitement de la station.

### Q1.2

> [!INDICATION]
> Reprendre une à une les exigences du DT2. Pour chacune, chercher sur le DT3 un repère géographique ou un symbole de la légende qui la vérifie.

#### Solution

Le site remplit **les quatre exigences d'implantation du DT2**, comme le montre le DT3.

- **Accès** — Le boulevard périphérique à deux fois deux voies permet l'accès des semi-remorques.
- **Milieu récepteur** — Le terrain borde le Rhône, qui reçoit les eaux traitées.
- **Collecte de l'effluent** — Un collecteur d'égout passe à proximité du terrain.
- **Environnement direct** — Le terrain se trouve à l'écart des zones d'habitation indiquées sur le plan, ce qui réduit les nuisances pour les riverains.

### Q1.3

> [!INDICATION]
> Repérer l'unité de chaque coefficient dans le DT4. Le dénominateur désigne la grandeur par laquelle il faut multiplier.

> [!INDICATION]
> Dans le DR1, vérifier l'unité demandée pour chaque case. Pour le coût, commencer par obtenir un montant en euros.

#### Solution

Le DT4 donne des valeurs unitaires. On multiplie la surface ou le coût unitaire par la capacité en équivalents-habitants et l'énergie unitaire par la masse de DBO5 éliminée.

Pour le filtre planté de roseaux, on note $C$ la capacité en équivalents-habitants et $s$ la surface par équivalent-habitant.

$$S=C\,s$$

$$S=300\,000\times 10\ \mathrm{m^2}$$

$$\boxed{S=3\,000\,000\ \mathrm{m^2}}$$

Pour les boues activées, $m_{\mathrm{DBO5}}$ désigne la masse éliminée et $e_u$ l'énergie par kilogramme éliminé.

$$E=m_{\mathrm{DBO5}}\,e_u$$

$$E=17\,100\times 3{,}2\ \mathrm{kWh}$$

$$\boxed{E=54\,720\ \mathrm{kWh}}$$

Pour le biofiltre, on note $c_u$ le coût par équivalent-habitant.

$$C_{\mathrm{inv}}=C\,c_u$$

$$C_{\mathrm{inv}}=\frac{300\,000\times 2\,142}{10^6}\ \text{millions d'euros}$$

$$\boxed{C_{\mathrm{inv}}=642{,}6\ \text{millions d'euros}}$$

> [!PIEGE]
> Le nombre d'équivalents-habitants caractérise une capacité de traitement. La masse de DBO5 caractérise la quantité de pollution éliminée. Pour commencer un calcul, écrire l'unité du coefficient au complet afin de voir quelle grandeur se simplifie.

### Q1.4

> [!INDICATION]
> Éliminer d'abord les traitements qui dépassent l'emprise disponible. Comparer ensuite les lignes « Énergie consommée » et « Coût investissement » des colonnes encore possibles.

#### Solution

Les $400\,000\ \mathrm{m^2}$ disponibles permettent d'implanter les boues activées ($318\,000\ \mathrm{m^2}$) ou le biofiltre ($75\,000\ \mathrm{m^2}$). Le filtre planté de roseaux exige $3\,000\,000\ \mathrm{m^2}$. **Le traitement par boues activées à aération prolongée est le plus adapté.** Parmi les solutions qui tiennent sur le terrain, il consomme le moins d'énergie et coûte le moins cher à l'investissement. Il demande $54\,720\ \mathrm{kWh}$ et 68,4 M€, contre $76\,950\ \mathrm{kWh}$ et 642,6 M€ pour le biofiltre.

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

On suit les flux d'énergie du procédé puis leurs effets dans le bilan proposé. La siccité est la fraction massique de matière sèche. Une boue plus sèche contient moins d'eau pour une même masse de matière sèche.

### Q2.1

> [!INDICATION]
> Identifier dans la légende du DT5 le type de trait utilisé pour l'énergie. Suivre les flèches qui traversent le contour de chaque station.

> [!INDICATION]
> Pour le type 2, suivre aussi la branche de biogaz qui revient vers le procédé et repérer où elle est utilisée.

#### Solution

Les traits continus du DT5 indiquent les flux d'énergie.

**Type 1, sans digestion**

- Entrée — Énergie électrique pour les traitements de l'eau et des boues.
- Sortie d'énergie représentée — Aucune.

**Type 2, avec digestion**

- Entrées — Énergie électrique pour les deux traitements et énergie chimique du gaz fourni par le réseau GRDF.
- Sorties — Énergie chimique du biogaz réinjecté sur le réseau GRDF et énergie thermique perdue via la torchère en cas de surpression du gazomètre.

Dans la STEU de type 2, **une partie du biogaz est utilisée en interne pour chauffer le digesteur**.

> [!METHODE]
> Le périmètre de l'étude fixe ce qu'est une entrée ou une sortie. Les boues sèches sortent sous la forme d'un flux de matière dans le DT5. Leur valorisation comme combustible compte ensuite dans le bilan du DR2.

### Q2.2

> [!INDICATION]
> Associer l'énergie annuelle au facteur en kilogrammes équivalent CO₂ par kilowattheure. Vérifier par les unités que le calcul donne bien un impact par an.

#### Solution

On multiplie l'énergie électrique annuelle $E_{\mathrm{el}}$ par le facteur d'émission $a_{\mathrm{el}}$.

$$I_{\mathrm{el}}=a_{\mathrm{el}}E_{\mathrm{el}}$$

$$I_{\mathrm{el}}=6\,160\,000\times 0{,}1$$

La ligne (1) du DR2 pour le type 1 reçoit **$616\,000$ kg éq. CO₂ par an**.

### Q2.3

> [!INDICATION]
> Convertir l'énergie annuelle réinjectée en équivalent CO₂ à l'aide du facteur donné. Examiner le rôle du signe déjà imprimé dans la case du DR2.

#### Solution

Avec le facteur d'émissions évitées $a_{\mathrm{gaz}}$ et l'énergie annuelle du biogaz réinjecté $E_{\mathrm{gaz}}$, la contribution au bilan est négative.

$$I_{\mathrm{gaz}}=-a_{\mathrm{gaz}}E_{\mathrm{gaz}}$$

$$I_{\mathrm{gaz}}=-5\,296\,000\times 0{,}2$$

La ligne (4) du DR2 donne **$-1\,059\,200$ kg éq. CO₂ par an pour le type 2**. Le signe moins est déjà imprimé dans la case. Pour le type 1, cette ligne vaut **0**.

> [!PIEGE]
> Une case qui comporte déjà un signe moins reçoit la valeur absolue sur le blanc. Dans le calcul du total, on reprend une seule fois le signe du crédit d'émissions évitées.

### Q2.4

> [!INDICATION]
> Additionner les cinq lignes dans chaque colonne de bilan, en gardant le signe de chaque valeur.

> [!INDICATION]
> Pour expliquer l'écart, chercher dans le DR2 les postes qui baissent grâce à la digestion et ceux qui augmentent.

#### Solution

L'impact total de chaque type est la somme algébrique des cinq postes du DR2. Les calculs sont exprimés en kilogrammes équivalent CO₂ par an.

$$I_1=616\,000+0+89\,005+0+575\,600$$

$$\boxed{I_1=1\,280\,605\ \mathrm{kg}\,\text{éq.}\,\mathrm{CO_2\cdot an^{-1}}}$$

$$I_2=760\,000+1\,284\,700+9\,767-1\,059\,200-106\,000$$

$$\boxed{I_2=889\,267\ \mathrm{kg}\,\text{éq.}\,\mathrm{CO_2\cdot an^{-1}}}$$

L'écart $I_1-I_2$ représente $391\,338$ kg éq. CO₂ par an, soit environ 31 % de $I_1$. **La digestion des boues réduit l'impact du bilan étudié.** La valorisation du biogaz et des boues séchées et la baisse des émissions liées au transport compensent la hausse des postes de consommation d'électricité et de gaz.

> [!METHODE]
> Pour calculer la baisse relative, prendre pour référence le bilan sans digestion. Ainsi, le taux de réduction est le rapport $\frac{I_1-I_2}{I_1}$. Les postes d'électricité, de gaz, de transport et de fin de vie sont comparés sur le même périmètre du DR2.

## Partie 3 — Comment la maîtrise de l'information permet de garantir la sécurité des personnes ?

Dans une adresse IPv4, le masque fixe la longueur du préfixe réseau. Les bits restants servent à identifier les hôtes. Le DT6 ajoute un plan d'adressage qui réserve une plage aux bornes pour organiser leur déploiement.

### Q3.1

> [!INDICATION]
> Compter les bits de la partie hôte à partir du masque. Repérer les deux combinaisons déjà réservées dans l'ensemble des adresses du sous-réseau.

> [!INDICATION]
> Sur chacun des quatre octets du DT6, partir du poids 128 à gauche et diviser le poids par deux à chaque colonne. Additionner les poids associés aux bits à 1.

#### Solution

Le masque $255.255.0.0$ fixe les 16 premiers bits du réseau. Les 16 bits restants permettent $2^{16}$ combinaisons. L'adresse de réseau $172.16.0.0$ et l'adresse de diffusion $172.16.255.255$ sont réservées.

$$\boxed{N_{\max}=2^{16}-2}$$

Le réseau peut donc adresser **65 534 hôtes**. La conversion de la première borne se fait octet par octet.

$$
\begin{array}{c|c|c}
\text{Octet binaire} & \text{Somme des poids actifs} & \text{Octet décimal}\\ \hline
\mathtt{10101100} & 128+32+8+4 & 172\\
\mathtt{00010000} & 16 & 16\\
\mathtt{00110010} & 32+16+2 & 50\\
\mathtt{11001000} & 128+64+8 & 200
\end{array}
$$

L'adresse de la borne nº 1 est **172.16.50.200**.

> [!PIEGE]
> Le DT6 affiche les quatre octets d'une adresse IPv4 complète sous le libellé « numéro d'hôte ». Avec le masque du sujet, les deux derniers octets remplissent la partie hôte. Les deux premiers donnent le préfixe du réseau.

### Q3.2

> [!INDICATION]
> Reporter la plage « Bornes WiFi » du DT6. Chercher une adresse dans cette plage qui conserve le préfixe du réseau et se distingue de l'adresse de la première borne.

#### Solution

On peut attribuer **172.16.50.201** à la borne nº 2 si cette adresse est libre. Elle appartient au réseau $172.16.0.0/16$ et à la plage réservée aux bornes par le DT6, de 172.16.50.0 à 172.16.50.255. Elle est distincte de celle de la borne nº 1.

### Q3.3

> [!INDICATION]
> Relier la place disponible pour les bornes, la couverture Wi-Fi du site et la transmission d'une alerte de détection. Préciser l'action rendue possible par l'information reçue.

#### Solution

La plage du DT6 comprend **256 adresses** dans le réseau $/16$, de quoi adresser les 150 bornes. Celles-ci assurent la couverture Wi-Fi prévue sur le site. Les détecteurs multigaz peuvent ainsi transmettre en temps réel les alertes à la supervision par le réseau de la station. **Le personnel peut être prévenu et secouru rapidement en cas de détection de gaz nocif.**

Les deux extrémités de la plage Wi-Fi sont comprises dans l'ensemble des adresses utilisables. L'adresse de réseau et l'adresse de diffusion de Q3.1 se trouvent en dehors de cette plage.

## Partie 4 — Comment justifier l'utilisation d'un séparateur de boues biologiques ?

La chaîne de puissance décrit les conversions d'énergie. Ensuite, le modèle de rotation utilise la masse du volume étudié, le rayon et la vitesse angulaire. À masse et rayon donnés, l'effort centrifuge est proportionnel au carré de la vitesse angulaire.

### Q4.1

> [!INDICATION]
> Identifier le composant qui change la nature de l'énergie. Suivre les flèches de part et d'autre de ce composant jusqu'aux organes qui tournent.

#### Solution

Sur la chaîne de puissance du DR3, les flux sont les suivants.

- Alimentation → variateur de vitesse — Énergie électrique, déjà indiquée.
- Variateur de vitesse → moteur — **Énergie électrique.**
- Moteur → multiplicateur à arbres parallèles — **Énergie mécanique de rotation.**
- Multiplicateur → bol et vis conique — **Énergie mécanique de rotation.**

### Q4.2

> [!INDICATION]
> Exprimer l'angle couvert en un tour, puis ramener la quantité de tours annoncée à une seconde.

#### Solution

Avec $n$ en tours par minute, on utilise $2\pi$ radians par tour et 60 secondes par minute.

$$\Omega_{\mathrm{bol}}=\frac{2\pi n}{60}$$

$$\boxed{\Omega_{\mathrm{bol}}\approx 272\ \mathrm{rad\cdot s^{-1}}}$$

### Q4.3

> [!INDICATION]
> Repérer la vitesse angulaire que l'énoncé fixe pour la suite. Utiliser les autres paramètres dans le DT7 et surveiller l'unité du résultat avant la conversion.

#### Solution

On applique le DT7 avec la vitesse de $300\ \mathrm{rad\cdot s^{-1}}$ imposée pour la suite.

$$F_{\mathrm{cb}}=\rho_{\mathrm{boues}}V_{\mathrm{bol}}R_{\mathrm{bol}}\Omega_{\mathrm{bol}}^2$$

$$F_{\mathrm{cb}}=\frac{1\,200\times 1\times 0{,}335\times 300^2}{1\,000}\ \mathrm{kN}$$

$$\boxed{F_{\mathrm{cb}}=36\,180\ \mathrm{kN}}$$

> [!PIEGE]
> La vitesse de $300\ \mathrm{rad\cdot s^{-1}}$ est une donnée de calcul imposée à partir de cette question. La force dépend de son carré. Le quotient par $1\,000$ à la fin sert uniquement à passer des newtons aux kilonewtons.

### Q4.4

> [!INDICATION]
> Comparer les forces obtenues pour les deux phases et utiliser la coupe de la centrifugeuse pour expliquer le trajet de chacune.

#### Solution

$$\boxed{F_{\mathrm{cb}}>F_{\mathrm{ce}}}$$

Dans les conditions du modèle, la force vaut $36\,180\ \mathrm{kN}$ pour les boues et $30\,200\ \mathrm{kN}$ pour l'eau. **La centrifugation permet de séparer les deux phases.** Les solides, plus denses, se concentrent près de la paroi du bol et sont convoyés par la vis. La phase liquide, plus proche de l'axe, est évacuée à l'autre extrémité.

À rayon, volume et vitesse identiques dans le modèle, l'effort calculé augmente avec la masse volumique. Le rapport des forces vaut environ $1{,}20$, ce qui revient à un effort environ 20 % plus élevé pour les boues.

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

Le volume d'inox sert à déterminer la charge sur les cornières. Pour le sol, la donnée de charge est le poids de la dalle équipée. Une contrainte moyenne de compression est une force normale répartie sur une surface.

### Q5.1

> [!INDICATION]
> Décomposer le tube en deux cylindres de même hauteur. Lequel faut-il retrancher pour conserver seulement l'inox ?

> [!INDICATION]
> Représenter une coupe circulaire. En suivant un diamètre entier, compter le nombre d'épaisseurs de matière traversées.

#### Solution

Le fût est un cylindre creux. Son diamètre intérieur $D_i$ s'obtient à partir du diamètre extérieur $D$ et de l'épaisseur $e$ du DT8.

$$D_i=D-2e$$

Avec $D=1{,}50\ \mathrm{m}$ et $e=0{,}010\ \mathrm{m}$, le diamètre intérieur est de $1{,}48\ \mathrm{m}$. Le volume de matière est la différence des deux volumes cylindriques de hauteur $H$.

$$V_f=\frac{\pi H}{4}\bigl(D^2-D_i^2\bigr)$$

$$V_f=\frac{7\pi}{4}(1{,}50^2-1{,}48^2)\ \mathrm{m^3}$$

$$\boxed{V_f\approx 0{,}328\ \mathrm{m^3}}$$

> [!METHODE]
> En coupe, la matière a la forme d'une couronne. La différence des aires des deux disques donne l'aire de cette couronne. On multiplie cette aire par la hauteur pour retrouver le volume du fût.

### Q5.2

> [!INDICATION]
> Passer du volume de matière à la masse du fût, puis faire le bilan des masses portées par les cornières.

> [!INDICATION]
> Convertir la masse totale en poids avec l'accélération de la pesanteur. Utiliser ensuite l'hypothèse de répartition égale.

#### Solution

Le fût est en inox 316, de masse volumique $\rho_{\mathrm{inox}}=8\,000\ \mathrm{kg\cdot m^{-3}}$.

$$m_f=\rho_{\mathrm{inox}}V_f$$

On utilise le volume avant arrondi pour déterminer la masse du fût.

$$\boxed{m_f\approx 2\,621\ \mathrm{kg}}$$

Le poids du fût et des équipements de masse $m_{\mathrm{eq}}$ est supposé réparti également sur les quatre cornières.

$$P_c=\frac{(m_f+m_{\mathrm{eq}})g}{4}$$

Avec les $1\,250\ \mathrm{kg}$ d'équipements, **chaque cornière supporte environ $9{,}49\ \mathrm{kN}$**.

> [!PIEGE]
> Exprimer la masse en kilogrammes et le poids en newtons. Garder le volume non arrondi jusqu'au calcul du poids par cornière, puis convertir en kilonewtons.

### Q5.3

> [!INDICATION]
> Sur la vue de dessus du DT8, repérer le contour porteur en contact avec le terrain et lire les deux cotes du rectangle.

> [!INDICATION]
> Répartir le poids total fourni sur cette surface. Mettre le résultat dans la même unité que la contrainte admissible avant de conclure.

#### Solution

Le DT8 cote la dalle rectangulaire à $4{,}00\ \mathrm{m}$ par $2{,}50\ \mathrm{m}$.

$$S_{\mathrm{dalle}}=L\,l$$

$$\boxed{S_{\mathrm{dalle}}=10{,}0\ \mathrm{m^2}}$$

La contrainte de compression moyenne résulte du poids $P$ de la dalle équipée.

$$\sigma_{\mathrm{sol}}=\frac{P}{S_{\mathrm{dalle}}}$$

$$\sigma_{\mathrm{sol}}=\frac{200\,000}{10{,}0}\ \mathrm{Pa}$$

$$\boxed{\sigma_{\mathrm{sol}}=0{,}020\ \mathrm{MPa}}$$

Cette valeur est inférieure à la contrainte admissible de $0{,}10\ \mathrm{MPa}$. **Le sol peut supporter la dalle équipée selon le modèle de compression de l'énoncé.**

> [!METHODE]
> Un newton par mètre carré donne un pascal. Pour exprimer la contrainte en mégapascals, diviser la valeur en pascals par $10^6$. La contrainte calculée représente ici un cinquième de la valeur admissible.

### Q5.4

> [!INDICATION]
> Comparer les produits du rejet direct et de la combustion. Reprendre ensuite le critère mécanique de Q5.3 pour répondre sur l'implantation.

#### Solution

**La torchère est pertinente pour traiter un excédent de méthane.** La combustion du méthane produit du dioxyde de carbone et de l'eau. Du fait du fort pouvoir de réchauffement du méthane, le rejet direct de cet excédent contribuerait davantage à l'effet de serre que le CO₂ issu de sa combustion. La contrainte calculée sous la dalle étant admissible, **l'implantation est possible au regard de la portance du sol étudiée**.

## Partie spécifique — Architecture et construction

## Partie A — Comment réduire les nuisances issues du local compresseur biogaz pour le voisinage ?

Le DTS3 fournit un modèle simplifié de transmission acoustique. On lit l'affaiblissement du mur, puis on le retranche au niveau émis. Le doublage se choisit en fonction de la limite de bruit du sujet.

### QA.1

> [!INDICATION]
> Repérer dans DTS2 l'exigence « Nuisances sonores ». Rechercher dans la mise en situation de la partie A la donnée qui caractérise les compresseurs.

#### Solution

Le DTS2 fixe **$L_{p,\max}=45\ \mathrm{dB}$**, avec un niveau extérieur exigé strictement inférieur à cette valeur. Le niveau sonore émis par les compresseurs est **$L_w=95\ \mathrm{dB}$**, donné dans l'énoncé.

### QA.2

> [!INDICATION]
> Isoler mentalement un mètre carré de mur. Lire son épaisseur sur le DTS1, puis exprimer le volume de la tranche en mètres cubes.

#### Solution

Le DTS1 indique une épaisseur de béton armé de **$e=0{,}16\ \mathrm{m}$**. La masse surfacique s'obtient en multipliant la masse volumique par cette épaisseur.

$$m_s=\rho e$$

$$m_s=2\,500\times 0{,}16\ \mathrm{kg\cdot m^{-2}}$$

$$\boxed{m_s=400\ \mathrm{kg\cdot m^{-2}}}$$

Pour une surface de $1\ \mathrm{m^2}$, la tranche de mur a un volume de $0{,}16\ \mathrm{m^3}$. Sa masse de $400\ \mathrm{kg}$ est donc rapportée à ce mètre carré.

### QA.3

> [!INDICATION]
> Sur le DTS3, reporter la masse surfacique en abscisse. Monter jusqu'à la courbe, puis lire l'ordonnée correspondante.

> [!INDICATION]
> Utiliser la relation de transmission donnée sous la courbe en identifiant le niveau émis et l'affaiblissement.

#### Solution

Sur la courbe du DTS3, à $400\ \mathrm{kg\cdot m^{-2}}$, on lit **$R_w\approx 46\ \mathrm{dB}$**. La relation fournie donne le niveau sonore perçu à l'extérieur.

$$L_p=L_w-R_w$$

$$L_p\approx (95-46)\ \mathrm{dB}$$

$$\boxed{L_p\approx 49\ \mathrm{dB}}$$

> [!METHODE]
> Le DTS3 donne deux accès à l'affaiblissement. La courbe utilise la masse surfacique. Le tableau s'appuie sur la composition du mur, ce qui permet de choisir un doublage.

### QA.4

> [!INDICATION]
> Comparer le niveau extérieur à la limite du DTS2. En cas de dépassement, isoler l'affaiblissement qui permettrait de passer sous cette limite.

> [!INDICATION]
> Dans le tableau du DTS3, retrouver le type et l'épaisseur du mur avant de choisir un doublage.

#### Solution

Le niveau extérieur estimé est supérieur à $45\ \mathrm{dB}$. **Le mur nu ne satisfait pas l'exigence acoustique.** Pour respecter le seuil strict, il faut dépasser un affaiblissement de $50\ \mathrm{dB}$.

D'après le tableau du DTS3, un **doublage collé en laine minérale de type 10 + 100 mm** sur le mur en béton de 160 mm porte l'affaiblissement à $54\ \mathrm{dB}$.

$$L_{p,\text{doublage}}=(95-54)\ \mathrm{dB}$$

Avec **$41\ \mathrm{dB}$** à l'extérieur, le mur doublé satisfait le seuil dans le modèle du sujet.

> [!PIEGE]
> Le tableau donne l'affaiblissement du mur doublé complet. Utiliser directement cette valeur dans la formule du DTS3. Le mot « inférieur » dans l'exigence impose de prévoir un niveau extérieur strictement sous la limite.

## Partie B — Comment valider l'intégrité structurale du local de déshydratation ?

On modélise d'abord la transmission des charges de la dalle et de la centrifugeuse vers la poutre. L'état limite ultime contrôle la résistance et l'état limite de service contrôle ici la déformation en usage.

### QB.1

> [!INDICATION]
> Sur le plan du DRS1, identifier le côté portant sur l'IPE450 et son appui opposé. Repérer la cote qui correspond à la distance entre les deux.

> [!INDICATION]
> Partager une bande de dalle portant entre ces deux appuis en deux portions égales. Reporter sur le plan la frontière obtenue sur toute la longueur de la poutre.

#### Solution

La dalle porte dans le sens des $8{,}00\ \mathrm{m}$ entre la poutre IPE450 et le mur. Sur le DRS1, tracer la médiane parallèle à ces appuis, à $4{,}00\ \mathrm{m}$ de la poutre. **Hachurer la bande du côté de l'IPE450**, sur toute la longueur de $8{,}30\ \mathrm{m}$.

$$S_i=L\,\frac{b}{2}$$

Avec $L$ la longueur de la poutre et $b$ la largeur entre la poutre et le mur, on obtient **$S_i=33{,}2\ \mathrm{m^2}$**.

> [!METHODE]
> Une bande de dalle de largeur constante, prise perpendiculairement aux appuis, transmet la moitié de son poids propre à chaque appui dans le modèle retenu. En répétant ce partage le long de la poutre, on obtient une largeur d'influence constante.

### QB.2

> [!INDICATION]
> À partir de la surface d'influence, former le volume de béton alvéolé. Passer successivement à la masse, au poids en newtons, puis au poids en décanewtons.

> [!INDICATION]
> Pour obtenir une charge par mètre de poutre, répartir le poids de cette portion sur la longueur de la poutre.

#### Solution

La portion de dalle a pour volume $S_i e$, avec $e=0{,}16\ \mathrm{m}$. On note $g_0$ l'accélération de la pesanteur et $g$ la charge linéique permanente demandée.

$$P_i=\rho S_i e g_0$$

$$P_i=\frac{1\,500\times 33{,}2\times 0{,}16\times 9{,}81}{10}\ \mathrm{daN}$$

$$\boxed{P_i\approx 7\,817\ \mathrm{daN}}$$

Ce poids est réparti uniformément sur la longueur de la poutre.

$$g=\frac{P_i}{L}$$

$$\boxed{g\approx 942\ \mathrm{daN\cdot m^{-1}}}$$

> [!PIEGE]
> Le passage aux décanewtons divise la valeur en newtons par 10. La division suivante, par une longueur, donne des $\mathrm{daN\cdot m^{-1}}$. La charge obtenue représente la contribution permanente du poids propre de la dalle sur l'IPE450.

### QB.3

> [!INDICATION]
> Relever dans le DTS4 les symboles aux deux extrémités. Pour les charges, distinguer les flèches présentes tout le long de la poutre des flèches isolées.

#### Solution

Représenter **un appui simple à chaque extrémité**, conformément au DTS4. Tracer les flèches verticales descendantes de la **charge uniformément répartie de la dalle** sur toute la portée et **deux charges ponctuelles descendantes** pour les actions de la centrifugeuse sur la poutre.

Pour placer ces deux flèches, reprendre les abscisses $2{,}95\ \mathrm{m}$ et $5{,}35\ \mathrm{m}$ mesurées depuis l'appui gauche sur le DTS4. Laisser le schéma du DRS1 sans valeurs.

```text
 ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   Charge de la dalle
               ↓           ↓                 Charges de la centrifugeuse
 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   Poutre IPE450
 △                                       △
○ ○                                     ○ ○  Appuis simples
```

> [!METHODE]
> Les deux appuis fournissent des réactions verticales dans ce modèle. Les flèches épaisses du DTS4 situent les points d'application des charges de la centrifugeuse.

### QB.4

> [!INDICATION]
> Lire le maximum sur le diagramme de moment à l'ELU. Dans le DTS5, choisir la ligne du profil et la colonne du module de section.

> [!INDICATION]
> Convertir les centimètres cubes en millimètres cubes pour associer le module à la limite élastique. Comparer ensuite les amplitudes des moments.

#### Solution

Sur le diagramme à l'ELU du DTS4, on relève **$M_{\max}=4{,}092\cdot 10^8\ \mathrm{N\cdot mm}$**. Le module de section $W_{\mathrm{el},z}$ est donné en $\mathrm{cm^3}$ dans le DTS5.

$$\boxed{W_{\mathrm{el},z}=1\,499{,}69\times 10^3\ \mathrm{mm^3}}$$

Le DTS5 adopte la convention de signe $M_f=-R_e W_{\mathrm{el},z}$. La limite élastique vaut $R_e=250\ \mathrm{N\cdot mm^{-2}}$.

$$M_f=-250\times 1\,499\,690\ \mathrm{N\cdot mm}$$

$$\boxed{M_f=-374\,922\,500\ \mathrm{N\cdot mm}}$$

On compare les valeurs absolues. Le moment maximal vaut $409{,}2\ \mathrm{kN\cdot m}$ pour un moment admissible d'environ $374{,}9\ \mathrm{kN\cdot m}$. **La poutre IPE450 est insuffisante vis-à-vis de la contrainte de flexion à l'ELU.**

> [!METHODE]
> La limite $R_e$ en mégapascals s'exprime aussi en newtons par millimètre carré. Le produit par un module de section en millimètres cubes donne bien un moment en newtons-millimètres. On peut aussi diviser $M_{\max}$ par $W_{\mathrm{el},z}$ pour obtenir la contrainte maximale, ici environ $273\ \mathrm{MPa}$.

### QB.5

> [!INDICATION]
> Lire l'ordonnée extrême de la courbe de déformée à l'ELS et prendre sa valeur absolue.

> [!INDICATION]
> Pour appliquer le critère du DTS5, relever la distance entre les deux appuis de la poutre. Garder la même unité pour les deux flèches.

#### Solution

Le DTS4 indique une flèche de $-29\ \mathrm{mm}$ au point le plus déformé à l'ELS, soit **$29\ \mathrm{mm}$ en valeur absolue**. La portée $L$ est de $8\,300\ \mathrm{mm}$.

$$f_{\mathrm{adm}}=\frac{L}{250}$$

$$\boxed{f_{\mathrm{adm}}=33{,}2\ \mathrm{mm}}$$

L'amplitude de $29\ \mathrm{mm}$ est inférieure à la limite. **Le critère de flèche est satisfait à l'ELS.**

> [!PIEGE]
> Les deux dimensions en plan ont des rôles distincts. Pour la charge d'influence, on prend la moitié de la distance entre le mur et la poutre. Pour le critère de flèche, la longueur utilisée est la portée entre les deux appuis de la poutre.

### QB.6

> [!INDICATION]
> Reprendre les verdicts obtenus à l'ELU et à l'ELS. Déterminer si le choix de la poutre remplit l'ensemble des conditions.

#### Solution

**L'IPE450 doit être écartée pour ce chargement.** La flèche est admissible à l'ELS et le moment de flexion dépasse la limite à l'ELU. Le profil retenu doit satisfaire les deux critères.

Avec le même acier et à moment maximal inchangé, on peut traduire le critère de résistance en un module de section minimal.

$$W_{\mathrm{el},z,\min}=\frac{|M_{\max}|}{R_e}$$

$$W_{\mathrm{el},z,\min}\approx 1{,}64\cdot10^6\ \mathrm{mm^3}$$

Il faut ensuite vérifier la flèche avec le profil retenu.

## Partie C — Comment réduire la consommation d’énergie du méthaniseur ?

En régime stationnaire dans une paroi plane, les résistances en série s'ajoutent. Elles comprennent le passage dans les couches et les échanges de surface. Le flux à travers la paroi est ensuite calculé pour l'ensemble de sa surface.

### QC.1

> [!INDICATION]
> Déterminer le sens du flux qui traverse une paroi latérale et choisir la ligne correspondante dans le tableau des résistances de surface.

> [!INDICATION]
> Sur la coupe, parcourir la paroi de l'intérieur à l'extérieur. Associer à chaque couche son épaisseur en mètres et sa conductivité, puis appliquer les relations de DTS6.

#### Solution

La paroi latérale est verticale, donc le flux qui la traverse est horizontal. Le DTS6 donne **$R_{\mathrm{si}}=0{,}13\ \mathrm{m^2\cdot K\cdot W^{-1}}$** et **$R_{\mathrm{se}}=0{,}04\ \mathrm{m^2\cdot K\cdot W^{-1}}$**.

$$
\begin{array}{l|c|c}
\text{Couche} & \text{Épaisseur }e & \text{Conductivité }\lambda\\
 & \mathrm{m} & \mathrm{W\cdot m^{-1}\cdot K^{-1}}\\ \hline
\text{Béton} & 0{,}200 & 1{,}75\\
\text{Polystyrène expansé} & 0{,}100 & 0{,}043\\
\text{Air} & 0{,}010 & 0{,}024\\
\text{Aluminium} & 0{,}002 & 230
\end{array}
$$

$$R_t=R_{\mathrm{si}}+\sum_i\frac{e_i}{\lambda_i}+R_{\mathrm{se}}$$

$$R_t=\left(0{,}13+\frac{0{,}200}{1{,}75}+\frac{0{,}100}{0{,}043}+\frac{0{,}010}{0{,}024}+\frac{0{,}002}{230}+0{,}04\right)\mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R_t\approx 3{,}03\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

$$U=\frac{1}{R_t}$$

$$\boxed{U\approx 0{,}330\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

> [!METHODE]
> Le polystyrène apporte environ $2{,}33\ \mathrm{m^2\cdot K\cdot W^{-1}}$, soit la plus grande contribution au total. À épaisseur donnée, une faible conductivité augmente la résistance. Prendre l'inverse du total donne la transmission thermique par mètre carré pour un écart de température d'un kelvin.

### QC.2

> [!INDICATION]
> Repérer la résistance applicable à cette étape. Calculer l'écart entre la température du méthaniseur et celle de l'air extérieur, puis utiliser la surface totale des parois latérales.

#### Solution

L'intérieur est à $37\,^\circ\mathrm C$ et l'extérieur à $-10\,^\circ\mathrm C$. On utilise la valeur imposée pour la suite de $R_t$, soit $3{,}15\ \mathrm{m^2\cdot K\cdot W^{-1}}$.

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

L'écart est de $47\ \mathrm K$. Le flux traverse la paroi de l'intérieur vers l'extérieur.

$$\Phi_{\mathrm{sortant}}=\frac{S\Delta T}{R_t}$$

$$\Phi_{\mathrm{sortant}}=\frac{574\times 47}{3{,}15}\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{sortant}}\approx 8\,564\ \mathrm W}$$

> [!PIEGE]
> Les températures sont données en degrés Celsius, mais leur différence a la même valeur numérique en kelvins. Repartir de la résistance indiquée dans « Pour la suite », indépendamment du résultat de QC.1.

### QC.3

> [!INDICATION]
> Définir un bilan positif quand le méthaniseur reçoit plus de chaleur qu'il n'en perd. Écrire la différence des flux avec cette convention.

#### Solution

On prend le flux apporté par les boues comme un apport et le flux traversant la paroi comme une perte.

$$\Delta\Phi=\Phi_{\mathrm{entrant}}-\Phi_{\mathrm{sortant}}$$

$$\Delta\Phi\approx (5\,787-8\,564)\ \mathrm W$$

$$\boxed{\Delta\Phi\approx -2\,777\ \mathrm W}$$

### QC.4

> [!INDICATION]
> À température constante, établir la condition d'équilibre entre les apports et les pertes. Utiliser la valeur absolue du bilan pour estimer l'action nécessaire.

#### Solution

**Les apports thermiques des boues sont insuffisants pour maintenir $37\,^\circ\mathrm C$.** On peut apporter environ **$2{,}8\ \mathrm{kW}$ de chaleur** avec un échangeur alimenté par un circuit d'eau chaude, par exemple avec de la chaleur récupérée sur l'installation. Une régulation permet d'ajuster l'apport au déficit thermique.

> [!METHODE]
> À la consigne, la somme de l'apport des boues et de l'appoint doit équilibrer les déperditions. On peut écrire cet équilibre avec $\Phi_{\mathrm{entrant}}+\Phi_{\mathrm{appoint}}=\Phi_{\mathrm{sortant}}$.

## Bilan

- **Dimensionnement et bilan carbone.** Appliquer chaque coefficient à sa grandeur de référence. Retenir les procédés compatibles avec la surface disponible, puis comparer leur consommation et leur coût. Pour le bilan carbone, additionner les postes avec leur signe et calculer une réduction relative à partir du cas de référence.
- **Réseau et chaîne de puissance.** Les bits d'hôte déterminent la capacité d'adressage. La plage réservée et la couverture Wi-Fi font le lien entre l'adressage des bornes et la remontée des alarmes. Dans une chaîne de puissance, localiser le convertisseur avant de nommer les flux qui l'entourent.
- **Pression et acoustique.** Identifier la surface d'application de l'effort. Convertir les contraintes dans une unité commune avant de les comparer. Pour les parois acoustiques, distinguer le niveau émis, l'affaiblissement et la valeur perçue à comparer au seuil.
- **Structure.** Sur le DRS1, repérer le sens de portée de la dalle puis la portée propre de la poutre. L'IPE450 satisfait le contrôle de la flèche à l'ELS et dépasse sa capacité de flexion à l'ELU. Un profil doit satisfaire les deux vérifications.
- **Thermique.** Partir des épaisseurs en mètres et des résistances de surface, puis distinguer le coefficient surfacique $U$ de la puissance traversant toute la paroi. Le bilan dans les conditions du sujet révèle un déficit d'environ $2{,}8\ \mathrm{kW}$ à compenser pour maintenir la consigne.
