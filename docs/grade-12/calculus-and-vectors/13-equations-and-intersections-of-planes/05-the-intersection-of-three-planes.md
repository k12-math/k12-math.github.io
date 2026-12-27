---
title: "The Intersection of Three Planes"
source: "https://courseware.cemc.uwaterloo.ca/11/31/assignments/181"
course: "Calculus and Vectors"
---

# The Intersection of Three Planes

## Lesson Part 1

### Introduction

Thus far, we have discussed the possible ways that two lines, a line and a plane, and two planes can intersect one another in $3$-space. Over the next two modules, we are going to look at the different ways that three planes can intersect in $\mathbb{R}^3$.

### Examples

#### Example 1

Find all points of intersection of the following three planes:

$$
\begin{align} x + 2y - 4z &= 3 \\ -2x + y + 3z &= 4\\ 4x - 3y - z &= -2 \end{align}
$$

??? success "Solution"

    As we have done previously, we might begin with a quick look at the three normal vectors, $\vec{n_1}=(1,2,-4), \vec{n_2}=(-2,1,3)$, and $\vec{n_3}=(4,-3,-1)$. Again, we just pulled those directly from the coefficients of the scalar equation. Since no normal vector is parallel to another, we conclude that these three planes are non-parallel.

    The approach we will take to finding points of intersection, is to eliminate variables until we can solve for one variable, and then substitute this value back into the previous equations to solve for the other two. This is known as back substitution.

    First, we will attempt to eliminate the variable $x$ by adding $2$ times equation $(1)$ to equation $(2)$. This gives

    $$
    \begin{align} 2 \times ~ (x+2y-4z&=3) \nonumber\\ + ~ (-2x+y+3z&=4) \nonumber\\ \hline 5y-5z&=10 \end{align}
    $$

    So we eliminated $x$. We're left with an equation in two variables, $y$ and $z$. We know that to solve for two variables, we need two equations, so now we use equations $(1)$ and $(3)$ to eliminate $x$ again to produce another equation in $y$ and $z$.

    Adding $-4$ times $(1)$ to $(3)$, we get

    $$
    \begin{align} -4 \times ~ (x+2y-4z&=3) \nonumber \\ + ~ (4x-3y-z&=-2) \nonumber \\ \hline -11y+15z&=-14 \end{align}
    $$

    So now we have two equations and two unknowns. Again, we can eliminate one of the two variables to find the solution to this system.

    We now use equations $(4)$ and $(5)$ to eliminate $y$ and solve for $z$. The solution we obtain for $z$ will satisfy both equations $(4)$ and $(5)$, and thus satisfy equations $(1)$, $(2)$, and $(3)$.

    Adding $11$ times $(4)$ to $5$ times $(5)$, we get

    $$
    \begin{align*} 11 \times ~ (5y-5z&=10) \\ + ~ 5 \times ~ (-11y+15z&=-14) \\ \hline 20z&=40 \end{align*}
    $$

    Solving, we get $z = 2$.

    We back substitute $z=2$ into equation $(5)$ (or we could have used $(4)$), to get

    $$
    \begin{align*} -11y+15z &= -14 \\ -11y + 15(2) &= -14 \\ -11y &= -44 \\ \therefore y &= 4 \end{align*}
    $$

    So $z=2$ and $y=4$. Substitute $y = 4, z = 2$ into any of $(1)$, $(2)$, or $(3)$ to solve for $x$. Choosing $(1)$, we get

    $$
    \begin{align*}x+2y-4z&= 3 \\x+2(4)-4(2) &= 3 \\\therefore x &= 3\end{align*}
    $$

    Therefore, the solution to this system of three equations is $(x, y, z) = (3, 4, 2)$, a point. This can be geometrically interpreted as three planes intersecting in a single point.

    ![](../../../assets/cemc/calculus-and-vectors/90111453-int_3.png)

    Algebraically, we can verify that this point does indeed satisfy the original three equations. This is probably something that you should do, a check for yourself, if you will. That is, even though we performed various operations on the original three equations, we still obtained a solution satisfying the original three equations.

## Lesson Part 2

### Introduction to Matrices

Mathematicians often develop new notation and ideas to help ease complicated calculations or procedures. In the previous example (involving a linear system with multiple variables), the process of solving the system is simplified by using a matrix to help organize and eliminate variables efficiently.

Informally, a matrix (the plural form is matrices) is an array of $m$ rows $\times$ $n$ columns.

For example,

$$
\begin{equation*}A = \left[ \begin{array}{rrr}1 & -2 & -\frac{2}{5} \\\frac{7}{2} & -24 & 2\end{array} \right]\end{equation*}
$$

is a $2 \times 3$ matrix since it has $2$ rows and $3$ columns. We often use a single, capital letter to represent a matrix, such as $A$ in our example. Further, $A_{ij}$ is the notation used to reference the element in the $i^{\text{th}}$ row and $j^{\text{th}}$ column of matrix $A$. In this example, $A_{21} = \frac{7}{2}$.

To translate a system of linear equations into matrix form, we write the coefficients and the constant terms of the linear equations as elements in the corresponding locations in the matrix. From our first example earlier,

$$
\begin{align*}\LARGE {\color{BrickRed}1}x \ {\color{NavyBlue}+\ 2}y \ {\color{Mulberry} - \ 4}z & \LARGE ~= 3 \\ \LARGE{\color{BrickRed}-2}x \ {\color{NavyBlue}+\ 1}y \ {\color{Mulberry}+\ 3}z &\LARGE ~= 4\\ \LARGE {\color{BrickRed} 4}x \ {\color{NavyBlue}-\ 3}y \ {\color{Mulberry}-1}z & \LARGE ~= -2 \end{align*}
$$

becomes

$$
\begin{equation*}\LARGE \left[ \begin{array}{rrr | r}{\color{BrickRed}1} & {\color{NavyBlue}2} & {\color{Mulberry}-4} & 3 \\{\color{BrickRed}-2} &{\color{NavyBlue}1} & {\color{Mulberry}3} & 4\\{\color{BrickRed}4} &{\color{NavyBlue}-3} & {\color{Mulberry}-1} & -2\end{array} \right]\end{equation*}
$$

Note that the matrix has a final column separated by a vertical line, which corresponds to the equal sign in the system of equations.

Such a matrix that includes the constant terms is known as an augmented matrix, and the elements in the matrix to the left of the vertical line form the coefficient matrix.

#### Gaussian Elimination

The benefit of using matrices becomes obvious when solving linear systems using a process known as Gaussian elimination. In Gaussian elimination (named after the mathematician Gauss), the aim is to transform a system of equations in augmented matrix form, such as

$$
\begin{equation*}A = \left[ \begin{array}{rrr | r}1 & 2 & -4 & 3 \\-2 & 1 & 3 & 4\\4 & -3 & -1 & -2\\\end{array} \right]\end{equation*}
$$

into another augmented matrix of the form

$$
\begin{equation*}D = \left[ \begin{array}{rrr | r}a & b & c & d\\0 & e & f & g \\0 & 0 & h & i\end{array} \right]\end{equation*}
$$

where $D$ is known as a matrix in row echelon form.

A matrix is said to be in row echelon form if

<!-- -->

-   all non-zero rows (rows with at least one non-zero element) are above any rows of all zeros, and
-   the leading coefficient (the first non-zero element from the left) of a non-zero row is always strictly to the right of the leading coefficient of the row above it.

Those two points are a little bit difficult to follow. It's easier if we attempt row echelon form and put these two points into practice.

$$
\begin{equation*}D = \left[ \begin{array}{rrr | r} {\color{NavyBlue}a} & b & c & d\\{\color{BrickRed}0} & {\color{NavyBlue}e} & f & g \\{\color{BrickRed}0} & {\color{BrickRed}0} & {\color{NavyBlue}h} & i\end{array} \right]\end{equation*}
$$

In the example of a $3\times 4$ matrix, we are attempting to transform the elements lying below the main diagonal to zeros.

The main diagonal of an $m \times n$ matrix $A$ $(m\leq n)$, is formed by the entries $A_{ii}$ for $1 \leq i \leq m$.

For example, the entries $D_{11}=a$, $D_{22}=e$, and $D_{33}=h$ form the main diagonal of matrix $D$. So we are attempting to have all of the elements below that main diagonal equal to $0$, as is shown in matrix $D$. How do we do that? Well, we use what are called row operations.

## Lesson Part 3

### Introduction to Matrices

#### Row Operations

To transform the original augmented matrix into row echelon form, we perform row operations. Possible row operations are as follows:

<!-- -->

-   Multiplying each entry in one row by a (non-zero) scalar
-   Adding (or subtracting) one row to (from) another
-   A combination of the above two row operations
-   Interchanging rows

Note that these row operations are identical to the operations permitted when solving systems of linear equations using the method of elimination.

When applied, each row operation creates an equivalent system of equations. When an equivalent system is created, the solution to each set of equations remains the same.

Let us consider solving the system of linear equations from Example 1 again, this time using matrices. We will perform the necessary row operations until the matrix is in row echelon form by following the same steps used when solving the system by the method of elimination.

$$
\begin{align*} x + 2y - 4z &= 3 & (1)\\ -2x + y + 3z &= 4 & (2)\\ 4x - 3y - z &= -2 & (3) \end{align*}
$$

$$
\begin{equation*} \left[ \begin{array}{rrr | r}1 & 2 & -4 & 3 \\-2 & 1 & 3 & 4\\4 & -3 & -1 & -2\\\end{array} \right]\end{equation*}
$$

So the one thing that we're going to do slightly differently than the first time we did this is we're actually going to replace equations once we have conducted the row operation. So let's have a look at what I mean. I want to eliminate the variable $x$. You recall what we did when we first solved this by the method of elimination? We eliminated $x$ and we got two equations in $y$ and $z$. We took two times $(1)$ and we added it to $(2)$. I'm going to replace $(2)$ with this new equation. So when I perform to perform this row operation, I get

$$
\begin{align*} x + 2y - 4z &= 3 \\ 2\times (1)+(2) \rightarrow ~ 0x + 5y - 5z &= 10 \\ 4x - 3y - z &= -2 \end{align*}
$$

So equivalently looking at the original matrix (the augmented matrix), I want to eliminate the variable $x$ which means I want a $0$ in the second row, first column. So I multiply row one, $R_1$, by $2$ and I add it to row two, $R_2$

$$
\begin{array}{r} 2\times R_1+R_2 \rightarrow \end{array} \left[ \begin{array}{rrr | r}1 & 2 & -4 & 3 \\0 & 5 & -5 & 10\\4 & -3 & -1 & -2\\\end{array} \right]
$$

Let's go on and look at the next operation

$$
\begin{align*} x + 2y - 4z &= 3 \\ 0x + 5y - 5z &= 10 \\ -4\times (1)+(3) \rightarrow 0x - 11y + 15z &= -14 \end{align*}
$$

What do we want to do? Remember we're trying to get $0$ below the main diagonal. Why would we do that? Well, think about getting a $0$ below the $0$ that we just got in the previous matrix. In the third row, first column, there is a $4$ (that represents $4x$ in the equation). We would like that $4$ to be a $0$. That is, we would like to eliminate that $x$ term. How do we do that? Well, if we take $-4$ times $R_1$ and add it to $R_3$ and replace $R_3$ with this result, then I get a $0$ in that location

$$
\begin{array}{r} \\ \\ -4\times R_1+R_3 \rightarrow \end{array} \left[ \begin{array}{rrr | r}1 & 2 & -4 & 3 \\0 & 5 & -5 & 10\\0 & -11 & 15 & -14\\\end{array} \right]
$$

The third row represents the equation $0x-11y+15=-14$. If you look all the way back to Example 1 when we first solved this system, these two new equations, $5y-5z=10$ and $-11y+15z=-14$, are exactly the two equations that we got when we solved this by the method of elimination the first time. That is, we eliminated the variable $x$.

What's next? Well, if you recall, next we wanted to eliminate the variable $y$.

$$
\begin{align*} x + 2y - 4z &= 3 \\ 0x + 5y - 5z &= 10 \\ 11\times (2)+5\times (3) \rightarrow 0x + 0y + 20z &= 40 \end{align*}
$$

So look to the matrix again. In the second row, second column, the coefficient is $5$ (representing $5y$). In the third row, second column, the coefficient is $-11$. I want that $-11$ to be $0$. Recall I'm trying to get $0$'s below the main diagonal. So if I take $11$ times $R_2$ and add it to $5$ times $R_3$, then I get $55y-55y=0y$, and I eliminate the variable $y$. The coefficient for $z$ becomes $20$ and the constant term is equal to $40$.

$$
\begin{array}{r} \\ \\ 11\times R_2+5\times R_3 \rightarrow \end{array} \left[ \begin{array}{rrr | r}1 & 2 & -4 & 3 \\0 & 5 & -5 & 10\\0 & 0 & 20 & 40\\\end{array} \right]
$$

This matrix is now in row echelon form. It's probably worth noting right now that row echelon form is not unique. That is, if I had chosen to do row operations in a different way, I could have ended up with a matrix in row echelon form that did not look identical to this one, but would give the exact same solution that this matrix will give us.

So looking at the equations now that correspond to each of the rows of the matrix, we have from $R_1$ the coefficients $1, 2, -4$, and the constant $3$. That gives to us the equation $x + 2y - 4z=3$. $R_2$ gives us $5y - 5z= 10$. In the final row in which we've eliminated $x$ and $y$, we end up with $20 z = 40$. Considering the equations, we can now solve for the three variables by back substitution.

$$
\begin{align}x + 2y - 4z &= 3 \tag{1}\\\phantom{0x +} 5y - 5z &= 10 \tag{2} \\\phantom{0x + 0y +} 20z &= 40 \tag{3}\end{align}
$$

From $(3)$, we get $z = 2$.

Substituting $z=2$ into $(2)$, we get $y = 4$.

Finally, substituting $y = 4, z = 2$ into $(1)$, we obtain $x = 3$.

Therefore the solution is $(3, 4, 2)$, as we previously determined in Example 1. That is, the three planes intersect in a single point $(3, 4, 2)$.

## Lesson Part 4

### Examples

#### Example 2

Use Gaussian elimination to determine all points of intersection of the following three planes:

$$
\begin{align}3x -12y -6z &= -9 \tag{1}\\-4x + y +3z &= 1 \tag{2} \\-x + 4y + 2z &= 2 \tag{3} \end{align}
$$

??? success "Solution"

    So the first thing we do is we take the system of equations, and we place it into augmented matrix form as follows:

    $$
    \left[ \begin{array}{rrr | r}3 & -12 & -6 & -9\\-4 & 1 & 3 & 1\\-1 & 4 & 2 & 2\\\end{array} \right]
    $$

    Next thing we want to do is we want to get zeros below the main diagonal. So again, the first location that I will focus on is row 2, column 1 ($-4$) - I want that to be a $0$. So what do we have to do to get a $0$ where that $-4$ is?

    Well, if I take $4 \times R_1 \left[\begin{array}{rrr | r}3 & -12 & -6 & -9 \end{array}\right]$, and I add it to $3 \times R_2 \left[\begin{array}{rrr | r}-4 & 1 & 3 & 1 \end{array}\right]$, then I will get a $0$ for the coefficient of my $x$ term. I'm going to take that result, and I'm going to replace row $2$ with it.

    $$
    \begin{array}{r} 4R_1+3R_2 \rightarrow \end{array}\left[ \begin{array}{rrr | r}3 & -12 & -6 & -9\\0 & -45 & -15 & -33\\-1 & 4 & 2 & 2\\\end{array} \right]
    $$

    Similarly, I now want the element in the third row, first column ($-1$) to be a $0$ next. If I take $R_1 \left[\begin{array}{rrr | r}3 & -12 & -6 & -9 \end{array}\right]$ in my original matrix and add it to $3\times R_3 \left[\begin{array}{rrr | r}-1 & 4 & 2 & 2\end{array}\right]$, and place that result into $R_3$, then I will have a $0$ in that location.

    $$
    \begin{array}{r} \\ \\ R_1+3R_3 \rightarrow \end{array}\left[ \begin{array}{rrr | r}3 & -12 & -6 & -9\\0 & -45 & -15 & -33\\0 & 0 & 0 & -3\\\end{array} \right]
    $$

    So we only had those two row operations to perform, and we have a matrix that's already in row echelon form. We have zeros below the main diagonal, and we've got that extra $0$ for free there. Have a look at the last row of this matrix. This row corresponds to the equation, $0x+0y+0z=-3$. So I've just written here, $0z=-3$. $0z=-3$? $0z$ never equals $-3$. There's no real value for $0$ such that $0z=-3$. So we conclude that this system of equations has no solution, and so the 3 even planes have no common points of intersection.

### Geometric Interpretation

Algebraically, there is only one interpretation of a system of three equations with no solution - there is no point which satisfies all three equations simultaneously. Recall that we call such a system of equations which has no solutions, inconsistent.

However, the algebraic interpretation does not give enough insight into the geometric interpretation. In fact, there are multiple possibilities with regards to the geometry of the planes when there is no algebraic solution.

So if we take a closer look at this example that we just did, Example 2, we had no solution.

$$
\begin{align*}(1) &&3x -12y -6z &= -9 \\ (2) && -4x + y +3z &= 1 \\ (3) && -x + 4y + 2z &= 2\end{align*}
$$

So we asked the question: what's happening with these 3 planes geometrically then? To visualize this geometrically, we note that equations $(1)$ and $(3)$ have normal vectors $\vec{n_1} = (3, -12, -6)$ and $\vec{n_3} = (-1, 4, 2)$, and so $\vec{n_1} = -3\vec{n_3}$. Thus, the planes described by $(1)$ and $(3)$ are parallel, but distinct since if we now look at the constants, $-9\neq -3(2)$. The normal vector of the second plane, $\vec{n_2} = (-4, 1, 3)$ is not parallel to either of these, so the second plane must intersect each of the other two planes in a line.

Before you look at the picture, can you visualise this? We have a pair of planes, which are parallel to one another but distinct, and then a third plane, which is not parallel to the other two planes.

Here's the picture of what it would look like - something like this, this type of orientation anyway.![](../../../assets/cemc/calculus-and-vectors/f21c1e43-noint_1.png)

## Lesson Part 5

### Closing Thoughts

In the next module, we will consider other possible ways that three planes can intersect, including those in which the solution contains a parameter. In this module, we considered only two of the eight distinct possible types of intersection. That is, in Example 1, we had three planes intersecting at a common point; in Example 2, we had a pair of parallel and distinct planes and a third plane that was not parallel. Can you visualize the other six? Can you draw the other six cases? I really want you to think about this right now, even attempt to draw as many other possibilities as you can before you have a look at the investigation. Within this investigation, you will have the opportunity to look at all eight different cases - the geometry of them, and also a little bit of what the matrix might look like in row echelon form.

### Check Your Understanding A

#### Question—Version 1

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|c} -1 & 2 & 1 & -4 \\ 0 & -3 & 3 & 6 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 1

b\) The 3 planes intersect in a line.

#### Feedback—Version 1

Observe that the row echelon form has exactly one row of zeros. Letting $z=t$, the second row gives $y=-2+t$ and from the first row we get $x=3 t$

Therefore, the intersection of these three planes is the line $x=3 t, y=-2+t$ and $z=t$.

#### Question—Version 2

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|c} -3 & 6 & 9 & -21 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 2

c\) The 3 planes intersect in a plane.

#### Feedback—Version 2

Observe that the row echelon form has exactly two rows of zeros. Letting $z=t, y=s$, the first row gives $x=7+2 s+3 t$.

Therefore, the intersection of these three planes is the plane $x=7+2 s+3 t, y=s, z=t$.

#### Question—Version 3

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|r} -2 & -3 & -1 & 10 \\ 0 & -3 & -3 & 12 \\ 0 & 0 & -3 & 9 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 3

a\) The 3 planes intersect in a single point.

#### Feedback—Version 3

From the row echelon form, we have three equations, and we can solve for the three variables by back substitution.

$$
\begin{align}\tag{1} -2 x-3 y-z &=10 \\\tag{2} -3 y-3 z &=12 \\\tag{3} -3 z &=9 \end{align}
$$

From $(3)$ we get $z=-3$.

Substituting $z=-3$ into $(2)$, we get $y=-1$.

Finally, substituting $y=-1$ and $z=-3$ into $(1)$ we obtain $x=-2$.

Therefore, the solution is $(-2,-1,-3)$, and the intersection of these three planes is a single point.

#### Question—Version 4

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|c} -6 & -9 & -5 & 44 \\ 0 & 0 & 0 & -3 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 4

d\) The 3 planes have no common intersection.

#### Feedback—Version 4

The second gives $0 x+0 y+0 z=-3$. This not possible for any values of $x, y$ and $z$, and thus, the system of equations has no solution.

Therefore, these three planes have no common intersection.

## Investigation

See the investigation in the side navigation.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 5: Check Your Understanding A | Question 01 |

## Review

### Question 01—Version 1

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|c} -1 & 2 & 1 & -4 \\ 0 & -3 & 3 & 6 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 1

b\) The 3 planes intersect in a line.

#### Feedback—Version 1

Observe that the row echelon form has exactly one row of zeros. Letting $z=t$, the second row gives $y=-2+t$ and from the first row we get $x=3 t$

Therefore, the intersection of these three planes is the line $x=3 t, y=-2+t$ and $z=t$.

### Question 01—Version 2

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|c} -3 & 6 & 9 & -21 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 2

c\) The 3 planes intersect in a plane.

#### Feedback—Version 2

Observe that the row echelon form has exactly two rows of zeros. Letting $z=t, y=s$, the first row gives $x=7+2 s+3 t$.

Therefore, the intersection of these three planes is the plane $x=7+2 s+3 t, y=s, z=t$.

### Question 01—Version 3

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|r} -2 & -3 & -1 & 10 \\ 0 & -3 & -3 & 12 \\ 0 & 0 & -3 & 9 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 3

a\) The 3 planes intersect in a single point.

#### Feedback—Version 3

From the row echelon form, we have three equations, and we can solve for the three variables by back substitution.

$$
\begin{align*}\tag{1} -2 x-3 y-z &=10 \\\tag{2} -3 y-3 z &=12 \\\tag{3} -3 z &=9 \end{align*}
$$

From $(3)$ we get $z=-3$.

Substituting $z=-3$ into $(2)$, we get $y=-1$.

Finally, substituting $y=-1$ and $z=-3$ into $(1)$ we obtain $x=-2$.

Therefore, the solution is $(-2,-1,-3)$, and the intersection of these three planes is a single point.

### Question 01—Version 4

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in row echelon form?

$$
\left[\begin{array}{rrr|c} -6 & -9 & -5 & 44 \\ 0 & 0 & 0 & -3 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 4

d\) The 3 planes have no common intersection.

#### Feedback—Version 4

The second gives $0 x+0 y+0 z=-3$. This not possible for any values of $x, y$ and $z$, and thus, the system of equations has no solution.

Therefore, these three planes have no common intersection.

## Exercises

1.  Determine how many distinct planes are in each of the following sets.

    <!-- -->

    a.  $\begin{aligned} 6x + 3y - 12z + 24 ~&= 0 \\ 10x + 5y - 20z + 40 ~&= 0 \\ 8x + 4y - 8z + 16 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} 12x - 4y + 6z + 16 ~&= 0 \\ 6x - 2y + 3z + 12 ~&= 0 \\ 18x - 6y + 9z + 24 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} x + 2y - 5z + 20 ~&= 0 \\ 3x + 6y - 15z + 20 ~&= 0 \\ 2x + 4y - 8z + 16 ~&= 0 \end{aligned}$

2.  Without calculation, determine the type of solution for each of the following sets of planes:

    <!-- -->

    a.  $\begin{aligned} 5x + 10y - 20z + 15 ~&= 0 \\ 2x + 4y - 8z + 6 ~&= 0 \\ 7x + 14y - 28z + 21 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} x - 3 ~&= 0 \\ y + 2 ~&= 0 \\ z - 8 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} x - 4y + 3z + 7 ~&= 0 \\ 3x + 4y - z + 4 ~&= 0 \\ 3x - 12y + 9z + 21 ~&= 0 \end{aligned}$

3.  For each set of planes in question 2, write the augmented matrix that represents the system.

4.  Find the point of intersection for the following sets of three planes.

    <!-- -->

    a.  $\begin{aligned} 3x - y + z - 19 ~&= 0 \\ x + 2y - 3z + 5 ~&= 0 \\ x + y - 2z + 1 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} 4x + y + 3z - 2 ~&= 0 \\ x - y - 2z + 17 ~&= 0 \\ 2x - 3y + 4z - 3 ~&= 0 \end{aligned}$

5.  Find the line of intersection for the following sets of three planes.

    <!-- -->

    a.  $\begin{aligned} x + 3y - z - 4 ~&= 0 \\ 3x + 8y - 4z - 4 ~&= 0 \\ x + 2y - 2z + 4 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} x + 9y + 3z - 23 ~&= 0 \\ x + 15y + 3z - 29 ~&= 0 \\ 4x - 13y + 12z - 43 ~&= 0 \end{aligned}$

6.  Find the intersection for each of the following sets of three planes using elimination.

    <!-- -->

    a.  $\begin{aligned} x - y + 4z - 5 ~&= 0 \\ 3x + y + z + 2 ~&= 0 \\ 5x - y + 9z - 1 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} x - 2y + 3z - 9 ~&= 0 \\ x + y - z - 4 ~&= 0 \\ 2x - 4y + 6z - 5 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} x + y + 2z + 2 ~&= 0 \\ 3x - y + 14z - 6 ~&= 0 \\ x + 2y + 5 ~&= 0 \end{aligned}$

7.  Find the intersection for the following sets of three planes by using Gaussian elimination.

    <!-- -->

    a.  $\begin{aligned} x - 3y - 2z + 9 ~&= 0 \\ -3x + 6y + 2z - 8 ~&= 0 \\ 2x - 5y + z - 3 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} 3x - 2y + 4z + 10 ~&= 0 \\ x + 3y - 2z + 1 ~&= 0 \\ 6x - 4y + 8z + 20 ~&= 0 \end{aligned}$

8.  Find the value(s) of $k$ so that the following planes intersect in a line:

    $$
    \begin{align*} x + 3y - 2z &= 0 \\ 2x + y - z &= 0 \\ 8x + 9y + kz &= 0 \end{align*}
    $$

??? success "Answers"

    1.  <!-- -->

        a.  $2$ distinct planes
        b.  $2$ distinct planes
        c.  $3$ distinct planes

    2.  <!-- -->

        a.  Intersect in a plane
        b.  Intersect in a point
        c.  Intersect in a line

    3.  <!-- -->

        a.  $\left[ \begin{array}{c c c | c} 5 & 10 & -20 & -15 \\ 2 & 4 & -8 & -6 \\ 7 & 14 & -28 & -21 \end{array} \right]$
        b.  $\left[ \begin{array}{c c c | c} 1 & 0 & 0 & 3 \\ 0 & 1 & 0 & -2 \\ 0 & 0 & 1 & 8 \end{array} \right]$
        c.  $\left[ \begin{array}{c c c | c} 1 & -4 & 3 & -7 \\ 3 & 4 & -1 & -4 \\ 3 & -12 & 9 & -21 \end{array} \right]$

    4.  <!-- -->

        a.  $(5, -2, 2)$
        b.  $(-4, 3, 5)$

    5.  <!-- -->

        a.  $\vec{r} = (12, 0, 8) + t(-4, 1, -1)$
        b.  $\vec{r} = (14, 1, 0) + t(-3, 0, 1)$

    6.  <!-- -->

        a.  No common intersection
        b.  No common intersection
        c.  Intersect in the line $\vec{r} = \left( -5, 0, \frac{3}{2} \right) + t \left( -2, 1, \frac{1}{2} \right)$

    7.  <!-- -->

        a.  $(2, 1, 4)$
        b.  $\vec{r} = \left( -\frac{12}{5}, 0, -\frac{7}{10} \right) + t\left( -4, 5, \frac{11}{2} \right)$

    8.  $k = -7$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Note that $5x + 10y - 20z + 15 = 0$, $7x + 14y - 28z + 21 = 0$, and $2x + 4y - 8z + 6 = 0$ are all equivalent to $x + 2y - 4z + 3 = 0$. Therefore, they represent the same plane and thus intersect in a plane.
        b.  Rearranging the equation of each plane, we obtain $x = 3, y = -2, z = 8$, which is the coordinate of a single point. Therefore, the intersection is a single point.
        c.  Note that $3x - 12y + 9z + 21 = 0$ is equivalent to $x - 4y + 3z + 7 = 0$, so two of the planes are coincident. The remaining plane is not a scalar multiple of either, and has a different normal vector, $(3, 4, -1)$ versus $(1, -4, 3)$, so it must intersect the other two in a line. Therefore, the intersection is a line.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Number the equations as follows:

            $$
            \begin{align} 3x - y + z - 19 &= 0 \tag{1} \\ x + 2y - 3z + 5 &= 0 \tag{2} \\ x + y - 2z + 1 &= 0 \tag{3} \end{align}
            $$

            Performing $(1) + (3)$ gives

            $$
            4x - z - 18 = 0 \tag{4}
            $$

            and $2(3) + (2)$ gives

            $$
            7x - z - 33 = 0 \tag{5}
            $$

            Then, $(4) - (5)$ gives $-3x + 15 = 0$, so $x = 5$. Substituing this into (4), $4(5) - z - 18 = 0$ so $z = 2$. Substituting $x = 5$ and $z = 2$ into $(3)$, $5 + y - 2(2) + 1 = 0$, so $y = -2$. Therefore, the point of intersection is $(5, -2, 2)$.

        b.  Number the equations as follows:

            $$
            \begin{align} 4x + y + 3z - 2 &= 0 \tag{1}\\ x - y - 2z + 17 &= 0 \tag{2}\\ 2x - 3y + 4z - 3 &= 0 \tag{3} \end{align}
            $$

            Performing $(1) + (2)$ gives

            $$
            5x + z + 15 = 0 \tag{4}
            $$

            and $3(1) - (3)$ gives

            $$
            x - 10z + 54 = 0 \tag{5}
            $$

            Then, $(5) + 10(5)$ gives $51x + 204 = 0$, so $x = -4$. Substituing this into $(4)$, $5(-4) - z + 15 = 0$ so $z = 5$. Substituting $x = -4, z = 5$ into $(1)$, $4(-4) + y + 3(5) - 2 = 0$, so $y = 3$. Therefore, the point of intersection is $(-4, 3, 5)$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Number the equations as follows:

            $$
            \begin{align} x - y + 4z - 5 &= 0 \tag{1} \\ 3x + y + z + 2 &= 0 \tag{2}\\ 5x - y + 9z - 1 &= 0 \tag{3} \end{align}
            $$

            Performing $(1) + (2)$ gives

            $$
            4x + 5z - 3 = 0 \tag{4}
            $$

            and $(2) + (3)$ gives

            $$
            8x + 10z + 1 = 0 \tag{5}
            $$

            Then $(5) - 2(4)$ gives $7 = 0$, so there is no solution, and the planes have no common intersection. In fact, each pair of planes intersect in a line, so the three planes will form a triangular prism, bounded by the three lines of intersection.

        b.  Number the equations as follows:

            $$
            \begin{align} x - 2y + 3z - 9 &= 0 \tag{1}\\ x + y - z - 4 &= 0 \tag{2} \\ 2x - 4y + 6z - 5 &= 0 \tag{3} \end{align}
            $$

            Performing $(3) - 2(1)$ gives $13 = 0$, so $(1)$ and $(3)$ do not intersect. Therefore, there is no intersection of the three planes.

        c.  Number the equations as follows:

            $$
            \begin{align} x + y + 2z + 2 &= 0 \tag{1} \\ 3x - y + 14z - 6 &= 0 \tag{2} \\ x + 2y + 5 &= 0 \tag{3} \end{align}
            $$

            From $(3)$, rearrange to obtain

            $$
            x = -5 - 2y \tag{4}
            $$

            . Substituting this into $(1)$ gives $-5 - 2y + y + 2z + 2 = 0$, or $z = \frac{1}{2}y + \frac{3}{2}$. Let $y = t$. Then $x = -5 - 2t, y = t, z = \frac{3}{2} + \frac{1}{2}t$ is the solution; in vector form, this is the line $\vec{r} = \left( -5, 0, \frac{3}{2} \right) + t\left( -2, 1, \frac{1}{2} \right)$.

    7.  There is no solution provided for this question.

    8.  Number the equations as follows:

        $$
        \begin{align} x + 3y - 2z &= 0 \tag{1}\\ 2x + y - z &= 0 \tag{2}\\ 8x + 9y + kz &= 0 \tag{3} \end{align}
        $$

        Performing $2(1) - (2)$ gives

        $$
        5y - 3z = 0 \tag{4}
        $$

        and $-4(2) + (3)$ gives

        $$
        5y + (4 + k)z = 0 \tag{5}
        $$

        Thus, $(1)$ and $(2)$ intersect in a line, and $(2)$ and $(3)$ intersect in a line. We need these to be the same line if all three planes are to intersect in a line, so we set $-3 = 4 + k$, giving $k = -7$. Therefore, the three planes intersect in a single line if $k = -7$.
