---
title: "The Pythagorean Theorem and trigonometry"
source: "https://courseware.cemc.uwaterloo.ca/40/127/assignments/1066"
course: "Problem Solving and Mathematical Discovery"
---

# The Pythagorean Theorem and trigonometry

## Written solution — Problem 140

!!! info ""

    **Problem 140**

    In the diagram, $ABCD$ is a parallelogram. Point $E$ is on $DC$ with $AE$ perpendicular to $DC$, and point $F$ is on $CB$ with $AF$ perpendicular to $CB$. If $AE=20$, $AF=32$, and $\cos(\angle EAF) = \frac{1}{3}$, determine the area of quadrilateral $AECF$.

    ![](../../../assets/cemc/problem-solving/27724c71-problem140-1.svg)

??? success "Solution"

    Let $\angle EAF = \theta$.

    Since $ABCD$ is a parallelogram, then $AB$ and $DC$ are parallel with $AB = DC$, and $DA$ and $CB$ are parallel with $DA = CB$.

    Since $AE$ is perpendicular to $DC$ and $AB$ and $DC$ are parallel, then $AE$ is perpendicular to $AB$.

    In other words, $\angle EAB = 90^\circ$, and so $\angle FAB = 90^\circ - \theta$.

    Since $\triangle AFB$ is right-angled at $F$ and $\angle FAB = 90^\circ - \theta$, then $\angle ABF = \theta$.

    Using similar arguments, we obtain that $\angle DAE = 90^\circ - \theta$ and $\angle ADE = \theta$.

    ![](../../../assets/cemc/problem-solving/8f8c01e0-problem140-final.svg)

    Since $\cos(\angle EAF) = \cos\theta = \frac{1}{3}$ and $\cos^2\theta+\sin^2\theta = 1$, then

    $$
    \sin \theta = \sqrt{1-\cos^2\theta} = \sqrt{1-\tfrac{1}{9}} = \sqrt{\tfrac{8}{9}} = \tfrac{2\sqrt{2}}{3}
    $$

    (Note that $\sin \theta \gt 0$ since $\theta$ is an angle in a triangle.)

    In $\triangle AFB$, $\sin \theta = \dfrac{AF}{AB}$ and $\cos \theta = \dfrac{FB}{AB}$.

    Since $AF = 32$ and $\sin \theta = \frac{2\sqrt{2}}{3}$, then $AB = \dfrac{AF}{\sin\theta} = \dfrac{32}{2\sqrt{2}/3} = \dfrac{48}{\sqrt{2}} = 24\sqrt{2}$.

    Since $AB = 24\sqrt{2}$ and $\cos \theta = \frac{1}{3}$, then $FB = AB \cos\theta = 24\sqrt{2}(\frac{1}{3}) = 8\sqrt{2}$.

    In $\triangle AED$, $\sin \theta = \dfrac{AE}{AD}$ and $\cos \theta = \dfrac{DE}{AD}$.

    Since $AE = 20$ and $\sin \theta = \frac{2\sqrt{2}}{3}$, then $AD = \dfrac{AE}{\sin\theta} = \dfrac{20}{2\sqrt{2}/3} = \dfrac{30}{\sqrt{2}} = 15\sqrt{2}$.

    Since $AD = 15\sqrt{2}$ and $\cos \theta = \frac{1}{3}$, then $DE = AD \cos\theta = 15\sqrt{2}(\frac{1}{3}) = 5\sqrt{2}$.

    (To calculate $AD$ and $DE$, we could also have used the fact that $\triangle ADE$ is similar to $\triangle ABF$.)

    Finally, the area of quadrilateral $AECF$ equals the area of parallelogram $ABCD$ minus the combined areas of $\triangle AFB$ and $\triangle ADE$.

    The area of parallelogram $ABCD$ equals $AB \cdot AE = 24\sqrt{2}\cdot 20 = 480\sqrt{2}$.

    The area of $\triangle AFB$ equals $\frac{1}{2}(AF)(FB) = \frac{1}{2}(32)(8\sqrt{2}) = 128\sqrt{2}$.

    The area of $\triangle AED$ equals $\frac{1}{2}(AE)(DE) = \frac{1}{2}(20)(5\sqrt{2}) = 50\sqrt{2}$.

    Thus, the area of quadrilateral $AECF$ is $480\sqrt{2} - 128\sqrt{2} - 50\sqrt{2} = 302\sqrt{2}$. $\square$

## Geometry

Geometry is perhaps my favorite area of mathematics. Geometry is taught less in schools than many of us would like. That being said, I don't envy those who have to make the tough decisions of what to put into curriculum and what to leave out. In a similar way, I really struggled with what to include in this part of the course.

Geometry starts with the simplest ideas, points and lines, and builds a wonderfully intriguing set of results. Geometry is full of opportunities for problem solving.

As we explore geometry here, we will look at problems involving

<!-- -->

-   the Pythagorean Theorem and trigonometry,
-   coordinate geometry, and
-   areas.

As a result I have almost certainly left out your favorite area of geometry.

We will not explicitly discuss

<!-- -->

-   angles (we will see these obliquely from time to time),
-   circles (we'll touch on these in a roundabout way), or
-   synthetic geometry (it would be just too much overhead to build up).

That being said, we will touch upon a broad spectrum of geometric concepts and ideas as we work through these problems. I would encourage you all to consider taking or working through a standalone course, in geometry.

Let's begin with the Pythagorean Theorem and trigonometry.

The Pythagorean Theorem is likely the first named theorem that we encounter in mathematics.

!!! info ""

    Pythagorean Theorem

    ![Triangle ABC with right angle at C, and sides a, b, and c across from angles A, B, and C respectively.](../../../assets/cemc/problem-solving/c1cf2bfb-pythagorean.svg)

    $a^2+b^2=c^2$

Like the Pythagorean theorem, the basics of trigonometry originate in right-angled triangles.

![Triangle ABC with right angle at C and angle theta at B, and sides a, b, and c across from angles A, B, and C respectively.](../../../assets/cemc/problem-solving/31b4aefd-trigonometry.svg)

$$
\sin\theta=\dfrac{b}{c}
$$

$$
\cos\theta=\dfrac{a}{c}
$$

$$
\tan\theta=\dfrac{b}{a}
$$

Let's investigate some problems

!!! info ""

    **Problem 137**

    In the diagram, right-angled triangles $AED$ and $BFC$ are constructed inside rectangle $ABCD$ so that $F$ lies on $DE$.

    ![](../../../assets/cemc/problem-solving/a9a52e9a-problem137-1.svg)

    If $AE = 21$, $ED = 72$, and $BF = 45$, what is the length of $AB$

### Thinking through the problem

I distinctly remember the origins of this problem. An earlier problem had a similar diagram where $\triangle AED$ and $\triangle BFC$ were separated. This earlier problem was a straightforward problem involving two applications of the Pythagorean Theorem. My late and great colleague Lloyd Auckland one day said, "What happens if you push these two triangles together?" And from that, we had a really intriguing problem.

What can you do first? Take a moment to see.

![](../../../assets/cemc/problem-solving/d9b40a0b-problem137-2.svg)

We've got right-angled triangles and some side lengths, so let's apply the Pythagorean Theorem.

We can apply the Pythagorean Theorem twice, to get

<!-- -->

-   $AD$ (and thus $BC$), and then
-   $FC$.

But how would we get $AB$?

Let's try looking at the problem differently. Try adding a vertical line through $F$ and see if this helps.

![The line through F meets AD at X and BC at Y.](../../../assets/cemc/problem-solving/bf84cd63-problem137-3.svg)

Any luck? Let's look at the solution.

### Narrated solution

By the Pythagorean Theorem in $\triangle AED$,

$$
\begin{align*} AD & = \sqrt{AE^2 + ED^2} \\ & = \sqrt{21^2 +72^2} \\ & = 75 \end{align*}
$$

Since $ABCD$ is a rectangle, $BC=AD=75$.

By the Pythagorean Theorem in $\triangle BFC$,

$$
\begin{align*} FC & = \sqrt{BC^2 - BF^2} \\ & = \sqrt{75^2 - 45^2} \\ & = 60 \end{align*}
$$

**Calculate $FY$**

Now draw a line through $F$ parallel to $AB$ meeting $AD$ at $X$ and $BC$ at $Y$.

![](../../../assets/cemc/problem-solving/92ed8fdf-problem137-6.svg)

To determine the length of $AB$, we can find the lengths of $FY$ and $FX$.

A good and sneaky way to calculate $FY$ is to calculate the area of $\triangle BFC$ in two different ways.

Since $\triangle BFC$ is right angled at $F$,

$$
\begin{align*} \text{Area of }\triangle BFC & = \frac{1}{2}(BF)(FC) \\ & = \frac{1}{2}(45)(60) \\ & = 1350 \end{align*}
$$

Also, we can think of $FY$ as the height of this triangle. So,

$$
\begin{align*} \text{Area of } \triangle BFC &= \frac{1}{2}(FY)(BC) \\ &= \frac{1}{2}(FY)(75) \end{align*}
$$

Therefore,

$$
\begin{align*} \frac{1}{2}(FY)(75) &= 1350 \\ FY &= 36\end{align*}
$$

![](../../../assets/cemc/problem-solving/15f4be03-problem137-7.svg)

We could have used a sine or cosine ratios in $\triangle BFC$, which is right-angled. But this method of getting the area in two ways is a great method to see.

**Calculate $FX$**

Since $FY=36$, then by the Pythagorean Theorem,

$$
\begin{align*} BY & = \sqrt{BF^2 - FY^2} \\ & = \sqrt{45^2 - 36^2} \\ & = 27 \end{align*}
$$

Thus,

$$
\begin{align*} YC & = BC - BY \\ & = 48 \end{align*}
$$

Since $\triangle AED$ and $\triangle FXD$ are right-angled at $E$ and $X$, respectively, and share a common angle $D$, then these triangles must be similar.

Since $YC=48$, then $XD=48$.

![](../../../assets/cemc/problem-solving/2b325b7b-problem137-final.svg)

Since $\triangle AED$ and $\triangle FXD$ are similar,

$$
\begin{align*} \dfrac{FX}{XD} & = \dfrac{AE}{ED} \\[1mm] \dfrac{FX}{48} & = \frac{21}{72} \\[1mm] FX & = 14 \end{align*}
$$

Similar triangles can be really helpful to look for in many problems, especially when there are lots of right-angled triangles lying around.

Therefore, $AB = XY = FX + FY = 36+14 = 50$. $\square$

Now that's a nice, simple answer.

!!! info ""

    **Problem 138**

    In the diagram, the shape consists of $48$ identical cubes with edge length $\sqrt{n}$. Entire faces of the cubes are attached to one another, as shown.

    ![Note that point Q is 4 cubes over, 6 cubes forward, and 4 cubes up from point P.](../../../assets/cemc/problem-solving/9a1fc3c7-problem138.svg)

    What is the smallest positive integer $n$ so that the distance from $P$ to $Q$ is an integer?

### Thinking through the problem

Note that the distance here is the direct distance, not the distance along the surface.

This problem combines multiple areas of mathematics and gets us to extend some more familiar concepts. For starters, there is no right-angled triangle here and no obvious way to incorporate trigonometry.

Can you extend the Pythagorean Theorem to three dimensions? Take a minute to think about it.

Even if you've seen this before, let's work through a derivation.

### Narrated solution

First, **calculate the distance $PQ$ in terms of $n$**.

Suppose that $R$ is the point at the bottom of the solid directly under $Q$, and $S$ is the back-left bottom corner of the figure.

![Point R is 4 cubes below point Q.](../../../assets/cemc/problem-solving/9cc28f1a-problem138-3d.svg)

Point $S$ is unseen in the problem's diagram ( as are some of the 48 cubes, I guess). A top view of the shape would look as follows:

![Point P is at the bottom left with point S 4 cubes up, and point R 6 cubes right from there.](../../../assets/cemc/problem-solving/d2839d13-problem138-2d.svg)

Since $QR$ is perpendicular to the bottom surface of the solid, then $\triangle PRQ$ is right angled at $R$. And so $PQ^2 = PR^2 + RQ^2$.

Can you visualize this right-angle triangle?

We also note that $\triangle PSR$ is right-angled at $S$ (since the solid is made up of cubes). Using the Pythagorean Theorem for a second time, $PR^2 = PS^2 + SR^2$.

Combining these two facts gives $PQ^2 = PS^2 + SR^2 + RQ^2$.

This is the three-dimensional Pythagorean Theorem: the square of the length of the line segment equals the sum of the squares of the corresponding changes in three perpendicular dimensions.

Putting this another way, imagine filling out the given solid to a full $4 \times 4 \times 6$ solid of cubes. $PQ$ would then be the so-called box diagonal, and the square of its length equals the sum of the squares of the lengths of the dimensions of the box.

Note that the distance $PS$ equals $4$ times the edge length of one of the small cubes. $SR$ is $6$ times the edge length, and $RQ$ is $4$ times the edge length.

Since the edge length of one cube is $\sqrt{n}$, then

$PS=4\sqrt{n}$, $SR=6\sqrt{n}$, $RQ = 4\sqrt{n}$

Thus,

$$
\begin{align*} PQ^2 & = (4\sqrt{n})^2 + (6\sqrt{n})^2 + (4\sqrt{n})^2 \\ & = 16n + 36n + 16n \\ & = 68n \end{align*}
$$

Therefore, $PQ = \sqrt{68n}$.

We now need to **find the smallest $n$ so that the distance $PQ=\sqrt{68n}$ is an integer.**

Go back and reread the problem to confirm that this is what we need to do.

For $\sqrt{68n}$ to be an integer, $68n$ must be a perfect square.

Wait, we've seen this before. Now how did we proceed previously? That's right, we looked at the prime factorization.

Note that

$$
\begin{align*}68n & = 4(17n) \\ & = 2(2)(17)(n) \end{align*}
$$

A positive integer is a perfect square whenever each prime factor occurs an even number of times.

Thus, for $68n$ to be a perfect square, $n$ must include a factor of $17$.

The smallest possible such $n$ is in fact $n=17$.

When $n=17$,

$$
\begin{align*}68n & = 2(2)(17)(17) \\ & = (2\times 17)^2\end{align*}
$$

which is a perfect square.

Therefore, the smallest positive integer $n$ for which the distance $PQ$ is an integer is $n=17$. $\square$

This is a kind of neat problem. We extended the Pythagorean Theorem and did some number theory in the same problem.

!!! info ""

    **Problem 139**

    In the diagram, two circles and a square lie between a pair of parallel lines that are a distance of $400$ apart. The square has a side length of $279$ and one of its sides lies along the lower line. The circles are tangent to each other, sitting one "above" the other so that each circle is tangent to one of the lines. Each circle also touches the square at only one point — the lower circle touches a side of the square and the upper circle touches a vertex of the square.

    ![](../../../assets/cemc/problem-solving/5f5d20c5-problem139-1.svg)

    If the upper circle has a radius of $65$, what is the radius of the lower circle?

The numbers in this problem are a bit crazy. What's going on? And so much for my earlier comment that there will be no circles.

Well, let's see what happens.

### Narrated solution

Let $r$ be the radius of the lower circle.

We label the square $ABCD$, with $CD$ lying along the bottom line; the center of the upper circle as $U$; and the center of the lower circle as $L$. We call $E$ the point at which the upper circle touches the top line; $G$ the point at which the lower circle touches the bottom line; $F$ the point at which the two circles touch; and $H$ the point at which the lower circle touches the square.

![](../../../assets/cemc/problem-solving/10d215ef-problem139-3.svg)

We join $EU$, $UF$, $FL$, $LG$, $LH$, and $UA$.

![](../../../assets/cemc/problem-solving/a9442422-problem139-4.svg)

When doing problems that involve circles that touch things, it is often really helpful to join centres of circles that are tangent—we've done that—and centres of circles to points of tangency to lines—we've done that.

We need to use two facts about circles. These facts show why these constructions are useful.

<!-- -->

1.  Radii are perpendicular to tangents.

    When the center of a circle is joined to a point of tangency, the resulting line segment is perpendicular to the tangent line. Thus, $UE$ is perpendicular to the top line, $LG$ is perpendicular to the bottom line, and $LH$ is perpendicular to $AD$.

2.  When two circles are tangent, the line segment joining their centres passes through the point of tangency between the circles.\
    Thus, $UFL$ is a straight line segment.

Since we're in a section on the Pythagorean Theorem, and because it's just a good idea, let's manufacture some right-angled triangles.

Extend $EU$ downwards to meet $LH$ at $J$.

Since $EU$ and $AD$ are perpendicular to the parallel lines and $LH$ is perpendicular to $AD$, then $EJ$ is perpendicular to $LH$.

![](../../../assets/cemc/problem-solving/06abce41-problem139-5.svg)

Next, extend $BA$ to meet $EJ$ at $K$.

Using a similar argument, $AK$ is perpendicular to $EJ$. Voila. Two right-angled triangles.

![](../../../assets/cemc/problem-solving/d22402c4-problem139-final.svg)

#### Examining $\triangle UJL$

Before we proceed, let's talk about strategy. We're going to focus on triangle $\triangle UJL$, which is right angled at $J$. We'll find its three side lengths in terms of $r$ and generate an equation in $r$ using the Pythagorean Theorem.

First, let's **find $UL$**

Since the radius of the upper circle is $65$,

$$
EU=UA=UF=65
$$

Since the radius of the lower circle is $r$,

$$
FL=LH=LG=r
$$

Thus, $UL = UF+FL = 65+r=r+65$.

Next, we **find $UJ$**

![](../../../assets/cemc/problem-solving/d5756fe1-problem139-8.svg)

Since the top and bottom lines are parallel, $EJ$ and $LG$ are perpendicular to these lines, and $LJ$ is parallel to these lines, $EU+UJ+LG$ equals the distance between the lines. We know the distance between the lines.

Thus, $65+UJ+r=400$ and so $UJ = 335 - r$. Here we have used the fact about tangent circles discussed previously.

Lastly, we **find $LJ$**

Let's look at $AKJH$. What kind of shape is this? $AKJH$ is, in fact, a rectangle. So,

$$
LJ = LH - JH = r - JH = r-AK
$$

(since $AK=JH$).

Now $\triangle UKA$ is right-angled and has $UA=65$.

Also, $UK = EK - EU = EK - 65$.

If we can figure out $EK$, that will give us the length of $UK$. With $UK$ and $UA$, we can then get the length of $AK$. $AK$ will give us the length of $LJ$, which is what we actually want. So do you see an easy way to get $EK$?

Try looking at the square whose side length we haven't yet used. There is a good strategy: figure out what information we haven't yet used.

$EK$ equals the difference between the distance between the lines and the side length of the square, or $400-279 = 121$.

Thus, $UK = 121 - 65 = 56$.

By the Pythagorean Theorem (there it is again) in $\triangle UKA$,

$AK = \sqrt{UA^2 - UK^2} = \sqrt{65^2 - 56^2}=33$

Thus (finally), $LJ = r-33$.

#### Solving for $r$

Finally, using the Pythagorean Theorem in $\triangle UJL$,

$$
\begin{align*} UJ^2 + LJ^2 & = UL^2 \\ (335-r)^2 + (r-33)^2 & = (r+65)^2 \\ r^2 - 670r + 335^2 + r^2 - 66r + 33^2 & = r^2 + 130r + 65^2 \\ r^2 - 866r + 109\,089 & = 0 \end{align*}
$$

While I suppose it's possible that some of you might be able to see how to factor that quadratic right off the top of your heads, I'm going to use the quadratic formula.

By the quadratic formula,

$$
\begin{align*} r & = \dfrac{866 \pm \sqrt{866^2 - 4(1)(109\,089)}}{2} \\ & = \dfrac{866 \pm 560}{2} \end{align*}
$$

Thus, $r=153$ or $r=713$.

Since $r$ must be less than the distance between the two lines, then $r = 153$. $\square$

In problems that involve multiple circles and tangency in various places, building right-angled triangles to which we can apply the Pythagorean Theorem can be really helpful.

Notice that the numbers in the problem all turned out really nicely, and we saw some unusual Pythagorean Triples. For example: $33$, $56$, $65$ and $120$, $182$, $218$. There's lots of work that you can do and lots of fun to be had in playing with such triples.

!!! info ""

    **Problem 140**

    In the diagram, $ABCD$ is a parallelogram. Point $E$ is on $DC$ with $AE$ perpendicular to $DC$, and point $F$ is on $CB$ with $AF$ perpendicular to $CB$.

    ![](../../../assets/cemc/problem-solving/27724c71-problem140-1.svg)

    If $AE=20$, $AF=32$, and $\cos(\angle EAF) = \dfrac{1}{3}$, determine the area of quadrilateral $AECF$.

### Thinking through the problem

Right-angled triangles and rectangles have areas that are easy to handle. Other shapes, not so much.

**Strategy:**

Find the area of the parallelogram and subtract the area of the two triangles to obtain the desired area.

**Sub-strategy:**

The angle information doesn't appear initially helpful. Can we relate angles somehow? It seems likely given the parallel lines and perpendicular lines. Let's try relating angles.

Before we start, see what you can do with the angles.

### Narrated solution

Let $\angle EAF = \theta$.

Since $ABCD$ is a parallelogram, then $AB$ and $DC$ are parallel with $AB=DC$ and $DA$ and $CB$ are also parallel with $DA=CB$. Since $AE$ is perpendicular to $DC$ and $AB$ and $DC$ are parallel, then $AE$ is also perpendicular to $AB$. Thus, $\angle EAB = 90^\circ$, and so $\angle FAB = 90^\circ - \theta$.

Since $\triangle AFB$ is right-angled at $F$ and $\angle FAB = 90^\circ - \theta$, then $\angle ABF = \theta$.

Using similar arguments, $\angle DAE = 90^\circ - \theta$ and $\angle ADE = \theta$.

![](../../../assets/cemc/problem-solving/8f8c01e0-problem140-final.svg)

Since $\cos(\angle EAF) = \cos\theta = \dfrac{1}{3}$, and $\cos^2 \theta + \sin^2 \theta = 1$, then $\sin \theta$, which must be positive, is $\sqrt{1-\cos^2\theta} = \sqrt{1-\dfrac{1}{9}} = \sqrt{\dfrac{8}{9}} = \dfrac{2\sqrt{2}}{3}$. Notice that $\sin \theta$ is greater than $0$ because $\theta$ is an angle in a triangle.

In $\triangle AFB$, $\sin \theta = \dfrac{AF}{AB}$ and $\cos \theta = \dfrac{FB}{AB}$.

In $\triangle AED$, $\sin \theta = \dfrac{AE}{AD}$ and $\cos \theta = \dfrac{DE}{AD}$.

Since $AF = 32$ and $\sin \theta = \dfrac{2\sqrt{2}}{3}$, then $AB = \dfrac{AF}{\sin\theta} = \dfrac{32}{2\sqrt{2}/3} = \dfrac{48}{\sqrt{2}} = 24\sqrt{2}$.

Since $AB = 24\sqrt{2}$ and $\cos \theta = \dfrac{1}{3}$, then $FB = AB \cos\theta = 24\sqrt{2}(\frac{1}{3}) = 8\sqrt{2}$.

Similarly, $AD = 15\sqrt{2}$ and $DE = 5\sqrt{2}$. To calculate $AD$ and $DE$ we could also have used the fact that $\triangle AED$ is similar to $\triangle AFB$.

Finally, the area of quadrilateral $AECF$ equals the area of parallelogram $ABCD$ minus the combined areas of $\triangle AFB$ and $\triangle AED$.

The area of parallelogram $ABCD$ equals $AB \cdot AE = 24\sqrt{2}\cdot 20 = 480\sqrt{2}$.

The area of $\triangle AFB$ equals $\frac{1}{2}(AF)(FB) = \frac{1}{2}(32)(8\sqrt{2}) = 128\sqrt{2}$.

The area of $\triangle AED$ equals $\frac{1}{2}(AE)(DE) = \frac{1}{2}(20)(5\sqrt{2}) = 50\sqrt{2}$.

Thus, the area of quadrilateral $AECF$ is $480\sqrt{2} - 128\sqrt{2} - 50\sqrt{2} = 302\sqrt{2}$. $\square$

What were the key things here? We used the difference of areas; we used right angled trigonometry; and we did some angle chasing.

### Written solution

See the side navigation for a formal written solution to Problem 140.

!!! info ""

    **Problem 141**

    In the diagram, $ABCD$ is a quadrilateral in which $\angle A + \angle C = 180^\circ$.

    ![AB has length 6; AD has length 5; BC has length 4; and BD has length 7.](../../../assets/cemc/problem-solving/f5512422-problem141.svg)

    What is the length of $CD$?

Let's see, we have triangles, we have some information about angles and sides...this is almost certainly a cosine law and/or sine law kind of problem.

### Narrated solution

In order to determine the length of $CD$, we must determine one of the angles, or at least some information about one of the angles, in $\triangle BCD$. To do this, we look at $\angle A$ and use the fact that $\angle A + \angle C = 180^\circ$.

Using the cosine law in $\triangle ABD$, we obtain

$$
\begin{align*} 7^2 & = 5^2 + 6^2 - 2(5)(6)\cos(\angle A) \\ 49 & = 61 - 60 \cos(\angle A) \\ \cos(\angle A) & = \frac{1}{5} \end{align*}
$$

Now we need to use angle relationships.

Since $\cos(\angle A) = \dfrac{1}{5}$ and $\angle A + \angle C = 180^\circ$, then $\cos(\angle C) = \cos(180^\circ - \angle A) = -\dfrac{1}{5}$.

We could have calculated the actual size of $\angle A$, or an approximation thereof, using the fact that $\cos(\angle A) = \dfrac{1}{5}$ and then used this to calculate the size of $\angle C$. But, we would probably introduce rounding error by doing this.

Now we move to $\triangle BCD$. Using the cosine law in $\triangle BCD$,

$$
\begin{align*} 7^2 & = 4^2 + CD^2 - 2(4)(CD)\cos(\angle C) \\ 49 & = 16 + CD^2 - 8(CD)\left(-\frac{1}{5}\right) \\ 0 & = 5CD^2 +8CD - 165 \\ 0 & = (5CD+33)(CD-5) \end{align*}
$$

So $CD = -\dfrac{33}{5}$(that one's not possible) or $CD=5$. We could have determined these roots using the quadratic formula if we did not see how to factor this quadratic.

Since $CD$ is a length, it must be positive, so $CD=5$. $\square$

As an alternative approach, we could have proceeded by using the sine law in $\triangle BCD$ to determine $\angle BDC$ and then found the size of $\angle DBC$, which would have allowed us to calculate $CD$ using the sine law. However, this would again introduce the potential of rounding error.

What ideas did we use here? We used the cosine law and trigonometry with supplementary angles.

!!! info ""

    **Problem 142**

    At what point across a river with straight parallel banks should a bridge $MN$ be constructed so that the road $AMNB$ from town $A$ on one side to town $B$ on the other will have minimum length?

### Thinking through the problem

At first glance, this problem is less well-defined than the previous problems. So what does this mean?

$A$ and $B$ are points on either side of a pair of parallel lines. $M$ and $N$ are points on the parallel lines. We'll assume that $MN$ must be perpendicular to the lines. That is, the bridge is perpendicular to the river.

![](../../../assets/cemc/problem-solving/dc868be9-problem142-1.svg)

Do you think this is a good assumption? It might be, since bridges are probably expensive to build, and a bridge perpendicular to the banks of the river would be shortest and hence, cheapest.

We want to find where to put $M$ and $N$ so that the length of $AMNB$ is minimal. In theory, we could introduce some algebra. Trust me, this gets really messy. Feel free to try this if you don't actually trust me.

So what do we do? Let's try some simpler cases.

### Trying simpler problems

First simpler case.

Suppose that $A$ and $B$ are directly across the river from each other.

Here, the straight line segment joining $A$ and $B$ is the shortest path between $A$ and $B$ and satisfies the conditions so must be the solution.

![Here AM and MN are perpendicular to the riverbanks.](../../../assets/cemc/problem-solving/4f0099b9-problem142-2.svg)

Second simpler case.

Suppose that the width of the river is $0$. (It's kind of a dry river.)

Here, the straight line segment joining $A$ and $B$ is the shortest path between $A$ and $B$ and satisfies the conditions so must be the solution.

![](../../../assets/cemc/problem-solving/2b4f5416-problem142-3.svg)

Do these help? Can you connect the general case to this second special case somehow?

### Narrated solution

The length of road $AMNB$ equals $AM+MN+NB$.

The length of $MN$ is fixed. This is the width of the river, which is presumably fixed. So to minimize $AM+MN+NB$, we need to minimize $AM+NB$.

To do this, we can actually ignore the river, collapsing it to a single line and points $M$ and $N$ to the single point $X$.

![](../../../assets/cemc/problem-solving/4e112c00-problem142-4.svg)

Thus $AM+NB=AX+XB$. And so we need to minimize $AX+XB$.

This sum is minimized when $AXB$ is a straight line, since the shortest distance between two points is a straight line (do you remember the triangle inequality?).

![](../../../assets/cemc/problem-solving/4521bf2d-problem142-5.svg)

Therefore, we locate $X$ where the line through $A$ and $B$ (subjected to the river of zero width) crosses the single line. This position must minimize the sum of these lengths. Note that this is consistent with both the special cases we looked at earlier.

Returning to the original problem, we find the points $M$ and $N$ that minimize the length of $AMNB$ by removing the river, joining $A$ and $B$ with a straight line, and then adding the river back in. By the above argument, this minimizes the length. $\square$

What ideas did we use here? We tried simpler problems and we used the fact that the shortest distance between two points is a straight line.

**Question:** How would we actually find the length of the road?

**Answer:** One way would be to form a right-angled “triangle” (note the quotes) by drawing a line perpendicular to the river from $A$ and a line parallel to the river from $B$ with the right angle occurring where these two lines intersect, but omitting the width of the river from the height of the “triangle.” The length of $AM+NB$ will equal the hypotenuse of this “triangle.”

![This creates a shaded triangle between A, M, and where the perpendicular line hits the riverbank, and a shaded quadrilateral between B, N, the side of the riverbank and the parallel and perpendicular lines drawn.](../../../assets/cemc/problem-solving/32673b96-problem142-7.svg)

Take a minute and try to piece this "triangle" together from the shaded parts shown in the diagram.
