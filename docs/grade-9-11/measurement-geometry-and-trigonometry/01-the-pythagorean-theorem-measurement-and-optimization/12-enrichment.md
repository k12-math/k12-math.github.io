---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/46/159/assignments/1224"
course: "Measurement, Geometry, and Trigonometry"
---

# Enrichment

## Heron's Formula

### Heron's Formula

Heron's formula is a useful tool in some situations for calculating the area of a triangle. The material presented here is applicable to some of the enrichment exercises.

#### Area of Triangles

When asked to calculate the area of a triangle, you probably examine the problem to determine the base length and the height of the triangle.

!!! info ""

    Recall

    The area of a triangle can be calculated using the formula

    $$
    \text{Area}=\dfrac12bh
    $$

    ![A triangle with base b and height h.](../../../assets/cemc/measurement-geometry-and-trigonometry/acd02fe5-area-triangle.svg)

This is a good formula to have. However, often we know the side lengths of a triangle and not its height, such as in the example below.

#### Example

!!! info ""

    In $\triangle ABC$, $AB=15$, $BC=13$, and $AC=14$. Determine the area of the triangle.

??? success "Solution"

    We are only given the side lengths of the triangle and not a height, so we will first determine the height of the triangle then calculate the area.

    Let's draw a diagram of $\triangle ABC$.

    !!! info ""

        Did You Know?

        The side lengths of triangles are often labelled using the lower case of the opposing vertex label.

    In this example, for $\triangle ABC$,

    <!-- -->

    -   $a=BC=13$,
    -   $b=AC=14$, and
    -   $c=AB=15$.

    We can also draw the height of the triangle from vertex $B$ to the side $AC$.

    ![The perpendicular height is labelled h.](../../../assets/cemc/measurement-geometry-and-trigonometry/b801b800-Example-1.svg)

    There are two right triangles in this diagram so we can apply the Pythagorean Theorem if we have expressions for the two partial lengths of $AC$. We will introduce a new variable $k$ to do this.

    Let $D$ be the point on $AC$ such that $BD$ is perpendicular to $AC$.

    Let $k$ be the length of $CD$ and $14-k$ be the length of $DA$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/566dda6f-Example-2.svg)

    Applying the Pythagorean Theorem to $\triangle BCD$, we can solve for $h^2$.

    $$
    \begin{align*} BD^2+CD^2&=BC^2\\ h^2+k^2&=13^2\\ h^2&=169-k^2 \end{align*}
    $$

    The equation $h^2=169-k^2$ tells us that we need to know what $k$ is in order to find $h$.

    Let's apply the Pythagorean Theorem to $\triangle BAD$, to find a second expression for $h^2$.

    $$
    \begin{align*} BD^2+AD^2&=BA^2\\ h^2+\left(14-k\right)^2&=15^2\\ h^2+(14-k)(14-k)&=225\\ h^2+14(14-k)-k(14-k)&=225\\ h^2+196-14k-14k+k^2&=225\\ h^2&=225-196+28k-k^2\\ h^2&=29+28k+k^2 \end{align*}
    $$

    Equating the two expressions for $h^2$, we can solve for $k$.

    $$
    \begin{align*} 29+28k-k^2&=169-k^2\\ 28k&=169-k^2-29+k^2\\ 28k&=140\\ k&=5 \end{align*}
    $$

    By substituting $k=5$ into our first expression for $h^2$, we can solve for $h$, $h\gt0$.

    $$
    \begin{align*} h^2&=169-k^2\\ h^2&=169-5^2\\ h&=\sqrt{144}\\ &=12 \end{align*}
    $$

    Now that we know the height of $\triangle ABC$, let's return to the area of the triangle formula.

    $$
    \text{Area}=\dfrac12bh=\dfrac12(14)(12)=84
    $$

    Therefore, the area of $\triangle ABC$ is $84$.

#### Heron's Formula

We can work through the process in the previous example for similar questions, but one of the powers of mathematics is that we can develop a method for solving problems such as this.

!!! info ""

    Heron's Formula

    For a triangle $ABC$ with side lengths $a$, $b$, $c$, and semiperimeter $s=\dfrac{a+b+c}2$, the area of the triangle can be calculated using the formula

    $$
    \text{Area}=\sqrt{s\left(s-a\right)\left(s-b\right)\left(s-c\right)}
    $$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/85f5a72f-proof-herons-formula.svg)

**Notes:**

<!-- -->

1.  Pay special attention to the fact that there is a product under the square root. You should be able to convince yourself that $s-a\gt0$, $s-b\gt0$, and $s-c\gt0$,
2.  If we know the three side lengths of a triangle, then there is only one triangle we can draw. If three side lengths uniquely define a triangle, then it makes sense that the side lengths are sufficient to determine the triangle's area.

Let's look at the previous example again to demonstrate how to apply Heron's formula. A justification for this formula is addressed in the exercises.

#### Example Revisited

!!! info ""

    In $\triangle ABC$, $AB=13$, $BC=14$, and $AC=15$. Determine the area of the triangle.

??? success "Solution"

    Since we are given the side lengths of the triangle, we will apply Heron's formula.

    Recall, for $\triangle ABC$,

    <!-- -->

    -   $a=BC=13$,
    -   $b=AC=14$, and
    -   $C=AB=15$.

    First, we calculate the semiperimeter of the triangle.

    $$
    \begin{align*} s&=\dfrac{a+b+c}2\\&=\dfrac{13+14+15}2\\&=21\end{align*}
    $$

    Now, we calculate the area of the triangle.

    $$
    \begin{align*} \text{Area}&=\sqrt{s\left(s-a\right)\left(s-b\right)\left(s-c\right)}\\ &=\sqrt{21\left(21-13\right)\left(21-14\right)\left(21-15\right)}\\ &=\sqrt{21\left(8\right)\left(7\right)\left(6\right)}\\ &=\sqrt{7056}\\ &=84 \end{align*}
    $$

    Therefore, the area of the triangle is $84$.

    Notice that this answer agrees with the answer we found previously.

#### Check Your Understanding 1

!!! info ""

    In $\triangle ABC$, $AB=21$, $BC=13$, and $AC=20$. Determine the area of the triangle.

??? success "Answer"

    $126$

??? success "Solution"

    Recall $a=BC=13$, $b=AC=20$, and $c=AB=21$.

    The semiperimeter of the triangle is

    $$
    \begin{align*} s&=\dfrac{a+b+c}2\\&=\dfrac{13+20+21}2\\&=27\end{align*}
    $$

    The area of the triangle is

    $$
    \begin{align*} A&=\sqrt{s\left(s-a\right)\left(s-b\right)\left(s-c\right)}\\ &=\sqrt{27\left(27-13\right)\left(27-20\right)\left(27-21\right)}\\ &=\sqrt{27\left(14\right)\left(7\right)\left(6\right)}\\ &=\sqrt{15~876}\\ &=126 \end{align*}
    $$

#### Check Your Understanding 2

!!! info ""

    Quadrilateral $ABCD$ has side lengths $AB=17$, $BC=26$, $CD=7$, and $DA=24$. If $\angle CDA=90^\circ$, determine the area of $ABCD$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/34277e17-cyu2-1.svg)

??? success "Answer"

    $288$

??? success "Solution"

    Constructing the diagonal $AC$ decomposes the quadrilateral into two triangles, one of which is a right triangle. We can determine the area of $ABCD$ by finding the sum of the areas of $\triangle ABC$ and $\triangle ACD$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/6933f8b7-cyu2-2.svg)

    $\triangle ACD$ is a right triangle so its area is $\dfrac12\left(24\right)\left(7\right)=84$.

    We can also apply the Pythagorean theorem to $\triangle ACD$ to determine the length of the diagonal $AC$, $AC\gt0$. This will give us all three side lengths of $\triangle ABC$.

    $$
    \begin{align*} AC^2&=AD^2+CD^2\\ AC^2&=24^2+7^2\\ AC^2&=576+49\\AC&=\sqrt{625}\\&=25 \end{align*}
    $$

    The semiperimeter of $\triangle ABC$ is

    $$
    \begin{align*} s&=\dfrac{BC+AC+AB}2\\&=\dfrac{26+25+17}2\\&=34\end{align*}
    $$

    The area of $\triangle ABC$ is

    $$
    \begin{align*} A&=\sqrt{s\left(s-BC\right)\left(s-AC\right)\left(s-AB\right)}\\ &=\sqrt{34\left(34-26\right)\left(34-25\right)\left(34-17\right)}\\ &=\sqrt{34\left(8\right)\left(9\right)\left(17\right)}\\ &=\sqrt{41~616}\\ &=204 \end{align*}
    $$

    Therefore, the area of $ABCD$ is $204+84=288$.

#### Algebra Facts

To prove Heron's formula in one of the exercises, we will require some algebraic facts that students sometimes encounter after grade 9.

!!! info ""

    **Fact 1: Perfect Square Trinomials**

    $$
    \left(x+y\right)^2=x^2+2xy+y^2
    $$

    $$
    \left(x-y\right)^2=x^2-2xy+y^2
    $$

The fact above is called **perfect square trinomials** because each of the trinomials on the right side can be expressed as the square of the binomial on the left side.

**Can you show that these equations are true?**

We can show these equations to be true by expanding the expression on the left side and showing all our steps.

For example,

$$
\begin{align*} \left(x-y\right)^2&=\left(x-y\right)\left(x-y\right)\\ &=x\left(x-y\right)-y\left(x-y\right)\\ &=x^2-xy-xy+y^2\\ &=x^2-2xy+y^2 \end{align*}
$$

!!! info ""

    **Fact 2: Difference of Squares**

    $$
    \left(x+y\right)\left(x-y\right)=x^2-y^2
    $$

This fact is called **difference of squares** because the expression on the right side is the difference of two perfect squares. It can be rewritten as a product of the two binomials on the left side.

Can you s**how this equation is true**?

We can show that this equation is true by expanding the expression on the left side and showing all our steps.

$$
\begin{align*} \left(x+y\right)\left(x-y\right)&=x\left(x-y\right)+y\left(x-y\right)\\ &=x^2-xy+xy-y^2\\ &=x^2-y^2 \end{align*}
$$

## Exercises

1.  *This is Problem 3 from the 2017 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    <!-- -->

    a.  In the diagram, $\triangle ABC$ is right-angled at $B$ and $\triangle ACD$ is right-angled at $A$. Also, $AB=3$, $BC=4$, and $CD=13$. What is the area of quadrilateral $ABCD$?

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/73b219d1-Q1-1.svg)

    b.  Three identical rectangles $PQRS$, $WTUV$, and $XWVY$ are arranged, as shown, so that $RS$ lies along $TX$. The perimeter of each of the three rectangles is $21$ cm. What is the perimeter of the whole shape?

        ![PQRS lies on top of the combined rectangle TUYX so that point W is half way between R and S.](../../../assets/cemc/measurement-geometry-and-trigonometry/e447e5f5-Q1-2.svg)

    c.  One of the faces of a rectangular prism has area $27$ cm<sup>2</sup>. Another face has area $32$ cm<sup>2</sup>. If the volume of the prism is $144$ cm<sup>3</sup>, determine the surface area of the prism in cm<sup>2</sup>.

2.  *This is Problem 2 from the 2013 [Fryer Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    The outside of a field consists of two straight sides each of length $100$ m joined by two semi-circular arcs each of diameter $60$ m, as shown.

    ![Where the semi-circles meet the rectangle creates right angles.](../../../assets/cemc/measurement-geometry-and-trigonometry/76e83e4b-Q2-1.svg)

    <!-- -->

    a.  Determine the perimeter of the field.

    b.  Amy and Billais run from point $C$ to point $D$. Amy runs along the perimeter of the field, and Billais runs in a straight line from $C$ to $D$. Rounded to the nearest metre, how much farther does Amy travel than Billais?

    c.  The diagram below shows a track of constant width $x$ m built around the field. The outside of the track has two straight sides each of length $100$ m joined by two semi-circular arcs. The perimeter of the outside of the track is $450$ m. Determine the value of $x$ rounded to the nearest whole number.

        ![The width of the field is 60 m.](../../../assets/cemc/measurement-geometry-and-trigonometry/ae026f53-Q2-2.svg)

3.  *This is adapted from Problem 20 of the 2018 [Pascal Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html).*

    In the diagram, $PQRST$ is a pentagon with $PQ = 8$, $QR = 2$, $RS = 13$, $ST = 13$, and $TP = 8$. Also, $\angle TPQ = \angle PQR = 90^\circ$.

    What is the area of pentagon $PQRST$?

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/19e7ceba-Q3-1.svg)

4.  *This is adapted from Problems 3a and 3b of the 2014 [Hypatia Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    A pyramid $ABCDE$ has a square base $ABCD$ of side length $20$. Vertex $E$ lies on the line perpendicular to the base that passes through $F$, the centre of the base $ABCD$. It is given that $EA = EB = EC = ED = 18$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/c25b3274-Q4.svg)

    <!-- -->

    a.  Determine the surface area of the pyramid $ABCDE$ including its base. Round your answer to one decimal place.
    b.  Determine the height $EF$ of the pyramid. Round your answer to one decimal place.

5.  *This is Problem 1 from the 2015 [Fryer Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    A company builds cylinders. Its Model A cylinder has radius $r = 10$ cm and height $h = 16$ cm. The volume of a cylinder with radius of $r$ and height $h$ is $V_{\text{Cylinder}}=\pi r^2h$.

    ![A generic cylinder with radius r and height h.](../../../assets/cemc/measurement-geometry-and-trigonometry/ac044048-Q5.svg)

    <!-- -->

    a.  What is the volume in cm<sup>3</sup> of a Model A cylinder?

    b.  The company also builds a Model B cylinder having a radius of $8$ cm. Each Model B cylinder has the same volume as each Model A cylinder. What is the height in cm of a Model B cylinder?

    c.  The company makes a rectangular box, called Box A, that holds six Model A cylinders. The cylinders are placed into the box vertically and tightly packed, as shown. Determine the volume in cm<sup>3</sup> of Box A.

        ![The six cans are stacked in a 3 by 2 grid.](../../../assets/cemc/measurement-geometry-and-trigonometry/c4c5346e-Q5Ec.svg)

    d.  The company makes another rectangular box, called Box B, that holds six Model B cylinders. The cylinders are placed into the box vertically and tightly packed, just as was shown in part c). State whether the volume of Box B is less than, greater than, or equal to, the volume of Box A.

6.  A bar of soap in the shape of a rectangular prism has a length of $9$ cm, a width of $6$ cm, and a height of $3$ cm. The manufacturer is considering changing the shape of this original soap bar by forming three hollow cylinders in the soap as it is made. Each cylinder would have a diameter of $1$ cm and the same length as the soap bar.

    <!-- -->

    a.  Suppose the outer dimensions of the new soap bar are the same as the dimensions of the original soap bar. What is the volume of soap saved in manufacturing each new bar?

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/4d3cc6d0-Q6Ea.svg)

    b.  Suppose the volume of soap in the new soap bar is the same as the volume of soap in the original soap bar. If the length and the width are kept the same, what is the height of the new soap bar?

    c.  Suppose the volume of soap in the new soap bar is the same as the volume of soap in the original soap bar. If the width and the height are kept the same, what is the length of the new soap bar? Round your answer to the nearest tenth of a centimetre.

7.  *This is Problem 4 from the 2012 [Fryer Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    The volume of a cylinder with radius $r$ and height $h$ equals $V_{\text{Cylinder}}=\pi r^2h$. The volume of a sphere with radius $r$ equals $V_{\text{Sphere}}=\dfrac43\pi r^3$.

    <!-- -->

    a.  The diagram shows a sphere that fits exactly inside a cylinder. That is, the top and bottom faces of the cylinder touch the sphere, and the cylinder and the sphere have the same radius, $r$. State an equation relating the height of the cylinder, $h$, to the radius of the sphere, $r$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/e161c977-Q7Ea.svg)

    b.  For the cylinder and sphere given in part a), determine the volume of the cylinder if the volume of the sphere is $288\pi$.

    c.  A solid cube with edges of length $1$ km is fixed in outer space. Darla, the baby space ant, travels on this cube and in the space around (but not inside) this cube. If Darla is allowed to travel no farther than $1$ km from the nearest point on the cube, then determine the total volume of space that Darla can occupy.

8.  The purpose of this question is to work through a proof of Heron's Formula.

    To do this, let us begin with a diagram of a triangle $ABC$ with side lengths $a$, $b$, $c$, and height $h$.

    The semiperimeter of $\triangle ABC$ is $s=\dfrac{a+b+c}2$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/040200d9-proof-herons-formula-1.svg)

    !!! info ""

        **Note**: In order for the height $h$ to be drawn inside the triangle, the angles at vertex $A$ and vertex $C$ must be acute. A triangle has at most one obtuse angle, so all triangles can be drawn with this orientation.

    We know the formula for the area of the triangle.

    $$
    \text{Area}=\dfrac12bh
    $$

    If we can find an expression for $h$ in terms of $a$, $b$, $c$, and $s$, then we can work to turn the formula above into Heron's formula.

    There are two right triangles in this diagram so we can apply the Pythagorean Theorem if we have expressions for the two partial lengths of $AC$.

    Let $D$ be the point on $AC$ such that $BD$ is perpendicular to $AC$.

    Let $k$ be the length of $CD$ and $b-k$ be the length of $DA$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/21d7c643-proof-herons-formula-2.svg)

    <!-- -->

    a.  Apply the Pythagorean Theorem twice to find two expressions for $h^2$. Then show that $k = \dfrac{a^2+b^2-c^2}{2b}$.
    b.  Substitute $k$ into the equation $h^2+k^2=a^2$. Show that $h^2=\dfrac{4s(s-a)(s-b)(s-c)}{b^2}$.
    c.  Use $\text{Area}=\dfrac12 bh$ to show that $\text{Area}=\sqrt{s\left(s-a\right)\left(s-b\right)\left(s-c\right)}$.

9.  *This is Problem 3 from the 2018 [Galois Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    Cylinder A has radius $12$ and height $25$. Cylinder B has radius $9$ and height $h$. Cylinder A is filled with water to a depth of $19$. Cylinder B is empty. Cylinder B is lowered to the bottom of Cylinder A, as shown. Depending on the value of $h$,

    <!-- -->

    i.  some water may spill out of Cylinder A onto the ground (Figure 1), or
    ii. some water may pour into Cylinder B (Figure 2), or
    iii. (i) then (ii).

    **Figure 1**

    ![The smaller cylinder, when pushed down into the larger cylinder, causes water to overflow out of the larger cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/62bdf118-Q8E-1.svg)

    **Figure 2**

    ![Once the smaller cylinder has been pushed down sufficiently far, water from the larger cylinder begins to pour into the smaller cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/4e35f09b-Q8E-2.svg)

    The walls and bases of the two cylinders are thin enough that their width can be ignored.

    <!-- -->

    a.  Suppose that $h = 30$. What is the volume of water that spills out of Cylinder A onto the ground?
    b.  Suppose that $h = 20$. Determine the volume of water that spills out of Cylinder A onto the ground and the depth of water in Cylinder B when it is on the bottom of Cylinder A.
    c.  Determine the range of values of $h$ so that when Cylinder B is on the bottom of Cylinder A, there is some water in Cylinder B but it is not full.

10. *Question 9 This is Problem 4 from the 2013 [Galois Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    A cube with edge length $9$ cm contains a certain amount of water.

    <!-- -->

    a.  When the cube has one face resting on the ground, the depth of the water is $1$ cm, as shown. What is the volume of water in the cube?

        ![PQ is one of the sides on the ground and is opposite to MN on the top of the cube. The water forms a rectangular prism within the cube.](../../../assets/cemc/measurement-geometry-and-trigonometry/f9a867e5-Q9E.svg)

    b.  The cube is turned so that one edge, $PQ$, is on the ground with the opposite edge, $MN$, directly above it. Calculate the depth of the water in the cube.

    c.  The cube is now positioned so that a single corner, $P$, is on the ground with the opposite corner, $N$, directly above it. To the nearest hundredth of a centimetre, calculate the depth of the water in the cube.

11. *This is Problem 8b from the 2017 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the diagram, $ABCD$ and $PNCD$ are squares of side length $2$, and $P N C D$ is perpendicular to $ABCD$. Point $M$ is chosen on the same side of $PNCD$ as $AB$ so that $\triangle PMN$ is parallel to $ABCD$, so that $\angle PMN = 90^\circ$, and $PM = MN$.

    Determine the volume of the solid $ABCDPMN$.

    ![BN and AP are connected.](../../../assets/cemc/measurement-geometry-and-trigonometry/390f34e3-Q10-1.svg)

??? success "Answers"

    1.  <!-- -->

        a.  $36$
        b.  $42$ cm
        c.  $166$ cm<sup>2</sup>

    2.  <!-- -->

        a.  $\left(200+60\pi\right)$ m
        b.  $78$ m
        c.  $x=10$

    3.  $100$

    4.  <!-- -->

        a.  $998.7$
        b.  $11.1$

    5.  <!-- -->

        a.  $1600\pi$ cm<sup>3</sup>
        b.  $25$ cm
        c.  $38~400$ cm<sup>3</sup>
        d.  The volume of Box B is equal to the volume of Box A.

    6.  <!-- -->

        a.  $\dfrac{27\pi}4$ cm<sup>3</sup>
        b.  $3+\dfrac{\pi}8$ cm
        c.  $10.4$ cm

    7.  <!-- -->

        a.  $h=2r$
        b.  $432\pi$
        c.  $6+\dfrac{13\pi}{3}$ km<sup>3</sup>

    8.  See solutions for details of proofs.

    9.  <!-- -->

        a.  $1161\pi$
        b.  Volume spilled from Cylinder A onto ground is $756\pi$; depth of water in Cylinder B is $\dfrac{80}{9}$
        c.  $16\lt h\lt 25$

    10. <!-- -->

        a.  $81$ cm<sup>3</sup>
        b.  $3$ cm
        c.  $4.54$ cm

    11. $\dfrac{16}3$

??? success "Solutions"

    1.  <!-- -->

        a.  The area of quadrilateral $ABCD$ is the sum of the areas of $\triangle ABC$ and $\triangle ACD$.

            Thus, the area of $\triangle ACD$ equals

            $$
            \begin{align*} \text{Area}_{\triangle ACD}&=\dfrac12\left(AC\right)\left(AD\right)\\ &=\dfrac12 \left(5\right)\left(12\right)\\ &=30 \end{align*}
            $$

            Finally, the area of quadrilateral $ABCD$ is $6+30=36$.

            <!-- -->

            -   Since $\triangle ABC$ is right-angled at $B$, its area is

                $$
                \begin{align*} \text{Area}_{\triangle ABC}&=\dfrac12\left(AB\right)\left(BC\right)\\ &=\dfrac12 \left(3\right)\left(4\right)\\ &=6 \end{align*}
                $$

            -   Since $\triangle ABC$ is right-angled at $B$, then by the Pythagorean Theorem, $AC\gt0$,

                $$
                \begin{align*} AC^2&=AB^2+BC^2\\ AC^2&=3^2+4^2\\AC^2&=25\\AC&=\sqrt{25}\\&=5\end{align*}
                $$

            -   Since $\triangle ACD$ is right-angled at $A$, then by the Pythagorean Theorem, $AD\gt0$,

                $$
                \begin{align*} AC^2+AD^2&=CD^2\\ 5^2+AD^2&=13^2\\ 25+AD^2&=169\\ AD^2&=169-25\\ AD&=\sqrt{144}\\ &=12 \end{align*}
                $$

        b.  Let the width of each of the identical rectangles be $a$.

            In other words, $QP = RS = TW = WX = UV = VY = a$.

            Let the height of each of the identical rectangles be $b$.

            In other words, $QR = PS = TU = WV = XY = b$.

            The perimeter of the whole shape equals the sum of its side lengths. Substituting for the known lengths, we obtain

            $$
            \begin{align*} \text{Perimeter}&=QP+PS+SX+XY+VY+UV+TU+TR+QR\\ &=a + b + SX + b + a + a + b + TR + b\\ &=3a + 4b + \left(SX + TR\right) \end{align*}
            $$

            However,

            $$
            \begin{align*} SX + TR &= \left(TR + RS + SX\right) - RS\\ &= \left(TW + WX\right) - RS\\ &= a + a - a\\ &= a \end{align*}
            $$

            Therefore, the perimeter of the whole shape equals $4a + 4b$.

            The perimeter of one rectangle is $2a + 2b$, which we are told equals $21$ cm.

            Finally, the perimeter of the whole shape is thus $2\left(2a + 2b\right)$, which equals $42$ cm.

        c.  Suppose that the rectangular prism has dimensions $a$ cm by $b$ cm by $c$ cm.

            Suppose further that one of the faces that is $a$ cm by $b$ cm is the face with area $27$ cm<sup>2</sup> and that another of the faces that is $a$ cm by $c$ cm is the face with area $32$ cm<sup>2</sup>. Therefore, $ab = 27$ and $ac = 32$.

            We are told that the volume of the prism is $144$ cm<sup>3</sup>, and so $abc = 144$.

            This means that $bc =\dfrac{16}3\left(\dfrac92\right) = 24$.

            In cm<sup>2</sup>, the surface area of the prism equals $2ab+ 2ac+ 2bc = 2(27) + 2(32) + 2(24) = 166$. Thus, the surface area of the prism is $166$ cm<sup>2</sup>.

            <!-- -->

            -   Since $abc = 144$ and $ab = 27$, then $c =\dfrac{abc}{ab}=\dfrac{144}{27} =\dfrac{16}{3}$.
            -   Since $abc = 144$ and $ac = 32$, then $b =\dfrac{abc}{ac}=\dfrac{144}{32} =\dfrac92$.

    2.  <!-- -->

        a.  The outside of the field consists of two straight sides each of length $100$ m joined by two semi-circular arcs each of diameter $60$ m.

            Thus, the perimeter of the field is equal to the total length of the two straight sides, or $200$ m, added to the circumference of a circle with diameter $60$ m, or $\pi\left(60\right)$ m.

            Thus, the perimeter of the field is $\left(200+60\pi\right)$ m.

        b.  Amy may run along the perimeter of the field from $C$ to $D$ in two possible ways.

            No matter which way Amy chooses, she will travel along one of the two straight sides, and one of the two semi-circular arcs.

            That is, Amy will travel exactly one half of the total perimeter of the field, or $\left(100+30\pi\right)$ m, in travelling from $C$ to $D$.

            Billais runs in a straight line distance from $C$ to $D$.

            Since each straight $100$ m side is perpendicular to each $60$ m diameter, then $CD$ is the hypotenuse of a right triangle with the other two sides having length $100$ m and $60$ m.

            By the Pythagorean Theorem, we can solve for $CD$, $CD\gt 0$.

            $$
            \begin{align*}CD^2&=100^2+60^2\\ CD^2&=10~000+3600\\ CD^2&=13~600\\ CD&=\sqrt{13~600} \end{align*}
            $$

            Thus, Amy travels $100+30\pi-\sqrt{13\,600}\approx78$ m farther than Billais.

        c.  The outside of the track consists of two straight sides each of length $100$ m joined by two semi-circular arcs each of diameter $60+x+x$ or $\left(60+2x\right)$ m.

            The perimeter of the outside of the track is equal to the total length of the two straight sides, or $200$ m, added to the circumference of a circle with diameter $\left(60+2x\right)$ m, or $\pi\left(60+2x\right)$ m.

            Thus, the perimeter of the outside of the track is $\left(200+\left(60+2x\right)\pi\right)$ m.

            Since the perimeter of the outside of the track is $450$ m, we can solve for $x$.

            $$
            \begin{align*} 200+\left(60+2x\right)\pi&=450\\ \left(60+2x\right)\pi &=250\\ 60+2x&=\dfrac{250}{\pi}\\ 2x&=\dfrac{250}{\pi}-60\\ x&=\dfrac{125}{\pi}-30\\ &\approx9.789 \end{align*}
            $$

            Rounded to the nearest whole number, the value of $x$ is $10$.

    3.  **Approach 1: Heron's Formula**

        We draw a perpendicular from $R$ to $X$ on $PT$ and join $R$ to $T$.

        Since quadrilateral $PQRX$ has three right angles at $P$, $Q$, and $X$, then it must have four right angles and so it is a rectangle. Its area is $lw=8\left(2\right)=16$.

        ![Pentagon PQRST has PQ = 8, PT = 8, QR = 2, RS = 13, and TS = 13. Also, TPQ = 90 degrees, PQR = 90 degrees, PXR = 90 degrees, and XRQ = 90 degrees. RT is also joined.](../../../assets/cemc/measurement-geometry-and-trigonometry/ffddbb94-Q3-2.svg)

        Next, $\triangle RXT$ is right-angled at $X$. Since $PQRX$ is a rectangle, then $XR=PQ=8$ and $PX=QR=2$. So $XT=PT-PX=8-6=2$.

        Thus, the area of $\triangle RXT$ is $\dfrac12\left(XT\right)\left(XR\right)=\dfrac12\left(6\right)\left(8\right)=24$.

        By the Pythagorean Theorem, we can solve for $TR$, $TR\gt0$.

        $$
        \begin{align*} TR^2&=XT^2+XR^2\\ TR^2&=6^2+8^2\\ TR^2&=36+64\\ TR^2&=100\\ TR&=\sqrt{100}\\ &=10 \end{align*}
        $$

        The semi-perimeter of $\triangle STR$ is $s=\dfrac12\left(ST+TR+RS\right)=\dfrac12\left(13+10+13\right)=18$.

        By Heron's formula, the area of $\triangle STR$ is

        $$
        \begin{align*} A&=\sqrt{s\left(s-ST\right)\left(s-TR\right)\left(s-RS\right)}\\&=\sqrt{18\left(18-13\right)\left(18-10\right)\left(18-13\right)}\\&=\sqrt{3600}\\&=60\end{align*}
        $$

        Therefore, the area of pentagon $PQRST$ is the sum of the areas of the pieces, or $60+24+16=100$.

        **Approach 2: Pythagorean Theorem**

        We draw a perpendicular from $R$ to $X$ on $PT$, join $R$ to $T$, and draw a perpendicular from $S$ to $Y$ on $RT$.

        Since quadrilateral $PQRX$ has three right angles at $P$, $Q$, and $X$, then it must have four right angles and so is a rectangle. Its area is $lw=8\left(2\right)=16$.

        ![Pentagon PQRST has PQ = 8, PT = 8, QR = 2, RS = 13, and TS = 13. Also, TPQ = 90 degrees, PQR = 90 degrees, PXR = 90 degrees, and XRQ = 90 degrees. RT and YS are also joined. YS is perpendicular to TR.](../../../assets/cemc/measurement-geometry-and-trigonometry/81d6390a-Q3-3.svg)

        Next, $\triangle RXT$ is right-angled at $X$. Since $PQRX$ is a rectangle, then $XR=PQ=8$ and $PX=QR=2$. So $XT=PR-PX=8-2=6$.

        Thus, the area of $\triangle RXT$ is $\dfrac12\left(XT\right)\left(XR\right)=\dfrac12\left(6\right)\left(8\right)=24$.

        Applying the Pythagorean Theorem, we can solve for $TR$, $TR\gt0$.

        $$
        \begin{align*} TR^2&=XT^2+XR^2\\ TR^2&=6^2+8^2\\ TR^2&=36+64\\ TR^2&=100\\ TR&=\sqrt{100}\\ &=10 \end{align*}
        $$

        Since $\triangle STR$ is isosceles with $ST=SR$ and $SY$ is perpendicular to $TR$, then $Y$ is the midpoint of $TR$. So $TY=YR=\dfrac12TR=5$.

        Applying the Pythagorean Theorem, we can solve for $SY$, $SY\gt0$.

        $$
        \begin{align*} SY^2+TY^2&=ST^2\\ SY^2+5^2&=13^2\\ SY^2+25&=169\\ SY^2&=169-25\\ SY&=\sqrt{144}\\ &=12 \end{align*}
        $$

        The area of $\triangle STR$ is $\dfrac12\left(TR\right)\left(SY\right)=\dfrac12\left(10\right)\left(12\right)=60$.

        Therefore, the area of pentagon $PQRST$ is the sum of the areas of the pieces, or $60+24+16=100$.

    4.  <!-- -->

        a.  **Approach 1: Heron's Formula**

            We will denote the area of a figure using vertical bars. For example, $\lvert \triangle BCE \rvert$ is the area of $\triangle BCE$.

            ![Recall pyramid ABCDE has square base ABCD of side length 20. Vertex E lies on the line perpendicular to the base that passes through F, the centre of the base ABCD. It is given that EA = EB = EC = ED = 18.](../../../assets/cemc/measurement-geometry-and-trigonometry/c25b3274-Q4.svg)

            $ABCD$ is a square so it has equal side lengths. Since $EA=EB=EC=ED$, then the $4$ triangular faces of pyramid $ABCDE$ are congruent and so all have equal area.

            The surface area of pyramid $ABCDE$ is equal to the sum of the base area and the areas of the $4$ triangular faces.

            $$
            \begin{align*} \text{Surface Area }&=\lvert ABCD \rvert + \lvert \triangle EAB \rvert + \lvert \triangle EBC \rvert + \lvert \triangle ECD \rvert + \lvert \triangle EDA \rvert \\ &= \lvert ABCD \rvert + 4\lvert \triangle EAB \rvert \end{align*}
            $$

            Square $ABCD$ has side length $20$ and so $\lvert ABCD \rvert =20\times20=400$.

            To determine $\rvert \triangle EAB\lvert$, we will apply Heron's formula.

            The semi-perimeter of $\triangle EAB$ is $s=\dfrac{a+b+c}2=\dfrac{18+18+20}2=28$.

            $$
            \begin{align*} \lvert\triangle EAB\rvert&=\sqrt{s\left(s-a\right)\left(s-b\right)\left(s-c\right)}\\ &=\sqrt{28\left(28-18\right)\left(28-18\right)\left(28-20\right)}\\ &=\sqrt{28\left(10\right)\left(10\right)\left(8\right)}\\ &=\sqrt{22~400} \end{align*}
            $$

            Thus the surface area of $ABCDE$ is

            $$
            \begin{align*} \text{Surface Area }&=\lvert ABCD \rvert + 4\lvert \triangle EAB \rvert\\ &=400 + 4\sqrt{22~400}\\ &\approx998.7 \end{align*}
            $$

            **Approach 2: Pythagorean Theorem**

            We will denote the area of a figure using vertical bars. For example, $\lvert \triangle BCE \rvert$ is the area of $\triangle BCE$.

            $ABCD$ is a square so it has equal side lengths. Since $EA=EB=EC=ED$, then the $4$ triangular faces of pyramid $ABCDE$ are congruent and so all have equal area.

            ![Recall pyramid ABCDE has square base ABCD of side length 20. Vertex E lies on the line perpendicular to the base that passes through F, the centre of the base ABCD. It is given that EA = EB = EC = ED = 18.](../../../assets/cemc/measurement-geometry-and-trigonometry/c25b3274-Q4.svg)

            The surface area of pyramid $ABCDE$ is equal to the sum of the base area and the areas of the $4$ triangular faces.

            $$
            \begin{align*} \text{Surface Area }&=\lvert ABCD \rvert + \lvert \triangle EAB \rvert + \lvert \triangle EBC \rvert + \lvert \triangle ECD \rvert + \lvert \triangle EDA \rvert \\ &= \lvert ABCD \rvert + 4\lvert \triangle EAB \rvert \end{align*}
            $$

            Square $ABCD$ has side length $20$ and so $\lvert ABCD \rvert =20\times20=400$.

            To determine $\rvert \triangle EAB\lvert$, we construct altitude $EJ$ as shown.

            ![Triangle EBA is split into right triangles EBJ and EAJ where EB = EA = 18 and BJ = JA = 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/0f394a3a-Q4S1.svg)

            $\triangle EAB$ is isosceles and so $EJ$ bisects $AB$ with $AJ=JB=10$.

            $\triangle EAJ$ is a right-angled triangle, so we can apply the Pythagorean Theorem to solve for $EJ$, $EJ\gt0$.

            $\begin{aligned} EA^2&=AJ^2+EJ^2\\ 18^2&=10^2+EJ^2\\ EJ^2&=324-100\\ EJ&=\sqrt{224} \end{aligned}$

            The area of $\triangle EAB$ is $\dfrac12\left(AB\right)\left(EJ\right)=\dfrac12\left(20\right)\left(\sqrt{224}\right)=10\sqrt{224}$.

            Thus, the surface area of $ABCDE$ is

            $\begin{aligned} \text{Surface Area }&=\lvert ABCD \rvert + 4\lvert \triangle EAB \rvert\\ &=400 + 4\left(10\sqrt{224}\right)\\ &=400+40\sqrt{224}\\ &\approx998.7 \end{aligned}$

        b.  As in part a) Approach 2, $J$ is positioned such that $EJ$ is an altitude of $\triangle EAB$ and $EJ=\sqrt{224}$. Since $EF$ is perpendicular to the base of the pyramid, then $EF$ is perpendicular to $FJ$, as shown. Further, $F$ is the centre of the base $ABCD$ and $J$ is the midpoint of $AB$, so $FJ$ is parallel to $CB$.

            ![In the same pyramid, right triangle EFJ is constructed.](../../../assets/cemc/measurement-geometry-and-trigonometry/0cc72435-Q4-2.svg)

            $\begin{aligned} FJ&=\dfrac12\times CB\\ &=\dfrac12\times20\\ &=10 \end{aligned}$

            By the Pythagorean Theorem, we can solve for $EF$, $EF\gt0$.

            $\begin{aligned} EJ^2&=EF^2+FJ^2\\ \left(\sqrt{224}\right)^2&=EF^2+10^2\\ EF^2&=224-100\\ EF&=\sqrt{124}\\ &\approx11.1 \end{aligned}$

            Therefore, the height $EF$ of the pyramid $ABCDE$ is approximately $11.1$.

    5.  <!-- -->

        a.  A Model A cylinder has radius $r=10$ cm and height $h=16$ cm and thus has volume $V=\pi r^2 h=\pi\left(10\right)^2\left(16\right)=1600\pi$ cm<sup>3</sup>.

        b.  A Model B cylinder has radius $r=8$ cm and thus has volume $V=\pi\left(8\right)^2\left(h\right)=64\pi h$ cm<sup>3</sup>. Since the volume of a Model B cylinder is equal to the volume of a Model A cylinder, then

            $$
            \begin{align*} 64\pi h&=1600\pi\\h&=\dfrac{1600\pi}{64\pi}\\&=25\end{align*}
            $$

            The height of a Model B cylinder is $25$ cm.

        c.  Consider the top-down view of the open Box A shown. We label the rectangle as $PQRS$.

            ![The six circles are arranged 3 by 2 in the rectangle PQRS. Squares touching the circles are drawn and the centres of the six circles are denoted.](../../../assets/cemc/measurement-geometry-and-trigonometry/fc661807-Q5S.svg)

            Since each circle has radius $10$ cm, then each circle has diameter $20$ cm, and so can be enclosed in a square with side length $20$ cm whose sides are parallel to the sides of rectangle $PQRS$.

            Each circle touches each of the four sides of its enclosing square.

            Because each of the circles touches one or two sides of rectangle $PQRS$ and each of the circles touches two or three of the other circles, then these six squares will fit together without overlapping to completely cover rectangle $PQRS$.

            Therefore, $PQ=SR=3\times 20=60$ cm and $PS=QR=2\times20=40$ cm since $PQRS$ is three squares wide and two squares tall.

            Finally, since the height of each Model A cylinder is $16$ cm, then the height of the box is $16$ cm, and so the volume of Box A is $60\times40\times16=38~400$ cm<sup>3</sup>.

        d.  The volume of Box B is equal to the volume of Box A.

            Intuitively, this makes some sense since the volume of a Model B cylinder is equal to the volume of a Model A cylinder and each box is tightly packed with six cylinders.

            We may follow the approach used in part c) to demonstrate that the volume of Box B is also $38~400$ cm<sup>3</sup>.

            Recall from part b) that a Model B cylinder has a radius of $8$ cm and a height of $25$ cm.

            Therefore, the volume of Box B is $48\times32\times25=38~400$ cm<sup>3</sup>, which is equal to the volume of Box A.

            <!-- -->

            -   The length of Box B is six times the radius of a Model B cylinder, or $6\times8=48$ cm.
            -   The width of Box B is four times the radius of a Model B cylinder, or $4\times8=32$ cm.
            -   The height of Box B equals the height of a Model B cylinder, or $25$ cm.

    6.  <!-- -->

        a.  The new soap bar has the same outer dimensions as the original soap bar so each of the hollow cylinders has a radius of $r=\dfrac12$ cm and a length of $9$ cm. Since there are $3$ cylinders, the volume of soap saved would be

            $3\times\pi r^2 l=3\pi\left(\dfrac12\right)^2\left(9\right)=\dfrac{27\pi}4$ cm<sup>3</sup>

        b.  We know the volume of soap in the new soap bar is the same as the volume of soap in the original soap bar and the length and the width are kept the same. We can think of the volume of the cylinders in part a) as being reshaped into a rectangular prism soap layer to add to the top of the original soap bar with length $9$ cm, width $6$ cm, and height $x$ cm.

            ![The new rectangular prism on top of the old rectangular prism is highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/3d20d09c-Q6S-1.svg)

            Substituting the volume from part a), we can solve for $x$.

            $$
            \begin{align*} V&=lwh\\ \dfrac{27\pi}4&=9\left(6\right)\left(x\right)\\ \dfrac{27\pi}4&=54x\\ x&=\dfrac{27\pi}{4\left(54\right)}\\ &=\dfrac\pi 8 \end{align*}
            $$

            Therefore, the height of the new soap bar is $3+x=3+\dfrac\pi 8$ cm.

        c.  We know the volume of soap in the new soap bar is the same as the volume of soap in the original soap bar and the width and the height are kept the same. We can think of the volume of the cylinders in part a) as being reshaped into a rectangular prism soap layer to add to the end of the original soap bar with a length of $y$ cm.

            ![The new rectangular prism to the left of the old rectangular prism is highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/e78a15ee-Q6S-2.svg)

            The volume of this layer would be the area of the side view of the soap bar times the length $y$. The side view is a rectangle with $3$ circles removed, so its area is

            $$
            \begin{align*} A_{\text{Side View}}&=A_{\text{Rectangle}}-3A_{\text{Circle}}\\ &=6\left(3\right)-3\left(\pi\left(\dfrac12\right)^2\right)\\ &=18-\dfrac{3\pi}4 \end{align*}
            $$

            Now, we can use the volume to solve for $y$.

            $$
            \begin{align*} V&=y\left(A_{\text{Side View}}\right)\\ \dfrac{27\pi}4&=y\left(18-\dfrac{3\pi}4\right)\\ y&=\dfrac{27\pi}4\div\left(18-\dfrac{3\pi}4\right)\\ &=1.355\ldots \end{align*}
            $$

            Therefore, the length of the new soap bar is approximately $9+y\approx9+1.4=10.4$ cm.

    7.  <!-- -->

        a.  The point $A$ lies on the sphere, vertically above the centre of the sphere, $O$.

            Similarly, point $B$ lies on the sphere, vertically below the centre of the sphere.

            The top and bottom faces of the cylinder touch the sphere at points $A$ and $B$ respectively, as shown.

            ![Recall a sphere is perfectly surrounded by a cylinder of radius r and height h.](../../../assets/cemc/measurement-geometry-and-trigonometry/0242424b-Q7aS.svg)

            The segment $AB$ passes through the centre of the sphere.

            Since $OA$ is a radius of the sphere, it has length $r$.

            Similarly, $OB$ has length $r$.

            Thus, the length of segment $AB$ is $2r$.

            However, segment $AB$ also represents the perpendicular distance between the top and bottom faces of the cylinder and thus has length equal to the height of the cylinder, $h$.

            Therefore, the equation relating the height of the cylinder to the radius of the sphere is $h = 2r$.

        b.  The volume of the sphere is given by the formula $V_{\text{Sphere}}=\dfrac43\pi r^3$.

            Since the volume of the sphere is $288\pi$, then we can solve for $r^3$.

            $$
            \begin{align*} \dfrac43\pi r^3&=288\pi\\ 4\pi r^3&=864\pi\\ r^3&=\dfrac{864\pi}{4\pi}\\ &=216 \end{align*}
            $$

            The volume of the cylinder is given by the formula $V_{\text{Cylinder}}=\pi r^2h$.

            From part a), $h = 2r$.

            Thus, the volume of the cylinder is

            $$
            \begin{align*} V_{\text{Cylinder}}&=\pi r^2h\\ &=\pi r^2\left(2r\right)\\ &=2\pi r^3\\ &=2\pi\left(216\right)\\ &=432\pi \end{align*}
            $$

        c.  The shape of the space that Darla is able to travel within is determined by the set of points that are exactly $1$ km from the nearest point on the cube.

            The surface of the cube is comprised of three types of points.

            These are

            To determine the volume of space that Darla is able to occupy, we will consider each of these three types of surface points as separate cases.

            **Case 1: Points on a face of the cube**

            The question we must answer is, “What set of points is exactly $1$ km away from the nearest point that is on a face of the cube?”

            Consider that if Darla begins from any point on a face of the cube, the maximum distance that she can travel is $1$ km.

            To travel $1$ km away from that point, but not be nearer to any other point on the cube, Darla must travel in a direction perpendicular to the face of the cube.

            If Darla travels $1$ km in a direction perpendicular to the face of a cube, beginning from each of the points on a face of the cube, then the shape of this space that she can occupy is another cube of side length $1$ km.

            This new cube extends directly outward from the original cube.

            Since this can be repeated from each of the $6$ faces of the original cube, then in this case Darla can occupy a volume of space equal to $6 \times 1 \times 1 \times 1 = 6$ km<sup>3</sup>, as shown.

            ![From a central cube, six cubes are drawn from each side of the central cube.](../../../assets/cemc/measurement-geometry-and-trigonometry/1c3985e9-Q7S-Cases-1.svg)

            **Case 2: Points on an edge of the cube**

            The question we must answer is, “What set of points is exactly $1$ km away from the nearest point that is on an edge of the cube?”

            Consider point $A$, the midpoint of the edge on which it lies.

            Let points $B$ and $C$ be the midpoints of their respective edges also, as shown.

            ![From the central cube, one cube is drawn on top of the central cube, and one cube is drawn to the right of the central cube. Point A lies on the middle of the intersection of the three cubes. Point B is directly above point A on the edge of the upper cube and point C is directly right of point A on the edge of the right cube. An arc is drawn between points B and C.](../../../assets/cemc/measurement-geometry-and-trigonometry/7cd84a1b-Q7S-2.svg)

            Darla can travel to both points $B$ and $C$ since point $A$ is on the original cube, $1$ km away from each of these points.

            However, Darla can also travel from $A$ to any point on the arc $BC$.

            This arc is one-quarter of the circumference of the circle with centre $A$, radius $1$ km, and passing through points $B$ and $C$, since $\angle BAC = 90^\circ$.

            Darla can repeat this movement, beginning from any point on this edge. Thus, this shape of space that can be occupied is one-quarter of a cylinder of radius $1$ km and height $1$ km, and has a volume of $\dfrac14\pi\left(1\right)^2\left(1\right) = \dfrac14\pi$ km<sup>3</sup>.

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/ec452b3f-Q7S-3.svg)

            Since this can be repeated from any point on each of the $12$ edges of the original cube, then in this case Darla can occupy a volume of space equal to $12 \times \dfrac14 \pi= 3\pi$ km<sup>3</sup>, as shown.

            ![The solid contains the cubes from case 1 and the new one-quarter cylindrical volumes added.](../../../assets/cemc/measurement-geometry-and-trigonometry/11ecfa8e-Q7S-Cases-2.svg)

            **Case 3: Points at a vertex of the cube**

            The question we must answer is, “What set of points is exactly $1$ km away from the nearest point that is at a vertex of the cube?” Consider point $P$, a vertex of the original cube.

            Let points $Q$, $R$, and $S$ be vertices of external cubes, as shown. Darla can travel to points $Q$, $R$, and $S$ since point $P$ is on the original cube, $1$ km away from each of these points.

            ![From the central cube, a cube is drawn above, in front of, and to the right of the central cube. Point P is at the intersection of all the cubes, point S is directly above S on the edge of the upper cube, point R is directly right of P on the edge of the right cube, and Q is directly in front of point P on the edge of the front cube. Arcs are drawn between S and Q, Q and R, and R and S.](../../../assets/cemc/measurement-geometry-and-trigonometry/1f048399-Q7S-5.svg)

            From Case 2, we also know that Darla can travel anywhere along the arcs $QR$, $RS$, and $SQ$.

            However, Darla can also travel up to $1$ km outward from $P$ to any point on the $3$-dimensional surface contained within these $3$ arcs.

            Since $\angle SPQ = \angle SPR = \angle QPR = 90^\circ$, this surface is one-eighth of the surface of the sphere with centre $P$ and radius $1$ km.

            Thus, the volume of the space that can be occupied is $\dfrac18 \times \dfrac43 \pi\left(1\right)^3 = \dfrac16 \pi$ km<sup>3</sup>.

            Since this can be repeated from each of the $8$ vertices of the original cube, then in this case Darla can occupy a volume of space equal to $8 \times \dfrac16\pi = \dfrac43\pi$ km<sup>3</sup> as shown.

            ![The completed solid showing the addition of the volumes from cases 1 and 2 with the new quarter spherical volumes added.](../../../assets/cemc/measurement-geometry-and-trigonometry/9d79dac6-Q7S-9.svg)

            **Summary**

            The total volume of space that Darla can occupy is the sum of the volume of space given by the three cases.

            <!-- -->

            -   Case 1: Points on a face of the cube,
            -   Case 2: Points on an edge of the cube, and
            -   Case 3: Points at a vertex of the cube.

            **Case 1**

            ![On the completed solid, the added cubes from case 1 are highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/cb251d19-Q7S-7.svg)

            **Case 2**

            ![On the completed solid, the quarter cylinder volumes from case 2 are highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/d315e73d-Q7S-8.svg)

            **Case 3**

            ![On the completed solid, the one-eighth spherical volumes from case 3 are highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/9d79dac6-Q7S-9.svg)

            That is, Darla can occupy a volume of space equal to $6 + 3\pi + \dfrac43\pi= 6 + \dfrac{13\pi}3$ km<sup>3</sup>.

    8.  <!-- -->

        a.  In the question, we were given the diagram.

            ![Triangle ABC with altitude BD drawn. Side lengths are a, c, and CD = k, DA = b minus k.](../../../assets/cemc/measurement-geometry-and-trigonometry/21d7c643-proof-herons-formula-2.svg)

            Applying the Pythagorean Theorem to $\triangle BCD$, we can solve for $h^2$.

            $$
            \begin{align*} BD^2+CD^2&=BC^2\\ h^2+k^2&=a^2\\ h^2&=a^2-k^2 \end{align*}
            $$

            Apply the Pythagorean Theorem to $\triangle BAD$ to find a second expression for $h^2$.

            $$
            \begin{align*} BD^2+AD^2&=BA^2\\ h^2+\left(b-k\right)^2&=c^2\\ h^2+b^2-2bk+k^2&=c^2\\ h^2&=c^2-b^2+2bk-k^2 \end{align*}
            $$

            Equating the two expressions for $h^2$, we can solve to find an expression for $k$.

            $$
            \begin{align*} c^2-b^2+2bk-k^2&=a^2-k^2\\2bk&=a^2-k^2-c^2+b^2+k^2\\2bk&=a^2+b^2-c^2\\k&=\dfrac{a^2+b^2-c^2}{2b}\end{align*}
            $$

            Therefore, $k=\dfrac{a^2+b^2-c^2}{2b}$ as required.

        b.  We can substitute $k=\dfrac{a^2+b^2-c^2}{2b}$ obtained in part a) into the expression $h^2=a^2-k^2$.

            $h^2$

            $=a^2-k^2$

            Substitute

            $=a^2-\left(\dfrac{a^2+b^2-c^2}{2b}\right)^2$

            Multiply by $1$ and exponent rule

            $=a^2\times\dfrac{4b^2}{4b^2}-\dfrac{\left(a^2+b^2-c^2\right)^2}{4b^2}$

            Exponent rule and common denominator

            $=\dfrac{\left(2ab\right)^2-\left(a^2+b^2-c^2\right)^2}{4b^2}$

            Difference of squares

            $=\dfrac{\Big(2ab+\left(a^2+b^2-c^2\right)\Big)\Big(2ab-\left(a^2+b^2-c^2\right)\Big)}{4b^2}$

            Regroup terms

            $=\dfrac{\Big(\left(a^2+2ab+b^2\right)-c^2\Big)\Big(c^2-\left(a^2-2ab+b^2\right)\Big)}{4b^2}$

            Perfect square trinomials

            $=\dfrac{\left(\left(a+b\right)^2-c^2\right)\left(c^2-\left(a-b\right)^2\right)}{4b^2}$

            Difference of squares

            $=\dfrac{\left(\left(a+b\right)+c\right)\left(\left(a+b\right)-c\right)\left(c+\left(a-b\right)\right)\left(c-\left(a-b\right)\right)}{4b^2}$

            Simplify

            $=\dfrac{\left(a+b+c\right)\left(a+b-c\right)\left(a+c-b\right)\left(b+c-a\right)}{4b^2}$

            $s=\dfrac{a+b+c}2$ so $2s=a+b+c$

            $=\dfrac{\left(2s\right)\left(2s-2c\right)\left(2s-2b\right)\left(2s-2a\right)}{4b^2}$

            Common factors of $2$

            $=\dfrac{16\left(s\right)\left(s-c\right)\left(s-b\right)\left(s-a\right)}{4b^2}$

            Simplify

            $=\dfrac{4\left(s\right)\left(s-c\right)\left(s-b\right)\left(s-a\right)}{b^2}$

            Therefore, $h^2=\dfrac{4s\left(s-a\right)\left(s-b\right)\left(s-c\right)}{b^2}$.

        c.  Let's return to the area of the triangle formula.

            $\text{Area}$

            $=\dfrac12bh$

            Express as a square root

            $=\sqrt{\dfrac14b^2h^2}$

            Substitute $h^2=\dfrac{4s\left(s-a\right)\left(s-b\right)\left(s-c\right)}{b^2}$

            $=\sqrt{\dfrac14b^2\left(\dfrac{4s\left(s-a\right)\left(s-b\right)\left(s-c\right)}{b^2}\right)}$

            Simplify

            $=\sqrt{s\left(s-a\right)\left(s-b\right)\left(s-c\right)}$

            Therefore, for a triangle with side lengths $a$, $b$, and $c$, and semiperimeter $s=\dfrac{a+b+c}2$, the area of the triangle can be calculated using the formula

            $$
            \text{Area}=\sqrt{s\left(s-a\right)\left(s-b\right)\left(s-c\right)}
            $$

    9.  <!-- -->

        a.  A cylinder having radius $r$ and height $h$ has volume $V=\pi r^2h$.

            Cylinder A has radius $12$ and height $25$, and so its volume is $V_{\text{Cylinder A}}=\pi\left(12\right)^2 \left(25\right) = 3600\pi$.

            Before Cylinder B is lowered into Cylinder A, the height of water in Cylinder A is $19$, and so initially the volume of water in Cylinder A is $\pi\left(12\right)^2 \left(19\right) = 2736\pi$.

            The height of Cylinder B, $30$, is greater than the height of Cylinder A, and so it is not possible for water to pour out of Cylinder A and into Cylinder B.

            When Cylinder B is lowered to the bottom of Cylinder A, the portion of Cylinder B lying inside Cylinder A has radius $9$ and height $25$ (the height of Cylinder A).

            Thus, the volume that Cylinder B occupies within Cylinder A is $\pi\left(9\right)^2 \left(25\right) = 2025\pi$.

            Since water cannot pour into Cylinder B, the space available for water within Cylinder A (and outside Cylinder B) is the difference between the volume of Cylinder A and the volume of Cylinder B lying inside Cylinder A, or $3600\pi-2025\pi=1575\pi$.

            The volume of water in Cylinder A was initially $2736\pi$ and once Cylinder B is lowered to the bottom of Cylinder A, the space available for water in Cylinder A becomes $1575\pi$.

            Therefore, the volume of water that spills out of Cylinder A and onto the ground is $2736\pi-1575\pi = 1161\pi$.

        b.  There are a few situations to consider:

            As Cylinder B is lowered into Cylinder A, water spills out of Cylinder A and onto the ground when:

            <!-- -->

            i.  the volume of water in Cylinder A exceeds the volume inside Cylinder A and outside Cylinder B, and
            ii. the top of Cylinder B lies above the top of Cylinder A, as shown.

            ![The smaller cylinder, when pushed down into the larger cylinder, causes water to overflow out of the larger cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/62bdf118-Q8E-1.svg)

            As Cylinder B is lowered into Cylinder A, water spills out of Cylinder A and into Cylinder B when:

            <!-- -->

            i.  the top of Cylinder B lies below the top of Cylinder A, and
            ii. the volume of water in Cylinder A (and outside Cylinder B) exceeds the volume inside Cylinder A that lies below the top of Cylinder B and outside Cylinder B, and
            iii. Cylinder B is not full of water, as shown.

            ![Once the smaller cylinder has been pushed down sufficiently far, water from the larger cylinder begins to pour into the smaller cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/4e35f09b-Q8E-2.svg)

            Suppose the top of Cylinder B has been lowered to the same level as the top of Cylinder A.

            At this point, the volume of space inside Cylinder A and outside Cylinder B is

            $\begin{aligned} V_\text{Cylinder A}-V_\text{Cylinder B}&=\pi \left(12\right)^2\left(25\right) - \pi\left(9\right)^2\left(20\right)\\ &= 3600\pi - 1620\pi \\ &= 1980\pi \end{aligned}$

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/3430d6ac-Q8E-3.svg)

            Since the top of Cylinder B is not below the top of Cylinder A, no water has spilled out of Cylinder A and into Cylinder B at this point.

            The initial volume of water in Cylinder A was $2736\pi$, and so at this point the volume of water that has spilled out of Cylinder A and onto the ground is $2736\pi- 1980\pi = 756\pi$.

            As Cylinder B is lowered below this level, water will spill out of Cylinder A and into Cylinder B. How much water will spill into Cylinder B?

            Notice the volume of water labelled $U$, lying directly underneath Cylinder B, will be displaced by Cylinder B when it is lowered to the bottom of Cylinder A.

            ![The larger cylinder has a height of 25 the smaller cylinder is inserted so that it aligns with the top of the larger cylinder and has a height of 20. The area U under the smaller cylinder has height 5.](../../../assets/cemc/measurement-geometry-and-trigonometry/f562f8d8-Q8S-1.svg)

            This volume of water will spill into Cylinder B since the top of Cylinder B will be below the top of Cylinder A.

            The shape of the water labelled $U$ is cylindrical, has radius equal to that of Cylinder B, $9$, and has height $25 -20 = 5$. So the volume of the water labelled $U$ is

            $$
            \begin{align*} V_U&=\pi\left(9\right)^2\left(5\right) \\ &= 405\pi \end{align*}
            $$

            In addition, the water labelled $S$ shown will also spill into Cylinder B when it is lowered to the bottom of Cylinder A.

            ![When the smaller cylinder is along the bottom of the larger cylinder, two areas labelled S with height 5 are created in the area outside and above the smaller cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/af5c751d-Q8S-2.svg)

            The shape of the water labelled $S$ is a cylindrical ring, inside Cylinder A and outside Cylinder B, having height $25 - 20 = 5$, and so has volume

            $$
            \begin{align*} V_{S}&=\pi\left(12\right)^2\left(5\right) - \pi\left(9\right)^2\left(5\right) \\ &=720\pi-405\pi\\ &=315\pi \end{align*}
            $$

            The volume of water that spills from Cylinder A into Cylinder B is $405\pi + 315\pi = 720\pi$.

            The depth, $d$, of water in Cylinder B when it is on the bottom of Cylinder A can be found by solving the equation.

            $$
            \begin{align*} \pi\left(9\right)^2\left(d\right) &= 720\pi\\ 81\pi d &=720\pi\\ d&=\dfrac{720\pi}{81\pi}\\ &=\dfrac{80}{9} \end{align*}
            $$

        c.  Let the volume of Cylinder A be $V_A$, the volume of Cylinder B be $V_B$, and the initial volume of water be $V_W$.

            As we determined in part a), $V_A = 3600\pi$, $V_B = 81\pi h$, and $V_W = 2736\pi$.

            If $V_W + V_B \gt V_A$, then water spills out of the large cylinder onto the ground.

            $$
            \begin{align*} V_W + V_B &\gt V_A\\ 2736\pi+81\pi h &\gt 3600\pi\\ 81\pi h &\gt 3600\pi-2736\pi\\ 81\pi h&\gt 864\pi\\ h&\gt \dfrac{864\pi}{81\pi}\\ h &\gt \dfrac{32}{3} \end{align*}
            $$

            If $\dfrac{32}{3} \lt h\lt25$, water will spill onto the ground and then into Cylinder B. If $h \leq \dfrac{32}{3}$, Cylinder B will actually be full of water when lowered into Cylinder A, since no water spills out of Cylinder A and the height of Cylinder B is less than the initial height of water.

            Assume that $\dfrac{32}{3} \lt h\lt25$. Then the volume of water that spills out of Cylinder A onto the ground is

            $$
            \begin{align*} V_{\text{water on ground}}&=V_W + V_B - V_A \\&= 81\pi h - 864 \pi.\end{align*}
            $$

            When the tops of the two cylinders are at the same level as shown, no water has spilled into Cylinder B, and so the volume of water in Cylinder A is the initial volume of water less the volume of water that has spilled out onto the ground.;

            ![The height of the smaller cylinder is h. The volume of water in A is 3600 times pi minus 81 times pi times h.](../../../assets/cemc/measurement-geometry-and-trigonometry/4f454089-Q8Sc-1.svg)

            $$
            \begin{align*} V_{\text{water in A}} &= 2736\pi - V_{\text{water on ground}} \\ &= 2736\pi-\left(81\pi h - 864 \pi\right)\\ &= 2736\pi-81\pi h + 864 \pi\\ &=3600\pi - 81\pi h \end{align*}
            $$

            From this point on, all water stays in Cylinder B or in Cylinder A.

            When Cylinder B is on the bottom of Cylinder A as shown, the volume of water outside of Cylinder B but inside Cylinder A is the volume of Cylinder A that lies below the top of Cylinder B less the volume of CylinderB.

            ![The height of the smaller cylinder is h and now has some water in in. The volume of water outside of B is 63 times pi times h and the volume of water inside B is 3600 times pi minus 144 times pi times h.](../../../assets/cemc/measurement-geometry-and-trigonometry/331234a2-Q8Sc-2.svg)

            $$
            \begin{align*} V_{\text{water outside of B}} &= \pi\left(12^2\right)h - \pi\left(9^2\right)h\\ &= 144\pi h - 81\pi h\\ &= 63\pi h \end{align*}
            $$

            Further, the volume of water in Cylinder A, $3600\pi-81\pi h$, must be equal to the volume of water outside of Cylinder B plus the volume of water inside of Cylinder B.

            That is,

            $$
            \begin{align*} V_{\text{water in A}}&=V_{\text{water outside of B}}+V_{\text{water in B}}\\ V_{\text{water in B}}&=V_{\text{water in A}}-V_{\text{water outside of B}}\\ &=3600\pi -81\pi h-63\pi h\\ &= 3600\pi - 144\pi h \end{align*}
            $$

            The volume of water in Cylinder B must be less than the volume of Cylinder B, and so

            $$
            \begin{align*} V_{\text{water in B}} &\lt V_B\\ 3600\pi - 144\pi h &\lt 81 \pi h\\ 3600\pi &\lt 81 \pi h + 144\pi h\\ 3600\pi&\lt225\pi h\\ \dfrac{3600\pi}{225\pi}&\lt h\\ 16&\lt h \end{align*}
            $$

            When Cylinder B is on the bottom of Cylinder A, there is some water in Cylinder B but it is not full when $16\lt h\lt 25$.

    10. <!-- -->

        a.  The shape formed by the water is a rectangular prism.

            The area of the base of this rectangular prism is the same as the area of the base of the cube, which is $9\times9=81$ cm<sup>2</sup>.

            Since the height of the water is $1$ cm, then the volume of water in the cube is $81\times1=81$ cm<sup>3</sup>.

        b.  When the cube is rotated $45^\circ$ about edge $PQ$ edge $MN$ will lie directly above $PQ$.

            In this position, the water now has the shape of a triangular prism, as shown.

            ![Now PQ lies along the edge of the ground and MN is opposite that side. Points A and C are added so that PAC is the triangular face of the triangular prism. Recall PQ = 9 cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/6287c977-Q9Sb.svg)

            Moreover, the triangular face is a right-angled isosceles triangle.

            It is right-angled since the adjacent faces of the cube are perpendicular to one another, and it is isosceles as a result of the symmetry created by rotating the cube such that $MN$ lies directly above $PQ$. (Put another way, by symmetry, the water level is such that $AP=CP$.)

            As shown below, the depth of the water, $h$, is equal to the length of altitude $PD$ in triangle $APC$.

            In $\triangle APD$, $\angle DAP=45^\circ$ (since $\triangle APC$ is a right-angled isosceles triangle) and so $\angle APD=180^\circ-90^\circ-45^\circ=45^\circ$.

            That is, $\triangle APD$ is also a right-angled isosceles triangle with $AD=DP=h$.

            ![Note APC = 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/5413b7fb-Q9Sc3-1.svg)

            The volume of the water is given by the area of this right-angled isosceles triangle $APC$ multiplied by the length of the prism, $PQ$, which is $9$ cm.

            Since $AD=DP=h$ and $\triangle ADP$ is congruent to $\triangle CDP$, then $AC=2AD=2h$.

            Thus, the area of $\triangle APC$ is $\dfrac12\left(AC\right)\left(DP\right)=\dfrac12\left(2h\right)\left(h\right)=h^2$.

            Therefore, the volume of water is equal to $(h^2\times9)$ cm<sup>3</sup>.

            In part a), we found the volume of water to be equal to $81$ cm<sup>3</sup>.

            Since no water has been lost, the volume is the same in this new orientation of the cube.

            $$
            \begin{align*} h^2\times9&=81\\ h^2&=9\\ h&=3&\text{since }h\gt0 \end{align*}
            $$

            Therefore, the depth of water in the cube is $3$ cm.

        c.  In this new position, the water now has the shape of a tetrahedron. By symmetry the water is the same distance “up" the edges and so $PR=PS=PT$.

            Three of the faces of this tetrahedron, $\triangle PRS$, $\triangle PST$, and $\triangle PTR$, are right triangles since adjacent edges of a cube are perpendicular, $\angle RPS=\angle SPT=\angle TPR=90^\circ$.

            That is, the tetrahedron has three congruent, right isosceles triangular faces, $\triangle PRS$, $\triangle PST$, and $\triangle PTR$.

            ![Point P is on the ground. Points R, T, and S form the base of the triangular prism PRST that is created by the water.](../../../assets/cemc/measurement-geometry-and-trigonometry/932a7b44-Q9Sc.svg)

            Since these three triangles are congruent, then the sides $RS$, $ST$, and $TR$ are all equal in length and thus the fourth face, $\triangle RST$, is equilateral.

            Suppose the tetrahedron has been repositioned to sit on $\triangle PRT$. In this position, we call the base of the tetrahedron $\triangle PRT$ and thus the height of the tetrahedron is $PS$ since $PS$ is perpendicular to $\triangle PRT$; $PS$ is perpendicular to both $PR$ and $PT$.

            ![RP = PT = SP = y.](../../../assets/cemc/measurement-geometry-and-trigonometry/5c2800ec-Q9Sc2-1.svg)

            Since the tetrahedron is a triangular-based pyramid, its volume is $\dfrac13\lvert\triangle PRT\rvert\times PS$, where $\lvert\triangle PRT\rvert$ denotes the area of $\triangle PRT$.

            Suppose that $PR=PS=PT=y$, as shown. Recall that these are all equal in length by symmetry.

            In $\triangle PRT$, $PR$ and $PT$ are perpendicular and so $\lvert\triangle PRT\rvert=\dfrac12\left(PR\right)\left(PT\right)=\dfrac12y^2$.

            Therefore, the volume of the tetrahedron is

            $\begin{aligned} V&=\dfrac13\lvert\triangle PRT\rvert\times PS\\ &=\dfrac13\left(\dfrac12y^2\right)\left( y\right)\\ &=\dfrac16y^3 \end{aligned}$

            In part a), we found the volume of water to be equal to $81$ cm<sup>3</sup>, and since no water has been lost, the volume is the same in this new orientation of the cube.

            $\begin{aligned} V&=\dfrac16y^3\\ 81&=\dfrac16y^3\\ y^3&=486\\ y&=\sqrt[3]{486} \end{aligned}$

            Now, the tetrahedron has been repositioned again so that it is easier to visualize its vertical height, $PF=h$, the length that we are asked to find.

            ![Now the base RTS lies on the ground, with point F dropped vertically downwards to the base from point P.](../../../assets/cemc/measurement-geometry-and-trigonometry/37f087cf-Q9Sc2-2.svg)

            Since opposite corner $N$ is directly above corner $P$, the line segment $PN$ is perpendicular to the ground.

            We call the point of intersection of $PN$ and the top surface of the water, point $F$.

            Applying the Pythagorean Theorem to $\triangle PRS$, we can solve for $RS$, $RS\gt0$.

            $$
            \begin{align*} RS^2&=PR^2+PS^2\\ RS^2&=y^2+y^2\\ RS^2&=2y^2\\ RS&=\sqrt{2y^2}\\ &=\sqrt2y \end{align*}
            $$

            So, $RS=ST=TR=\sqrt{2}y$.

            Again, since the tetrahedron is a triangular-based pyramid its volume is $\dfrac13\lvert\triangle RST\rvert\times h$.

            We will determine the area of $\triangle RST$ by constructing altitude $RM$, as shown.

            ![Point M bisects ST. RMS = 90 degrees and SM = the square root of 2 divided by 2 all multiplied by y.](../../../assets/cemc/measurement-geometry-and-trigonometry/e401e253-Q9Sc3-2.svg)

            Point $M$ is the midpoint of $TS$, so $MS=\dfrac{\sqrt{2}}{2}y$.

            By the Pythagorean Theorem, we can solve for $RM$, $RM\gt0$.

            $$
            \begin{align*} RS^2&=RM^2+MS^2\\ \left(\sqrt2y\right)^2&=RM^2+\left(\dfrac{\sqrt{2}}{2}y\right)^2\\ 2y^2&=RM^2+\dfrac12y^2\\ RM^2&=2y^2-\dfrac12y^2\\ RM^2&=\dfrac32y^2\\ RM&=\sqrt{\dfrac32y^2}\\ &=\sqrt{\dfrac32}y \end{align*}
            $$

            The area of $\triangle RST$ is

            $$
            \begin{align*} \lvert \triangle RST\rvert&=\dfrac12\left(TS\right)\left(RM\right)\\ &=\dfrac12\left(\sqrt{2}y\right)\left( \sqrt{\dfrac32}y\right)\\ &=\dfrac{\sqrt{3}}{2}y^2 \end{align*}
            $$

            So the volume of the tetrahedron (the volume of the water) is

            $$
            \begin{align*} V&=\dfrac13\lvert\triangle RST\rvert\times PF\\ &=\dfrac13\left(\dfrac{\sqrt{3} }{2}y^2\right)\left(h\right)\\ &=\dfrac{\sqrt{3}}{6}y^2h \end{align*}
            $$

            Again, in part a), we found the volume of water to be equal to $81$ cm<sup>3</sup>, and since no water has been lost, the volume is the same in this new orientation of the cube.

            Finally, we substitute $y=\sqrt[3]{486}$, we can solve for $h$.

            $$
            \begin{align*} V&= \dfrac{\sqrt{3}}{6}y^2h\\ 81&=\dfrac{\sqrt{3}}{6}(\sqrt[3]{486})^2h\\ h&=\dfrac{6\times 81}{\sqrt{3}(\sqrt[3]{486})^2}\\ &\approx4.539 \end{align*}
            $$

            To the nearest hundredth of a centimetre, the depth of water in the cube is $4.54$ cm.

    11. **Approach 1: Subtraction of Solids**

        Draw a line segment through $M$ in the plane of $\triangle PMN$ parallel to $P N$ and extend this line until it reaches the plane through $P$, $A$, and $D$ at $Q$ on one side and the plane through $N$, $B$, and $C$ at $R$ on the other side.

        Join $Q$ to $P$ and $A$. Join $R$ to $N$ and $B$.

        ![Recall ABCD and PNCD are squares and PNCD is perpendicular to ABCD. Point M is chosen on the same side of PNCD as AB so that triangle PMN is parallel to ABCD so tha tangle PMN = 90 degrees, and PM = MN.](../../../assets/cemc/measurement-geometry-and-trigonometry/6fbb4768-Q10-2.svg)

        The volume of solid $ABCDPMN$ equals the volume of solid $ABCDP QRN$ minus the volumes of solids $PMQA$ and $NMRB$.

        Solid $ABCDP QRN$ is a trapezoidal prism. This is because $NR$ and $BC$ are parallel, which makes $NRBC$ a trapezoid. Similarly, $P QAD$ is a trapezoid. Also, $P N$, $QR$, $DC$, and $AB$ are all perpendicular to the planes of these trapezoids and equal in length, since they equal the side lengths of the squares.

        Solids $PMQA$ and $NMRB$ are triangular-based pyramids. We can think of their bases as being $\triangle PMQ$ and $\triangle NMR$. Their heights are each equal to $2$, the height of the original solid.

        The volume of $ABCDPQRN$ equals the area of trapezoid $NRBC$ times the width of the prism, which is $2$. That is, this volume equals

        $$
        \dfrac12\left(NR + BC\right)\left(NC\right)\left(NP\right) = \dfrac12\left(NR + 2\right)\left(2\right)\left(2\right) = 2NR + 4
        $$

        So we need to find the length of $NR$.

        Consider quadrilateral $P NRQ$. This quadrilateral is a rectangle since $P N$ and $QR$ are perpendicular to the two side planes of the original solid. Thus, $NR$ equals the height of $\triangle PMN$.

        Join $M$ to the midpoint $T$ of $P N$. Since $\triangle PMN$ is isosceles, then $MT$ is perpendicular to $P N$.

        ![PT= TN.](../../../assets/cemc/measurement-geometry-and-trigonometry/cdb1645a-Q10S-1.svg)

        Since $NT =\dfrac12 P N = 1$ and $\angle PMN = 90^\circ$ and $\angle T NM = 45^\circ$, then $\triangle MT N$ is also right-angled and isosceles with $MT = T N = 1$.

        Therefore, $NR = MT = 1$ and so the volume of $ABCDP QRN$ is $2NR+4=2\left(1\right) + 4 = 6$.

        The volumes of solids $PMQA$ and $NMRB$ are equal. Each has height $2$ and their bases $\triangle PMQ$ and $\triangle NMR$ are congruent, because each is right-angled (at $Q$ and at $R$) with $P Q = NR = 1$ and $QM = MR = 1$.

        Thus, the volume of each pyramid is

        $$
        \dfrac13\left(\text{Area of Base}\right)\left(\text{Height}\right)=\dfrac13\left(\dfrac12\left(1\right)\left(1\right)\right)\left(2\right) = \dfrac13
        $$

        Finally, the volume of the original solid equals $6 - 2\left( \dfrac13 \right) =\dfrac{16}{3}$.

        **Approach 2: Addition of Solids**

        We determine the volume of $ABCDPMN$ by splitting it into two solids: $ABCDP N$ and $ABNPM$ by slicing along the plane of $ABNP$.

        Solid $ABCDP N$ is a triangular prism, since $\triangle BCN$ and $\triangle ADP$ are each right-angled, $BC = CN = AD = DP = 2$, and segments $P N$, $DC$, and $AB$ are perpendicular to each of the triangular faces and equal in length.

        The volume of $ABCDP N$ equals the area of $\triangle BCN$ times the length of $DC$, or

        $$
        \left(\dfrac12\left(BC\right)\left(CN\right)\right)\left(DC\right) = \dfrac12\left(2\right)\left(2\right)\left(2\right) = 4
        $$

        Solid $ABNPM$ is a pyramid with rectangular base $ABNP$. Note that $P N$ and $AB$ are perpendicular to the planes of both of the side triangular faces of the original solid, that $P N = AB = 2$ and $BN = AP = \sqrt{2^2 + 2^2} = \sqrt{8}$, by the Pythagorean Theorem.

        ![Point T on PN and point S on AB are connected to form triangle MTS.](../../../assets/cemc/measurement-geometry-and-trigonometry/e38c44d5-Q10-3.svg)

        Therefore, the volume of $ABNPM$ equals $\dfrac13\left(AB\right)\left(BN\right)h =\dfrac{2\sqrt{8}}3 h$, where $h$ is the height of the pyramid (that is, the distance that $M$ is above plane $ABNP$).

        So we need to calculate $h$.

        Join $M$ to the midpoint, $T$, of $P N$ and to the midpoint, $S$, of $AB$. Join $S$ and $T$. By symmetry, $M$ lies directly above $ST$.

        Since $\triangle PMN$ is right-angled and isosceles, then $MT$ is perpendicular to $P N$. Since $NT = \dfrac12P N = 1$ and $\angle T NM = 45^\circ$, then $\triangle MT N$ is also right-angled and isosceles with $MT = T N = 1$.

        We can now consider $\triangle SMT$. The height of this triangle is $h$, from $M$ to $X$ on $ST$.

        ![Point X is on ST and is formed by dropping down a line segment from M. This line has height h. Triangle MXT has angle X = 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/5fa53cd5-Q10S-2.svg)

        The plane of $ABCD$ is parallel to the plane of $PMN$, and since the angle between plane $ABCD$ and plane $P NBA$ is $45^\circ$, then the angle between plane $P NBA$ and plane $PMN$ is also $45^\circ$, and so $\angle MT S = 45^\circ$. Therefore, $\triangle MXT$ is right-angled and isosceles and $XT=h$.

        By the Pythagorean Theorem in $\triangle MXT$, since $h\gt0$, we have

        $$
        \begin{align*} MX^2+XT^2&=MT^2\\h^2+h^2&=1^2\\2h^2&=1\\h^2&=\dfrac12\\h&=\dfrac1{\sqrt2}\end{align*}
        $$

        This means that the volume of $ABNPM$ is $\dfrac{2\sqrt{8}}3 h=\dfrac{2\sqrt{8}}3 \left(\dfrac1{\sqrt2}\right)=\dfrac43$, and so the volume of solid $ABCDPMN$ is $4 + \dfrac43 =\dfrac{16}3$.
