---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/43/146/assignments/1156"
course: "Quadratic Relations"
---

# Enrichment

## Exercises

1.  *This is Problem B1 of the 2011 [Canadian Senior Mathematics Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    The parabola with equation $y = 25-x^2$ intersects the $x$-axis at points $A$ and $B$, as shown.

    ![The parabola opens down and has maximum at (0, 25). A rectangle is drawn from points A and B downwards creating rectangle ABCD.](../../../assets/cemc/quadratic-relations/4751382b-Q1.svg)

    <!-- -->

    a.  Determine the length of $AB$.
    b.  Rectangle $ABCD$ is formed as shown with $C$ and $D$ below the $x$-axis and $BD=26$. Determine the length of $BC$.
    c.  If $CD$ is extended in both directions, it meets the parabola at points $E$ and $F$. Determine the length of $EF$.

2.  *This is Question 4a from the 2012 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The horizontal line $y=k$ intersects the parabola with equation $y=2(x-3)(x-5)$ at points $A$ and $B$. If the length of line segment $AB$ is $6$, what is the value of $k$?

3.  *This is Question 4b from the 2007 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the diagram, the parabola intersects the $x$-axis at $A(-3,0)$ and $B(3, 0)$ and has its vertex at $C$ below the $x$-axis. The area of $\triangle ABC$ is $54$. Determine the equation of the parabola. Explain how you got your answer.

    ![The minimum C lies on the y-axis.](../../../assets/cemc/quadratic-relations/fd559353-Q3.svg)

4.  *This is Question 7b from the 2005 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the diagram, the parabola $y=-\dfrac14(x-r)(x-s)$ intersects the axes at three points. The vertex of the parabola is the point $V$. Determine the value of $k$ and the coordinates of $V$.

    ![The parabola opens down and has one x-intercept on each side of the y-axis. The x-intercepts are (negative k, 0) and (3k, 0). The y-intercept is (0, 3k).](../../../assets/cemc/quadratic-relations/6469f44f-Q4.svg)

5.  *This is adapted from Question 7a in the 2009 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The parabola $y=(x-1)^2+3$ is shifted $p$ units to the right and $q$ units down. The $x$-intercepts of the resulting parabola are $3$ and $5$. What are the values of $p$ and $q$?

6.  *This is adapted from Question 8a on the 1998 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the graph, the parabola has the same shape as $y=x^2$ (i.e., its equation has $a=1$). Prove that $de=f$.

    ![A parabola that opens up has one x-intercept on each side of the y-axis. The x-intercepts are (negative d, 0) and (e, 0). The y-intercept is (0, negative f).](../../../assets/cemc/quadratic-relations/6259224d-Q6.svg)

??? success "Answers"

    1.  <!-- -->

        a.  $AB = 10$
        b.  $BC=24$
        c.  $EF =14$

    2.  $k =16$

    3.  Answers may vary; for instance, $y=2(x-3)(x+3)$ or $y=2x^2-18$.

    4.  $k=4$ and the coordinates of the vertex are $(4,~16)$.

    5.  $p=3$ and $q=4$

    6.  See the solutions for the proof.

??? success "Solutions"

    1.  <!-- -->

        a.  The points $A$ and $B$ are the points where the parabola with equation $y=25-x^2$ intersects the $x$-axis.

            To find their coordinates, we solve the equation $0 = 25-x^2$ to get $x^2 = 25$ or $x=\pm 5$.

            Thus, $A$ has coordinates $(-5,~0)$ and $B$ has coordinates $(5,~0)$.

            Therefore, $AB = 5 - (-5) = 10$.

        b.  Since $ABCD$ is a rectangle, then $BC=AD$ and $\angle DAB = 90^\circ$.

            Since $BD = 26$ and $AB=10$, then by the Pythagorean Theorem,

            $$
            AD = \sqrt{BD^2 - AB^2} = \sqrt{26^2-10^2} = \sqrt{676-100}=\sqrt{576}=24
            $$

            since $AD \gt 0$.

            Since $BC=AD$, then $BC=24$.

        c.  Since $ABCD$ is a rectangle with sides parallel to the axes, then $D$ and $C$ are vertically below $A$ and $B$ respectively.

            Since $AD=BC=24$, $A$ has coordinates $(-5,~0)$ and $B$ has coordinates $(5,~0)$, then $D$ has coordinates $(-5,~-24)$ and $C$ has coordinates $(5,~-24)$.

            Thus, line segment $DC$ lies along the line with equation $y=-24$.

            Therefore, the points $E$ and $F$ are the points of intersection of the line $y=-24$ with the parabola with equation $y=25-x^2$.

            To find their coordinates, we solve $-24=25-x^2$ to get $x^2=49$ or $x=\pm 7$.

            Thus, $E$ and $F$ have coordinates $(-7,~-24)$ and $(7,~-24)$ and so $EF = 7-(-7)=14$.

    2.  Since the $x$-intercepts of the parabola with equation $y=2(x-3)(x-5)$ are $x=3$ and $x=5$, then its axis of symmetry is at $x = \dfrac{3+5}{2}=4$.

        If a horizontal line intersects the parabola at two points, then these points are symmetric across the axis of symmetry.

        Since the line $y=k$ intersects the parabola at two points $A$ and $B$ with $AB=6$, then each of $A$ and $B$ must be $3$ units from the axis of symmetry.

        Therefore, the $x$-coordinates of $A$ and $B$ are $4-3=1$ and $4+3=7$.

        Thus, the coordinates of $A$ and $B$, in some order, are $(1,~k)$ and $(7,~k)$.

        Substituting $(1,~k)$ into the equation of the parabola gives $k = 2(1-3)(1-5)=16$.

        (Substituting $(7,~k)$ would give the same value of $k$.)

    3.  Recall the diagram for this problem:\
        ![A parabola opens up with x-intercepts A (negative 3, 0) and B (3, 0). The vertex C is below the x-axis on the y-axis. A triangle joins points A, B, and C.](../../../assets/cemc/quadratic-relations/fd559353-Q3.svg)

        **Approach 1**

        From the diagram, the parabola has $x$-intercepts $x=3$ and $x=-3$.

        Therefore, the equation of the parabola is of the form $y=a(x-3)(x+3)$ for some real number $a$.

        Triangle $ABC$ can be considered as having base $AB$ (of length $3-(-3)=6$) and height $OC$ (where $O$ is the origin).

        Suppose $C$ has coordinates $(0,~-c)$. Then $OC=c$.

        Thus, the area of $\triangle ABC$ is $\dfrac{1}{2}(AB)(OC)=\dfrac{1}{2}(6)(c)=3c$. But we know that the area of $\triangle ABC$ is $54$, so $3c=54$ or $c=18$.

        Since the parabola passes through $C(0,~-18)$, then this point must satisfy the equation of the parabola.

        Therefore, $-18=a(0-3)(0+3)$ or $-18=-9a$ or $a=2$.

        Thus, an equation of the parabola is $y=2(x-3)(x+3)$.

        **Approach 2**

        Triangle $ABC$ can be considered as having base $AB$ (of length $3-(-3)=6$) and height $OC$ (where $O$ is the origin).

        Suppose $C$ has coordinates $(0,~-c)$. Then $OC=c$.

        Thus, the area of $\triangle ABC$ is $\dfrac{1}{2}(AB)(OC)=\dfrac{1}{2}(6)(c)=3c$. But we know that the area of $\triangle ABC$ is $54$, so $3c=54$ or $c=18$.

        Therefore, the parabola has vertex $C(0,~-18)$, so has equation $y=a(x-0)^2-18$.

        (The vertex of the parabola must lie on the $y$-axis since its roots are equally distant from the $y$-axis, so $C$ must be the vertex.)

        Since the parabola passes through $B(3,~0)$, then these coordinates satisfy the equation, so $0=3^2(a)-18$ or $9a=18$ or $a=2$.

        Therefore, an equation of the parabola is $y=2x^2-18$.

    4.  From the diagram, the $x$-intercepts of the parabola are $x=-k$ and $x=3k$:

        ![The parabola opens down and has one x-intercept on each side of the y-axis. The x-intercepts are (negative k, 0) and (3k, 0). The y-intercept is (0, 3k).](../../../assets/cemc/quadratic-relations/6469f44f-Q4.svg)

        Since we are given that $y=-\dfrac14(x-r)(x-s)$, then the $x$-intercepts are $r$ and $s$, so $r$ and $s$ equal $-k$ and $3k$ in some order.

        Therefore, we can rewrite the equation of the parabola as $y=-\dfrac14(x-(-k))(x-3k)$.

        Since the point $(0,~3k)$ lies on the parabola, then $3k=-\dfrac14(0+k)(0-3k)$ or $12k=3k^2$ or $k^2-4k=0$ or $k(k-4)=0$.

        Thus, $k=0$ or $k=4$.

        Since the two roots are distinct, then we cannot have $k=0$ (otherwise both $x$-intercepts would be $0$).

        Thus, $k=4$.

        This tells us that an equation of the parabola is $y=-\dfrac14(x+4)(x-12)$.

        We still have to determine the coordinates of the vertex, $V$ .

        Since the $x$-intercepts of the parabola are $-4$ and $12$, then the $x$-coordinate of the vertex is the average of these intercepts, or $4$.

        Therefore, the $y$-coordinate of the vertex is $y=-\dfrac14(4+4)(4-12)=16$.

        Thus, the coordinates of the vertex are $(4,~16)$.

    5.  The vertex of $y=(x-1)^2+3$ is $(1,~3)$.

        Since the new parabola is a translation of the original parabola and has $x$-intercepts $3$ and $5$, then its equation is $y=1(x-3)(x-5)$, its axis of symmetry is $x=4$, and the $y$-coordinate of its vertex is $y_\text{vertex}=1(4-3)(4-5)=-1$.

        Therefore, the vertex of the new parabola is $(4,~-1)$.

        Thus, the point $(1,~3)$ is translated $p$ units to the right and $q$ units down to reach $(4,~-1)$, so $p=3$ and $q=4$.

    6.  Since the given graph is congruent to $y=x^2$ and has $x$-intercepts $-d$ and $e$, then its general form is $y=(x+d)(x-e)$.

        To find the $y$-intercept, let $x=0$. Therefore, the $y$-intercept is $-de$.

        We are given that the $y$-intercept is $-f$.

        Therefore, $-f=-de$ or $f=de$.
