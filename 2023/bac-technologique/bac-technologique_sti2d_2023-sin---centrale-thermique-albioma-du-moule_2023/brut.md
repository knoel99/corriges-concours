# Bac technologique STI2D — 2023-SIN - Centrale thermique Albioma du Moule 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2460341275f9511cdca05790ed6a4c8639dfbe6c#diff-85dc3edd04e123eacc684a90029ae127bb1e514347de9abd3623cfb501abab3a) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable comprend une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé. Les questions 1 à 5 portent sur la cogénération et le bilan énergétique de la centrale du Moule. Les questions 6 à 10 étudient la transmission des mesures, de la boucle 4–20 mA au bus RS485.

## Partie relative aux enseignements communs

### Q1

#### Solution

La bagasse est le résidu fibreux de la canne après extraction du jus. L’utiliser comme combustible **valorise un déchet local et renouvelable**, réduit la consommation de charbon et augmente la part des énergies renouvelables dans la production guadeloupéenne.

D’après le DTR1, Gardel livre sa bagasse à la centrale pendant la campagne sucrière. La centrale fournit en retour **de la vapeur et de l’électricité** à la sucrerie. Elle lui transmet aussi des données de fonctionnement. La proximité des installations, visible sur le DTR2, réduit les transports de bagasse et leurs coûts. Elle raccourcit les conduites de vapeur et limite ainsi les pertes thermiques.

### Q2

#### Solution

La combustion chauffe l’eau de la chaudière et produit de la vapeur surchauffée. Cette vapeur permet d’entraîner le groupe turbo-alternateur, qui fournit l’électricité. Un échangeur permet de livrer de la chaleur utile à la sucrerie, notamment sous forme de vapeur. **La production conjointe d’électricité et de chaleur utile par le même procédé est une cogénération** (DTR3).

| Combustible à l’origine | Part de la puissance produite (DTR1) | Avantages | Inconvénients |
| --- | ---: | --- | --- |
| Charbon | **80 %** | PCI élevé, stockable et utilisable hors campagne sucrière. | Ressource fossile non renouvelable, polluante et fortement émettrice de gaz à effet de serre. |
| Bagasse | **20 %** | Résidu local et renouvelable, disponible à proximité pendant la campagne. | PCI quatre fois plus faible que celui du charbon, approvisionnement saisonnier. |

### Q3

#### Solution

L’énergie primaire d’un combustible est le produit de sa masse par son énergie massique de combustion. Notons $e_{\mathrm C}$ celle du charbon et $e_{\mathrm b}$ celle de la bagasse.

$$e_{\mathrm b} = \frac{e_{\mathrm C}}{4}$$

$$E_{\mathrm{pC}} = m_{\mathrm C}\,e_{\mathrm C}$$

$$E_{\mathrm{pC}} = 150\,000 \times 8{,}141\;\mathrm{MWh}$$

$$\boxed{E_{\mathrm{pC}} = 1\,221\,150\;\mathrm{MWh}}$$

$$E_{\mathrm{pb}} = m_{\mathrm b}\,e_{\mathrm b}$$

$$E_{\mathrm{pb}} = 150\,000 \times \frac{8{,}141}{4}\;\mathrm{MWh}$$

$$\boxed{E_{\mathrm{pb}} = 305\,287{,}5\;\mathrm{MWh}}$$

$$E_{\mathrm{ptot}} = E_{\mathrm{pC}} + E_{\mathrm{pb}}$$

$$\boxed{E_{\mathrm{ptot}} = 1\,526\,437{,}5\;\mathrm{MWh}}$$

### Q4

#### Solution

On suppose que la puissance de 60 MW est maintenue pendant les 365 jours de l’année et que les masses de la Q3 sont consommées sur cette période.

$$E_{\mathrm f} = P_{\mathrm f}\,\Delta t$$

$$E_{\mathrm f} = 60 \times (365 \times 24)\;\mathrm{MWh}$$

$$\boxed{E_{\mathrm f} = 525\,600\;\mathrm{MWh}}$$

Le rendement rapporte l’énergie finale à l’énergie primaire consommée sur la même durée.

$$\eta = \frac{E_{\mathrm f}}{E_{\mathrm{ptot}}}$$

$$\eta = \frac{525\,600}{1\,526\,437{,}5}$$

$$\boxed{\eta \approx 34{,}4\;\%}$$

### Q5

#### Solution

La bagasse est disponible surtout pendant la campagne sucrière. La centrale risquerait de manquer de combustible hors campagne ou après une faible récolte. À énergie primaire égale, il faut **quatre tonnes de bagasse pour remplacer une tonne de charbon**, ce qui accroît les besoins de stockage et de manutention.

Pour assurer l’approvisionnement toute l’année, la centrale peut stocker une partie de la bagasse dans des conditions adaptées et **compléter avec d’autres biomasses**, comme le bois et les résidus forestiers cités dans le DTR1. La diversification des sources renouvelables à l’échelle du réseau réduit aussi la dépendance à la récolte de canne.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

Le DTR4 indique **15 m** de portée pour le RS232C et **1 à 2 km** pour la boucle de courant. La boucle 4–20 mA convient donc aux quelques centaines de mètres de la liaison avec Gardel. Elle peut également desservir plusieurs récepteurs.

La droite du DTR6 associe 4 mA à 0 °C et 20 mA à 300 °C. On interpole entre ces deux points.

$$T = T_{\min} + \frac{I_s-I_{\min}}{I_{\max}-I_{\min}}\,(T_{\max}-T_{\min})$$

$$T = \frac{12-4}{20-4}\times 300\;{}^\circ\mathrm{C}$$

$$\boxed{T = 150\;{}^\circ\mathrm{C}}$$

Graphiquement, on trace l’horizontale d’ordonnée 12 mA jusqu’à la droite, puis on projette le point d’intersection sur l’axe des températures. On lit **150 °C**.

### Q7

#### Solution

Le débitmètre possède une sortie active qui impose le courant de la boucle. On raccorde **en série** les entrées de la salle de contrôle de la centrale, de l’enregistreur et de la salle de contrôle de Gardel, puis on ferme la boucle sur la sortie du débitmètre. Le même courant traverse ainsi les trois entrées. En parallèle, il se partagerait entre les branches.

Le DTR5 prévoit deux fils par capteur. Pour 100 boucles séparées, il faut donc **200 fils de 500 m**, soit la longueur cumulée de conducteurs suivante.

$$L_{\mathrm{boucle}} = N\,n_{\mathrm{fils}}\,d$$

$$L_{\mathrm{boucle}} = 100\times 2\times 500\;\mathrm{m}$$

$$\boxed{L_{\mathrm{boucle}} = 100\,000\;\mathrm{m}}$$

Cela correspond à 50 000 m de câble à deux conducteurs. On suppose que le tarif $p$ de 0,25 € s’applique à un mètre de fil de cuivre.

$$C_{\mathrm{boucle}} = p\,L_{\mathrm{boucle}}$$

Pour 100 000 m de fil, le coût est de **25 000 €**. Si le tarif porte sur le mètre de câble à deux conducteurs, les 50 000 m coûtent 12 500 €.

### Q8

#### Solution

Le RS485 transmet un signal différentiel sur la paire A–B. En **semi-duplex**, les deux sens de transmission utilisent les **deux mêmes fils** à tour de rôle. Dans l’organisation du DTR7, le maître adresse une requête à un capteur numéroté. Le capteur interrogé prend alors la parole sur le bus et renvoie sa mesure numérique.

Avec un tronc commun de 500 m, le métrage de fil de transmission est donné par la relation suivante.

$$L_{\mathrm{bus}} = 2d$$

$$L_{\mathrm{bus}} = 1\,000\;\mathrm{m}$$

Les conducteurs du bus coûtent **250 €** à 0,25 € par mètre de fil. L’économie de fil se traduit par une économie de coût $\Delta C$.

$$\Delta C = C_{\mathrm{boucle}} - C_{\mathrm{bus}}$$

Sur le cuivre de transmission, l’économie vaut **24 750 €**. Le DTR4 donne une capacité de 32 émetteurs et 32 récepteurs pour la configuration décrite. Avec ces interfaces, il faut segmenter le bus pour raccorder les 100 capteurs. Le calcul porte sur la paire commune le long du parcours de 500 m.

Si le tarif porte sur le mètre de câble à deux conducteurs, les 500 m du bus coûtent 125 € et l’économie est de 12 375 €.

### Q9

#### Solution

Dans le chronogramme du DTR8, les bits de données sont repérés de D0 à D7. L’octet de poids fort PF a seulement D0 à 1, ce qui donne **1**. L’octet de poids faible pf a D0, D1 et D2 à 1, ce qui donne **7**. Le poids de l’octet fort vaut $2^8$ dans la valeur numérique $n$.

$$n = 2^8\,\mathrm{PF} + \mathrm{pf}$$

$$n = 256\times 1+7$$

$$\boxed{T = 263\;{}^\circ\mathrm{C}}$$

La réponse comprend sept octets (numéro du capteur, code fonction, nombre d’octets de mesure, deux octets de mesure et deux de CRC). Chaque octet est transmis avec son bit de début et son bit d’arrêt, soit dix bits sur la ligne.

$$N_{\mathrm{bits}} = 7 \times (8+1+1)$$

$$\boxed{N_{\mathrm{bits}} = 70\;\mathrm{bits}}$$

Avec un débit $D$ de $10^6$ bits par seconde, la durée d’émission de la trame est la suivante.

$$t = \frac{N_{\mathrm{bits}}}{D}$$

$$t = \frac{70}{10^6}\;\mathrm{s}$$

$$\boxed{t = 70\;\mu\mathrm{s}}$$

### Q10

#### Solution

**Le RS485 convient à la modernisation** si le bus est dimensionné pour la distance, le débit et le nombre de capteurs. Il mutualise les fils entre capteurs et transmet les mesures sous forme numérique. Le protocole décrit dans les DTR7 et DTR8 permet d’identifier le capteur par son adresse et de détecter des erreurs de transmission grâce au CRC. La réduction du métrage de fil diminue les besoins en cuivre et le coût de câblage. Le suivi des mesures aide à repérer les dérives de fonctionnement de la centrale.

## Bilan

La cogénération valorise conjointement l’électricité et la chaleur. La bagasse réduit les besoins en charbon et son apport saisonnier est complété par d’autres ressources. Pour transmettre les mesures, le passage des boucles 4–20 mA à un bus RS485 partagé réduit fortement le métrage de cuivre.
