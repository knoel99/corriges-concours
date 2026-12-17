# École polytechnique — Mécanique (Paris, 2e série) 1855 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Le tirage associe une question expérimentale sur les lois du mouvement à l’équilibre d’une tige entre un sol et un mur rugueux. Le texte exprime le frottement en degrés. Il faut donc distinguer l’angle de frottement du coefficient qui figure dans les inégalités de contact.

## Lois du mouvement et expériences

> [!INDICATION]
> Imaginer d’abord un mobile pour lequel le frottement peut être réduit progressivement.

> [!INDICATION]
> Dans un essai d’accélération, distinguer la force qui tire le mobile de la résultante de toutes les forces exercées sur lui.

### Solution

Sur une voie horizontale, on donne une vitesse à un chariot, puis on le laisse libre. Plus les frottements et la traînée sont réduits, plus les distances parcourues pendant des intervalles de temps égaux restent égales. La verticale du poids est compensée par l’appui. Ce comportement conduit, dans un référentiel galiléen, au principe d’inertie, $\sum\vec F=\vec0\Rightarrow\vec v$ constante.

Pour éprouver la loi de la dynamique, on exerce une traction horizontale mesurée et approximativement constante sur le même chariot. On corrige de la résistance au roulement et on relève les positions à intervalles réguliers. Pour des départs au repos, la distance est proportionnelle au carré du temps, donc l’accélération est constante. À masse fixe, doubler la résultante double l’accélération. À résultante fixe, doubler la masse la divise par deux. La direction de l’accélération est celle de la résultante. Ces comparaisons éprouvent $\sum\vec F=m\vec a$ pour une masse constante.

Enfin, deux chariots de masses connues se repoussent par l’intermédiaire d’un ressort léger. En l’absence de résultante extérieure horizontale appréciable, les quantités de mouvement acquises durant la séparation sont opposées. Des capteurs aux deux extrémités d’un ressort de masse négligeable donnent aussi à chaque instant des forces de même intensité et de sens opposés. Les actions réciproques portent sur **deux corps différents**. Ces expériences contrôlent les lois dans la précision des mesures et permettent d’en distinguer les trois contenus.

> [!METHODE]
> Comparer des essais à une seule grandeur modifiée, mesurer la force effective et garder trace des résistances. C’est ce qui permet d’attribuer un changement d’accélération à la masse ou à la résultante.

## Position limite de la tige

> [!INDICATION]
> Isoler la tige et nommer séparément la réaction normale et le frottement à chacun des deux contacts.

> [!INDICATION]
> Prendre le moment au pied de la tige et exprimer les conditions de contact par des inégalités avant de chercher les valeurs limites.

### Solution

La phrase selon laquelle l’intersection des plans est perpendiculaire au plan vertical est littéralement impossible, puisque leur droite commune appartient à ce plan. Prenons la configuration déterminée par les deux indications compatibles, un sol horizontal et un mur vertical, et étudions la tige dans une coupe verticale normale à leur arête. L’angle de frottement est $\varphi=10^\circ$, donc le coefficient sans dimension est $\mu=\tan\varphi$ aux deux appuis.

Soient $\theta$ l’inclinaison de la tige sur le sol, $L$ sa longueur, $P$ son poids appliqué au milieu. Au mur, la réaction comporte une normale horizontale $H$ et une composante verticale $T$ comptée positivement vers le haut. Au sol, l’équilibre des forces impose un frottement horizontal d’intensité $H$, dirigé vers le mur, et une réaction normale $N=P-T$. L’équilibre des moments autour du pied s’écrit
$$H L\sin\theta+T L\cos\theta=\tfrac12 P L\cos\theta.$$
Pour $0<\theta<90^\circ$, $H$ est positif. Posons $s=T/H$. La condition au mur est $|s|\le\mu$ et l’équation des moments donne $P=2H(\tan\theta+s)$. Comme $N=H(2\tan\theta+s)$, la condition au sol $H\le\mu N$ impose
$$2\tan\theta+s\geq1/\mu.$$
Un tel $s\le\mu$ existe seulement si $\tan\theta\ge(1-\mu^2)/(2\mu)$. La condition suffit aussi. On peut alors choisir $s=\mu$ et $H=P/[2(\tan\theta+\mu)]$, ce qui satisfait les deux conditions de frottement. À la position limite, elles sont toutes deux des égalités.

La formule de l’angle double donne $(1-\mu^2)/(2\mu)=\cot(2\varphi)$. Ainsi **la tige fait au moins $70^\circ$ avec le sol et au plus $20^\circ$ avec le mur**. Son écartement horizontal maximal au pied est $L\sin20^\circ$ dans cette configuration.

> [!PIEGE]
> Écrire d’emblée un frottement égal à la valeur maximale à chaque contact ne décrit que la limite recherchée. Les inégalités montrent d’abord de quel côté de cette limite des positions d’équilibre existent.

## Bilan

La loi du mouvement appartient au bilan des forces sur un corps isolé. Pour un corps étendu au repos, le bilan des moments et les conditions propres aux contacts complètent ce bilan.
