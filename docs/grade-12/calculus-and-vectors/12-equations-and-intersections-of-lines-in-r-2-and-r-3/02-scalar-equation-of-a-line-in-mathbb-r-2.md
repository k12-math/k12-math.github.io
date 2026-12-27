---
title: "Scalar Equation of a Line in \\(\\mathbb{R}^2\\)"
source: "https://courseware.cemc.uwaterloo.ca/11/30/assignments/164"
course: "Calculus and Vectors"
---

# Scalar Equation of a Line in \\(\\mathbb{R}^2\\)

## Lesson Part 1

### Examples

#### Example 1

Let's start right off with an example. Given the line $y = -\frac{2}{3}x + 5$, find a vector equation and parametric equations describing the line.

??? success "Solution"

    So we start right off with an example because this is a problem that we did last module.

    Since the slope is $-\frac{2}{3}$, we may choose direction vector $\vec{d} = (3, -2)$.

    A point on the line is $(0, 5)$ (conveniently, the $y$-intercept), and so the vector equation is $\vec{r} = (0, 5) + t(3, -2),~t \in \mathbb{R}$ and separating this vector equation into its parametric equations, we get $x = 3t$ and $y = 5 - 2t, ~ t \in \mathbb{R}$.

    The above example shows the standard method for finding the vector/parametric equations of a line.

    As we saw in the previous module, we may be required to go in the opposite direction to find the Cartesian equation of a line given the vector/parametric equations.

    **Method 3**

    So we worked through two methods for doing this in the last module. Let's look at yet another possibility.

    Solve each of the parametric equations for $t$ to get $t = \dfrac{x}{3}$ and $t = -\dfrac{y - 5}{2}$.

    And again, $t$ is equal to $t$. So we set these equal to one another and we get an equation in $x$ and $y$ and we simplify it:

    $\begin{aligned} t&=t \\ \dfrac{x}{3}&= -\dfrac{y - 5}{2} \\ -2x&= 3y - 15 \\ 0&= 2x + 3y - 15 \end{aligned}$

    We can only solve for $t$ this way if the direction vector, $\vec{d}$, has non-zero components. And we did divide by the components of $\vec{d}$ here, so we need them to be non-zeros in the denominators.

    This form of the equation is called the scalar equation of a line in $\mathbb{R}^2$ ($2$-space). And we will define this scalar equation of a line a little more formally in a few moments here.

    Let's have a look at this line $2x + 3y - 15$. And specifically, let's consider the coefficients of $x$ and $y$ in the scalar equation $\textcolor{Mulberry}{2}x + \textcolor{Violet}{3}y - 15 = 0$.

    Define a vector $\vec{n} = (\textcolor{Mulberry}{2}, \textcolor{Violet}{3})$ (formed by taking these highlighted coefficients in the scalar equation). Now, you're probably thinking, why would I do that? Well, bear with me for a moment.

    Graph vector $\vec{n}=(2,3)$ along with the direction vector for the line, $\vec{d}=(3,-2)$, on the same $xy$-plane.

    ![](../../../assets/cemc/calculus-and-vectors/489861f8-normalvector.png)

    So I'm looking at this graph. And wow, those two vectors, $\vec{d}$ and $\vec{n}$, they look to be orthogonal (perpendicular). I don't know that they are. I mean, it looks close. But I know how to check.

    If I have two vectors and I want to know if they're perpendicular, well, I can take their dot product.

    $$
    \vec{d} \cdot \vec{n} = (3, -2) \cdot (2, 3) = 6-6=0
    $$

    Hence, the two vectors are indeed orthogonal.

    In fact, I didn't just pull $\vec{n}$ out of nowhere. This vector is a special vector, and it has a special name: The vector $\vec{n}$ is known as a normal vector.

### Definition

A normal vector to a line is a vector, $\vec{n}$, which is orthogonal to the direction vector, $\vec{d}$, of the line.

### Check Your Understanding A

#### Question

State a normal vector for the line in $\mathbb{R}^2$ with the following equation:

$x=(-(4 t))-1$, $y=4 t+5$

Note: Answer in the form $\left(x_0, y_0\right)$

??? success "Answer"

    $(-4,-4)$

    **Feedback**

    Given the parametric form with direction vector $\vec{d}=\left(d_1, d_2\right)$, then a normal vector is $\left(-d_2, d_1\right)$.

    Hence for $x=(-(4 t))-1$, $y=4 t+5$, a normal vector is $(-4,-4)$.

## Lesson Part 2

So now it's time to more formally define the scalar equation of a line in $\mathbb{R}^2$.

The scalar equation of a straight line in a plane is given by $Ax+By+C=0$ where $\vec{n}=(A,B)$ is a normal vector to the line.

So we only looked at one specific example and then we claimed that the line $Ax+By+C=0$ has this normal, $\vec{n}=(A,B)$. Well we better show that this is actually the case. Well how would we do that?

Since the normal vector is orthogonal to the line, it is orthogonal to any arbitrary segment of the line as well.

For an arbitrary line, let $\vec{n} = (A, B)$ be a normal vector to the line.

If $P_0\,(x_0, y_0)$ is a fixed point on the line, and $P\,(x, y)$ is any arbitrary point on the line (distinct from $P_0$), then $P_0P$ is a line segment. In fact, we can get the direction of the line. It would be $\overrightarrow{P_0P}$. Thus, the normal vector $\vec{n}=(A, B)$ is orthogonal to $\overrightarrow{P_0P}$, and so

$\begin{aligned} \vec{n} \cdot \overrightarrow{P_0P}&= 0 \\ (A, B) \cdot (x - x_0, y - y_0)&= 0 & \text{tip minus tail}\\ A(x - x_0) + B(y - y_0)&= 0 \\ Ax - Ax_0 + By - By_0&= 0 \\ Ax + By - (\underbrace{Ax_0 + By_0}_{\text{constant}})&= 0 & a, b, x_0, y_0 \text{ are scalar}\\ \therefore Ax + By + C&= 0 \end{aligned}$

where $A$ and $B$ are the components of the normal vector and $C = -(Ax_0 + By_0) = -(\vec{n} \cdot \overrightarrow{OP_0})$, a constant.

This is the scalar equation of a line in $\mathbb{R}^2$ with normal vector $(A, B)$.

The above derivation illustrates a useful fact about the normal vector.

If we know the coordinates of the normal vector $(A, B)$ to a line, and the coordinates of a specific point $P_0\,(x_0, y_0)$ on the line, we can quickly find the scalar equation $Ax + By + C = 0$.

How so? How would that work? Well let's go back to our previous example.

### Examples

#### Example 1 Revisited

Given the line $y = -\frac{2}{3}x + 5$, find a vector equation and parametric equations describing the line.

??? success "Solution"

    In our example, $\vec{d} = (3, -2)$.

    By inspection, a normal vector is $\vec{n} = (2, 3)$. And we can check that that works. Again, we just take $\vec{d} \cdot \vec{n}$ and make sure it's equal to $0$. So 2 comma 3 is certainly the normal vector. Any non-zero scalar multiple of $(2,3)$ would also work. So we have the normal vector.

    Since $(0,5)$ lies on the line, substitute the point and $\vec{n}$ into $Ax + By + C = 0$ and solve for $C$. Then $2x+3y+C=0$ becomes $2(0) + 3(5) + C = 0$ and so $C=-15$.

    Therefore, the scalar equation of the line is $2x+3y-15=0$ which confirms what we previously determined.

## Lesson Part 3

### Examples

Let's look at another, new example.

#### Example 2

Given $\vec{r} = (7, -1) + t(4, 3), ~ t \in \mathbb{R}$, find the scalar equation of the line.

??? success "Solution"

    Well, very quickly from the vector equation, the line has direction $\vec{d} = (4, 3)$ and passes through $P_0\,(7,-1)$.

    So if I look at the direction vector, $(4, 3)$, I can quickly by inspection get a vector perpendicular to it: $\vec{n} = (3, -4)$ is a normal vector to the line (since $\vec{d}\cdot\vec{n}=0)$.

    Again, notice what I have to do here. All I have to do is switch the $x$ and $y$ components of the direction vector and negate one of them, and I have the normal vector. But again it's always good practice to check that this dot product of these two vectors is indeed $0$.

    The scalar equation is of the form $3x - 4y + C = 0$. That is we take our normal vector $(3, -4)$, and we substitute in for $A$ and $B$.

    Further, substituting $P_0\,(7, -1)$, the specific point that this line passes through, and solving for $C$ gives $3(7) - 4(-1) + C = 0$ and so $C=-25$.

    Therefore, the scalar equation of the line is $3x - 4y - 25 = 0$.

#### Example 3

Find the vector equation of the line $4x - 7y + 12 = 0$.

??? success "Solution"

    So this time we're asked to go in the opposite direction. We're given the scalar equation of a line. We're asked for the vector equation.

    By inspection, $\vec{n} = (4, -7)$. The coefficient of the $x$ term and the coefficient of the $y$ term — there's our normal vector. And so again, by inspection, we can come up with a direction vector. Switch the $x$ and $y$ components and negate one of them, we get $\vec{d} = (7, 4)$. And check it. $28 - 28 = 0$. Good.

    Now all we need is a point on the line. Letting $y = 0$ and solving for $x$, the equation of the line becomes $4x + 12 = 0$, so $x = -3$.

    Thus, a point on the line is $P_0\,(-3, 0)$, and so a vector equation is

    $$
    \vec{r} = (-3, 0) + t(7, 4),~t \in \mathbb{R}
    $$

#### Check Your Understanding B

##### Question

Find the scalar equation of a line that is identical to the line

$x=-6 t+5$, $y=5 t$

??? success "Answer"

    $-5x-6y+25=0$

    **Feedback**

    If the given line has direction vector $\vec{d}=\left(d_1, d_2\right)$, then $\vec{n}=\left(-d_2, d_1\right)$ is a normal vector of the line.

    Thus, an equation of the line in scalar form is $-d_2 x+d_1 y+C=0$ where $C$ can be determined by substituting any point on the line, such as $(5,0)$ into the equation and solving.

#### Example 4

Find the obtuse and acute angles between the lines $l_1: -2x+5y-7=0$ and $l_2: 6x+y-4=0$.

??? success "Solution"

    Well it turns out that the angle between any pair of lines is also the angle between their normal vectors. Does this make sense? Can you prove this?

    It would be a good exercise. At the very least, you should be able to draw a picture of this for yourselves. Draw any two lines. Draw normal vectors to the lines. And see if you can at least confirm this for yourself in your mind that this would be the case that the angle between two lines is equal to the angle between their normal vectors. At any rate, we'll leave that as an exercise. Let's proceed.

    The normal vector for $l_1$ is $\vec{n_1}=(-2,5)$, and the normal vector for $l_2$ is $\vec{n_2}=(6,1)$. Again, just taking the coefficients from the scalar equations.

    And so we want to find the angle between these two normal vectors. Well, this is a problem that we have done a few times now.

    Using the equivalent forms of the dot product, we have

    $\begin{aligned}\vec{n_1} \cdot \vec{n_2}&= \lvert\vec{n_1}\rvert\lvert\vec{n_2}\rvert\cos(\theta) & \text{theta is the angle between the 2 normals}\\ (-2,5) \cdot (6,1)&= \lvert(-2,5)\rvert\lvert(6,1)\rvert\cos(\theta) \\ -12+5&= \sqrt{29}\sqrt{37}\cos(\theta) \\ -\dfrac{7}{\sqrt{29}\sqrt{37}}&= \cos(\theta) \\ \theta&=\cos^{-1}\left(-\dfrac{7}{\sqrt{29}\sqrt{37}}\right) \\ \therefore \theta&\approx 102.3^{\circ}\end{aligned}$

    Therefore, the angle between the normals $\vec{n_1}$ and $\vec{n_2}$ is approximately $102.3^{\circ}$ and so the obtuse and acute angles between the two lines are approximately $102.3^{\circ}$ and the supplement of that which is $180^{\circ}-102.3^{\circ}=77.7^{\circ}$.

    So that's it for this module. It was a nice quick short one. Next up we'll look at equations of lines, but this time will move into the third dimension, $\mathbb{R}^3$. Thanks for listening.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01—Version 1 |
| Lesson Part 3: Check Your Understanding B | Question 03—Version 1 |

## Review

### Question 01—Version 1

State a normal vector for the line in $\mathbb{R}^2$ with the following equation:

$x=(-(4 t))-1$, $y=4 t+5$

Note: Answer in the form $\left(x_0, y_0\right)$

#### Answer—Version 1

$(-4,-4)$

#### Feedback—Version 1

Given the parametric form with direction vector $\vec{d}=\left(d_1, d_2\right)$, then a normal vector is $\left(-d_2, d_1\right)$.

Hence for $x=(-(4 t))-1$, $y=4 t+5$, a normal vector is $(-4,-4)$.

### Question 01—Version 2

State a normal vector for the line in $\mathbb{R}^2$ with the following equation:

$\vec{r}=(0,-1)+t(-3,2)$

Note: Answer in the form $\left(x_0, y_0\right)$

#### Answer—Version 2

$(-2,-3)$

#### Feedback—Version 2

Given the vector form with direction vector $\vec{d}=\left(d_1, d_2\right)$, then a normal vector is $\left(-d_2, d_1\right)$.

Hence for $\vec{r}=(0,-1)+t(-3,2)$, a normal vector is $(-2,-3)$.

### Question 02

Find the scalar equation of the line that passes through the point $P(-1,1)$ and has normal vector $\vec{n}=(4,-1)$.

??? success "Answer"

    $y=5+4x$

    **Feedback**

    Given $\vec{n}=\left(n_1, n_2\right)$, the scalar equation of the line has form $n_1 x+n_2 y+C=0$. Here this gives us

    $4 x-y+C=0$

    To determine $C$, substitute in $P\left(p_1, p_2\right)$ (that is $x=1$ and $y=1$) and solve

    $4(-1)-(1)+C=0$

    which gives us $C=5$.

    The answer results from substituting this value for $C$: $4 x-y+5=0$.

### Question 03—Version 1

Find the scalar equation of a line that is identical to the line

$x=-6 t+5$, $y=5 t$

#### Answer—Version 1

$-5x-6y+25=0$

#### Feedback—Version 1

If the given line has direction vector $\vec{d}=\left(d_1, d_2\right)$, then $\vec{n}=\left(-d_2, d_1\right)$ is a normal vector of the line.

Thus, an equation of the line in scalar form is $-d_2 x+d_1 y+C=0$ where $C$ can be determined by substituting any point on the line, such as $(5,0)$ into the equation and solving.

### Question 03—Version 2

Find the scalar equation of a line that is identical to the line

$(x, y)=(1,5)+t(2,-4)$

#### Answer—Version 2

$4x+2y-14=0$

#### Feedback—Version 2

If the given line has direction vector $\vec{d}=\left(d_1, d_2\right)$, then $\vec{n}=\left(-d_2, d_1\right)$ is a normal vector of the line.

Thus, an equation of the line in scalar form is $-d_2 x+d_1 y+C=0$ where $C$ can be determined by substituting any point on the line, such as $(1,5)$ into the equation and solving.

## Exercises

1.  For the following, find a normal vector of the line and two points on the line.

    <!-- -->

    a.  $2x + y + 6 = 0$
    b.  $3x - 2y + 15 = 0$
    c.  $y - 8 = 0$
    d.  $y = 4x - 8$

2.  Determine the scalar equation of each of the following lines:

    <!-- -->

    a.  The line perpendicular to the vector $(2, 3)$ that passes through the point $(-6, 2)$.
    b.  The line that passes through $( 5, -1)$ and $(8, -3)$.
    c.  $\ell_1 : (10, -4) + t(1, -2)$
    d.  $\begin{cases} x = -3 - t \\ y = 2 + 4t \end{cases}$

3.  Write a set of possible parametric equations that describe each of the following lines:

    <!-- -->

    a.  $5x + y + 10 = 0$
    b.  $2x - 3y + 24 = 0$
    c.  $x + 3 = 0$
    d.  $y = \frac{1}{2}x + 3$

4.  Find the scalar equation of the line that is:

    <!-- -->

    a.  parallel to $2x + 3y - 8 = 0$ and has an $x$-intercept of $-3$.
    b.  perpendicular to $5x + y + 12 = 0$ and has the same $y$-intercept.

5.  Find the scalar equation and a vector equation for:

    <!-- -->

    a.  the $x$-axis
    b.  the $y$-axis

6.  Determine whether the two given lines are parallel, coincident, perpendicular, or none of these:

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (19, 12) + t(4, 3) \newline \ell_2 &: 4x + 3y - 12 = 0 \end{aligned}$
    b.  $\begin{aligned} \ell_1 &: (-1, 18) + t(2, -5) \newline \ell_2 &: 5x + 2y - 11 = 0 \end{aligned}$

7.  For each pair of lines,

    <!-- -->

    i.  Find the value(s) of $a$ that make them parallel
    ii. Find the value(s) of $a$ that make the angle between them $60^\circ$

    <!-- -->

    a.  $\begin{aligned} x + 2y + 6 &= 0 \newline 4x + ay - 20 &= 0 \end{aligned}$
    b.  $\begin{aligned} 5x + ay - 23 &= 0 \newline 2x + y + 3 &= 0 \end{aligned}$

8.  Explain why lines have scalar equations in $\mathbb{R}^2$, but not $\mathbb{R}^3$.

9.  A line has scalar equation $Ax + By + C = 0$. Determine the conditions on $A, B, C$ such that:

    <!-- -->

    a.  the line hits the origin
    b.  the line is horizontal
    c.  the line is vertical
    d.  the line is parallel to $\ell : (4, 5) + t(2, 1)$
    e.  the line is perpendicular to $\ell : (6, -1) + t(1, 4)$

10. Find the angle that the line $3x + 8y - 12 = 0$ makes with the $x$-axis.

11. Prove that the angle between the normal vectors of two lines is equal to the angle between the two lines.

??? success "Answers"

    1.  Answers may vary.

        <!-- -->

        a.  $\vec{n} = (2, 1)$. Two possible points on the line are $(0, -6), (1, -8)$; in general, $(x, -2x - 6)$.
        b.  $\vec{n} = (3, -2)$. Two possible points on the line are $(-5, 0), (-3, 3)$; in general, $\left( x, \frac{3}{2}x + \frac{15}{2} \right)$.
        c.  $\vec{n} = (0, 1)$. Two possible points on the line are $(0, 8), (1, 8)$; in general, $(x, 8)$.
        d.  $\vec{n} = (4, -1)$. Two possible points on the line are $(0, -8), (1, -4)$; in general, $(x, 4x - 8)$.

    2.  <!-- -->

        a.  $2x + 3y + 6 = 0$
        b.  $2x + 3y - 7 = 0$
        c.  $2x + y - 16 = 0$
        d.  $4x + y + 10 = 0$

    3.  Answers may vary.

        <!-- -->

        a.  $\begin{cases} x = -t \\ y = -10 + 5t \end{cases}$
        b.  $\begin{cases} x = -12 + 3t \\ y = 2t \end{cases}$
        c.  $\begin{cases} x = -3 \\ y = t \end{cases}$
        d.  $\begin{cases} x = 2t \\ y = t + 3 \end{cases}$

    4.  <!-- -->

        a.  $2x + 3y + 6 = 0$
        b.  $x - 5y - 60 = 0$

    5.  <!-- -->

        a.  Scalar: $y = 0$\
            Vector : $\vec{r} = (0, 0) + t(1, 0), t \in \mathbb{R}$
        b.  Scalar: $x = 0$\
            Vector : $\vec{r} = (0, 0) + s(0, 1), s \in \mathbb{R}$

    6.  <!-- -->

        a.  Perpendicular
        b.  Parallel (and distinct)

    7.  <!-- -->

        a.  <!-- -->

            i.  $a = 8$
            ii. $a = \dfrac{-32 \pm 20\sqrt{3}}{11}$

        b.  <!-- -->

            i.  $a = \frac{5}{2}$
            ii. $a = 40 \pm 25\sqrt{3}$

    8.  See solutions.

    9.  <!-- -->

        a.  $C = 0$; $A, B$ non-zero
        b.  $A = 0, B \neq 0$; no restrictions on $C$
        c.  $B = 0, A \neq 0$; no restrictions on $C$
        d.  $B = -2A$; $A, B$ non-zero, no restrictions on $C$
        e.  $B = 4A$; $A, B$ non-zero, no restrictions on $C$

    10. $\theta \approx 20.6^\circ$

    11. Angle between two lines is the acute angle; see diagram below.\
        ![l1 and l2 at angle theta less than or equal to 90 to each other; normals n1,n2 at angles theta](../../../assets/cemc/calculus-and-vectors/910a7dc1-answer11.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since the line is perpendicular to $(2, 3)$, $(2, 3)$ is a normal vector to the line. Hence, the scalar equation of the line is of the form $2x + 3y + C = 0$. As it passes through $(-6, 2)$,

            $$
            \begin{align*} 2(-6) + 3(2) + C &= 0 \newline C &= 6 \end{align*}
            $$

            Therefore, the scalar equation is $2x + 3y + 6 = 0$.

        b.  Since the line passes through $(5, -1)$ and $(8, -3)$, a direction vector is $(3, -2)$, and a normal vector is $(2, 3)$. Hence, the scalar equation of the line is of the form $2x + 3y + C = 0$. As it passes through $(5, -1)$,

            $$
            \begin{align*} 2(5) + 3(-1) + C &= 0 \newline C &= -7 \end{align*}
            $$

            Therefore, the scalar equation is $2x + 3y - 7 = 0$.

        c.  The direction vector is $(1, -2)$ so a normal vector is $(2, 1)$. Hence, the scalar equation is $2x + y + C = 0$. As $(10, -4)$ lies on the line,

            $$
            \begin{align*} 2(10) + (-4) + C &= 0 \newline C &= -16 \end{align*}
            $$

            Therefore, the scalar equation is $2x + y - 16 = 0$.

        d.  From the equation for $x$, $t = -3 - x$.\
            From the equation for $y$, $t = \dfrac{y - 2}{4}$. Equating the two equations for $t$,

            $$
            \begin{align*} \dfrac{y - 2}{4} &= -3 - x \newline y - 2 &= -12 - 4x \newline y &= -4x - 10 \newline \end{align*}
            $$

            Therefore, the scalar equation is $4x + y + 10 = 0$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Parallel lines have the same normal, so the line has an equation of the form $2x + 3y + C = 0$. Since the $x$-intercept is $-3$,

            $$
            \begin{align*} 2(-3) + 3(0) + C &= 0 \\ C &= 6 \end{align*}
            $$

            Therefore, the equation of the line is $2x + 3y + 6 = 0$.

        b.  Perpendicular lines have perpendicular normals. A vector normal to $5x + y + 12 = 0$ is $(5, 1)$, so a normal vector to the line is $(1, -5)$. Hence, it will have an equation of the form $x - 5y + C = 0$.

            The $y$-intercept of $5x + y + 12 = 0$ is $(0, -12)$. Since the line has the same $y$-intercept,

            $$
            \begin{align*} 0 - 5(-12) + C &= 0 \newline C &= -60 \end{align*}
            $$

            Therefore, the equation of the line is $x - 5y - 60 = 0$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The direction vector of $\ell_1$ is $(4, 3)$; a normal vector to $\ell_2$ is $(4, 3)$. Since the normal vector of one line is parallel to the direction vector of the other, the two lines must be perpendicular.
        b.  The direction vector of $\ell_1$ is $(2, -5)$; a normal vector to $\ell_2$ is $(5, 2)$. By inspection these two vectors are orthogonal, so the lines must be parallel to one another. However, $(-1, 18)$ lies on $\ell_1$ but $5(-1) + 2(18) - 11 = 20 \neq 0$, so it does not lie on $\ell_2$; therefore, the lines are parallel and distinct.

    7.  There is no solution provided for this question.

    8.  In $\mathbb{R}^3$, a line does not have a unique direction for its normal vector; conversely, for a given normal vector, no unique direction is perpendicular to it. Indeed, any line in $\mathbb{R}^3$ is always orthogonal to a *plane*, and any of the (infinitely many) vectors in the plane will be orthogonal to the line itself. Therefore, there can be no scalar equation for the line.

    9.  There is no solution provided for this question.

    10. A normal vector to $3x + 8y - 12 = 0$ is $(3, 8)$, so a direction vector is $(8, -3)$. The angle between the line and the $x$-axis is the angle between its direction vector, $(8, -3)$, and the vector $(1, 0)$. Using the dot product,

        $$
        \begin{aligned} (8, -3) \cdot (1, 0) ~&= \left\lvert (8, -3) \right\rvert \left\lvert (1, 0) \right\rvert \cos{(\theta)} \newline 8 ~&= \sqrt{73}\cos{(\theta)} \newline \cos{(\theta)} ~&= \dfrac{8}{\sqrt{73}} \newline \theta ~&\approx 20.6^\circ \end{aligned}
        $$

        Therefore, the angle between the line $3x + 8y - 12 = 0$ and the $x$-axis is approximately $20.6^\circ$.

    11. There is no solution provided for this question.
