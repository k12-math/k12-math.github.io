---
title: "The Intersection of Two Lines in \\( \\mathbb{R}^2 \\) and \\( \\mathbb{R}^3 \\)"
source: "https://courseware.cemc.uwaterloo.ca/11/30/assignments/174"
course: "Calculus and Vectors"
---

# The Intersection of Two Lines in \\( \\mathbb{R}^2 \\) and \\( \\mathbb{R}^3 \\)

## Lesson Part 1

### Intersection of Lines in $\mathbb{R}^2$ and $\mathbb{R}^3$

#### $2$ Dimensions

There are three cases to consider with respect to the way two lines may intersect in $\mathbb{R}^2$.

<!-- -->

1.  Intersect in exactly one point
2.  No intersection points - the lines are **parallel and distinct**
3.  Infinite number of intersection points - the lines are **coincident** (the same line)

![](../../../assets/cemc/calculus-and-vectors/175d0784-coincident.png)

#### $3$ Dimensions

The three cases in which two lines may intersect in $\mathbb{R}^2$ also exist in $\mathbb{R}^3$. The two lines may

<!-- -->

-   intersect in exactly one point,
-   be parallel and distinct and not intersect at all, or
-   be coincident and intersect in an infinite number of points.

However, there is one additional possibility in $\mathbb{R}^3$ not found in $\mathbb{R}^2$: These are called skew lines.

Two lines in $\mathbb{R}^3$ are said to be skew lines if they are not parallel and do not intersect. Equivalently, they are lines that are not coplanar.

So there's an investigation here that I'd like you to take a brief moment to have a look at. It will show this idea of skew lines. In fact, it will show diagrams for all of the possible ways that two lines can intersect in $\mathbb{R}^3$.

Remember to click and drag on the diagrams to get the full $3$-D effect of what's happening in these four cases.

## Investigation

See the investigation in the side navigation.

## Lesson Part 2

Hopefully you took the time to play around with that investigation and at least had a look at the skew lines, the new case that we haven't seen. The first three are pretty self-explanatory. We've seen them in $\mathbb{R}^2$. But this investigation does a much better job than we can do, with a diagram of showing this idea of what skew lines look like.

### Examples

#### Example 1—Part A

Find the points of intersection of the following lines.

In $\mathbb{R}^2$: $\begin{aligned}[t] l_1&: 2x - 3y + 8 = 0 \\ l_2&: 2x - 3y - 1 = 0 \end{aligned}$

??? success "Solution"

    We'll solve this in two different ways.

    **Method 1**

    Since the normal vectors for the two lines are equal ($\vec{n_1}=(2,-3)=\vec{n_2}$) and the constant terms are not equal ($8\neq-1$), then $l_1$ and $l_2$ are parallel but distinct.

    Thus, the two lines, $l_1$ and $l_2$, do not intersect.

    **Method 2**

    Perhaps we don't recognize that the two normals are equal to one another.

    Using elimination, we subtract the two equations.

    If we do that, all terms on the left side subtract out except for $8 - -1$, which is $9$. On the right side, $0 - 0 = 0$. And we end up with $9 = 0$.

    This statement is clearly never true and is independent of the values of $x$ and $y$.

    Hence, the two lines share no common point and thus do not intersect.

    Since these are lines in $\mathbb{R}^2$, they must be parallel and distinct.

    If a linear system of equations has no solutions, such as the system in part A, then the system is said to be inconsistent.

    If a linear system has at least $1$ solution, then it is said to be consistent.

#### Example 1—Part B

Find the points of intersection of the following lines.

In $\mathbb{R}^2$: $\begin{aligned}[t] l_1&: x - 5y + 6 = 0 \\ l_2&: 3x + 10y - 7 = 0 \end{aligned}$

??? success "Solution"

    So learning a little bit from example A, we take a quick look at the normal vectors: $(1, -5)$ and $(3, 10)$. Recognizing that the normal vectors are not scalar multiples of one another ($l_1$ and $l_2$ are not parallel), we again use the method of elimination.

    Multiplying the first equation by $2$ and adding the two equations, we get

    $\begin{aligned} & 2x & - & 10y & + & 12 & = & 0 \\ + & 3x & + & 10y & - & 7 & = & 0 \\ \hline & 5x & & & + & 5 & = & 0 \end{aligned}$

    so $x = -1$.

    Substituting $x = -1$ into the first equation, we solve to get $y = 1$.

    Hence, the two lines intersect at the point $(-1, 1)$.

    This is an example of a linear system of equations that is consistent. Again, it had at least one solution.

### Check Your Understanding A

#### Question

Determine the relationship between the given pair of lines:

Line 1: $x=1+t$, $y=3 t-1$\
Line 2: $x=2-s$, $y=2+3 s$

Are they coincident, parallel and distinct, or neither?

Answer

Neither

??? success "Feedback"

    Start by comparing the direction vectors, which are $(1,3)$ and $(-1,3)$.

    These vectors are not scalar multiples of each other, so we can conclude that these lines are not parallel.

## Lesson Part 3

### Examples

#### Example 1—Part C

Find the points of intersection of the following lines.

In $\mathbb{R^3}$: $\begin{aligned}[t] l_1&: (x, y, z) = (9, 3, 4) + t~(4, 0, 2),~t \in \mathbb{R} \\ l_2&: x= 3r - 2,~~y = 6 - 3r,~~z = r - 1,~r \in \mathbb{R} \end{aligned}$

??? success "Solution"

    These are lines in $\mathbb{R}^3$ obviously. The first line, $l_1$, is given in vector form. The second line, $l_2$, is given in parametric form. There are many different approaches for solving systems of this form.

    **Method 1**

    In this first method, we will solve by converting both lines into parametric equations (more accurately, we will convert line one into parametric equations; line two is already there) and determining the values of the parameters $t$ and $r$.

    Converting $l_1$ into parametric form gives $x = 9 + 4t,~~y = 0t+3 = 3$, and$~~z = 4 + 2t$.

    Since the $x$-coordinates for the two lines are equal at the point of intersection, equating the parametric equations for $x$, we get

    $\begin{aligned} 9 + 4t & = 3r - 2 \\ \therefore 3r & = 4t + 11 \qquad \qquad \qquad (1) \end{aligned}$

    Similarly, since the $y$-coordinates for the two lines must be equal at the point of intersection, equating the parametric equations for $y$, we get

    $\begin{aligned} 3 & = 6 - 3r \\ 3r & =3 \\ \therefore r & =1 \end{aligned}$

    Substituting $r = 1$ into the equation for $l_2$ gives $x = 3(1)-2=1, y = 6-3(1)=3$, and $z =1-1= 0$.

    We must verify that this point $(1,3,0)$ also lies on $l_1$. Why?

    Well, we don't want to get carried away here just because we found a point. How did we get that point $(1, 3, 0)$? Well, we took $r = 1$. Where did $r = 1$ come from? We equated the $y$ components for the two lines. So while we know that the $y$ values for the two points on the lines are equal when $r = 1$, we still must verify that that's true for the $x$ and $z$ coordinates.

    By substituting $r = 1$ into equation $(1)$, we can find the value of the parameter $t$ for $l_1$.

    $\begin{aligned} 3r & = 4t + 11 \qquad \qquad \qquad (1) \\ 3(1) & =4t+11 \\ 4t & =-8 \\ t & =-2 \end{aligned}$

    Substituting $t = -2$ into the equation for $l_1$ gives $(x,y,z)= (1, 3, 0)$, verifying the point that we got on $l_2$.

    Therefore, $l_1$ and $l_2$ intersect at the point $(1, 3, 0)$.

    **Method 2**

    Another way to solve this system is to write the equation of $l_1$ in symmetric form, and then substitute the parametric equations of $l_2$ into $l_1$.

    To this effect, the symmetric equations of $l_1$ are

    $$
    l_1: \ \ \ \frac{x - 9}{4} = \frac{z - 4}{2},~~y = 3
    $$

    So notice here that the $y$ component of the direction vector for $l_1$ is equal to $0$. So we write $y = 3$ separately.

    Substituting $l_2$ ($x=3r-2$ and $z=r-1$) into $l_1$ and solving for $r$, we get

    $\begin{aligned} \dfrac{(3r - 2) - 9}{4} & = \dfrac{(r - 1) - 4}{2} \\ \dfrac{3r - 11}{4} & = \dfrac{r - 5}{2} \\ 6r - 22 & = 4r - 20 \\ 2r & = 2 \\ r & = 1 \end{aligned}$

    Just take a moment and verify the results from this rational equation for yourself.

    When $r = 1$, the $x$ and $z$ coordinates of $l_2$ are $x=3(1)-2=1$ and $z=1-1=0$.

    These ($x=1, z=0$) also satisfy the symmetric equations of $l_1$. We can see this by substituting $1$ and $0$ into the symmetric equation. We get $\dfrac{1 - 9}{4} = \dfrac{0 - 4}{2}$. Both sides here are equal to $-2$.

    We must still verify that the $y$ coordinate of $l_1$, $y=3$, also satisfies $l_2$ when $r = 1$.

    Substituting, we get $y = 6-3r=6 - 3(1) = 3$.

    Therefore, the point of intersection is $(1, 3, 0)$, as we previously determined in method number one.

## Lesson Part 4

### Examples

#### Example 1—Part D

Find the points of intersection of the following lines.

In $\mathbb{R}^3$: $l_1: \vec{r} = (3, 1, -1) + t~(2, 1, -3),\ t \in \mathbb{R}$ and $l_2: \dfrac{x - 7}{2}=\dfrac{y - 12}{-4}=\dfrac{z - 17}{5}$

??? success "Solution"

    Again, these are two lines in $\mathbb{R}^3$. The first line is given this time in vector equation form. The second line is given in symmetric form.

    **Method 1**

    The parametric equations for $l_1$ are $x = 3 + 2t,~y = 1 + t,~z = -1 - 3t,~t \in \mathbb{R}$.

    To convert the symmetric equations for $l_2$ to parametric equations, equate each expression with $r$ (since they are equal to one another, they are equal to some parameter $r\in\mathbb{R}$) and solve each for the appropriate coordinate; that is

    for $x$:

    $\begin{aligned} r & = \dfrac{x - 7}{2} & x & = 2r + 7 \end{aligned}$

    for $y$:

    $\begin{aligned} r & = \dfrac{y - 12}{-4} & y & = -4r + 12 \end{aligned}$

    for $z$:

    $\begin{aligned} r & = \dfrac{z - 17}{5} & z & = 5r + 17 \end{aligned}$

    Having both lines in parametric equation form, equating the corresponding parametric equations for $l_1$ and $l_2$, we get

    $\begin{aligned} 3 + 2t & = 2r + 7 \\ t-r & = 2 \qquad\qquad (1) \end{aligned}$

    and

    $\begin{aligned} 1 + t & = -4r + 12 \\ t+4r & = 11 \qquad\qquad (2) \end{aligned}$

    and

    $\begin{aligned} -1 - 3t & = 5r + 17 \\ 3t +5r & = -18 \qquad\qquad (3) \end{aligned}$

    We have a system of three linear equations in two unknowns, $t$ and $r$.

    We may, again, use the method of elimination to solve for $t$ and $r$.

    Subtracting equations $(1)$ and $(2)$, we get $-5r=-9$ and so $r=\frac95$.

    Substituting $r=\frac95$ into $(1)$ and solving for $t$ gives $t=2+\frac95=\frac{19}{5}$.

    For the system of equations to be consistent (have a solution), $r=\frac95$ and $t=\frac{19}{5}$ must also satisfy equation $(3)$.

    We know that $r=\frac95$ and $t=\frac{19}{5}$ certainly satisfy equations $(1)$ and $(2)$, since we used equations $(1)$ and $(2)$ to find $r$ and $t$. So we just have to verify that they satisfy the third equation.

    Substituting, we get

    $3t+5r= 3\left(\dfrac{19}{5}\right)+5\left(\dfrac{9}{5}\right)$ $= \dfrac{57+45}{5} = \dfrac{102}{5} \neq -18$

    The left side becomes $\dfrac{102}{5}$ which is clearly not equal to the right side, $-18$. So here we can see the importance of ensuring that all three coordinates are equal for these given parameters.

    Therefore, this system of equations has no solution and hence these two lines do not intersect.

    By inspecting the parametric equations of both lines, we see that the direction vectors of the two lines are not scalar multiples of each other, so the lines are not parallel.

    These lines are in $\mathbb{R}^3$, are not parallel, and do not intersect, and so $l_1$ and $l_2$ are skew lines.

    **Method 2**

    As before, an alternative solution is to derive the parametric equations for $l_1$, and then substitute them into the symmetric equation for $l_2$ and verify consistency.

    Substituting the parametric equations $x =3+2t$ and $y=1+t$ of $l_1$ into the symmetric equations of $l_2$, we get the following rational equation:

    $\begin{aligned} \dfrac{x - 7}{2} & = \dfrac{y - 12}{-4} \\ \dfrac{(3 + 2t) - 7}{2} & = \dfrac{(1 + t) - 12}{-4} \\ \dfrac{2t - 4}{2} & = \dfrac{t - 11}{-4} \\ -4(t - 2) & = t - 11 \\ -5t & = -19 \\ t & = \dfrac{19}{5} \end{aligned}$

    Just take a moment to verify this.

    Repeating the process by using the parametric equations $y =1+t$ and $z=-1-3t$, we get

    $\begin{aligned} \dfrac{y - 12}{-4} & = \dfrac{z - 17}{5} \\ \dfrac{(1 + t )- 12}{-4} & = \dfrac{(-1 - 3t) - 17}{5} \\ \dfrac{t - 11}{-4} & = \dfrac{-3t - 18}{5} \\ 5t-55 & =12t+72 \\ 7t & =-127 \\ t & =-\dfrac{127}{7} \neq \dfrac{19}{5} \end{aligned}$

    And we solve the rational equation to get $t=-\dfrac{127}{7}$, which is clearly not $\dfrac{19}{5}$, the value for $t$ that we just obtained.

    Thus, there is no point on $l_1$ that also satisfies $l_2$.

    There is no solution to this system of equations, so the lines do not intersect.

    So this concludes our module on the intersection of lines in $\mathbb{R}^2$ and $\mathbb{R}^3$. I will again warn that, especially when working in $\mathbb{R}^3$, that when you find a point where you believe to be a point of intersection that you verify that you have checked that all of the components of both lines are satisfied by your given parameters—and that you do not rush it—and verify this consistency. Thanks for listening.

### Check Your Understanding B

#### Question

Determine the relationship between the given pair of lines:

$x=1-t$\
$y=2+t$\
$z=1+t$

$x=-s$\
$y=3+s$\
$z=2+s$

Are they coincident, parallel and distinct, or neither?

??? success "Answer"

    Coincident

    **Feedback**

    Start by comparing the direction vectors, which are $\vec{d}_1=(-1,1,1)$ and $\vec{d}_2=(-1,1,1)$.

    Since these vectors are scalar multiples of each other, our lines are either coincident or parallel and distinct. We determine which by examining the difference of the position vectors of points on the lines, $(1,2,1)$ and $(0,3,2)$. If that difference is a scalar multiple of the direction vectors the lines are coincident, otherwise they are parallel and distinct. The difference, $(1,-1,-1)$, is a scalar multiple of the direction vectors so we conclude the lines are coincident.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01—Version 1 |
| Lesson Part 4: Check Your Understanding B | Question 02—Version 1 |

## Review

### Question 01—Version 1

Determine the relationship between the given pair of lines:

Line 1: $x=1+t$, $y=3 t-1$\
Line 2: $x=2-s$, $y=2+3 s$

Are they coincident, parallel and distinct, or neither?

#### Answer—Version 1

Neither

#### Feedback—Version 1

Start by comparing the direction vectors, which are $(1,3)$ and $(-1,3)$.

These vectors are not scalar multiples of each other, so we can conclude that these lines are not parallel.

### Question 01—Version 2

Determine the relationship between the given pair of lines:

$\dfrac{x-3}{2}=\dfrac{y-1}{-4}$ and $5-2 x=y+2$

Are they coincident, parallel and distinct, or neither?

#### Answer—Version 2

Parallel and distinct

#### Feedback—Version 2

The easiest way to determine the relationship between two lines is to write each of their equations in some standard form. In this case if you rewrite each equation in the form $y=m x+b$ you will get:

$\dfrac{x-3}{2}=\dfrac{y-1}{-4} \quad \rightarrow \quad y=(-(2 x))+7$\
$5-2 x=y+2 \quad \rightarrow \quad y=(-(2 x))+3$

The slopes of the lines are the same but the equations differ, so these lines are parallel and distinct.

### Question 02—Version 1

Determine the relationship between the given pair of lines:

$x=1-t$\
$y=2+t$\
$z=1+t$

$x=-s$\
$y=3+s$\
$z=2+s$

Are they coincident, parallel and distinct, or neither?

#### Answer—Version 1

Coincident

#### Feedback—Version 1

Start by comparing the direction vectors, which are $\vec{d}_1=(-1,1,1)$ and $\vec{d}_2=(-1,1,1)$.

Since these vectors are scalar multiples of each other, our lines are either coincident or parallel and distinct. We determine which by examining the difference of the position vectors of points on the lines, $(1,2,1)$ and $(0,3,2)$. If that difference is a scalar multiple of the direction vectors the lines are coincident, otherwise they are parallel and distinct. The difference, $(1,-1,-1)$, is a scalar multiple of the direction vectors so we conclude the lines are coincident.

### Question 02—Version 2

Determine the relationship between the given pair of lines:

$(x, y)=(1,2,1)+s(-1,0,2)$\
$(x, y)=(-1,2,5)+t(-1,0,2)$

Are they coincident, parallel and distinct, or neither?

#### Answer—Version 2

Coincident

#### Feedback—Version 2

Start by comparing the direction vectors, which are $\vec{d}_1=(-1,0,2)$ and $\vec{d}_2=(-1,0,2)$.

Since these vectors are scalar multiples of each other, our lines are either coincident or parallel and distinct. We determine which by examining the difference of the position vectors of points on the lines, $(1,2,1)$ and $(-1,2,5)$. If that difference is a scalar multiple of the direction vectors the lines are coincident, otherwise they are parallel and distinct. The difference, $(2,0,-4)$, is a scalar multiple of the direction vectors so we conclude the lines are coincident.

## Exercises

1.  Of the following four lines, determine which intersects the $y$-axis, which is parallel to the $y$-axis, which is coincident with the $y$-axis, and which is skewed with the $y$-axis.

    <!-- -->

    a.  $\ell_1 : (1, 1, 1) + t(0, 1, 0)$
    b.  $\ell_2 : (3, 0, 0) + t(1, 0, 0)$
    c.  $\ell_3 : (3, 2, 1) + t(1, 4, 1)$
    d.  $\ell_4 : (0, 7, 0) + t(0, 4, 0)$

2.  Determine, without calculation, the number of solutions to each of the following systems of equations in $\mathbb{R}^2$.

    <!-- -->

    a.  $\begin{aligned} 2x + 5y - 12 ~&= 0 \newline 3x + 4y + 20 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} 3x - 2y + 8 ~&= 0 \newline 9x - 6y + 20 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} 12x + 8y - 40 ~&= 0 \newline 15x + 10y - 50 ~&= 0 \end{aligned}$
    d.  $\begin{aligned} 12x - 18y + 24 ~&= 0 \newline 14x + 21y + 28 ~&= 0 \end{aligned}$

3.  Determine the intersection of the following pairs of lines in $\mathbb{R}^2$, if it exists.

    <!-- -->

    a.  $\begin{aligned} \ell_1 ~&: (1, 13) + s(1, 2) \newline \ell_2 ~&: (10, -18) + t(2, -3) \end{aligned}$
    b.  $\begin{aligned} x + 3y + 10 ~&= 0 \newline 2x - 9y + 5 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} &3x - y + 15 = 0 \newline &\ell_2 : (6, -1) + t(1, 3) \end{aligned}$

4.  Determine if the following pairs of parallel lines in $\mathbb{R}^3$ are distinct or coincident.

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (1, 4, -3) + s(2, 1, 2) \newline \ell_2 &: (-5, 1, -9) + t(2, 1, 2) \newline \end{aligned}$
    b.  $\begin{aligned} \ell_1 &: (6, -2, -2) + s(2, -6, 4) \newline \ell_2 &: (10, -14, 10) + t(2, -6, 4) \newline \end{aligned}$

5.  Determine if the following pairs of lines in $\mathbb{R}^3$ intersect, or if they are skew.

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (16, 1, -3) + s(4, 1, -1) \newline \ell_2 &: (3, -2, 8) + t(1, -1, 2) \newline \end{aligned}$
    b.  $\begin{aligned} \ell_1 &: (9, 11, -7) + s(2, 1, -1) \newline \ell_2 &: (5, 9, 13) + t(2, 1, 3) \newline \end{aligned}$

6.  For each of the following pairs of lines in $\mathbb{R}^3$, determine if they are intersecting, parallel, coincident, or skew. If they intersect, find the point of intersection.

    <!-- -->

    a.  $\ell_1 : \begin{cases} x = -1 + 3t \\ y = 1 + 4t \\ z = -2t \end{cases} \qquad \qquad \ell_2 : \begin{cases} x = -1 + 2s \\ y = 3s \\ z = -7 + s \end{cases}$
    b.  $\begin{aligned} \vec{r_1} &= (2, 1, 0) + s(1, -1, 1) \newline \vec{r_2} &= (3, 0, -1) + t(2, 3, -1) \newline \end{aligned}$
    c.  $\dfrac{x - 7}{2} = -1 - y = \dfrac{3 - z}{4} \qquad \qquad \dfrac{3 - x}{6} = \dfrac{y - 1}{3} = \dfrac{z - 11}{12}$

7.  Find the point on the line $\ell : (17, -13) + t(5, 1)$ that is closest to the origin.

8.  Find the value(s) of $a$ and $b$ that make the lines

    $$
    \begin{aligned} \ell_1 &: (3, 0, -2) + t(3, 1, -3) \newline \ell_2 &: (15, 4, a) + s(5, b, -5) \newline \end{aligned}
    $$

    <!-- -->

    a.  Coincident
    b.  Parallel and distinct
    c.  Intersecting
    d.  Skew

9.  Determine the parametric equations of a line whose direction vector is perpendicular to the direction vectors of the two lines

    $$
    \dfrac{x - 4}{3} = \dfrac{y + 1}{5} = \dfrac{z - 4}{2}
    $$

    and

    $$
    \dfrac{x}{6} = \dfrac{y - 7}{10} = \dfrac{z + 3}{5}
    $$

    and passes through the point $(5, 0, -2)$.

10. Find the vector equation of the line through the point $(8, 10, 10)$ that meets the line $\dfrac{x + 8}{-1} = \dfrac{y - 11}{3} = \dfrac{z - 1}{4}$ at right angles.

??? success "Answers"

    1.  <!-- -->

        a.  Parallel and distinct
        b.  Intersects
        c.  Skew
        d.  Coincident

    2.  <!-- -->

        a.  One solution.
        b.  No solution.
        c.  Infinitely many solutions.
        d.  One solution.

    3.  <!-- -->

        a.  $(-4, 3)$
        b.  $(-7, -1)$
        c.  No points of intersection.

    4.  <!-- -->

        a.  Coincident
        b.  Distinct

    5.  <!-- -->

        a.  Skew
        b.  Intersecting

    6.  <!-- -->

        a.  Intersect at $(5, 9, -4)$
        b.  Skew
        c.  Coincident

    7.  $\left( \frac{41}{13}, -\frac{205}{13} \right)$

    8.  <!-- -->

        a.  $a = -14, b = \frac{5}{3}$
        b.  $a \neq -14, b = \frac{5}{3}$
        c.  $a = -14, b \neq \frac{5}{3}$
        d.  $a \neq -14, b \neq \frac{5}{3}$

    9.  $\begin{cases} x = 5 + 5t \\ y = -3t \\ z = -2 \end{cases}$

    10. $(8, 10, 10) + t(-433, 77, -166), t \in \mathbb{R}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The normal vectors are, by inspection, $(2, 5)$ and $(3, 4)$. These are not scalar multiples so the lines must intersect in one point.
        b.  The normal vectors are, by inspection, $(3, -2)$ and $(9, -6)$. These are scalar multiples so the lines are at least parallel. However, $(0, 4)$ is on the line $3x - 2y + 8 = 0$ but it does not satisfy $9x - 6y + 20 = 0$, so the lines are distinct. Therefore there are no solutions.
        c.  Note that $15x + 10y - 50 = \frac{5}{4} \left( 12x + 8y - 40 \right)$, so the two equations represent the same line. Hence the lines are coincident and there are infinitely many solutions.
        d.  The normal vectors are, by inspection, $(12, -18)$ and $(14, 21)$. These are not scalar multiples so the lines must intersect in one point.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Note that if $t = -3$, then $(1, 4, -3) + (-3)(2, 1, 2) = (1, 4, -3) + (-6, -3, -6) = (-5, 1, -9)$. Thus a point on $\ell_2$ lies on $\ell_1$, so the lines are coincident.

        b.  If the lines were coincident, then $(6, -2, -2)$, which lies on $\ell_1$, must also lie on $\ell_2$. Using the parametric equations for $\ell_2$, we would need

            $$
            \begin{align} 6 &= 10 + 2t \newline -2 &= -14 - 6t \newline -2 &= 10 + 4t \end{align}
            $$

            From $(1)$, $t = -2$. But substituting this into $(3)$ gives $-2 = 10 + 4(-2) = 2$, which is impossible. Therefore the lines are distinct.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  A direction vector for $\ell_1$ is $(3, 4, -2)$, and a direction vector for $\ell_2$ is $(2, 3, 1)$. By inspection these are not parallel. Equating the corresponding parametric equations of both lines, we obtain the following system:

            $$
            \begin{align} -1 + 3t &= -1 + 2s \tag{1} \newline 1 + 4t &= 3s \tag{2} \newline -2t &= -7 + s \tag{3} \end{align}
            $$

            Adding $2 \times (3)$ to $(2)$ gives $1 = -14 + 5s$, so $s = 3$. Substituting into $(1)$ gives $t = 2$. Verifying, these values satisfy the system, so the two lines must intersect where $t = 2, s = 3$. Substituting these values into the equations for $\ell_1$ and $\ell_2$, we see the two lines intersect at $(5, 9, -4)$.

        b.  By inspection, the direction vectors of the lines are not parallel. The parametric equations for $\ell_1$ are $\begin{cases} x = 2 + s \\ y = 1 - s \\ z = s \end{cases}$ and the parametric equations for $\ell_2$ are $\begin{cases} x = 3 + 2t \\ y = 3t \\ z = -1 - t \end{cases}$.

            If the lines intersect in a common point, then corresponding parametric equations must be equal. In particular, equating the equations for $z$ in $\ell_1$ and $\ell_2$, $s = -1 - t$. Substituting this into the equation for $y$ in $\ell_1$, $y = 1 - s = 1 - (-1 - t) = 2 + t$. Finally, substituting this into the equation for $y$ in $\ell_2$, $2 + t = 3t$ and hence $t = 1, s = -2$.

            However, substituting these values for $s$ and $t$ into the equations for $x$ give $x = 0$ for $\ell_1$ and $x = 5$ for $\ell_2$, a contradiction. Hence the two lines do not intersect. Since they are not parallel, they must be skew lines.

        c.  The parametric equations for $\ell_1$ are $\begin{cases} x = 7 + 2t \\ y = -1 - t \\ z = 3 - 4t \end{cases}$, and the parametric equations for $\ell_2$ are $\begin{cases} x = 3 - 6s \\ y = 1 + 3s \\ z = 11 + 12s \end{cases}$.\
            In vector form, this is

            $$
            \begin{aligned} \ell_1 &: (7, -1, 3) + t(2, -1, -4) \newline \ell_2 &: (3, 1, 11) + s(-6, 3, 12) \end{aligned}
            $$

            By inspection, the direction vectors are parallel. Letting $t = -2$ in the equation for $\ell_1$, $(7, -1, 3) + (-2)(2, -1, -4) = (3, 1, 11)$ lies on $\ell_1$. Since $(3, 1, 11)$ also lies on $\ell_2$, the two lines are coincident.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  To be coincident, we first need the direction vectors to be parallel. If $b = \frac{5}{3}$, then $\left( 5, \frac{5}{3}, -5 \right) = \frac{5}{3} \left(3, 1, -3 \right)$ and so the direction vectors will be parallel.

            Parallel lines are coincident if any point on one line lies on the other. In particular, $(15, 4, a)$, which lies on $\ell_2$, must also lie on $\ell_1$. Setting $t = 4$ in the vector equation of $\ell_1$ gives $(3, 0, -2) + (4)(3, 1, -3) = (15, 4, -14)$ as a point on $\ell_1$. Then if $a = -14$, the lines will be coincident.

            Therefore, the lines are coincident if $a = -14, b = \frac{5}{3}$.

        b.  From **a**, if $b = \frac{5}{3}$, the direction vectors, and hence the lines, will be parallel. If $a = -14$, the lines will be coincident, so if $a \neq -14$, they will be distinct. Therefore, the lines are parallel and distinct if $a \neq -14, a \in \mathbb{R}$ and $b = \frac{5}{3}$.

        c.  To ensure the lines intersect, there must be a solution to the system of equations

            $$
            \begin{align} 3 + 3t &= 15 + 5s \tag{1} \newline t &= 4 + bs \tag{2} \newline -2 - 3t &= a - 5s \tag{3} \end{align}
            $$

            From $(1)$, $s = \dfrac{3t - 12}{5} = \frac{3}{5}(t - 4) ~~ (4)$.\
            Substituting $(4)$ into $(3)$, $-2 - 3t = a + 12 - 3t$ and so $a = -14$.\
            Substituting $(4)$ into $(2)$,

            $$
            \begin{aligned} t &= 4 + \frac{3b}{5} (t - 4) \newline t - 4 &= \frac{3b}{5} (t - 4) \newline \end{aligned}
            $$

            If $b = \frac{5}{3}$, the lines are coincident (from **b**). If $b \neq \frac{5}{3}$, then $t = 4$ and the common point will be $(3, 0, -2) + 4(3, 1, -3) = (15, 4, -14)$.

            Therefore, the lines will intersect in exactly one point if $a = -14$ and $b \neq \frac{5}{3},\ b\in\mathbb{R}$.

        d.  Two lines are skew if and only if they are neither coincident, parallel and distinct, nor intersecting. Using the conditions from **a, b**, and **c**, we see therefore that $\ell_1$ and $\ell_2$ are skew if $a \neq -14, \ a\in\mathbb{R}$ and $b \neq \frac{5}{3}, \ b\in\mathbb{R}$.

    9.  There is no solution provided for this question.

    10. Let $\ell_1$ be the line described by $\dfrac{x + 8}{-1} = \dfrac{y - 11}{3} = \dfrac{z - 1}{4}$, and $\ell_2$ be the line passing through $(8, 10, 10)$ that meets $\ell_1$ at right angles.

        From the given equation, the parametric equations of $\ell_1$ are

        $$
        \begin{cases} x = -8 - t \\ y = 11 + 3t \\ z = 1 + 4t \end{cases}, ~ t \in \mathbb{R}
        $$

        This gives the vector equation $\vec{r} = (-8, 11, 1) + t(-1, 3, 4)$.

        Let the point of intersection of $\ell_1$ and $\ell_2$ be $(a, b, c)$. Since this lies on $\ell_1$, $(a, b, c) = (-8 - t, 11 + 3t, 1 + 4t)$. Then a direction vector for $\ell_2$ is $(a, b, c) - (8, 10, 10) = (-8 - t, 11 + 3t, 1 + 4t) - (8, 10, 10) = (-16 - t, 1 + 3t, -9 + 4t)$.

        Since $\ell_2$ is perpendicular to $\ell_1$,

        $$
        \begin{aligned} (-16 - t, 1 + 3t, -9 + 4t) \cdot (-1, 3, 4) &= 0 \newline 16 + t + 3 + 9t - 36 + 16t &= 0 \newline 26t &= 17 \newline t &= \frac{17}{26} \end{aligned}
        $$

        So a direction vector for $\ell_2$ is $\left(-16 - \left( \frac{17}{26} \right), 1 + 3\left( \frac{17}{26} \right), -9 + 4\left( \frac{17}{26} \right) \right) = \left( -\frac{433}{26}, \frac{77}{26}, -\frac{166}{26} \right)$, or equivalently, $(-433, 77, -166)$.

        Therefore, an equation for $\ell_2$ is $\vec{r} = (8, 10, 10) + t(-433, 77, -166), t \in \mathbb{R}$.
