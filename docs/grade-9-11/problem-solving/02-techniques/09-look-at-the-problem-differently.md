---
title: "Look at the problem differently"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1044"
course: "Problem Solving and Mathematical Discovery"
---

# Look at the problem differently

## Written solution — Problem 42

!!! info ""

    **Problem 42**

    Each diagram shows a triangle, labelled with its area.

    ![A triangle with area m and vertices at the points (0,0); (4,1); and (1,4).](../../../assets/cemc/problem-solving/cb2aef78-problem42a.svg) ![A triangle with area n and vertices at the points (0,1); (3,0); and (4,4).](../../../assets/cemc/problem-solving/2941ae29-problem42b.svg) ![A triangle with area p and vertices at the points (0,4); (2,0); and (4,3).](../../../assets/cemc/problem-solving/37d77d8d-problem42c.svg)

    What is the correct ordering of the areas of these triangles?

??? success "Solution"

    In each diagram, we label the origin $(0,0)$ as $O$, the point $(4,0)$ as $A$, the point $(4,4)$ as $B$, and the point $(0,4)$ as $C$.

    Thus, in each diagram, square $OABC$ is $4$ by $4$ and so has area $16$.

    In the first diagram, we label $(1,4)$ as $E$ and $(4,1)$ as $F$.

    In the second diagram, we label $(0,1)$ as $G$ and $(3,0)$ as $H$.

    In the third diagram, we label $(2,0)$ as $J$ and $(4,3)$ as $K$.

    ![](../../../assets/cemc/problem-solving/c4723298-problem42-4.svg) ![](../../../assets/cemc/problem-solving/dd0f3d53-problem42-ws-b.svg) ![](../../../assets/cemc/problem-solving/bc171f86-problem42-ws-c.svg)

    In the first diagram, the area of $\triangle OEF$ equals the area of square $OABC$ minus the areas of $\triangle OCE$, $\triangle EBF$, and $\triangle FAO$.

    Each of these three triangles is right-angled at a corner of the square.

    Since $OC=4$ and $CE=1$, the area of $\triangle OCE$ is $\frac{1}{2}(4)(1)=2$.

    Since $EB=3$ and $BF=3$, the area of $\triangle EBF$ is $\frac{1}{2}(3)(3)=\frac{9}{2}$.

    Since $FA=1$ and $AO=4$, the area of $\triangle FAO$ is $\frac{1}{2}(1)(4)=2$.

    Therefore, the area of $\triangle OEF$ equals $16-2-\frac{9}{2}-2=\frac{15}{2}$, or $m = \frac{15}{2}$.

    In the second diagram, the area of $\triangle GBH$ equals the area of square $OABC$ minus the areas of $\triangle GCB$, $\triangle BAH$, and $\triangle HOG$.

    Each of these three triangles is right-angled at a corner of the square.

    Since $GC=3$ and $CB=4$, the area of $\triangle GCB$ is $\frac{1}{2}(3)(4)=6$.

    Since $BA=4$ and $AH=1$, the area of $\triangle BAH$ is $\frac{1}{2}(4)(1)=2$.

    Since $HO=3$ and $OG=1$, the area of $\triangle HOG$ is $\frac{1}{2}(1)(3)=\frac{3}{2}$.

    Therefore, the area of $\triangle HOG$ equals $16-6-2-\frac{3}{2}=\frac{13}{2}$, or $n = \frac{13}{2}$.

    In the third diagram, the area of $\triangle CKJ$ equals the area of square $OABC$ minus the areas of $\triangle CBK$, $\triangle KAJ$, and $\triangle JOC$.

    Each of these three triangles is right-angled at a corner of the square.

    Since $CB=4$ and $BK=1$, the area of $\triangle CBK$ is $\frac{1}{2}(4)(1)=2$.

    Since $KA=3$ and $AJ=2$, the area of $\triangle KAJ$ is $\frac{1}{2}(3)(2)=3$.

    Since $JO=2$ and $OC=4$, the area of $\triangle JOC$ is $\frac{1}{2}(2)(4)=4$.

    Therefore, the area of $\triangle CKJ$ equals $16-2-3-4=7$, or $p = 7$.

    Since $m=\frac{15}{2}=7\frac{1}{2}$, and $n = \frac{13}{2}=6\frac{1}{2}$, and $p=7$, then $n\lt p\lt m$. $\square$

This is another useful problem solving technique but perhaps the least well-defined technique of all of those so far. What do I mean by "looking at the problem differently?" Well, sometimes we might need to manipulate what we are given before we can make any progress. This is not easy to do, but it's good to know about and to have seen some examples.

Sometimes we need to look at what we aren't asked for. This comes up more often and can be particularly helpful in geometry and counting problems .

Sometimes we need to add something to what we were given that doesn't change the problem. This almost seems like the opposite of trying a simpler problem. We're actually trying to make it more complicated somehow.

Let's work through some examples. This set of examples will be even less representative than others set so far but hopefully will give you a sense of what might be possible. I won't solve most of these examples completely, but hopefully they will give you a sense of what kinds of things we can do to look at problems differently.

!!! info ""

    **Problem 40**

    What number goes in the box to make the following equation valid?

    $$
    10 \times 20 \times 30 \times 40 \times 50 = 100 \times 2 \times 300 \times 4 \times \Box
    $$

This is hopefully not a hard problem, but I want to demonstrate this idea of manipulating what we're given.

## Narrated solution

We rewrite the left side of the given equation as

$$
10 \times 10 \times 10 \times 10 \times 10 \times 1 \times 2 \times 3 \times 4 \times 5
$$

and the right side as

$$
10 \times 10 \times 10 \times 10 \times 1 \times 2 \times 3 \times 4 \times \Box
$$

Comparing the two sides shows that the right side is missing $10 \times 5$, and so the integer $50$ goes in the box.

Now we could of course multiplied both sides out in our heads or using a calculator and solve this in a normal pseudo-algebraic way, but this hides a bunch of what's going on in the problem.

!!! info ""

    **Problem 41**

    Determine all real numbers $x$ for which $\sqrt[3]{(2+x)^2} + 3\sqrt[3]{(2-x)^2} =4\sqrt[3]{4-x^2}$.

## Partial solution

An obvious first step would be to expand the binomial squares under the cube roots. This would be catastrophic. What could we do instead? Well, let's manipulate a bit.

We can use the fact that $\sqrt[3]{a} = a^{1/3}$ and that $(a^b)^c = a^{bc} = (a^c)^b$ to rewrite

$$
\sqrt[3]{(2+x)^2} = \left((2+x)^2\right)^{1/3} = (2+x)^{2/3} = \left((2+x)^{1/3}\right)^2 = \left(\sqrt[3]{2+x}\right)^2
$$

Similarly, $\sqrt[3]{(2-x)^2} = \left(\sqrt[3]{2-x}\right)^2$.

What about the third term?

$$
4\sqrt[3]{4-x^2} = 4 \sqrt[3]{(2+x)(2-x)} = 4\sqrt[3]{2+x}\sqrt[3]{2-x}
$$

What have we accomplished? Well, we haven't really done anything. We haven't made any forward progress but we've rearranged things a bit and our new equation now reads

$$
\left(\sqrt[3]{2+x}\right)^2 + 3\left(\sqrt[3]{2-x}\right)^2 = 4\sqrt[3]{2+x}\sqrt[3]{2-x}
$$

Does this look any better? Well, actually it does. Now we can make a substitution.

If $u = \sqrt[3]{2+x}$ and $v = \sqrt[3]{2-x}$ the equation becomes $u^2 - 4uv + 3v^2 = 0$, which is a much more standard problem.

How would we proceed from here? Well, we could factor this quadratic in $u$ and $v$, solve for $u$ in terms of $v$, back substitute in terms of $x$, and solve the two resulting equations.

!!! info ""

    **Problem 42**

    Each diagram shows a triangle, labelled with its area.

    ![A triangle with area m and vertices at the points (0,0); (4,1); and (1,4).](../../../assets/cemc/problem-solving/cb2aef78-problem42a.svg) ![A triangle with area n and vertices at the points (0,1); (3,0); and (4,4).](../../../assets/cemc/problem-solving/2941ae29-problem42b.svg) ![A triangle with area p and vertices at the points (0,4); (2,0); and (4,3).](../../../assets/cemc/problem-solving/37d77d8d-problem42c.svg)

    What is the correct ordering of the areas of these triangles?

A triangle is one of the simplest shapes that we have, but with surprisingly complicated possibilities. As any of you who have taken a course in Euclidean geometry will know, we all learn early on how to calculate the area of a triangle with a base and a perpendicular height. However, none of these three triangles obviously has this property. So what do we do? How can we convert this problem into one where we're calculating the areas of easier shapes? This would be looking at the problem differently, because we're not going to calculate what we need directly.

## Partial Solution

Well, let's calculate the area $m$.

![Recall that m is the area of a triangle with vertices at the points 0,0; 4,1; and 1,4.](../../../assets/cemc/problem-solving/9df10570-problem42-2.svg)

Label the origin $(0,0)$ as $O$, the point $(4,0)$ as $A$, the point $(4,4)$ as $B$, and the point $(0,4)$ as $C$.

![](../../../assets/cemc/problem-solving/797cbaf5-problem42-3.svg)

Thus square $OABC$ is $4$ by $4$, and so has area $16$.

Let's label $(1,4)$ as the point $E$, and $(4,1)$ as the point $F$.

![Triangle OEF has area m.](../../../assets/cemc/problem-solving/c4723298-problem42-4.svg)

The area of triangle $OEF$ equals the area of square $OABC$ minus the areas of triangle $OCE$, $EBF$, and $FAO$. (This is a "look at what's not there" kind of approach.)

![](../../../assets/cemc/problem-solving/50bafeb6-problem42-5.svg)

Each of these three triangles is right angled, because it's at the corner of the square. Since it's quite easy to calculate the area of right-angled triangles, we can go down this road.

Since $OC=4$ and $CE=1$, the area of $\triangle OCE$ is $\frac{1}{2}(4)(1)=2$.

Since $EB=3$ and $BF=3$, the area of $\triangle EBF$ is $\frac{1}{2}(3)(3)=\frac{9}{2}$.

Similarly, the area of $\triangle FAO$ is $\frac{1}{2}(1)(4)=2$.

Therefore,

$$
\begin{align*}\text{Area of }\triangle OEF & = 16-2-\frac{9}{2}-2 \\ m & = \frac{15}{2} \end{align*}
$$

Do you think you could repeat this argument for the other two triangles?

## Written solution

See the side navigation for a formal written solution to Problem 42.

!!! info ""

    **Problem 43**

    A water tower in the shape of a cylinder has radius $10$ m and height $30$ m. A spiral staircase, with constant slope, circles once around the outside of the water tower starting at the bottom and ending partway up the cylinder. A vertical ladder of height $5$ m then extends from the top of the staircase to the top of the tower.

    ![](../../../assets/cemc/problem-solving/822c969d-problem43-1.svg)

    What is the total distance along the staircase and up the ladder to the top of the tower?

## Thinking about the problem

To calculate this total distance, we add the length of the vertical ladder, which is $5$ meters, to the length of the spiral staircase, which is harder to calculate. As this is a three-dimensional problem, somehow converting to two dimensions makes sense as we saw earlier in "try a simpler problem." However, a cross-section won't really work in this case.

Do you remember learning how to calculate the surface area of a cylinder? There are three pieces: the top, which is a circle; the bottom, also a circle; and the lateral face, a curved surface. What shape is this lateral face when it is unrolled?

Think about taking the label off of a can of soup. Hmm, I'm getting hungry thinking about soup. Maybe it's almost lunchtime. When the lateral face is unrolled, it turns out to be a rectangle.

[:material-play-circle-outline: Watch the video at CEMC](https://courseware.cemc.uwaterloo.ca/40/123/assignments/1044){ .md-button }

## Narrated solution

The spiral staircase wraps once around the tower. Since the tower has radius $10$ m, then its circumference is $2\times \pi \times 10$ m $= 20\pi$ m.

We can thus **unwrap** the outside of the tower to form a rectangle of width $20\pi$ m and height $30$ m.

Since the staircase has a constant slope, then the staircase becomes a straight line on the unwrapped tower.

![The staircase starts from the bottom corner of the rectangle and meets the side of the rectangle 5 metres down.](../../../assets/cemc/problem-solving/8a4f251d-problem43-2.svg)

Since the ladder accounts for the final five meters of the height of the tower and the tower has a total height $30$ meters, then the top of the spiral staircase is $30-5=25$m above its base.

We can calculate the length of the staircase (which is positive), using the Pythagorean Theorem.

$$
\sqrt{(20\pi\text{ m})^2 + (25\text{ m})^2} = \sqrt{400\pi^2 + 625} \text{ m}
$$

The total distance along the staircase and up the ladder is the sum of the two pieces, which is $5+\sqrt{400\pi^2 + 625}$ m. We could use a calculator to get the approximation, $72.6$ m, but the exact form is kind of nice, even if it's not kind of nice.

You may have noticed that I carry the units inside the calculations in this problem. While this might be the most correct and safest thing to do, it can be awkward and it's not necessarily everyone's preference.

!!! info ""

    **Problem 44**

    In the diagram, $ACDF$ is a rectangle with $AC=200$ and $CD=50$. The point $B$ lies on the line $AC$ and the point E lies on the line $FD$. Also, $\triangle FBD$ and $\triangle AEC$ are congruent triangles which are right-angled at $B$ and $E$, respectively.

    ![B and E appear to be across the rectangle from one another. AE and BF intersect at G. BD and CE intersect at H.](../../../assets/cemc/problem-solving/028feab2-problem44.svg)

    What is the area of the shaded region, $BHEG$?

Sometimes, doing something that might apparently make the problem more complicated actually makes it much simpler.

## Strategy

A natural idea might be to split the shaded area with a horizontal line into two right angled triangles.

![The shaded region is split directly in half and composed of triangles GBH and GEH.](../../../assets/cemc/problem-solving/2534e965-problem44s.svg)

Finding the vertical height of these triangles isn't hard. It should be half of the height of the rectangle, but finding the width or either of the lengths of the legs is really hard. However, adding a vertical line makes a huge difference.

Try joining $BE$.

![](../../../assets/cemc/problem-solving/2e7292fe-problem44s2.svg)

How does this help? It turns out that when we do this, both $BAFE$ and $BCDE$ are rectangles.

Now the diagonals of a rectangle partition it into four triangles of equal area. Let's look at rectangle $ABEF$ and its diagonals $AE$ and $BF$. Diagonal $AE$ of the rectangle splits it into two congruent triangles, which have equal area. The diagonals bisect each other, so the four smaller triangles all have equal area.

Since a quarter of rectangle $ABEF$ is shaded and a quarter of rectangle $BCDE$ is shaded, then a quarter of the total area is shaded.

Now, finding a quarter of the total area of the big rectangle is not too hard given the dimensions of the rectangle.

!!! info ""

    **Problem 45**

    In the diagram, $\triangle ABC$ is isosceles with $AC=BC=7$. Point $D$ is on $AB$ with $\angle CDA=60^\circ$, $AD=8$, and $CD=3$.

    ![](../../../assets/cemc/problem-solving/4ac704ef-problem45.svg)

    Determine the length of $BD$.

To end this lesson, here's another in a series of occasional favorite problems from my colleagues in the CEMC. This problem is a favorite of my colleague because of the variety of different approaches that can be taken to solve it, from more standard with less cleverness, to pretty clever.

## Narrated solution 1

In $\triangle BCD$, we know two side lengths and can easily get one angle. This makes the cosine law a reasonable approach that we can be pretty sure will work.

Since $\angle CDB=180^\circ - \angle CDA=180^\circ - 60^\circ = 120^\circ$, then using the cosine law in $\triangle CDB$, we obtain

$$
\begin{align*} CB^2 & = CD^2 + DB^2 - 2(CD)(DB)\cos(\angle CDB) \\[1mm] 7^2 & = 3^2 + DB^2-2(3)(DB)\cos(120^\circ) & \text{substituting}\\[1mm] 49 & = 9 + DB^2 - 6(DB)\left(-\tfrac{1}{2}\right) \\[1mm] 0 & = DB^2 + 3DB - 40 \\[1mm] 0 & = (DB-5)(DB+8) & \text{factoring} \end{align*}
$$

Factoring gives that $DB=5$, or $DB=-8$. Since $DB\gt 0$, then $DB=5$.$\square$

That's not a bad solution. Pretty standard, not very elegant, but it does do the trick. It also helps us find some interesting triangles. We've got two triangles in this diagram with integer side lengths and either $60$ degree or $120$ degree angles. I wonder if there are more such triangles.

## Narrated solution 2

We've got a $60^{\circ}$ degree angle in the triangle and we are programmed to look for $30^\circ$– $60^\circ$– $90^\circ$ triangles. Let's see if we can construct one and whether that helps.

Drop a perpendicular from $C$ to $P$ on $AD$.

![](../../../assets/cemc/problem-solving/68b60f55-problem45-s1.svg)

Since $\triangle ACB$ is isosceles, then $AP=PB$.

Since $\triangle CDP$ is a $30^\circ$– $60^\circ$– $90^\circ$ triangle, then $PD = \frac{1}{2}(CD)=\frac{3}{2}$.

Therefore, $AP=AD-PD = 8 - \frac{3}{2}=\frac{13}{2}$.

This tells us that

$$
\begin{align*} DB & = PB - PD \\ & = AP-PD \\ & = \tfrac{13}{2}-\tfrac{3}{2} \\ & = 5 \quad \square \end{align*}
$$

Again, a nice solution. A little bit more clever because we made a construction. Let's look at one more solution.

## Narrated solution 3

This is a really clever solution and a really good way of looking at this problem from a different perspective, which makes it fall apart very elegantly.

Since $\triangle ACB$ is symmetric about the vertical line through $C$, we can reflect $CD$ in this vertical line, finding point $E$ on $AD$ with $CE=3$ and $\angle CED=60^\circ$.

![](../../../assets/cemc/problem-solving/319c0dc9-problem45-s2.svg)

Then $\triangle CDE$ has two $60^\circ$ angles, so must have a third, and so is equilateral.

Therefore, $ED=CD=CE=3$.

So $DB=AE=AD-ED=8-3=5$. $\square$

This concludes our last example of looking at a problem from a different perspective.
