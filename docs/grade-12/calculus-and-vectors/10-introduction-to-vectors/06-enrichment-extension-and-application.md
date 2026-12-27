---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/11/28/assignments/185"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Application

## Exercises

1.  Two $3$-dimensional vectors, $\vec{u}$ and $\vec{v}$, are placed tail to tail. Describe, geometrically, all three dimensional vectors $\vec{w}$ that, when placed tail to tail with $\vec{u}$ and $\vec{v}$, form the same angle with both vectors simultaneously.

2.  (Note: These results may be used in later problems) Prove the following statements:\
    **Statement 1:** If point $P$ divides the segment $AB$ in the ratio $a : b$, then for any point $O$, we have

    $$
    \overrightarrow{OP} = \dfrac{b}{a + b}\overrightarrow{OA} + \dfrac{a}{a + b}\overrightarrow{OB}
    $$

    **Statement 2:** If, for a point $O$, we have $\overrightarrow{OP} = b\overrightarrow{OA} + a\overrightarrow{OB}$ with $a + b = 1$, then $A$, $P$, and $B$ are collinear and $P$ divides the segment $AB$ in the ratio $a : b$.

3.  In a quadrilateral $ABCD$, $T$ is the midpoint of the side $AB$, $U$ is the midpoint of the side $CD$, $L$ is the midpoint of the diagonal $AC$, and $M$ is the midpoint of the diagonal $BD$. Denote $\overrightarrow{AB} = \vec{a}$, $\overrightarrow{BC} = \vec{b}$, and $\overrightarrow{CD} = \vec{c}$.

    <!-- -->

    a.  Show that $\overrightarrow{AD} + \overrightarrow{BC} = 2\overrightarrow{TU}$.

    b.  Show that $\overrightarrow{AD} + \overrightarrow{CB} = 2\overrightarrow{LM}$.

    c.  If $ABCD$ is a trapezoid, with parallel bases $BC = 5$ and $AD = 9$, find

        <!-- -->

        i.  the length of the line segment connecting the midpoints of the non-parallel sides; and
        ii. the length of the line segment connecting the midpoints of the diagonals.

4.  In $\triangle{ABC}$, $AM$, $BN$, and $CP$ are medians. Prove that $\overrightarrow{AM} + \overrightarrow{BN} + \overrightarrow{CP} = \vec{0}$.

5.  In $\triangle{ABC}$, the altitudes from $B$ and $C$ meet at point $H$. Denote $\overrightarrow{AB} = \vec{b}$, $\overrightarrow{AC} = \vec{c}$, and $\overrightarrow{AH} = \vec{h}$.

    <!-- -->

    a.  Express $\overrightarrow{BH}$ and $\overrightarrow{CH}$ in terms of $\vec{b}$, $\vec{c}$, and $\vec{h}$.

    b.  <!-- -->

        i.  Use the dot product to express the fact that $\overrightarrow{BH}$ and $\overrightarrow{CH}$ are altitudes.
        ii. Use the equations in part i) to show that $AH$ is also an altitude, and hence that the altitudes in a triangle are concurrent.

6.  **Definition**: A vector $\vec{u}$ is said to be a **linear combination** of some (other) vectors $\vec{a}, \vec{b}, \dots$ if $\vec{u}$ can be written as

    $$
    \vec{u} = k_1\vec{a} + k_2\vec{b} + \cdots
    $$

    where $k_1, k_2, \dots$ are constants.

    A non-zero vector situated on a line is said to be a *base* for the line, because any other vector on the line can be expressed uniquely in terms of the given vector. In higher dimensions, two non-collinear vectors in a plane form a base for the plane, because any vector in the plane can be expressed uniquely as a linear combination of those two vectors; similarly, three non-coplanar vectors form a base for the (three-dimensional) space.

    <!-- -->

    a.  ![Regular octagon with vertices A,B,C,D,E,F,G,H](../../../assets/cemc/calculus-and-vectors/27d5ce18-exercise8a.png)

        In the diagram, $ABCDEFGH$ is a regular octagon (recall: a regular octagon has all sides equal length and all angles equal measure), as shown below. Let $\overrightarrow{AB} = \vec{a}$ and $\overrightarrow{AH} = \vec{b}$. Since these vectors are not collinear, they form a basis for the plane, and all other vectors in the plane can be expressed as linear combinations of $\vec{a}$ and $\vec{b}$. Express the vectors along the other sides of the octagon ( $\overrightarrow{BC}, \overrightarrow{CD}, \overrightarrow{DE}, \dots$) as a sum of scalar multiples of $\vec{a}$ and $\vec{b}$.

    b.  ![Cube with vertices A,B,C,D,O,E,F,G; vectors OB, OA, OC drawn](../../../assets/cemc/calculus-and-vectors/fd2523bc-exercise8b.png)

        Consider the cube $ABCDEFGO$ shown. The vectors $\vec{i} = \overrightarrow{OE}, \vec{j} = \overrightarrow{OG}$, and $\vec{k} = \overrightarrow{OD}$ form a basis for the space as they are non-coplanar. Therefore, all vectors (in three-dimensional space) can be expressed uniquely as linear combinations of $\vec{i}$, $\vec{j}$, and $\vec{k}$.

        <!-- -->

        i.  Express the vectors $\vec{a} = \overrightarrow{OA}$, $\vec{b} = \overrightarrow{OB}$, and $\vec{c} = \overrightarrow{OC}$ as linear combinations of $\vec{i}$, $\vec{j}$, and $\vec{k}$.
        ii. Observe that no pair of the vectors $\vec{a}, \vec{b}, \vec{c}$ are collinear. Prove that they are not coplanar by showing that $\vec{b}$ cannot be written as a linear combination of $\vec{a}$ and $\vec{c}$.
        iii. As a result of part b), $\vec{a}, \vec{b}, \vec{c}$ also form a basis for the space. Express $\vec{i}$, $\vec{j}$, and $\vec{k}$ as linear combinations of $\vec{a}$, $\vec{b}$, and $\vec{c}$.
        iv. Express the vector $\overrightarrow{AG}$ as a linear combination of $\vec{i}$, $\vec{j}$, and $\vec{k}$
        v.  Express the vector $\overrightarrow{AG}$ as a linear combination of $\vec{a}$, $\vec{b}$, and $\vec{c}$

7.  In the figure below, $ABCD$ and $DEFG$ are parallelograms. Point $D$ divides the segment $AG$ in the ratio $1 : 2$. Point $E$ is the midpoint of the segment $DC$. If $BD$ is perpendicular to $DF$, and $\cos{\left( \angle{ADC} \right)} = 0.3$, find the ratio $AD : DE$.\
    ![Image of figure described in question](../../../assets/cemc/calculus-and-vectors/9eddb07f-exercise7.png)

??? success "Answers"

    1.  Let $p$ be the plane containing $\vec{u}$ and $\vec{v}$. Rotate $p$ $90^\circ$ along an axis that bisects the angle formed by $\vec{u}, \vec{v}$ to form the rotated plane $\pi$. Then any vector $\vec{w}$ that lies in the plane $\pi$ will form the same angle with $\vec{u}$ and $\vec{v}$ simultaneously. See the diagram below.\
        ![Diagram described in question.](../../../assets/cemc/calculus-and-vectors/a2abed1c-answer1.png)

    2.  **Statement 1:** Proof; see solutions.\
        **Statement 2:** Proof; see solutions.

    3.  <!-- -->

        a.  Proof.

        b.  Proof.

        c.  <!-- -->

            i.  $7$
            ii. $2$

    4.  Proof; see solutions.

    5.  <!-- -->

        a.  $\overrightarrow{BH} = -\vec{b} + \vec{h}$; $\overrightarrow{CH} = -\vec{c} + \vec{h}$
        b.  Proof.

    6.  <!-- -->

        a.  $\begin{aligned} \overrightarrow{BC} &= \vec{b} + \sqrt{2}\vec{a} \newline \overrightarrow{CD} &= -\vec{a} - \sqrt{2}\vec{b} \newline \overrightarrow{DE} &= \vec{b} \newline \overrightarrow{EF} &= -\vec{a} \newline \overrightarrow{FG} &= -\vec{b} - \sqrt{2}\vec{a} \newline \overrightarrow{GH} &= -\vec{a} - \sqrt{2}\vec{b} \end{aligned}$

        b.  <!-- -->

            i.  $\begin{aligned} \vec{a} &= \vec{i} + \vec{k} \newline \vec{b} &= \vec{i} + \vec{j} + \vec{k} \newline \vec{a} &= \vec{j} + \vec{k} \end{aligned}$
            ii. Proof; see solutions.
            iii. $\begin{aligned} \vec{i} &= \vec{b} - \vec{c} \newline \vec{j} &= \vec{b} - \vec{a} + \vec{k} \newline \vec{k} &= \vec{a} - \vec{b} + \vec{c} \end{aligned}$
            iv. $\overrightarrow{AG} = \vec{j} - \vec{k} - \vec{i}$
            v.  $\overrightarrow{AG} = \vec{b} - 2\vec{a}$

    7.  $4 : 5$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  **Statement 1:** Since $P$ divides $AB$ in the ratio $a : b$, we have $\dfrac{\left\lvert \overrightarrow{AP} \right\rvert}{\left\lvert \overrightarrow{PB} \right\rvert} = \dfrac{a}{b}$. But $A, P, B$ are collinear so $b\overrightarrow{AP} = a\overrightarrow{PB}$.

        Observe that

        $$
        \begin{align*} a\overrightarrow{OP} &= a\overrightarrow{OB} + a\overrightarrow{BP} \newline &= a\overrightarrow{OB} - a\overrightarrow{PB} \tag{1} \end{align*}
        $$

        and

        $$
        \begin{align*} b\overrightarrow{OP} &= b\overrightarrow{OA} + b\overrightarrow{AP} \newline &= b\overrightarrow{OA} + a\overrightarrow{PB} \tag{2} \end{align*}
        $$

        Adding $(1)$ and $(2)$ gives

        $$
        \begin{align*} (a + b)\overrightarrow{OP} &= a\overrightarrow{OB} + b\overrightarrow{OA} \newline \overrightarrow{OP} &= \dfrac{a}{a + b}\overrightarrow{OB} + \dfrac{b}{a + b}\overrightarrow{OA} \end{align*}
        $$

        as desired.

        **Statement 2:** Since $a + b = 1$, then

        $$
        \begin{align*} \overrightarrow{OP} &= a\overrightarrow{OB} + b\overrightarrow{OA} \newline &= a\overrightarrow{OB} + (1 - a)\overrightarrow{OA} \newline &= \overrightarrow{OA} + a\left( \overrightarrow{OB} - \overrightarrow{OA} \right) \newline &= \overrightarrow{OA} + a\left( \overrightarrow{OB} + \overrightarrow{AO} \right) \newline &= \overrightarrow{OA} + a\overrightarrow{AB} \newline \overrightarrow{OP} - \overrightarrow{OA} &= \overrightarrow{AB} \newline \overrightarrow{OP} + \overrightarrow{AO} &= \overrightarrow{AB} \newline \overrightarrow{AP} &= a\overrightarrow{AB} \tag{1} \end{align*}
        $$

        So $\overrightarrow{AP}$ and $\overrightarrow{AB}$ are collinear. Then $P$ must lie on $AB$ and hence $A, P, B$ are collinear, with $AB = AP + PB$.

        From $(1)$, $\dfrac{AP}{AB} = a$, so $AP = aAB$. Also, $\dfrac{PB}{AB} = \dfrac{AB - AP}{AB} = 1 - \dfrac{AP}{AB} = 1 - a = b$, so $PB = bAB$ and $\dfrac{PB}{AB} = b$. Thus, $P$ divides $AB$ in the ratio $a : b$.

    3.  There is no solution provided for this question.

    4.  ![Triangle ABC with medians AM, BN, CP](../../../assets/cemc/calculus-and-vectors/0f580e84-solution6.png) Let $\vec{a} = \overrightarrow{AB}$, $\vec{b} = \overrightarrow{BC}$, $\vec{c} = \overrightarrow{CA}$. From the diagram,

        $$
        \begin{align*} \overrightarrow{AM} &= \vec{a} + \frac{1}{2} \vec{b} \tag{1} \newline \overrightarrow{BN} &= \vec{b} + \frac{1}{2} \vec{c} \tag{2} \newline \overrightarrow{CP} &= \vec{c} + \frac{1}{2} \vec{a} \tag{3} \end{align*}
        $$

        and

        $$
        \vec{a} + \vec{b} = \overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC} = -\vec{c} \tag{4}
        $$

        Summing $(1)$, $(2)$, and $(3)$ and using $(4)$,

        $$
        \begin{aligned} \overrightarrow{AM} + \overrightarrow{BN} + \overrightarrow{CP} &= \frac{3}{2} \left( \vec{a} + \vec{b} + \vec{c} \right) \newline &= \frac{3}{2} \left( -\vec{c} + \vec{c} \right) \newline &= \vec{0} \end{aligned}
        $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  ![Regular octagon with vertices A,B,C,D,E,F,G,H; trapezoid ABCH with altitudes AT, BU drawn](../../../assets/cemc/calculus-and-vectors/1ba8d426-solution8a.png)

            Let the length of a side of the octagon be $1$ unit, without loss of generality. From the diagram, we see

            $$
            \overrightarrow{EF} = -\overrightarrow{AB} = -\vec{a}
            $$

            since $AB$ and $EF$ are parallel sides. Similarly,

            $$
            \overrightarrow{DE} = \overrightarrow{AH} = \vec{b}
            $$

            Draw trapezoid $ABCH$ with altitudes $AT$ and $BU$ as shown in the diagram; it is isosceles since $AH = BC$. Since the octagon is regular, $\angle{BAH} = 135^\circ$. Using the fact that $AT$ is an altitude and $HC \parallel AB$, $\angle{TAH} = 135 - 90^\circ = 45^\circ$ and $\triangle{ATH}$ is isosceles. Then $AT = TH = \frac{1}{\sqrt{2}}$, and the length of $HC$ is $\frac{1}{\sqrt{2}} + 1 + \frac{1}{\sqrt{2}} = 1 + \sqrt{2}$. $\overrightarrow{HC}$ is parallel to $\overrightarrow{AB}$ and hence

            $$
            \overrightarrow{HC} = (1 + \sqrt{2}) \vec{a}
            $$

            Note that

            $$
            \overrightarrow{BC} = \overrightarrow{BA} + \overrightarrow{AH} + \overrightarrow{HC} = -\vec{a} + \vec{b} + (1 + \sqrt{2})\vec{a} = \vec{b} + \sqrt{2}\vec{a}
            $$

            $FG$ is the side opposite $BC$ in the octagon, so $\overrightarrow{FG} = -\overrightarrow{BC} = -\vec{b} - \sqrt{2}\vec{a}$.

            To find $\overrightarrow{HG}$, observe that the octagon is symmetric about the axis $AE$. In particular, $AB$ is symmetric to $AH$ and $BC$ is symmetric to $HG$. Then we may simply switch $\overrightarrow{AB} = \vec{a}$ with $\overrightarrow{AH} = \vec{b}$ in the expression for $\overrightarrow{BC}$, to obtain an expression for $\overrightarrow{HG}$. Doing so,

            $$
            \overrightarrow{HG} = \vec{a} + \sqrt{2}\vec{b}
            $$

            Finally, since $CD$ is the side opposite $HG$ in the octagon,

            $$
            -\overrightarrow{CD} = \overrightarrow{GH} = -\vec{a} - \sqrt{2}\vec{b}
            $$

        b.  <!-- -->

            i.  ![Cube with vertices A,B,C,D,O,E,F,G; vectors OB, OA, OC drawn](../../../assets/cemc/calculus-and-vectors/fd2523bc-exercise8b.png) From the diagram,

                $$
                \begin{align*} \vec{a} &= \overrightarrow{OA} \newline &= \overrightarrow{OE} + \overrightarrow{EA} \newline &= \overrightarrow{OE} + \overrightarrow{OD} \newline &= \vec{i} + \vec{k} \newline \newline \vec{b} &= \overrightarrow{OB} \newline &= \overrightarrow{OF} + \overrightarrow{FB} \newline &= \overrightarrow{OE} + \overrightarrow{EF} + \overrightarrow{FB} \newline &= \overrightarrow{OE} + \overrightarrow{OG} + \overrightarrow{OD} \newline &= \vec{i} + \vec{j} + \vec{k} \newline \newline \vec{c} &= \overrightarrow{OC} \newline &= \overrightarrow{OG} + \overrightarrow{GC} \newline &= \overrightarrow{OG} + \overrightarrow{OD} \newline &= \vec{j} + \vec{k} \end{align*}
                $$

            ii. Suppose $\vec{b} = k_1\vec{a} + k_2\vec{c}$ for some constants $k_1, k_2$. Using the results from part i),

                $$
                \begin{align*} \vec{b} &= k_1\vec{a} + k_2\vec{c} \newline \vec{i} + \vec{j} + \vec{k} &= k_1 \left( \vec{i} + \vec{k} \right) + k_2 \left( \vec{j} + \vec{k} \right) \newline \vec{i} + \vec{j} + \vec{k} &= k_1 \vec{i} + k_2 \vec{j} + (k_1 + k_2) \vec{k} \newline \end{align*}
                $$

                Since $\vec{i}, \vec{j}, \vec{k}$ form a basis, the coefficients must be equal on both sides (otherwise, it would not be a unique linear combination). Then $k_1 = 1, k_2 = 1, k_1 + k_2 = 1$, which is absurd. Therefore, $\vec{b}$ cannot be written as a linear combination of $\vec{a}$ and $\vec{b}$.

            iii. From part i), we have the system

                $$
                \begin{align} \vec{a} &= \vec{i} + \vec{k} \newline \vec{b} &= \vec{i} + \vec{j} + \vec{k} \newline \vec{c} &= \vec{j} + \vec{k} \end{align}
                $$

                Adding $(1)$ to $(2)$ and then subtracting $(3)$ gives

                $$
                \vec{k} = \vec{a} - \vec{b} + \vec{c} \tag{4}
                $$

                Substituting $(4)$ into $(1)$ gives $\vec{i} = \vec{b} - \vec{c}$; substituting $(4)$ into $(3)$ gives $\vec{j} = \vec{b} - \vec{a}$.

            iv. &nbsp;

                $$
                \begin{align*} \overrightarrow{AG} &= \overrightarrow{AE} + \overrightarrow{EG} \newline &= -\overrightarrow{OD} + \overrightarrow{EF} + \overrightarrow{FG} \newline &= -\vec{k} + \overrightarrow{OG} - \overrightarrow{OE} \newline &= -\vec{k} + \vec{j} - \vec{i} \newline &= \vec{j} - \vec{k} - \vec{i} \newline \end{align*}
                $$

            v.  &nbsp;

                $$
                \begin{align*} \overrightarrow{AG} &= \vec{j} - \vec{k} - \vec{i} \newline &= \left( \vec{b} - \vec{a} \right) - \left( \vec{a} - \vec{b} + \vec{c} \right) - \left( \vec{b} - \vec{c} \right) \newline &= \vec{b} - 2\vec{a} \end{align*}
                $$

    7.  There is no solution provided for this question.
