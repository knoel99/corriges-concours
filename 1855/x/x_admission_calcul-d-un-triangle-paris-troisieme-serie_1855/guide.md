# École polytechnique — Calcul d’un triangle (Paris, 3e série) 1855 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

On connaît cette fois trois longueurs d’arcs. Résoudre le triangle demande de calculer ses trois angles intérieurs, puis d’en déduire la surface. L’excès sphérique est assez petit pour rendre sensible un arrondi prématuré.

## Angles du triangle

> [!INDICATION]
> Diviser chaque longueur d’arc par le rayon avant d’appliquer une fonction trigonométrique.

> [!INDICATION]
> Choisir la formule des cosinus qui exprime un côté angulaire au moyen des deux autres et de leur angle compris.

### Solution

Les longueurs sont $a=71{,}284\ \mathrm m$, $b=94{,}998\ \mathrm m$, $c=110{,}749\ \mathrm m$, sur une sphère de rayon $R=442{,}488\ \mathrm m$. Notons $u=a/R$, $v=b/R$, $w=c/R$. Ces trois nombres sont les longueurs angulaires en radians. La loi des cosinus donne
$$\cos A=\frac{\cos u-\cos v\cos w}{\sin v\sin w},\quad
\cos B=\frac{\cos v-\cos w\cos u}{\sin w\sin u},\quad
\cos C=\frac{\cos w-\cos u\cos v}{\sin u\sin v}.$$
Les angles intérieurs sont les arccosinus dans $(0,\pi)$. Ils valent en radians $0{,}6972332863$, $1{,}0213838870$, $1{,}4402048979$, soit, à la seconde d’arc près,
$$\boxed{A\simeq39^\circ56'55'',\quad B\simeq58^\circ31'16'',\quad C\simeq82^\circ31'04''.}$$

> [!METHODE]
> L’ordre des angles doit suivre celui des arcs opposés. Les valeurs obtenues croissent bien de A à C.

## Surface en mètres carrés

> [!INDICATION]
> Conserver les angles calculés avant leur conversion en degrés, minutes et secondes.

> [!INDICATION]
> Former leur excès sur un angle plat et revenir au rayon de la sphère.

### Solution

Avec les valeurs non arrondies, l’excès sphérique vaut $E=A+B+C-\pi\simeq0{,}01722941755$. La formule de Girard donne alors
$$\boxed{S=R^2 E\simeq 3\,373{,}44\ \mathrm m^2.}$$
Un contrôle indépendant utilise la formule de l’Huilier. Avec $s=(u+v+w)/2$,
$$\tan(E/4)=\sqrt{\tan(s/2)\tan((s-u)/2)\tan((s-v)/2)\tan((s-w)/2)}.$$
Les trois longueurs vérifient les inégalités triangulaires et l’évaluation donne le même excès positif.

> [!PIEGE]
> Un arrondi au degré avant la somme effacerait une partie importante de l’excès, qui vaut ici un peu moins d’un degré.

## Bilan

Le rayon intervient une première fois pour convertir chaque côté en angle au centre, puis au carré pour convertir l’excès angulaire en aire. Garder la précision intermédiaire dans les deux étapes.
