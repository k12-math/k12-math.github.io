---
title: "Distance From a Point to a Line in \\( \\mathbb{R}^2 \\) and \\( \\mathbb{R}^3 \\)"
source: "https://courseware.cemc.uwaterloo.ca/11/30/assignments/178"
course: "Calculus and Vectors"
---

# Distance From a Point to a Line in \\( \\mathbb{R}^2 \\) and \\( \\mathbb{R}^3 \\)

## Lesson Part 1

### In This Module

<!-- -->

-   We will investigate the distance from a point to a line in both $2$ and $3$ dimensions, starting with $\mathbb{R}^2$.

### Distance from a Point to a Line in $\mathbb{R}^2$

#### Example 1

Find the distance from the point $Q\,(-4,3)$ to the line, given in scalar equation form, $l: 5x+y+8=0$.

![](../../../assets/cemc/calculus-and-vectors/a4c748f3-example1_a.png)

??? success "Solution"

    Let the line orthogonal to $l$ and passing through $Q$ meet $l$ at $P$, as shown.

    ![A line called vector n is drawn orthogonal to line l](../../../assets/cemc/calculus-and-vectors/d6c77c7b-example1_b.png)

    The distance from $Q$ to $l$ is the length of $QP$, which is equal to $\lvert \textbf{proj }(\overrightarrow{QP_0} \text{ onto } \vec{n}) \rvert$, where $P_0$ is any point on $l$ and $\vec{n}$ is the normal to $l$.

    ![](../../../assets/cemc/calculus-and-vectors/17de6bd3-example1_c.png)

    So have a look at this again. We're saying that if I take any point $P_0$ on $l$, I take the vector $\overrightarrow{QP_0}$, I project it onto the normal to the line. Then, the magnitude of that vector is the required length $QP$.

    So we choose a point $P_0$. The point $(0, -8)$ works well. We just let $x = 0$ and we get $y = -8$. So $P_0$ is a point on the line. And we determine $\overrightarrow{QP_0}$. Again, just tip minus tail. So $(0, -8) - (-4, 3)$. We get $(4,-11)$ is $\overrightarrow{QP_0}$.

    Since a normal to $l$ is $\vec{n}=(5,1)$ (directly from the scalar equation of the line), then you'll recall that if you want to find the magnitude of the projection of $\overrightarrow{QP_0}$ onto $\vec{n}$, we take the magnitude of the dot product of the two vectors, $\overrightarrow{QP_0}$ and $\vec{n}$. And we divide by the magnitude of vector $\vec{n}$:

    $\begin{aligned} \lvert \overrightarrow{QP} \rvert & =\lvert\textbf{proj } (\overrightarrow{QP_0} \text{ onto } \vec{n}) \rvert \\ & =\dfrac{\lvert\overrightarrow{QP_0}\cdot\vec{n}\rvert} {\lvert\vec{n}\rvert} \\ & =\dfrac{\lvert(4,-11)\cdot(5,1)\rvert}{\sqrt{5^2+1^2}} \\ & =\dfrac{9}{\sqrt{26}} \\ & =\dfrac{9\sqrt{26}}{26} \end{aligned}$

    Therefore, after rationalizing that denominator, I get that the distance from the point $Q\,(-4,3)$ to the line $l: 5x+y+8=0$ is $\dfrac{9\sqrt{26}}{26}$.

## Lesson Part 2

### Distance from a Point to a Line in $\mathbb{R}^3$

#### Example 2

Find the distance from the point $Q\,(4,-1,1)$ to the line $l$, given in parametric equation form:

$\begin{aligned} x &= 1+2t \\ y&= 3-t\\ z&= -1+t, ~ t \in \mathbb{R} \end{aligned}$

??? success "Solution"

    If we attempt to repeat the method just used for finding the distance between a point and a line in $\mathbb{R}^2$, we get $QP=\lvert\textbf{proj } (\overrightarrow{QP_0} \text{ onto } \vec{n}) \rvert$ where $\overrightarrow{QP_0}=(1,3,-1)-(4,-1,1)=(-3,4,-2)$ and $\vec{n}$ is a normal vector to the line.

    ![The point Q(4,-1,1) with vector n through P and another vector to P0 where P and P0 are on l.](../../../assets/cemc/calculus-and-vectors/85829d98-example2_0.png)

    This presents a problem.

    A line in $\mathbb{R}^3$ has an infinite number of non-parallel normal vectors orthogonal to the line.

    The only way this method we used in $\mathbb{R}^2$ will be effective is if we know the normal to the line that passes through $Q$.

    At the moment, we certainly do not have this.

    However, we can take the projection idea used in the $\mathbb{R}^2$ example, modify it so that we aren't required to project onto a normal, and produce the distance that we need in $\mathbb{R}^3$. How might we do that?

    **Method 1**

    Let the line orthogonal to $l$ and passing through $Q\,(4,-1,1)$ meet $l$ at $P$, as shown.

    ![A vector is also drawn from point Q to P not, a point on l](../../../assets/cemc/calculus-and-vectors/40b74443-example2_method1_a.png)

    The distance from $Q$ to $l$ is the length of $QP$, that is, the length we are looking for.

    If $P_0$ is some other point on the line, $l$, such as $(1,3,-1)$, then the magnitude of the vector projection of $\overrightarrow{P_0Q}$ onto the line, $l$, gives the length $P_0P$.

    ![line l from point P to point P not and onwards is labelled as vector d](../../../assets/cemc/calculus-and-vectors/0a72c9f7-example2_method1_b.png)

    So notice here that we are not projecting on to the normal this time; we're actually taking $\overrightarrow{P_0Q}$ and we're going to project it onto $l$. That is, $\lvert\textbf{proj } (\overrightarrow{P_0Q} \text{ onto } \vec{d}) \rvert= P_0P$ where $\vec{d}$ is the direction of $l$.

    If we determine $\lvert\overrightarrow{P_0Q}\rvert$, we then have two of the three side lengths of right-angled $\triangle PP_0Q$.

    The third side length is $QP$, the required distance from point $Q$ to the line.

    So let's calculate each of these two quantities.

    $\begin{aligned} P_0P & =\lvert\textbf{proj } (\overrightarrow{P_0Q} \text{ onto } \vec{d}) \rvert \\ & =\dfrac{\lvert\overrightarrow{P_0Q}\cdot\vec{d}\rvert} {\lvert\vec{d}\rvert} \\ & =\dfrac{\lvert((4,-1,1)-(1,3,-1))\cdot(2,-1,1)\rvert}{\sqrt{2^2+(-1)^2+1^2}} \\ & =\dfrac{\lvert(3,-4,2)\cdot(2,-1,1)\rvert}{\sqrt{2^2+(-1)^2+1^2}} \\ & =\dfrac{12}{\sqrt{6}} \\ & =2\sqrt{6} \end{aligned}$

    ![](../../../assets/cemc/calculus-and-vectors/2120d8a7-example2_method1_c.png)

    We are left still to find the magnitude of $\overrightarrow{P_0Q}$—that is the hypotenuse of the right triangle.

    $$
    P_0Q =\lvert(3,-4,2)\rvert =\sqrt{3^2+(-4)^2+2^2} =\sqrt{29}
    $$

    By the Pythagorean theorem, we get $QP^2=P_0Q^2-P_0P^2$ or

    $$
    QP^2=(\sqrt{29})^2-(2\sqrt{6})^2=29-24=5
    $$

    and so $QP=\sqrt{5}$ (since $QP\gt 0$).

    Therefore, the distance from the point $Q\,(4,-1,1)$ to the line $l$ is $\sqrt{5}$.

## Lesson Part 3

### Distance from a Point to a Line in $\mathbb{R}^3$

#### Example 3

Find the distance from the point $Q\,(4,-1,1)$ to the line $l$:

$\begin{aligned} x &= 1+2t \\ y&= 3-t\\ z&= -1+t, ~ t \in \mathbb{R} \end{aligned}$

This happens to be the exact same question that we just did. That is, we're going to look at another possible way of finding this distance from a point to a line in $\mathbb{R}^3$.

??? success "Solution"

    **Method 2**

    We begin by letting $P\,(x,y,z)$ be any point on $l$.

    ![A vector QP is drawn as well as a direction vector on the line l through P(x,y,z).](../../../assets/cemc/calculus-and-vectors/479ae333-example2_method2.png)

    Since $P$ is on the line, its components $(x,y,z)$ are equal to the corresponding parametric equations and so

    $$
    (x,y,z)=(1+2t,3-t,-1+t)
    $$

    When $\overrightarrow{QP}$ is orthogonal to $l$, the distance from $Q$ to the line is given by $\lvert \overrightarrow{QP}\rvert$.

    So we require $\overrightarrow{QP}$ to be orthogonal to $l$. Well, we can do that by requiring $\overrightarrow{QP}\cdot\vec{d}=0$, where $\vec{d}$ is the direction vector for the line. (Recall: two vectors are orthogonal if their dot product is equal to $0$.)

    So we take $\overrightarrow{QP}$. We dot it with $\vec{d}$. We set it equal to $0$ to essentially force this general point $P$ to be in a location such that $\overrightarrow{QP}$ is orthogonal to the line. Then we solve this equation for $t$.

    $\begin{aligned} \overrightarrow{QP}\cdot\vec{d} & =0 \\ ((1+2t,3-t,-1+t)-(4,-1,1))\cdot(2,-1,1) & =0 \\ (-3+2t,4-t,-2+t)\cdot(2,-1,1) & =0 \\ -6+4t-4+t-2+t & =0 \\ 6t & =12 \\ t & =2 \end{aligned}$

    Take a brief moment here to verify this solution for yourself.

    So, when $t=2$ the position of $P$ is such that $\overrightarrow{QP}$ is orthogonal to $l$.

    When $t=2$, point $P$ is $(1+2t,3-t,-1+t)=(5,1,1)$.

    Therefore, the distance from point $Q$ to the line $l$ is $\lvert\overrightarrow{QP}\rvert=\lvert(5,1,1)-(4,-1,1) \rvert = \lvert(1,2,0)\rvert=\sqrt{1^2+2^2+0^2}=\sqrt{5}$, just as we determined previously in method number 1.

## Lesson Part 4

### Distance from a Point to a Line in $\mathbb{R}^3$

#### Example 4

Find the distance from the point $Q\,(4,-1,1)$ to the line $l$, given with the following parametric equations:

$\begin{aligned} x & = 1+2t \\ y&= 3-t\\ z&= -1+t, ~ t \in \mathbb{R} \end{aligned}$

??? success "Solution"

    I think I've seen this question before. In fact, yes, this is the same question that we've already done twice. And we are going to look at a third possible solution defining this distance from a point to a line in $\mathbb{R}^3$.

    **Method 3**

    Although this third method for finding the distance from a point to a line in $\mathbb{R}^3$ is less conventional than the first two methods, it is included here because it is an interesting approach, and it provides a little bit of review from some previously studied content, which is always good.

    Choose $P_0\,(1,3,-1)$ to be a specific point on the line, so then $\overrightarrow{P_0Q}=(3,-4,2)$.

    ![There is a vector from point P not on line l to point Q. Line l is labelled vector d from point P not to another, unnamed point.](../../../assets/cemc/calculus-and-vectors/c389cede-example2_method3_a.png)

    Recall that the area of the parallelogram bound by vectors $\overrightarrow{P_0Q}$ and $\vec{d}$ (the direction vector of the line), is given by $\lvert\overrightarrow{P_0Q}\times\vec{d}\rvert$.

    Take a moment to determine the area of this parallelogram, that is $\lvert\overrightarrow{P_0Q}\times\vec{d}\rvert=\lvert(3,-4,2)\times(2,-1,1)\rvert$.

    Completing the cross product, we get $(3,-4,2)\times(2,-1,1)=(-4+2,4-3,-3+8)=(-2,1,5)$.

    Thus, by determining the magnitude of this cross product, the area of the parallelogram is $\lvert(3,-4,2)\times(2,-1,1)\rvert=\lvert(-2,1,5)\rvert=\sqrt{30}$.

    The area of this parallelogram can also be determined by the product of its base and height.

    If we call the base $\lvert\vec{d}\rvert$, then the height, $h$, is the distance from $Q$ to the line; the distance that we are required to find.

    ![](../../../assets/cemc/calculus-and-vectors/7df43720-example2_method3_b.png)

    Since the area of the parallelogram is $\sqrt{30}$ and $\lvert\vec{d}\rvert=\lvert(2,-1,1)\rvert=\sqrt{6}$, then base times height is equal to $\sqrt{6}\times h=\sqrt{30}$ and so $h=\sqrt{\frac{30}{6}}=\sqrt{5}$.

    Therefore, the distance from the point $Q~(4,-1,1)$ to the line $l$ is, again, $\sqrt{5}$.

    So that was an interesting approach, I kind of like that. Again, a little bit less conventional but pretty neat.

    That concludes this unit on vectors, specifically equations of lines in $\mathbb{R}^2$ and $\mathbb{R}^3$, and their intersections.

    In the next, unit we will extend some of these ideas to look at the equations of planes in $\mathbb{R}^3$, including again intersections of lines and planes and planes and planes. Thanks for listening.

## Exercises

1.  For the following, find the distance between the given point $P$ and the line $\ell$.

    <!-- -->

    a.  $P~(1, 2) ; ~~ \ell : 3x + y - 12 = 0$
    b.  $P~(5, -3) ; ~~ \ell : (-8, 2) + t(2, 1)$
    c.  $P~(4, 4) ; ~~ \ell : \begin{cases} x = -5 + t \\ y = 2 + 2t \end{cases}$
    d.  $P~(-3, 1, 0) ; ~~ \ell : (7, -2, -3) + t(3, 2, -1)$
    e.  $P~(0, 0, 0) ; ~~ \ell : \begin{cases} x = 12 + 3t \\ y = 7 - t \\ z = -3 + t \end{cases}$

2.  Find the distance between each of the following pairs of parallel lines.

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (5, 2, 3) + s(3, 1, -1) \newline \ell_2 &: (-4, 2, 4) + t(3, 1, -1) \end{aligned}$
    b.  $\begin{aligned} \ell_1 &: (0, 2, 3) + s(3, 3, 1) \newline \ell_2 &: (4, -1, 1) + t(3, 3, 1) \end{aligned}$

3.  <!-- -->

    a.  Find the point on the line $\ell : \begin{cases} x = 2 + 3s \\ y = 1 - s \\ z = -4 + s \end{cases}$ that is closest to the point $(5, -2, 8)$.
    b.  Determine the distance between $(5, -2, 8)$ and $\ell$.

4.  The point $A~(-5, 2, 4)$ is reflected in the line with equation $\dfrac{x}{4} = \dfrac{y}{2} = z - 1$. Find the coordinates of its image, $A'$.

5.  <!-- -->

    a.  Find the equation of $\ell$, the line of intersection of the two planes $\pi_1 : 2x - 3y + 4z = 3$ and $\pi_2 : 2x + 3y - 2z = -3$.
    b.  Determine the point on $\ell$ that is closest to the point $P~(2, 1, -2)$ and find the distance between them.

6.  Find the distance between each of the following pairs of skew lines.

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (4, 1, 0) + s(1, 3, 2) \newline \ell_2 &: (-5, 3, 3) + t(-1, 1, 2) \end{aligned}$
    b.  $\ell_1 : \dfrac{x}{3} = \dfrac{y - 4}{4} = z - 8 \qquad \qquad \ell_2 : \dfrac{x + 1}{2} = \dfrac{y - 5}{5} = \dfrac{z + 2}{2}$

??? success "Answers"

    1.  <!-- -->

        a.  $\dfrac{7\sqrt{10}}{10}$
        b.  $\dfrac{23\sqrt{5}}{5}$
        c.  $\dfrac{16\sqrt{5}}{5}$
        d.  $\dfrac{\sqrt{12922}}{14}$
        e.  $\dfrac{\sqrt{17006}}{11}$

    2.  <!-- -->

        a.  $\dfrac{\sqrt{1298}}{11}$
        b.  $\dfrac{\sqrt{10450}}{19}$

    3.  <!-- -->

        a.  $\left( \frac{94}{11}, -\frac{13}{11}, -\frac{20}{11} \right)$
        b.  $\dfrac{3\sqrt{1474}}{11}$

    4.  $A'~\left( \frac{1}{21}, -\frac{94}{21}, -\frac{68}{21} \right)$

    5.  <!-- -->

        a.  $\ell : (0, -1, 0) + t(-1, 2, 2)$
        b.  Closest point $\left( \frac{2}{9}, -\frac{13}{9}, -\frac{4}{9} \right)$; distance is $\frac{2\sqrt{26}}{3}$

    6.  <!-- -->

        a.  $\dfrac{8\sqrt{3}}{3}$
        b.  $\dfrac{77\sqrt{74}}{74}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Let $P~(5, 2, 3)$ be a point on $\ell_1$; let $Q~(-4 + 3t, 2 + t, 4 - t)$ be a point on $\ell_2$ such that $\overrightarrow{PQ} = \overrightarrow{OQ} - \overrightarrow{OP}$ is perpendicular to the direction vector $\vec{d} = (3, 1, -1)$ of $\ell_2$.

            $$
            \begin{aligned} \overrightarrow{PQ} \cdot \vec{d} &= 0 \newline \left[ (-4 + 3t, 2 + t, 4 - t) - (5, 2, 3) \right] \cdot (3, 1, -1) &= 0 \newline (-9 + 3t, t, 1 - t) \cdot (3, 1, -1) &= 0 \newline 3(-9 + 3t) + t + (-1)(1 - t) &= 0 \newline 11t - 28 &= 0 \newline t &= \frac{28}{11} \end{aligned}
            $$

            Then $\overrightarrow{PQ} = \left( -9 + 3\left( \frac{28}{11} \right), \frac{28}{11}, 1 - \left( \frac{28}{11} \right) \right) = \left( -\frac{15}{11}, \frac{28}{11}, -\frac{17}{11} \right)$ and the distance between the lines is

            $$
            \begin{aligned} \left\lvert \overrightarrow{PQ} \right\rvert &= \sqrt{\left(-\frac{15}{11}\right)^2 + \left(\frac{28}{11}\right)^2 + \left(-\frac{17}{11}\right)^2} \newline &= \dfrac{\sqrt{1298}}{11} \end{aligned}
            $$

            Alternatively, since the lines are parallel, we could simply find the distance from the point $P~(5, 2, 3)$ on $\ell_1$ to $\ell_2$. Choosing $Q~(-4, 2, 4)$ on $\ell_2$, $\overrightarrow{PQ} = (-9, 0, 1)$, and the distance is given by

            $$
            \begin{aligned} D &= \dfrac{\left\lvert \vec{d} \times \overrightarrow{PQ} \right\rvert}{\left\lvert \vec{d} \right\rvert} \\ &= \dfrac{\left\lvert (3, 1, -1) \times (-9, 0, 1) \right\rvert}{\left\lvert (3, 1, -1) \right\rvert} \\ &= \dfrac{\left\lvert (1, 6, 9) \right\rvert}{\sqrt{11}} \\ &= \dfrac{\sqrt{118}}{\sqrt{11}} \\ &= \dfrac{\sqrt{1298}}{11} \end{aligned}
            $$

        b.  Using the second method from the solution to a), let $P~(0, 2, 3)$ be a point on $\ell_1$ and $Q~(4, -1, 1)$ be a point on $\ell_2$. Then $\overrightarrow{PQ} = (4, -3, -2)$.

            Let $\vec{d} = (3, 3, 1)$ be a direction vector for the two lines. The distance between the lines is

            $$
            \begin{aligned} D &= \dfrac{\left\lvert \vec{d} \times \overrightarrow{PQ} \right\rvert}{\left\lvert \vec{d} \right\rvert} \\ &= \dfrac{\left\lvert (3, 3, 1) \times (4, -3, -2) \right\rvert}{\left\lvert (3, 3, 1) \right\rvert} \\ &= \dfrac{\left\lvert (3, 10, -21) \right\rvert}{\sqrt{19}} \\ &= \dfrac{\sqrt{550}}{\sqrt{19}} \\ &= \dfrac{\sqrt{10450}}{19} \end{aligned}
            $$

    3.  There is no solution provided for this question.

    4.  The line defined by $\dfrac{x}{4} = \dfrac{y}{2} = z - 1$ has vector equation $\vec{r} = (0, 0, 1) + t(4, 2, 1), t \in \mathbb{R}$.

        Let $B~(4t, 2t, 1 + t)$ be a point on the line such that $\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}$ is perpendicular to the direction vector $(4, 2, 1)$ of the line. Then,

        $$
        \begin{aligned} \overrightarrow{AB} \cdot (4, 2, 1) &= 0 \newline \left[ (4t, 2t, 1 + t) - (-5, 2, 4) \right] \cdot (4, 2, 1) &= 0 \newline (4t + 5, 2t - 2, -3 + t) \cdot (4, 2, 1) &= 0 \newline 16t + 20 + 4t - 4 - 3 + t &= 0 \newline 21t &= -13 \newline t &= -\frac{13}{21} \end{aligned}
        $$

        and hence $\overrightarrow{AB} = \left( 4\left(-\frac{13}{21}\right) + 5, 2\left(-\frac{13}{21}\right) - 2, -3 + \left(-\frac{13}{21}\right) \right) = \left( \frac{53}{21}, -\frac{68}{21}, -\frac{76}{21} \right)$.

        ![Vector from line to point A; point B on line with vector AB perpendicular to line; A' at position OA + 2AB](../../../assets/cemc/calculus-and-vectors/12c561a1-solution4.png) If $A'$ is the reflection of $A$ about the line, then its coordinates are given by $\overrightarrow{OA'} = \overrightarrow{OA} + 2\overrightarrow{AB}$, as shown in the diagram to the right.

        $$
        \begin{aligned} \overrightarrow{OA'} &= (-5, 2, 4) + 2\left( \frac{53}{21}, -\frac{68}{21}, -\frac{76}{21} \right) \newline \overrightarrow{OA'} &= \left( \frac{1}{21}, -\frac{94}{21}, -\frac{68}{21} \right) \end{aligned}
        $$

        Therefore, the coordinates of $A'$ are $\left( \frac{1}{21}, -\frac{94}{21}, -\frac{68}{21} \right)$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Let $P~(4, 1, 0)$ be a point on $\ell_1$ and $Q~(-5, 3, 3)$ be a point on $\ell_2$. Then $\overrightarrow{PQ} = (-5, 3, 3) - (4, 1, 0) = (-9, 2, 3)$.

            $\vec{d_1} = (1, 3, 2)$ is a direction vector for $\ell_1$, and $\vec{d_2} = (-1, 1, 2)$ is a direction vector for $\ell_2$. Thus $\vec{n} = (1, 3, 2) \times (-1, 1, 2) = (4, -4, 4)$, or equivalently, $(1, -1, 1)$, is a vector that is normal to both $\ell_1$ and $\ell_2$. The distance between the lines is given by

            $$
            \begin{aligned} D &= \left\lvert \text{proj}\left( \overrightarrow{PQ}~\text{onto}~\vec{n} \right) \right\rvert \\ &= \dfrac{\left\lvert \overrightarrow{PQ} \cdot \vec{n} \right\rvert}{\left\lvert \vec{n} \right\rvert} \newline &= \dfrac{\left\lvert -9(1) + 2(-1) + 3(1) \right\rvert}{\sqrt{1^2 + (-1)^2 + 1^2}} \newline &= \dfrac{\left\lvert -8 \right\rvert}{\sqrt{3}} \newline &= \frac{8\sqrt{3}}{3} \end{aligned}
            $$

        b.  $\ell_1$ has vector equation $(0, 4, 8) + s(3, 4, 1)$ and $\ell_2$ has vector equation $(-1, 5, -2) + t(2, 5, 2)$.

            Let $P~(0, 4, 8)$ be a point on $\ell_1$ and $Q~(-1, 5, -2)$ be a point on $\ell_2$. Then $\overrightarrow{PQ} = (-1, 5, -2) - (0, 4, 8) = (-1, 1, -10)$.

            $\vec{d_1} = (3, 4, 1)$ is a direction vector for $\ell_1$, and $\vec{d_2} = (2, 5, 2)$ is a direction vector for $\ell_2$. Thus $\vec{n} = (3, 4, 1) \times (2, 5, 2) = (3, -4, 7)$ is a vector that is normal to both $\ell_1$ and $\ell_2$. The distance between the lines is given by

            $$
            \begin{aligned} D &= \left\lvert \text{proj}\left( \overrightarrow{PQ}~\text{onto}~\vec{n} \right) \right\rvert \\ &= \dfrac{\left\lvert \overrightarrow{PQ} \cdot \vec{n} \right\rvert}{\left\lvert \vec{n} \right\rvert} \newline &= \dfrac{\left\lvert -1(3) + 1(-4) - 10(7) \right\rvert}{\sqrt{3^2 + (-4)^2 + 7^2}} \newline &= \dfrac{\left\lvert 77 \right\rvert}{\sqrt{74}} \newline &= \frac{77\sqrt{74}}{74} \end{aligned}
            $$
