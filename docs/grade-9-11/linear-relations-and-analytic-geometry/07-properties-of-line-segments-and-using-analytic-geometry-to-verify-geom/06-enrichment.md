---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/42/143/assignments/1140"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Enrichment

## The Shoelace Formula

### The Shoelace Formula

The shoelace formula, sometimes referred to as Gauss's area formula, is an algorithm that can be used to calculate the area of a polygon with known Cartesian coordinates for it's vertices. It is called the shoelace formula because there is a way to visualize the pattern of multiplications that resembles a shoelace.

!!! info ""

    Shoelace Formula

    The area of a polygon with vertices $(x_1,y_1), ~(x_2,y_2), \ldots,~ (x_n,y_n)$, ordered **counterclockwise**, can be calculated as:

    $\dfrac{1}{2}\Big( (x_1y_2+x_2y_3+\cdots+x_ny_1)-(y_1x_2+y_2x_3+\cdots+y_nx_1)\Big)$

    Note: if you were to order the vertices in clockwise order, the formula would give the negative of the area.

We will explain why the formula works later on this page.

Let's first consider the following right triangle:

![A triangle with vertices A(2, 5), B(2, negative 2), and C(6, negative 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/2f3aaa4f-Shoe-Graph.svg)

We could calculate the area of this triangle using $A=\dfrac{bh}{2}$. We can see from the figure that the height of the triangle is $7$ and the base of the triangle is $4$. Therefore, the area of the triangle is $14$ square units.

Now let's use the shoelace formula to calculate the area.

**Step 1:** List the points vertically, starting and ending at point $A$, moving in counterclockwise order.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/312ef3cd-Shoe-Form-1.svg)

**Step 2**: Multiply the $x$-value of the *first* point by the $y$-value of the *second* point. Continue to multiply each $x$-value (in the left column) by the $y$-value (in the right column) in the row immediately below it. The final multiplication will be the $x$-value of the final point with the $y$-value of the first point (which has been repeated).

Sum all of these values.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/b45ebac4-Shoe-Form-2.svg)

**Step 3:** Multiply the $y$-value of the *first* point by the $x$-value of the *second* point. Continue to multiply each $y$-value (in the right column) by the $x$-value (in the left column) in the row immediately below it. The final multiplication will be the $y$-value of the final point with the $x$-value of the first point (which has been repeated).

![](../../../assets/cemc/linear-relations-and-analytic-geometry/855b0f1e-Shoe-Form-3.svg)

Sum all of these values and subtract from the value found in Step 2. Half of this value is equal to the area of the triangle.

Notice that if we combine the images from Step 2 and Step 3, the operations resemble a tied shoelace.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/0e6bd934-Shoe-Form-4.svg)

If we substitute the values above into the shoelace formula we can combine Steps 1 through 3.

$\begin{aligned} A&=\dfrac{1}{2} \left ( {\Big((2)(-2)+(2)(-2)+(6)(5)\Big)} - { \Big((5)(2)+(-2)(6)+(-2)(2)\Big)} \right)\\[5px] A&=\dfrac{1}{2} \Big(22-(-6)\Big)\\[5px] A&=\dfrac{1}{2}\Big(28\Big)\\[5px] A&=14 \end{aligned}$

Notice that the shoelace formula has the same result as using $A=\dfrac{bh}{2}$!

#### Explaining the Shoelace Formula

Let's consider the following triangle which has been enclosed in a rectangle of smallest area with all sides parallel to the axes.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/5b72c537-Shoe-Proof-Tri.svg)

We will denote the area of a figure using vertical bars. For example, $\mid \triangle ABC\mid$ is the area of $\triangle ABC$.

To calculate $\mid \triangle ABC\mid$, we can subtract $\mid\triangle ADC\mid$, $\mid\triangle AEB\mid$, and $\mid\triangle CFB\mid$ from $\mid DEBF\mid$.

The side lengths of $DEBF$ are equal to $(x_2-x_1)$ and $(y_3-y_2)$. Therefore,

$\mid DEBF\mid =(x_2-x_1)(y_3-y_2)=x_2y_3-x_2y_2-x_1y_3+x_1y_2$

Similarly, we can calculate $\mid\triangle ADC\mid$, $\mid\triangle AEB\mid$, and $\mid\triangle CFB\mid$ as follows:

<!-- -->

-   $\mid\triangle ADC\mid=\dfrac{1}{2}(x_3-x_1)(y_3-y_1)=\dfrac{1}{2}(x_3y_3-x_3y_1-x_1y_3+x_1y_1)$
-   $\mid\triangle AEB\mid=\dfrac{1}{2}(x_2-x_1)(y_1-y_2)=\dfrac{1}{2}(x_2y_1-x_2y_2-x_1y_1+x_1y_2)$
-   $\mid\triangle CFB\mid=\dfrac{1}{2}(x_2-x_3)(y_3-y_2)=\dfrac{1}{2}(x_2y_3-x_2y_2-x_3y_3+x_3y_2)$

We know

$\mid\triangle ABC\mid=\mid DEBF \mid - \mid\triangle ADC\mid - \mid\triangle AEB\mid - \mid\triangle CFB\mid$

We can now substitute as follows:

$\begin{aligned} \lvert\triangle ABC \rvert &= x_2y_3-x_2y_2-x_1y_3+x_1y_2 \\[2px] & \hspace{60px} -\dfrac{1}{2}(x_3y_3-x_3y_1-x_1y_3+x_1y_1)\\[2px] &\hspace{60px} - \dfrac{1}{2}(x_2y_1-x_2y_2-x_1y_1+x_1y_2)\\[2px] & \hspace{60px} - \dfrac{1}{2}(x_2y_3-x_2y_2-x_3y_3+x_3y_2) \end{aligned}$

Collecting like terms and simplifying, we get:

$\begin{aligned} \mid\triangle ABC \mid &= \dfrac{1}{2}x_2y_3-\dfrac{1}{2}x_1y_3+\dfrac{1}{2}x_1y_2+\dfrac{1}{2}x_3y_1-\dfrac{1}{2}x_2y_1-\dfrac{1}{2}x_3y_2\\[5px] &=\dfrac{1}{2}(x_2y_3+x_1y_2+x_3y_1)-\dfrac{1}{2}(x_1y_3+x_2y_1+x_3y_2)\\[5px] &=\dfrac{1}{2}\Big((x_1y_2+x_2y_3+x_3y_1) - (y_1x_2+y_2x_3+y_3x_1)\Big) \end{aligned}$

which is equivalent to the shoelace formula for triangles.

A complete proof of the shoelace formula would involve looking at all possible cases. For example, what happens if point $C$ is to the right of point $B$, meaning $x_2\lt x_3$?

Let's now look at a quadrilateral which can further be extended to other polygons by breaking them into more triangles.

Consider the following figure. It has the same coordinates from $\triangle ABC$ above, but we have added a fourth point $D(x_4,y_4)$ to create the quadrilateral $ABDC$. Notice now that in counterclockwise order our points are not in numerical order (i.e., $(x_4,y_4)$ comes before $(x_3,y_3)$).

![](../../../assets/cemc/linear-relations-and-analytic-geometry/e9282903-Shoe-Proof-Prism.svg)

Now we will extend the result from finding our triangle areas above, to a quadrilateral by dividing the quadrilateral into triangles.

Using the triangles $\triangle ABC$ and $\triangle BDC$, working counterclockwise, and using the results from above we get:

<!-- -->

-   $\begin{aligned} \mid\triangle ABC \mid &=\dfrac{1}{2}\Big((x_1y_2+x_2y_3+x_3y_1) - (y_1x_2+y_2x_3+y_3x_1)\Big) \end{aligned}$
-   $\begin{aligned} \mid\triangle BDC \mid &=\dfrac{1}{2}\Big((x_2y_4+x_4y_3+x_3y_2)-(y_2x_4+y_4x_3+y_3x_2) \Big) \end{aligned}$

Adding the two areas gives us:

$\begin{aligned} \mid ABDC \mid &=\dfrac{1}{2}\Big((x_1y_2+x_2y_3+x_3y_1) - (y_1x_2+y_2x_3+y_3x_1)\Big) \\[2px] &\hspace{60px} + \dfrac{1}{2}\Big((x_2y_4+x_4y_3+x_3y_2)-(y_2x_4+y_4x_3+y_3x_2)\Big)\\[5px] &=\dfrac{1}{2}(x_1y_2+x_2y_3+x_3y_1-y_1x_2-y_2x_3-y_3x_1 \\[2px] & \hspace{60px}+x_2y_4+x_4y_3+x_3y_2-y_2x_4-y_4x_3-y_3x_2)\\[5px] &=\dfrac{1}{2}(x_1y_2+x_3y_1-y_1x_2-y_3x_1+x_2y_4+x_4y_3-y_2x_4-y_4x_3)\\[5px] &=\dfrac{1}{2}(x_1y_2+x_3y_1+x_2y_4+x_4y_3-y_1x_2-y_3x_1-y_2x_4-y_4x_3)\\[5px] &=\dfrac{1}{2}\Big((x_1y_2+x_2y_4+x_4y_3+x_3y_1)-(y_1x_2+y_2x_4+y_4x_3+y_3y_1)\Big) \end{aligned}$

which is again equivalent to the shoelace formula for a quadrilateral.

## Exercises

1.  Use the shoelace formula from The Shoelace Formula page to calculate the area of the polygons shown in the figures below:

    <!-- -->

    a.  ![The following points, listed in clockwise order, are connected: (1, 6), (3, 3), (1, 0), (1, 2), (negative 2, 2), (negative 2, 4), and (1, 4). The image created by the points is an arrow.](../../../assets/cemc/linear-relations-and-analytic-geometry/3146d470-Q1a.svg)

    b.  ![The following points, listed in clockwise order, are connected: (6, 7), (6, 4), (5, 3), (3,3), (2, 4), (2, 7), (3, 6), (5,6). The image created by the connected points resembles the outline of an animal's face.](../../../assets/cemc/linear-relations-and-analytic-geometry/0e86a58c-Q1b.svg)

    c.  ![See the adjacent alternative format for the listed points. The image created by the connected points resembles a maple leaf.](../../../assets/cemc/linear-relations-and-analytic-geometry/592cc074-Q1c.svg)

        The following points, listed in clockwise order, are connected:

        $(0, 10)$, $(2, 7)$, $(4, 9)$, $(3, 4)$, $(5, 5)$, $(5, 4)$, $(8, 5)$, $(7, 2)$, $(9, 1)$, $(4, -3)$, $(5, -4)$, $(1, -3)$, $(2, -6)$, $(-1, -6)$, $(0, -3)$, $(-5, -4)$, $(-4, -3)$, $(-9, 1)$, $(-7, 2)$, $(-8, 5)$, $(-5, 4)$, $(-5, 6)$, $(-3, 3)$, $(-4, 8)$, $(-2, 7)$

2.  *This is Problem 5a from the 1998 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    A square $OABC$ is drawn with vertices as shown. Find the equation of the circle with largest area that can be drawn inside the square.

    ![The vertices are O(0, 0), A(2, 2), B(0, 4), and C(negative 2, 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/d3375878-Q2.svg)

3.  *This is Problem 1c from the 2005 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the diagram, triangles $AOB$ and $CDB$ are right-angled and $M$ is the midpoint of $AC$. What are the coordinates of $M$?

    ![AOB has a right angle at the origin. B is on the x-axis and A is on the y-axis. OB = 40 and AB = 50. BDC has a right angle at D, which lies on the x-axis. C is directly above D. BD = 48 and BC = 50.](../../../assets/cemc/linear-relations-and-analytic-geometry/667cfb3b-Q3-1.svg)

4.  *This is Problem 4b from the 2006 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the diagram, the circle with centre $C(1,1)$ passes through the point $(0,0)$, intersects the $y$-axis at $A$, and intersects the $x$-axis at $B(2,0)$. Determine, with justification, the coordinates of $A$ and the area of the part of the circle that lies in the first quadrant.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/18779977-Q4-1.svg)

5.  *This is Problem 4b from the 2014 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Points $A(k,3)$, $B(3,1)$, and $C(6,k)$ form an isosceles triangle. If $\angle ABC=\angle ACB$, determine all possible values of $k$.

6.  *This is Problem 3b from the 2015 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    $\triangle MNP$ has vertices $M(1,4)$, $N(5,3)$, and $P(5,c)$. Determine the sum of the two values of $c$ for which the area of $\triangle MNP$ is $14$.

7.  *This is Problem 1 from the 2011 [Hypatia Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    In the diagram, $D$ and $E$ are the midpoints of $AB$ and $BC$ respectively.

    ![The coordinates are A(0, 6), B(0, 0), and C(8, 0).](../../../assets/cemc/linear-relations-and-analytic-geometry/1cacc416-Q7.svg)

    <!-- -->

    a.  Determine an equation of the line passing through the points $C$ and $D$.
    b.  Determine the coordinates of $F$, the point of intersection of $AE$ and $CD$.
    c.  Determine the area of $\triangle DBC$.
    d.  Determine the area of quadrilateral $DBEF$.

??? success "Answers"

    1.  <!-- -->

        a.  The area of the polygon is $12$ square units.
        b.  The area of the polygon is $12$ square units.
        c.  The area of the polygon is $140.5$ square units.

    2.  The required equation is $x^2+(y-2)^2=2$ or $x^2+y^2-4y+2=0$.

    3.  The coordinates of $M$ are:

        $$
        \left(\dfrac{1}{2}(0+88),\dfrac{1}{2}(30+14)\right)=(44,22)
        $$

    4.  The point $A$ has coordinates $(0,2)$.\
        The area of the part of the circle inside the first quadrant is $\pi+2$.

    5.  $k=8$ or $k=4$

    6.  The sum of the values is $6$.

    7.  <!-- -->

        a.  The equation of the line passing through points $C$ and $D$ is $y=-\dfrac{3}{8}x+3$.
        b.  The coordinates of point $F$ are $\left(\dfrac{8}{3},2\right)$.
        c.  The area of $\triangle DBC$ is $12$.
        d.  The area of quadrilateral $DBEF$ is $8$.

??? success "Solutions"

    1.  <!-- -->

        a.  First, we will list the points counterclockwise, vertically starting and ending at point $(-2,4)$.

            ![See the adjacent image description for the points. The diagram resembles a tied shoestring.](../../../assets/cemc/linear-relations-and-analytic-geometry/64a071c6-Q1Sa.svg)

            The points are $(-2, 4)$, $(-2, 2)$, $(1, 2)$, $(1, 0)$, $(3, 3)$, $(1, 6)$, $(1, 4)$, $(-2, 4)$.

            Substituting into the shoelace formula, we get:

            $\begin{aligned} A&=\dfrac{1}{2}\Big( (x_1y_2+x_2y_3+\cdots+x_ny_1)-(y_1x_2+y_2x_3+\cdots+y_nx_1)\Big)\\ A&=\dfrac{1}{2} \Big((-2)(2)+(-2)(2)+(1)(0)+(1)(3)+(3)(6)+(1)(4)+(1)(4)\Big) \\[2px] &\hspace{60px} - \Big(4)(-2)+(2)(1)+(2)(1)+(0)(3)+(3)(1)+(6)(1)+(4)(-2)\Big)\\[5px] A&=\dfrac{1}{2}\Big( 21-(-3) \Big)\\[5px] A&=\dfrac{1}{2}\Big( 24\Big)\\[5px] A&=12 \end{aligned}$

            Therefore, the area of the polygon is $12$ square units.

        b.  First, we will list the points counterclockwise, vertically starting and ending at point $(2,7)$.

            ![See the adjacent image description for the points. The diagram resembles a tied shoestring.](../../../assets/cemc/linear-relations-and-analytic-geometry/74b1600a-Q1Sb.svg)

            The points are $(2, 7)$, $(2, 4)$, $(3, 3)$, $(5, 3)$, $(6, 4)$, $(6, 7)$, $(5, 6)$, $(3, 6)$, $(2, 7)$.

            Substituting into the shoelace formula, we get:

            $\begin{aligned} A&=\dfrac{1}{2} \Big((2)(4)+(2)(3)+(3)(3)+(5)(4)+(6)(7)+(6)(6)+(5)(6)+(3)(7)\Big) \\[2px] &\hspace{60px} - \Big((7)(2)+(4)(3)+(3)(5)+(3)(6)+(4)(6)+(7)(5)+(6)(3)+(6)(2)\Big)\\[5px] A&=\dfrac{1}{2}\Big( 172-148\Big)\\[5px] A&=\dfrac{1}{2}\Big( 24\Big)\\[5px] A&=12 \end{aligned}$

            Therefore, the area of the polygon is $12$ square units.

        c.  First, we will list the points counterclockwise, horizontally this time, starting and ending at point $(0,10)$. Note we place the $x$-values above the $y$-values.

            ![See the adjacent image description for the points. The diagram resembles a tied shoestring.](../../../assets/cemc/linear-relations-and-analytic-geometry/9e8c105c-Q1Sc.svg)

            The points are $(0, 10)$, $(-2, 7)$, $(-4, 8)$, $(-3, 3)$, $(-5, 6)$, $(-5, 4)$, $(-8, 5)$, $(-7, 2)$, $(-9, 1)$, $(-4, -3)$, $(-5, -4)$, $(0, -3)$, $(-1, -6)$, $(2, -6)$, $(1, -3)$, $(5, -4)$, $(4, -3)$, $(9, 1)$, $(7, 2)$, $(8, 5)$, $(5, 4)$, $(5, 5)$, $(3, 4)$, $(4, 9)$, $(2, 7)$, $(0, 10)$.

            Substituting into the shoelace formula, we get:

            $\begin{aligned} A&=\dfrac{1}{2} \Big((0)(7)+(-2)(8)+(-4)(3)+(-3)(6)+(-5)(4)+(-5)(5)+(-8)(2) \\[2px] &\hspace{60px}+(-7)(1)+(-9)(-3)+(-4)(-4)+(-5)(-3)+(0)(-6)+(-1)(-6)\\[2px] &\hspace{60px}+(2)(-3)+(1)(-4)+(5)(-3)+(4)(1)+(9)(2)+(7)(5)\\[2px] &\hspace{60px} +(8)(4)+(5)(5)+(5)(4)+(3)(9)+(4)(7)+(2)(10)\Big) \\[2px] &\hspace{40px}- \Big((10)(-2)+(7)(-4)+(8)(-3)+(3)(-5)+(6)(-5)+(4)(-8)+(5)(-7)\\[2px] &\hspace{60px}+ (2)(-9)+(1)(-4)+(-3)(-5)+(-4)(0)+(-3)(-1)+(-6)(2)\\[2px] &\hspace{60px} +(-6)(1)+(-3)(5)+(-4)(4)+(-3)(9)+(1)(7)+(2)(8)\\[2px] &\hspace{60px} +(5)(5)+(4)(5)+(5)(3)+(4)(4)+(9)(2)+(7)(0)\Big)\\[5px] A&=\dfrac{1}{2}\Big( 134-(-147)\Big)\\[5px] A&=\dfrac{1}{2}\Big( 281\Big)\\[5px] A&=140.5 \end{aligned}$

            Therefore, the area of the polygon is $140.5$ square units.

    2.  The centre of the circle is $(0,2)$.

        The square has side length of $2\sqrt{2}$.

        The diameter of the circle is equal to the side length of the square, or $2\sqrt{2}$, so its radius is $\sqrt{2}$.

        Substituting the known information into the equation of a circle not centered at the origin, we get that the required equation is $x^2+(y-2)^2=2$ or $x^2+y^2-4y+2=0$.

    3.  By the Pythagorean Theorem, $AO^2=AB^2-OB^2=50^2-40^2=900$ so $AO=30$.

        Therefore, the coordinates of $A$ are $(0,30)$.

        By the Pythagorean Theorem, $CD^2=CB^2-BD^2=50^2-48^2=196$, so $CD=14$.

        ![Recall triangle OAB is right angled at the origin, A is on the y-axis and B is on the x-axis. OA = 30, AB = 50, and BO = 40. Triangle BDC is right angled at D where D is on the x-axis and C is directly above D. BD = 48, DC = 14, and BC = 50. M is the midpoint of AC.](../../../assets/cemc/linear-relations-and-analytic-geometry/2d6cb5b9-Q3-2.svg)

        Therefore, the coordinates of $C$ are $(40+48,14)=(88,14)$.

        Since $M$ is the midpoint of $AC$, then the coordinates of $M$ are:

        $$
        \left(\dfrac{1}{2}(0+88),\dfrac{1}{2}(30+14)\right)=(44,22)
        $$

    4.  The length of $OC$ is $\sqrt{1^2+1^2}=\sqrt{2}$.

        Since $C$ is the centre of the circle and $O$ lies on the circle, then the circle has radius $\sqrt{2}$.

        Since the circle has centre $(1,1)$ and radius $\sqrt{2}$, its equation is $(x-1)^2+(y-1)^2=2$.

        To find the coordinates of $A$, we substitute $x=0$ to obtain $(0-1)^2+(y-1)^2=2$ or $(y-1)^2=1$, and so $y=0$ or $y=2$.

        Since $y=0$ gives us the point $O$, then $y=2$ gives us $A$, i.e., $A$ has coordinates $(0,2)$.

        Next, to calculate the area of the part of the circle that lies in the first quadrant, we will first "complete the square" by adding point $D(2,2)$, which is on the circle, by symmetry.

        ![](../../../assets/cemc/linear-relations-and-analytic-geometry/e1cc2bbe-Q4-2.svg)

        We know the radius of the circle is equal to $\sqrt{2}$ from above, so the area of the circle is $\pi(\sqrt{2})^2=2\pi$.

        The area of the portion of the circle outside the square is thus $2\pi-4$. This area is divided into four equal sections (each of area $\dfrac{1}{4}(2\pi-4)=\dfrac{1}{2}\pi-1$), two of which are the only portions of the circle outside the first quadrant.

        Therefore, the area of the part of the circle inside the first quadrant is equal to the area of the entire circle minus two of the four equal portions outside the square. This area can be calculated as $2\pi-2\left(\dfrac{1}{2}\pi-1\right)=\pi+2$.

    5.  In isosceles triangle $ABC$, $\angle ABC=\angle ACB$, so the sides opposite these angles ($AC$ and $AB$, respectively) are equal in length.

        Since the vertices of the triangle are $A(k,3)$, $B(3,1)$, and $C(6,k)$, then we obtain:

        $$
        \begin{align*} AC&=AB\\ \sqrt{(k-6)^2+(3-k)^2}&=\sqrt{(k-3)^2+(3-1)^2}\\ (k-6)^2+(3-k)^2&=(k-3)^2+(3-1)^2\\ (k-6)^2+(3-k)^2&=(k-3)^2+2^2\\ (k-6)^2&=4 \end{align*}
        $$

        Thus, $k-6=2$ or $k-6=-2$, and so $k=8$ or $k=4$.

        We can check by substitution that each satisfies the equation.

    6.  Points $N(5,3)$ and $P(5,c)$ lie on the same vertical line. We can consider $NP$ as the base of $\triangle MNP$. Suppose that the length of this base is $b$.

        The corresponding height of $\triangle MNP$ is the distance from $M(1,4)$ to the line through $N$ and $P$. Since $M$ lies on the vertical line $x=1$ and $N$ and $P$ lie on the vertical line $x=5$, then the height is $h=4$.

        ![Points P sub 1 (5, c sub 1) and P sub 2 (5, c sub 2) are on the line x = 5. A perpendicular is drawn from M to the line x = 5.](../../../assets/cemc/linear-relations-and-analytic-geometry/f4c9954c-Q6.svg)

        Since the area of $\triangle MNP$ is $14$, then $\dfrac{1}{2}bh=14$.

        Since $h=4$, then $\dfrac{1}{2}b(4)=14$ or $2b=14$ and so $b=7$.

        Therefore, $P(5,c)$ is a distance of $7$ units away from $N(5,3)$.

        Since $NP$ is a vertical line segment, then $c=3+7$ or $c=3-7$, and so $c=10$ or $c=-4$.

        The sum of these two values is $10+(-4)=6$.

        (We could have noted that, since the two values of $c$ will be symmetric about $y=3$, then the average of their values is $3$ and so the sum of their values is $2\times3=6$.)

    7.  <!-- -->

        a.  Since $D$ is the midpoint of $AB$, it has coordinates $\left(\dfrac{1}{2}(0+0),\dfrac{1}{2}(0+6)\right)=(0,3)$.

            The line passing through $C$ and $D$ has slope $\dfrac{3-0}{0-8}$ or $-\dfrac{3}{8}$.

            The $y$-intercept of this line is the $y$-coordinate of point $D$, or $3$.

            Therefore, the equation of the line passing through points $C$ and $D$ is $y=-\dfrac{3}{8}x+3$.

        b.  Since $E$ is the midpoint of $BC$, it has coordinates $\left(\dfrac{1}{2}(8+0),\dfrac{1}{2}(0+0)\right)=(4,0)$.

            Next, we find the equation of the line passing through the points $A$ and $E$.

            This line has slope $\dfrac{6-0}{0-4}$ or $-\dfrac{6}{4}$ or $-\dfrac{3}{2}$.

            The $y$-intercept of this line is the $y$-coordinate of point $A$, or $6$.

            Therefore, the equation of the line passing through points $A$ and $E$ is $y=-\dfrac{3}{2}x+6$.

            Point $F$ is the intersection point of the lines with equation $y=-\dfrac{3}{8}x+3$ and $y=-\dfrac{3}{2}x+6$.

            To find the coordinates of point $F$ we solve the system of equations by using substitution and equating $y$:

            $$
            \begin{align*} -\dfrac{3}{8}x+3&=-\dfrac{3}{2}x+6\\ 8\left(-\dfrac{3}{8}x+3\right)&=8\left(-\dfrac{3}{2}x+6\right)\\ -3x+24&=-12x+48\\ 9x&=24\\ x&=\dfrac{24}{9}\\ x&=\dfrac{8}{3} \end{align*}
            $$

            So the $x$-coordinate of point $F$ is $\dfrac{8}{3}$.

            Substituting $x=\dfrac{8}{3}$ into $y=-\dfrac{3}{2}x+6$, we find that $y=-\dfrac{3}{2}\times\dfrac{8}{3}+6$ or $y=2$.

            The coordinates of point $F$ are $\left(\dfrac{8}{3},2\right)$.

        c.  Triangle $DBC$ has base $BC$ of length $8$, and height $BD$ of length $3$.

            Therefore, the area of $\triangle DBC$ is $\dfrac{1}{2}\times8\times3$ or $12$.

        d.  The area of quadrilateral $DBEF$ is the area of $\triangle DBC$ minus the area of $\triangle FEC$.

            Triangle $FEC$ has base $EC$.

            Note that $EC=BC-BE=8-4$ or $4$.

            The height of $\triangle FEC$ is equal to the vertical distance from point $F$, or $2$.

            Therefore, the area of $\triangle FEC$ is $\dfrac{1}{2}\times4\times2$ or $4$.

            Thus, the area of quadrilateral $DBEF$ is $12-4$ or $8$.
