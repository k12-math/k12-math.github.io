---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/42/142/assignments/1135"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Enrichment

## Matrices

### Matrices

In this unit, we considered solving a system of linear equations algebraically using the methods of substitution or elimination. Mathematicians also use matrices to solve systems of equations.

#### A Matrix

A matrix (plural: matrices) is a rectangular array with rows and columns.

In math a matrix is comprised of numbers and/or variables.

The matrix $\begin{bmatrix} 1&3 & 2\\ 9&7& 5 \end{bmatrix}$ is a $2\times 3$ matrix with two rows (horizontal) and three columns (vertical); we always refer to the number of rows in a matrix before the number of columns.

#### Row Operations with a Matrix

We can use a matrix to solve linear systems, but first we will need to understand matrix row operations.

To begin, we will note that it is important to communicate what operations are being done to a matrix and so we use letters and symbols to help make the communication efficient.

When completing row operations in a matrix we typically denote each row as $R_n$ where $n$ represents the row number.

In our matrix $\begin{bmatrix} 1&3 & 2\\ 9&7& 5 \end{bmatrix}$, we have $R_1$ as the top row and $R_2$ as the bottom row.

Next there are only certain operations that are allowed on matrices. All of these operations can be achieved by some combination of the following:

<!-- -->

-   switching rows

    <!-- -->

    -   If we switch Row 1 and Row 2 in our matrix, we write $R_1\leftrightarrow R_2$ to communicate that we have completed this operation.

-   multiplying or dividing a row by a nonzero constant

    <!-- -->

    -   If we multiply Row 2 by $3$, we write $R_2\rightarrow 3R_2$ to communicate this operation.

-   adding a multiple of a row to/from another.

    <!-- -->

    -   If we add Row 1 to Row 2, we write $R_2\rightarrow R_2+R_1$ to communicate this operation.

#### Reduced Row Echelon Form

One way to solve a linear system using a matrix is to change the matrix to **reduced row echelon form**. A matrix is said to be in reduced row echelon form when it satisfies these conditions:

<!-- -->

1.  Every row which has a nonzero entry is above every row consisting entirely of zeroes.
2.  If there are nonzero entries in a row, the leftmost nonzero entry is $1$. Such an entry is called a leading $1$.
3.  The leading $1$ in any row must be to the right of the leading $1$ in any row above it.
4.  Every leading $1$ is the only nonzero entry in its column.

Using the allowed operations we can work from an original matrix to reduced row echelon form.

When we use a matrix to solve a system and the matrix is in reduced row echelon form, we can easily identify the value(s) of our unknown(s) as we will show below.

#### Solving a Linear System Using Matrices

Let's consider an example from within the lesson on solving linear systems algebraically.

We are given two equations:

$$
\begin{align*} 2x+9y&=100 \tag{1}\\ 15x-4y&=35 \tag{2} \end{align*}
$$

To set up our original **augmented** matrix, the coefficients for $x$ go in the first column, the coefficients for $y$ in the second column and the answer in the third column. This gives us the matrix

$\left[ \begin{array} {cc|c} 2 & 9 & 100\\ 15 & -4 & 35\end{array} \right]$

Notice that we use a vertical line to separate the first and second columns (the columns with the variable coefficients) from the third column (the column with the answers).

Now we work with matrix row operations to to put this matrix into reduced row echelon form.

$\left[ \begin{array} {cc|c} 2 & 9 & 100\\ 15 & -4 & 35\end{array} \right]$

$R_1 \rightarrow 4R_1$

$R_2\rightarrow 9R_2$

$\left[ \begin{array} {cc|c} 8 & 36 & 400\\ 135 & -36 & 315 \end{array} \right]$

$R_2\rightarrow R_1+R_2$

$\left[ \begin{array} {cc|c} 8 & 36 & 400\\ 143 & 0 & 715 \end{array} \right]$

$R_2\rightarrow R_2\div 143$

$\left[ \begin{array} {cc|c} 8 & 36 & 400\\ 1 & 0 & 5 \end{array} \right]$

$R_1\rightarrow R_1+(-8)R_2$

$\left[ \begin{array} {cc|c} 0 & 36 & 360\\ 1 & 0 & 5 \end{array} \right]$

$R_1\rightarrow R_1 \div 36$

$\left[ \begin{array} {cc|c} 0 & 1 & 10\\ 1 & 0 & 5 \end{array} \right]$

$R_1 \leftrightarrow R_2$

$\left[ \begin{array} {cc|c} 1 & 0 & 5\\0 & 1 & 10 \end{array} \right]$

The final matrix is now in reduced row echelon form.

We can rewrite the system of equations from this final matrix as:

$$
\begin{align*} 1x+0y&=5 \\ 0x+1y&=10 \end{align*}
$$

**OR**

$$
\begin{align*} x&=5 \\ y&=10 \end{align*}
$$

We can see that using the matrix operations gives us the same solution that we saw within the lesson.

## Exercises

1.  *This is Problem 1c from the 2002 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Lines are concurrent if they each pass through the same point. The lines $y=2x+3$, $y=8x+15$, and $y=5x+b$ are concurrent. What is the value of $b$?

2.  *This is Problem 2b from the 2005 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    If $a$, $b$, and $c$ are numbers such that $-3b+7c=-10$, $b-2c=3$, and $a+2b-5c=13$, what is the value of $a$?

3.  *This is Problem 19 from the 2017 [Fermat Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    A point is equidistant from the coordinate axes if the vertical distance from the point to the $x$-axis is equal to the horizontal distance from the point to the $y$-axis. The point of intersection of the vertical line $x=a$ with the line with equation $3x+8y=24$ is equidistant from the coordinate axes. What is the sum of all possible values of $a$?

4.  *This is Problem 18 from the 2009 [Cayley Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    A line with slope equal to $1$ and a line with slope equal to $2$ intersect at the point $P(1,6)$, as shown. Determine the area of $\triangle PQR$.

    ![Q and R lie on the negative x-axis where Q is farther than R from the origin. Lines are drawn through QP and RP. That is, the line through RP is steeper than the line passing through QP.](../../../assets/cemc/linear-relations-and-analytic-geometry/49122ac7-Q4.svg)

5.  *This is Problem 12 from the 2004 [Cayley Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    In the magic square, the sum of the three numbers in any row, column, or diagonal is the same. Determine the sum of the three numbers in any row.

    ![In the 3 by 3 grid, the top row has values 2x, 3, and 2. In the second row, the only given value is negative 3 in the last columns. In the third row, the first two columns contain 0 and x respectively.](../../../assets/cemc/linear-relations-and-analytic-geometry/ab79e560-Q6.svg)

6.  *This is Problem 3 from the 2010 [Galois Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    <!-- -->

    a.  Solve the system of equations algebraically for $(x,y)$: $x+y=42$ and $x-y=10$.
    b.  Suppose that $p$ is an even integer and that $q$ is an odd integer. Explain why the system of equations $x+y=p$ and $x-y=q$ has no positive integer solutions $(x,y)$.
    c.  Determine all pairs of positive integers $(x,y)$ that satisfy the equation $x^2-y^2=420$.

7.  After reading the Matrices page try to solve each system of equations by completing matrix operations so your final matrix is in reduced row echelon form.

    <!-- -->

    a.  &nbsp;

        $$
        \begin{align*} x-2y&=4 \tag{1}\\ 2x+y&=3 \tag{2} \end{align*}
        $$

    b.  &nbsp;

        $$
        \begin{align*} 5x-2y&=24 \tag{1}\\ 2x+y&=15 \tag{2} \end{align*}
        $$

    c.  &nbsp;

        $$
        \begin{align*} 3x+2y&=-2 \tag{1}\\ 5x-3y&=-73 \tag{2} \end{align*}
        $$

??? success "Answers"

    1.  The value of $b$ is $9$.

    2.  The value of $a$ is $6$.

    3.  The sum of the values of $a$ is $-\dfrac{144}{55}$.

    4.  The area of $\triangle PQR$ is $9$ square units.

    5.  The sum of the three numbers in any row is $3$.

    6.  <!-- -->

        a.  The solution to the system of equations is $(x,y)=(26,16)$.

        b.  Because $x=\dfrac{p+q}{2}$ is an odd integer divided by two, it will never be an integer.

            Therefore, the system of equations has no positive integer solutions.

        c.  The pairs of positive integers $(x,y)$ that satisfy $x^2-y^2=420$ are $(106,104)$, $(38,32)$, $(26,16)$, and $(22,8)$.

    7.  <!-- -->

        a.  $x=2$ and $y=-1$
        b.  $x=6$ and $y=3$
        c.  $x=-8$ and $y=11$

??? success "Solutions"

    1.  We first determine the point of intersection of lines $y=2x+3$ and $y=8x+15$, and then substitute this point into the line $y=5x+b$, since it lies on all three lines.

        Using substitution, we set the first two equations equal to each other and solve.

        $\begin{aligned} 2x+3&=8x+15\\ -12&=6x\\ x&=-2 \end{aligned}$

        Substituting $x=-2$ into the first equation, we obtain $y=2(-2)+3=-1$, so the point of intersection is $(-2,-1)$, which must lie on the third line.

        Thus,

        $\begin{aligned} -1&=5(-2)+b\\ b&=9 \end{aligned}$

        Therefore, the value of $b$ is $9$.

    2.  **Approach 1**

        Adding the three equations together, we obtain:

        $$
        \begin{align*} a+2b-5c&=13 \tag{1}\\ -3b+7c&=-10\tag{2}\\ b-2c&=3\tag{3}\\ \hline a&=6 \end{align*}
        $$

        Therefore, $a=6$.

        **Approach 2**

        Multiplying $b-2c=3$ by $3$, we obtain $3b-6c=9$.

        Adding the new equation to $-3b+7c=-10$, we obtain $c=-1$.

        Substituting this back into $b-2c=3$, we obtain $b=3+2c=1$.

        Substituting into $a+2b-5c=13$, we get

        $$
        a=-2b+5c+13=-2-5+13=6
        $$

    3.  If $a\gt0$, the distance from the vertical line with equation $x=a$ to the $y$-axis is $a$.

        If $a\lt0$, the distance from the vertical line with equation $x=a$ to the $y$-axis is $-a$.

        In each case, there are exactly two points on the vertical line with equation $x=a$ that are also a distance of $a$ or $-a$ (as appropriate) from the $x$-axis: $(a,a)$ and $(a,-a)$. These points lie on the horizontal lines with equations $y=a$ and $y=-a$, respectively.

        (If $a=0$, the line $x=a$ coincides with the $y$-axis and the unique point on this line that is equidistant from the coordinate axes is the origin $(0,0)$ which does not lie on the line with equation $3x+8y=24$).

        If the point $(a,a)$ lies on the line $3x+8y=24$, then $3a+8a=24$, or $a=\dfrac{24}{11}$.

        If the point $(a,-a)$ lies on the line $3x+8y=24$, then $3a+8(-a)=24$ or $a=-\dfrac{24}{5}$.

        The sum of these values of $a$ is $\dfrac{24}{11}+\left(-\dfrac{24}{5}\right)=\dfrac{120-264}{55}=-\dfrac{144}{55}$.

    4.  **Approach 1**

        The slope of line segment $QP$ is $1$. Using $m=1$ and the point $P(1,6)$, we can determine the $y$-intercept of the line that lies on the line segment $QP$ so we can write the equation of the line in the form $y=mx+b$.

        $\begin{aligned} y&=mx+b\\ 6&=(1)(1)+b\\ 5&=b \end{aligned}$

        Therefore, the equation of the line is $y=x+5$.

        Using this equation we can solve for the $x$-intercept or the $x$-coordinate of $Q$ by substituting $y=0$ and solving for $x$.

        $\begin{aligned} y&=x+5\\ 0&=x+5\\ -5&=x \end{aligned}$

        The slope of line segment $RP$ is $2$. Using $m=2$ and the point $P(1,6)$, we can determine the $y$-intercept of the line that lies on the line segment $RP$ so we can write the equation of the line in the form $y=mx+b$.

        $\begin{aligned} y&=mx+b\\ 6&=(2)(1)+b\\ 4&=b \end{aligned}$

        Therefore the equation of the line is $y=2x+4$.

        Using this equation, we can solve for the $x$-intercept or the $x$-coordinate of $R$ by substituting $y=0$ and solving for $x$.

        $\begin{aligned} y&=2x+4\\ 0&=2x+4\\ -2&=b \end{aligned}$

        Therefore, $QR=-2-(-5)=3$ and $P$ is $6$ units above the $x$-axis.

        Thus, treating $QR$ as the base of $\triangle PQR$, we find that its area is $\dfrac{1}{2}(3)(6)=9$ square units.

        **Approach 2**

        The slope of line segment $QP$ is $1$. Since the "rise" of $QP$ is $6$ units, then the "run" of $QP$ should also be $6$ units. Therefore, $Q$ is $6$ units horizontally to the left of $P$, and so has coordinates $(-5,0)$.

        The slope of line segment $RP$ is $2$. Since the rise of $RP$ is $6$ units, then the run of $RP$ is $\dfrac{1}{2}(6)=3$ units. Therefore, $R$ is $3$ units horizontally to the left of $P$, and so has coordinates $(-2,0)$.

        Therefore, $QR=-2-(-5)=3$ and $P$ is $6$ units above the $x$-axis.

        Thus, treating $QR$ as the base of $\triangle PQR$, we find that its area is $\dfrac{1}{2}(3)(6)=9$ square units.

    5.  The sum of the numbers in the first row is $2x+5$, so the sum of the numbers in any row, column, or diagonal is also $2x+5$.

        Using the above information and assigning the variable $y$ to the bottom right corner of the magic square gives us the following equations:

        $2-3+y=2x+5$ or $y=2x+6$ and $0+x+y=2x+5$ or $y=x+5$.

        Setting these two equations equal to each other, we get $2x+6=x+5$, which gives us $x=-1$.

        Substituting $x=-1$ into $2x+5$, we get that the sum of the three numbers in any row is $3$.

    6.  <!-- -->

        a.  We will solve the system of equations by the method of elimination.

            Adding the first equation to the second, we get $2x=52$, and so $x=26$.

            Substituting $x=26$ into the first equation, we get $26+y=42$, and so $y=16$.

            The solution to the system of equations is $(x,y)=(26,16)$.

        b.  We proceed as in part a) by solving the system of equations by the method of elimination.

            Adding the first equation to the second, we get $2x=p+q$, and so $x=\dfrac{p+q}{2}$.

            We are given that $p$ is an even integer and that $q$ is an odd integer.

            The sum of an even integer and an odd integer is always and odd integer.

            Thus, $x=\dfrac{p+q}{2}$ is an odd integer divided by two, which is never an integer.

            Therefore, the system of equations has no positive integer solutions.

        c.  The left side of the equation $x^2-y^2$, is a difference of squares.

            Factoring $x^2-y^2$, then the equation $x^2-y^2=420$ becomes $(x+y)(x-y)=420$.

            Since $x$ and $y$ are positive integers, then $x+y$ is a positive integer.

            Since $(x+y)(x-y)=420$ and $x+y$ is a positive integer, then $x-y$ is a positive integer.

            Since $x$ and $y$ are positive integers, then $x+y\gt x-y$.

            Thus, we are searching for pairs of positive integers whose product is equal to $420$.

            We list all of the possibilities below where $x+y \gt x-y$:

            | $x+y$ | $x-y$ | $(x+y)(x-y)$ |
            | --- | --- | --- |
            | $420$ | $1$ | $420$ |
            | $210$ | $2$ | $420$ |
            | $140$ | $3$ | $420$ |
            | $105$ | $4$ | $420$ |
            | $84$ | $5$ | $420$ |
            | $70$ | $6$ | $420$ |
            | $60$ | $7$ | $420$ |
            | $42$ | $10$ | $420$ |
            | $35$ | $12$ | $420$ |
            | $30$ | $14$ | $420$ |
            | $28$ | $15$ | $420$ |
            | $21$ | $20$ | $420$ |

            Each of the pairs of factors listed above determines a system of equations.

            For example the first pair, $420$ and $1$, gives the system of equations:

            $\begin{aligned} x+y&=420\\ x-y&=1 \end{aligned}$

            From part b), we know that for positive integer solutions $(x,y)$ of this system of equations to exist, we either need both factors to be odd or both factors to be even.

            Thus, we may eliminate the pairs of factors that have different parity (one factor is odd and the other factor is even) from our table above.

            The following possibilities remain:

            | $x+y$ | $x-y$ | $(x+y)(x-y)$ |
            | --- | --- | --- |
            | $210$ | $2$ | $420$ |
            | $70$ | $6$ | $420$ |
            | $42$ | $10$ | $420$ |
            | $30$ | $14$ | $420$ |

            We also know from part b) that to determine $x$ for each of the $4$ systems of equations generated by the table above, we add the two factors and then divide the sum by $2$.

            The value of $y$ is then determined by substituting $x$ back into either equation.

            We complete the solutions in the table below:

            | $x+y$ | $x-y$ | $(x+y)(x-y)$ | $2x$ | $x$ | $y$ |
            | --- | --- | --- | --- | --- | --- |
            | $210$ | $2$ | $420$ | $212$ | $106$ | $104$ |
            | $70$ | $6$ | $420$ | $76$ | $38$ | $32$ |
            | $42$ | $10$ | $420$ | $52$ | $26$ | $16$ |
            | $30$ | $14$ | $420$ | $44$ | $22$ | $8$ |

            Therefore, the pairs of positive integers $(x,y)$ that satisfy $x^2-y^2=420$ are $(106,104)$, $(38,32)$, $(26,16)$, and $(22,8)$.

    7.  <!-- -->

        a.  We use row operations to solve.

            $\left[ \begin{array} {cc|c} 1 & -2 & 4\\ 2 & 1 & 3 \end{array} \right]$

            $R_2\rightarrow R_2-2R_1$

            $\left[ \begin{array} {cc|c} 1 & -2 & 4\\ 0 & 5 & -5 \end{array} \right]$

            $R_2\rightarrow R_2\div5$

            $\left[ \begin{array} {cc|c} 1 & -2 & 4\\ 0 & 1 & -1 \end{array} \right]$

            $R_1\rightarrow R_1+2R_2$

            $\left[ \begin{array} {cc|c} 1 & 0 & 2\\ 0 & 1 & -1 \end{array} \right]$

            Therefore, $x=2$ and $y=-1$.

        b.  We use row operations to solve.

            $\left[ \begin{array} {cc|c} 5 & -2 & 24\\ 2 & 1 & 15 \end{array} \right]$

            $R_1\rightarrow R_1+2R_2$

            $\left[ \begin{array} {cc|c} 9 & 0 & 54\\ 2 & 1 & 15 \end{array} \right]$

            $R_1\rightarrow R_1\div 9$

            $\left[ \begin{array} {cc|c} 1 & 0 & 6\\ 2 & 1 & 15 \end{array} \right]$

            $R_2\rightarrow R_2-2R_1$

            $\left[ \begin{array} {cc|c} 1 & 0 & 6\\ 0 & 1 & 3 \end{array} \right]$

            Therefore, $x=6$ and $y=3$.

        c.  We use row operations to solve.

            $\left[ \begin{array} {cc|c} 3 & 2 & -2\\ 5 & -3 & -73 \end{array} \right]$

            $R_1 \rightarrow 3R_1$

            $R_2\rightarrow 2R_2$

            $\left[ \begin{array} {cc|c} 9 & 6 & -6\\ 10 & -6 & -146 \end{array} \right]$

            $R_1\rightarrow R_1+R_2$

            $\left[ \begin{array} {cc|c} 19 & 0 & -152\\ 10 & -6 & -146 \end{array} \right]$

            $R_1\rightarrow R_1\div 19$

            $\left[ \begin{array} {cc|c} 1 & 0 & -8\\ 10 & -6 & -146 \end{array} \right]$

            $R_2\rightarrow R_2-10R_1$

            $\left[ \begin{array} {cc|c} 1 & 0 & -8\\ 0 & -6 & -66 \end{array} \right]$

            $R_2\rightarrow R_2 \div -6$

            $\left[ \begin{array} {cc|c} 1 & 0 & -8\\ 0 & 1 & 11 \end{array} \right]$

            Therefore, $x=-8$ and $y=11$.
