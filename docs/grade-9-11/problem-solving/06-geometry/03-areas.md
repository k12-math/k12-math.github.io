---
title: "Areas"
source: "https://courseware.cemc.uwaterloo.ca/40/127/assignments/1068"
course: "Problem Solving and Mathematical Discovery"
---

# Areas

## Written solution — Problem 148

!!! info ""

    **Problem 148**

    In the diagram, points $X$, $Y$, and $Z$ are on the sides of $\triangle UVW$, as shown. Line segments $UY$, $VZ$, and $WX$ intersect at $P$. Point $Y$ is on $VW$ such that $VY:YW=4:3$. If $\triangle PYW$ has an area of $30$ and $\triangle PZW$ has an area of $35$, determine the area of $\triangle UXP$.

    ![X lies on UV, Y lies on VW, and Z lies on UW.](../../../assets/cemc/problem-solving/36bf79f5-problem148-1.svg)

??? success "Solution"

    Let the areas of $\triangle PYV$, $\triangle PZU$, $\triangle UXP$, and $\triangle XVP$ be $a$, $b$, $c$, and $d$, respectively.

    ![](../../../assets/cemc/problem-solving/b9cb4291-problem148-2.svg)

    Since $\displaystyle\frac{|\triangle PYV|}{|\triangle PYW|}=\frac{VY}{YW}=\frac{4}{3}$,

    then $|\triangle PYV|=\frac{4}{3}\times |\triangle PYW|=\frac{4}{3}(30)=40$.

    Thus, $a=40$.

    Also, $\displaystyle\frac{|\triangle VZW|}{|\triangle VZU|}=\frac{ZW}{ZU}=\displaystyle\frac{|\triangle PZW|}{|\triangle PZU|}$ or $|\triangle VZW|\times |\triangle PZU| = |\triangle PZW| \times |\triangle VZU|$.

    Thus, $\displaystyle\frac{|\triangle VZU|}{|\triangle PZU|}=\frac{|\triangle VZW|}{|\triangle PZW|}=\frac{35+30+40}{35}=\frac{105}{35}=\frac{3}{1}$.

    Therefore, $\displaystyle\frac{|\triangle VZU|}{|\triangle PZU|}=\frac{3}{1}$, or $\displaystyle\frac{b+c+d}{b}=\frac{3}{1}$ or $b+c+d=3b$ and $c+d=2b$.

    Next, $\displaystyle\frac{|\triangle UVY|}{|\triangle UYW|}=\frac{VY}{YW}=\frac{4}{3}$, so $\displaystyle\frac{40+c+d}{30+35+b}=\frac{4}{3}$.

    Since $c+d=2b$, we have $3(40+2b)=4(65+b)$, so $120+6b=260+4b$,

    then $2b=140$ and $b=70$.

    Next, $\displaystyle\frac{|\triangle UXW|}{|\triangle XVW|}=\frac{UX}{XV}=\displaystyle\frac{|\triangle UXP|}{|\triangle XVP|}$, or $\displaystyle\frac{35+b+c}{30+a+d}=\frac{c}{d}$.

    Since $b=70$ and $a=40$, $\displaystyle\frac{105+c}{70+d}=\frac{c}{d}$, or $d(105+c)=c(70+d)$.

    Thus, $105d+cd=70c+cd$ or $105d=70c$, and $\displaystyle\frac{d}{c}=\frac{70}{105}=\frac{2}{3}$ or $d=\displaystyle\frac{2}{3}c$.

    Since $c+d=2b=2(70)=140$, we have $c+d=c+\frac{2}{3}c=\frac{5}{3}c=140$, or $c=\frac{3}{5}(140)=84$.

    Therefore, the area of $\triangle UXP$ is $84$. $\square$

In Problem 142, we calculated areas of figures directly.

In some problems, we have to calculate areas indirectly by either

<!-- -->

-   comparing one area with a different given area, or by
-   decomposing an area in a less obvious way.

Before proceeding, we should remind ourselves of two important facts.

!!! info ""

    Important Fact #1

    In $\triangle ABC$, if $D$ is on $BC$, then $\dfrac{\text{Area of }\triangle ABD}{\text{Area of }\triangle ACD} = \dfrac{BD}{DC}$.

**Justification:**

![Two triangles: ABC with D lying on BC, and ABD. Both triangles share height h from BC to A.](../../../assets/cemc/problem-solving/bdc848bd-areas.svg)

$$
\dfrac{\text{Area of }\triangle ABD}{\text{Area of }\triangle ACD} = \dfrac{\tfrac{1}{2}(BD)h}{\tfrac{1}{2}(DC)h} = \dfrac{BD}{DC}
$$

!!! info ""

    Important Fact #2

    If $\triangle ABC$ and $\triangle PQR$ are similar, then

    $$
    \frac{\text{Area of }\triangle ABC}{\text{Area of }\triangle PQR} = \left(\frac{AB}{PQ}\right)^2 = \left(\frac{AC}{PR}\right)^2 = \left(\frac{BC}{QR}\right)^2
    $$

!!! info ""

    **Problem 146**

    In square $ABCD$, $P$ is the midpoint of $DC$ and $Q$ is the midpoint of $AD$.

    ![](../../../assets/cemc/problem-solving/3a219156-problem146.svg)

    If the area of the quadrilateral $QBCP$ is $15$, what is the area of square $ABCD$?

## Strategy

Let's determine the fraction of the square,the quadrilateral $QBPC$ takes up. A perfectly valid approach would be to introduce some algebra, perhaps calling the side length of the square $2x$. But we can do this entirely with ratios by looking at the other pieces.

This is looking at the problem differently.

## Narrated solution

Diagonal $AC$ of square $ABCD$ forms two triangles which each have area equal to $\frac{1}{2}$ that of the square.

$\triangle QDP$ is similar to $\triangle ADC$ and has side lengths equal to $\frac{1}{2}$ those of $\triangle ADC$.

Therefore, the area of $\triangle QDP$ is $\frac{1}{4}$ of the area of $\triangle ADC$, and so is $\frac{1}{8}$ of the area of the whole square.

Next, imagine drawing a horizontal line through $Q$. This will divide square $ABCD$ into two rectangles of equal area.

$QB$ divides the top half into two pieces of equal area.

Therefore, the area of $\triangle AQB$ is $\frac{1}{4}$ of the area of the whole square.

So, the combined areas of $\triangle AQB$ and $\triangle QDP$ make up $\dfrac{1}{4}+\dfrac{1}{8} = \dfrac{3}{8}$ of the area of the entire square, which means that the area of quadrilateral $QBCP$ is $\dfrac{5}{8}$ that of the whole square, since these parts cover the square entirely.

Thus, the area of square $ABCD$ is $\dfrac{8}{5} \cdot 15 = 24$. $\square$

The key idea here: we break the original square into pieces that are easy to compare to the entire figure.

!!! info ""

    **Problem 147**

    $\triangle PQR$ has $PQ=150$ and $PR=QR=125$. Three line segments are drawn parallel to $QR$, dividing $\triangle PQR$ into four sections of equal area, as shown.

    ![](../../../assets/cemc/problem-solving/e2c45e02-problem147-1.svg)

    What is the height, $h$, of the bottom section?

The first difficulty in this problem: how do we actually calculate the area of the big triangle? The second difficulty: how do we then break it into these equal pieces?

## Narrated solution

We label the other two vertices of the bottom section as $S$ on $PR$ and $T$ on $PQ$.

![](../../../assets/cemc/problem-solving/5db98421-problem147-2.svg)

First, we calculate the area of $\triangle PQR$ this by dropping a perpendicular from $R$ to $M$ on $PQ$.

![](../../../assets/cemc/problem-solving/2f52a525-problem147-2b.svg)

Since $PR=QR$ and $\triangle PQR$ is isosceles, and the perpendicular from $R$ to $PQ$ meets $PQ$ at its midpoint. Thus, $PM = MQ = \frac{1}{2}(150)=75$.

By the Pythagorean Theorem,

$$
RM^2 = RQ^2 - MQ^2 = 125^2 - 75^2 = 10\,000
$$

Since $RM\gt 0$, then $RM = \sqrt{10\,000} = 100$.

Therefore, the area of $\triangle PQR$ is $\frac{1}{2}(RM)(PQ)= \frac{1}{2}(100)(150) = 7500$.

An alternative way of calculating this area would be to use Heron's Formula if this is something that you know.

Next, let $F$ be the point on $QR$ for which $PF$ is perpendicular to $QR$, and let $G$ be the point where $PF$ intersects $TS$, also at a $90^\circ$ angle.

![](../../../assets/cemc/problem-solving/fe90d5f8-problem147-3.svg)

The area of $\triangle PQR$ is also equal to $\frac{1}{2}(QR)(PF)$.

Thus, $\frac{1}{2}(125)(PF) = 7500$ and so $PF = \dfrac{15\,000}{125}=120$.

Since $TS$ is parallel to $QR$, then $\angle PTS = \angle PQR$ and $\angle PST = \angle PRQ$.

This means that $\triangle PTS$ is similar to $\triangle PQR$.

Since each of the original four sections of $\triangle PQR$ is one-quarter of the total area, then $\triangle PTS$ is three-quarters of the total area of $\triangle PQR$.

This means that the dimensions of $\triangle PTS$ are $\sqrt{\dfrac{3}{4}} = \dfrac{\sqrt{3}}{2}$ of those of $\triangle PQR$. This is from Important Fact #2. In general, if two similar triangles have areas in the ratio $k:1$, then the corresponding sides are in the ratio $\sqrt{k}:1$.

Therefore, $PG = \dfrac{\sqrt{3}}{2} PF = \dfrac{\sqrt{3}}{2}(120)=60\sqrt{3}$.

Finally, since $TS$ is parallel to $QR$, then $h = GF = PF - PG = 120 - 60\sqrt{3}$. $\square$

The key ideas here: calculating the area of the triangle by turning it on its side, calculating the area of the triangle in two different ways (we've seen that before) to get its height, and using the ratio of similar figures.

!!! info ""

    **Problem 148**

    In the diagram, points $X$, $Y$, and $Z$ are on the sides of $\triangle UVW$, as shown.

    ![X lies on UV, Y lies on VW, and Z lies on UW.](../../../assets/cemc/problem-solving/36bf79f5-problem148-1.svg)

    Line segments $UY$, $VZ$, and $WX$ intersect at $P$. Point $Y$ is on $VW$ such that $VY:YW=4:3$. If $\triangle PYW$ has an area of $30$ and $\triangle PZW$ has an area of $35$, determine the area of $\triangle UXP$.

Without Important Fact #1, this problem is really hard. With this fact, we still have to be careful and perhaps a bit clever, but we can chase things around.

## Narrated solution

Let the areas of triangle $PYV$, $PZU$, $UXP$, and $XVP$, be $a$, $b$, $c$, and $d$, respectively.

![](../../../assets/cemc/problem-solving/b9cb4291-problem148-2.svg)

We use the notation $|\triangle PYV|$ to represent the area of $\triangle PYV$, and a similar notation for other triangles. We'll use Important Fact #1 over, and over, and over again.

Looking at the ratio of areas, since $\dfrac{|\triangle PYV|}{|\triangle PYW|}=\dfrac{VY}{YW}=\dfrac{4}{3}$, then

$$
|\triangle PYV|=\frac{4}{3}\cdot |\triangle PYW|=\frac{4}{3}(30)=40
$$

![](../../../assets/cemc/problem-solving/05f475e5-problem148-7.svg)

Thus, $a=40$. Here, we had a known ratio.

Next, look at $\triangle VWZ$ with point $P$ on $VZ$. Since $|\triangle WPV|: |\triangle WPZ| = 2:1$, then $VP:PZ=2:1$. These areas were $70$ and $35$.

![](../../../assets/cemc/problem-solving/42005ab7-problem148-8.svg)

Using this ratio above the line segment $VZ$, we get that $|\triangle UPV|:|\triangle UPZ| = 2:1$ and so $c+d=2b$.

![](../../../assets/cemc/problem-solving/00242707-problem148-9.svg)

Next, $\dfrac{|\triangle UVY|}{|\triangle UYW|}=\dfrac{VY}{YW}=\dfrac{4}{3}$, so $\dfrac{40+c+d}{30+35+b}=\dfrac{4}{3}$.

![](../../../assets/cemc/problem-solving/f9028148-problem148-10.svg)

Since $c+d=2b$, we have $3(40+2b)=4(65+b)$, so $120+6b=260+4b$, then $2b=140$ and $b=70$.

Where would you go next? Take a moment to think about it.

Next, $\dfrac{|\triangle UXW|}{|\triangle XVW|}=\dfrac{UX}{XV}=\dfrac{|\triangle UXP|}{|\triangle XVP|}$, or $\dfrac{35+b+c}{30+a+d}=\dfrac{c}{d}$.

![](../../../assets/cemc/problem-solving/6304b6b8-problem148-11.svg)

Since $b=70$ and $a=40$, then $\dfrac{105+c}{70+d}=\dfrac{c}{d}$, or $d(105+c)=c(70+d)$.

Rearranging and simplifying gives $105d+cd=70c+cd$ or $105d=70c$, so $\dfrac{d}{c}=\dfrac{70}{105}=\dfrac{2}{3}$, or $d=\dfrac{2}{3}c$.

Do you notice anything about these fractions? Since we've added something to the numerator and something to the denominator and haven't changed the ratio, then the ratio of what we added must be equal to the ratio of what we started with.

Since $c+d=2b=2(70)=140$, we have $c+d=c+\frac{2}{3}c=\frac{5}{3}c=140$, or $c=\frac{3}{5}(140)=84$. That's what we wanted.

Therefore, the area of $\triangle UXP$ is $84$. $\square$

Before reviewing the key ideas, take a few moments to read back through this solution, and try to follow the high-level and algebraic steps through.

What were the key ideas here? Use algebra, work systematically, use ratios of areas and ratios of side lengths.

## Written solution

See the side navigation for a formal written solution to Problem 148.

!!! info ""

    **Problem 149**

    $ABC$ is the upper-right quarter of a circle with radius $8$. A semi-circle with diameter $AB$ is drawn inside the quarter circle, as shown. A second semi-circle with diameter $BC$ is also drawn inside the quarter circle.

    ![The area of intersection of the two semi-circles is shaded. The area inside the quarter circle, but outside the two semi-circles is also shaded.](../../../assets/cemc/problem-solving/25f5003c-problem149-1.svg)

    What is the area of the shaded region?

Finding the areas of segments of circular disks is not necessarily easy. One famous problem along these lines deals with a shape called an arbelos. The overlapping piece between the two semi-circles will turn out to be relatively easy to deal with. The other shaded part has a trickier shape, but we can work with this by looking at the pieces that we know.

## Narrated solution

Let the area of the shaded region that lies outside of both semi-circles be $X$. Let the area of the shaded region that lies inside of both semi-circles be $Y$.

![](../../../assets/cemc/problem-solving/c334fced-problem149-2.svg)

The sum of the areas of both semi-circles counts the shaded area $Y$ twice (since the area of overlap of the semi-circles is $Y$).

Therefore, if we subtract $Y$ from the sum of the areas of both semi-circles and add $X$, we get that the area of quarter-circle $ABC$ is equal to

Area of semi-circle on $AB$ $+$ Area of semi-circle on $BC -Y +X$.

This is inclusion exclusion.

We know that the area of quarter-circle $ABC$ is $\frac14\pi(8)^2=16\pi$.

We also know that the area of the semi-circle drawn on $AB$ is $\frac12\pi(4)^2=8\pi$ and the area of the semi-circle drawn on $BC$ is also $8\pi$.

Thus, $16\pi=8\pi+8\pi-Y+X$ or $16\pi=16\pi-Y+X$, and so $Y=X$. Hmm. Have a look at that.

Before moving on, we need to decide whether to try to calculate $X$ or $Y$. It turns out that $Y$ is the better choice. Can you see why?

We build square $DBEF$ so that $D$ is four vertical units up from $B$ and $E$ is four horizontal units to the right of $B$.

![Notice that AD, EC, DF, and EF are also of length 4 and that the square seems to encompass the shaded region where the semi-circles overlap.](../../../assets/cemc/problem-solving/ae73eae9-problem149-3.svg)

We'll show that $F$ lies on both semi-circles. At this point, $F$ is on the square only. It looks like it's on the semi-circles, so let's confirm that.

Since $ABC$ is a quarter of a circle, then $\angle ABC=90^{\circ}$.

Beginning at point $B$, we move up vertically $4$ units to point $D$, and then move right $4$ units in a direction perpendicular to $AB$. After these two moves, we arrive at the point labelled $F$.

Since the diameter of the semi-circle drawn on $AB$ has length $8$, then the radius of this semi-circle is $4$. Therefore, $D$ is the centre of this semi-circle (since $DB=4$), and $F$ lies on this semi-circle (since $DF=4$).

Beginning again at point $B$, we can move right four units to the point $E$ and then move up vertically four units in a direction perpendicular to $BC$. Since these are the same two moves we made previously (up $4$ and right $4$) we must again arrive at $F$. Since the diameter of the semi-circle on $BC$ has length $8$, then the radius of the semi-circle is $4$.

Therefore, $E$ is the center of the semi-circle since $EB$ is $4$ and $F$ lies on the semi-circle with diameter $BC$.

The two semi-circles intersect at exactly one point (other than point $B$).

Since we have shown that $F$ lies on both semi-circles, then $F$ must be this point of intersection of the two semi-circles.

Therefore, $DBEF$ is a square with side length $4$, and $F$ is the point of intersection of the two semi-circles.

Finally, we find the value of $Y$.

First, we construct $BF$, the diagonal of square $DBEF$.

![BF cuts through the shaded region where the semi-circles overlap.](../../../assets/cemc/problem-solving/8f16c16c-problem149-4.svg)

By symmetry, $BF$ divides the shaded area $Y$ into two equal areas.

Each of these equal areas, $\frac{1}{2}Y$, is equal to the area of $\triangle BEF$ subtracted from the area of the quarter-circle $BEF$.

That is,

$$
\begin{align*} \frac{1}{2}Y &=\frac{1}{4}\pi(4)^2-\frac{1}{2}(4)(4) \\ \frac{1}{2}Y &=4\pi-8 \\ Y&=8\pi-16 \end{align*}
$$

Since $X=Y$, then the area of the shaded region is $X+Y=2Y=16\pi-32$. $\square$

The key ideas here: inclusion/exclusion in a non-counting context, dealing with non-standard areas by comparing two areas, and dissecting the segment of a circular area into sectors and triangles.

This concludes our lessons on geometry.
