---
title: "Parametric and Vector Equations of Lines in \\(\\mathbb{R}^2\\)"
source: "https://courseware.cemc.uwaterloo.ca/11/30/assignments/101"
course: "Calculus and Vectors"
---

# Parametric and Vector Equations of Lines in \\(\\mathbb{R}^2\\)

## Lesson Part 1

### Parametric Description of Lines in $\mathbb{R}^2$

You begin a trip from home, point $A$, travelling to point $B$ and you are walking at a constant speed.

Your position, $P \, (x,y)$, relative to your initial position, $A \, (x_0, y_0)$, changes over time, $t$.

Specifically, the $x$ and $y$ coordinates of point $P$ depend on time $t$, the amount of time that has passed since you left home (point $A$).

![](../../../assets/cemc/calculus-and-vectors/87ca6c58-cardiagram.png)

So in the diagram, we can see here that your horizontal displacement of your walk at time $t$ is $(x-x_0)$, while your vertical displacement is $(y-y_0)$.

Your velocity, $\vec{v}$, can be described by the algebraic vector $\vec{v}=(v_x, v_y)$, where $v_x$ is the horizontal component of the velocity, and $v_y$ is the vertical component of your velocity.

Using this information, we can derive a relationship between the $x$ and $y$ coordinates and time, $t$.

So to do that, we consider our distance, speed, time formula. Here we have velocity, so it's a vector. But horizontal velocity is equal to horizontal displacement divided by time. And you can see the set of equations that follow here.

$\begin{aligned} \text{horizontal velocity}&= \text{horizontal displacement} \div \text{time} \\ v_x &= \dfrac{(x - x_0)}{t} \\ v_x t &= x - x_0 \\ \therefore x&= x_0 + v_x t \end{aligned}$

When we simplify and solve for $x$, we get $x_0 + v_x t$.

And then we repeat this process, this time for vertical velocity equals vertical displacement divided by time.

$\begin{aligned} \text{vertical velocity}&= \text{vertical displacement} \div \text{time} \\ v_y&= \dfrac{(y - y_0)}{t} \\ v_y t&= y - y_0 \\ \therefore y&= y_0 + v_y t \end{aligned}$

And we simplify the equation, solve for $y$. We get $y = y_0 + v_y t$.

These two equations give the position, $P\,(x, y)$, as a function of a single variable, $t$.

Now, clearly the position of $P\,(x,y)$ could be given by a linear function. $y=mx+b$ comes to mind—it's something that we've used many times in the past—but we have instead expressed both $x$ and $y$ in terms of a third variable, $t$.

When we describe the relationship between two variables ($x$ and $y$ in this case) using a third variable ($t$ in this case), the third variable is called a parameter.

The equations describing the relationship between the two variables and the parameter are known as parametric equations.

**Parametric Equations of a Line in $\mathbb{R}^2$**

In general, the parametric equations of a straight line in a plane are of the form

$$
x = x_0 + at
$$

$$
y = y_0 + bt
$$

where $(x, y)$ is the position vector of any point on the line, $(x_0, y_0)$ is the position vector of a specific point on the line, and $(a, b)$ is a direction vector of the line; and the parameter $t \in \mathbb{R}$.

It turns out that each value of $t$ gives a unique point on the line. And we'll talk more about that later.

#### Direction Vector of a Line

So the direction vector of a line—what is the direction vector of a line? Well, not surprisingly, for a given line, $l$, any vector $\vec{d} = (a, b)$ which is parallel to the line is a direction vector of the line.

Furthermore, the slope of a line with direction vector $\vec{d} =(a, b)$ is $m= \frac{b}{a}$, provided $a \neq 0$. If $a=0$, if you think slope—rise over run—then we have a run of 0, which means that the line is vertical, provided $b \neq 0$.

![A direction vector is a vector of the same slope as the line, but at origin](../../../assets/cemc/calculus-and-vectors/a6c42c4d-directionvector.png)

Parametric equations provide an alternative description of various curves—we'll just concern ourselves with lines here—that could be difficult to express in traditional ways, like in a Cartesian equation form, such as $y = f(x)$.

## Lesson Part 2

### Examples

Finally on to some examples. That was a lot of theory, a lot of buildup there. But let's have a look at this example 1. How do we use all this information? What might we be asked to do?

#### Example 1—Part A

Give a direction vector for a line that passes through the points $A \, (7, 3)$ and $B \, (2, 4)$.

??? success "Solution"

    The easiest way to find a direction vector for a line is to find a vector between two points on the line, and as it turns out in this question, we are given just that. We're given two points on the line.

    So a direction vector for the line is $\overrightarrow{AB}$. So tip minus tail. In this manner, $\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA} = (2, 4) - (7, 3) = (-5, 1)$ will be a suitable direction vector for this line (or any non-zero scalar multiple of it would also work).

#### Example 1—Part B

Give a direction vector for a line that has slope $-\frac{3}{11}$.

??? success "Solution"

    Since slope of a line is defined as $m=\frac{\text{rise}}{\text{run}}$, as we mentioned previously, the line with slope $-\frac{3}{11}$ has a rise of $-3$ (vertical component) and a run of $11$ (horizontal component).

    Thus, the vector $(11, -3)$ would serve as a suitable direction vector.

#### Example 1—Part C

Give a direction vector for a line that is vertical and passes through the point $(5, 17)$.

??? success "Solution"

    A vertical line has a run of $0$, so the $x$-component of the direction vector will be zero.

    Furthermore, any vector of the form $(0, k), k\neq0$ is parallel to any vertical line, so we can choose whatever $k$ we want here. Again, $k\neq0$. But for simplicity, choose $k=1$. $(0, 1)$ is a good direction vector for this vertical line, any vertical line.

### Check Your Understanding A

#### Question

State a direction vector for a line parallel to $x=9-3 t$, $y=-9-t$.

Note: Answer in the form $\left(x_0, y_0\right)$.

??? success "Answer"

    $(-3,-1)$

    **Feedback**

    Any non-zero scalar multiple of the vector $(-3,-1)$ is a direction vector for a line parallel to $x=9-3 t$, $y=-9-t$.

    Note: You may be required to first find the slope of the line.

## Lesson Part 3

### Examples

#### Example 2—Part A

A line with direction vector $(4, -2)$ passes through the point $(-1, 3)$. Sketch the line.

??? success "Solution"

    OK\. Well, the line passes through this fixed point, $(-1,3)$. So we begin by plotting it. It's easy.

    A line with direction vector $\vec{d}=(4,-2)$ has slope $m=\frac{-2}{4}=-\frac{1}{2}$.

    ![The points negative 1, 3 and 4, negative 2 are plotted. A direction vector is drawn from the origin to the point 4, negative 2.](../../../assets/cemc/calculus-and-vectors/4128020d-example2b.png)

    So we have a point and a slope. Beginning at the point $(-1,3)$ and using $m=-\frac{1}{2}$, we determine a second point on the line. That is start at $(-1,3)$. Go down $1$ and right $2$ to the point $(1,2)$, and then sketch the line, $l$.

    ![](../../../assets/cemc/calculus-and-vectors/b463ea18-example2d.png)

#### Example 2—Part B

A line with direction vector $(4, -2)$ passes through the point $(-1, 3)$. Determine parametric equations of the line.

??? success "Solution"

    We know the general form for parametric equations. All that's required here is for us to substitute in the point that lies on the line.

    We just have the one that's given in the question, $(-1,3)$. So we can substitute it in for $(x_0,y_0)$. And our $(a,b)$, or direction vector for the line, is $(4, -2)$.

    We substitute this vector in, and we get the parametric equations for the line.

    So the line passing through the point $(-1,3)$ with direction $(4,-2)$ has parametric equations

    $\begin{aligned}x&= x_0 + at = -1+4t & \\ y&= y_0 + bt = 3-2t, t \in \mathbb{R} \end{aligned}$

    Make sure that at the end of these parametric equations that you do write that $t \in \mathbb{R}$—a good practice to put that in.

#### Example 2—Part C

A line with direction vector $(4, -2)$ passes through the point $(-1, 3)$. Determine three other points on this line.

??? success "Solution"

    Well, there are many ways to do this. We have two points already from our sketch. We know that $(-1,3)$ was on the line. We found the $(1,2)$ on the line. We could continue with using the slope to find other points.

    Or since we just found the parametric equations (recall that the parametric equations are $x=-1 + 4t$ and $y=3-2t$), then why don't we substitute in different values for $t$ into the parametric equations? Each value of $t$ gives a unique point on the line.

    So substitute $t = 1$, for example, into the parametric equations. And we get $(3,1)$.

    Substituting $t=1,2,$ and $3$, in turn, into the parametric equations of the line gives the $3$ points: $(3,1), (7,-1), (11,-3)$, each of which lies on the line.

    In fact, substitute in $t$ equals whatever value you want, any real number. We want the points to be different than the ones we already have. So, for example, we don't want to substitute in $t = 0$, because that gives us the original point that we used from the question: $(-1,3)$.

#### Example 2—Part D

A line with direction vector $(4, -2)$ passes through the point $(-1, 3)$. Does the point $(-10, 9)$ lie on the line?

??? success "Solution"

    OK, well, again, well, this is a question that we could do using slope and point. But we have these parametric equations. So we'll use them again.

    If $(-10, 9)$ lies on the line, then its components ($x=-10$ and $y=9$) must satisfy the parametric equations simultaneously (at the same time).

    $\begin{aligned} x&= -1+4t \\ -10&= -1+4t & \text{substitute the x-coordinate for the point}\\ -9&= 4t \\ t&=- \dfrac{9}{4}\end{aligned}$

    And we do the exact same thing for $y$.

    $\begin{aligned} y&= 3-2t \\ 9&= 3-2t \\ 6&= -2t \\ t&=-3\end{aligned}$

    And notice what happens here, that we get two different values for $t$. If $(-10, 9)$ lies on this line, then these $t$ values need to be equal. That is, we have a contradiction here.

    And it turns out that there is no value of $t$ such that both components satisfy the parametric equations simultaneously, so $(-10, 9)$ is not on the line.

#### Example 2—Part E

A line with direction vector $(4, -2)$ passes through the point $(-1, 3)$. Express the equation of the line in $y = mx + b$ form.

??? success "Solution"

    Well, certainly, we have enough information to do this at this point. This would be a question that now could have done back in grade 9 or 10, easily.

    To express the equation of a line in $y=mx+b$ form given its parametric equations, we have a number of different approaches that we may take.

    **Method 1**

    Since we know the slope (we calculated it earlier) is $m=-\frac12$ and the line passes through the point $(-1,3)$, then substituting these into the general form gives

    $\begin{aligned} y&= mx+b \\ 3&= -\frac12(-1)+b \\ b&=\frac52 \end{aligned}$

    and so the equation of the line is $y=-\dfrac12 x+\dfrac52$.

    **Method 2**

    Or alternatively, we could use the parametric equations. And how would we do that?

    We begin by solving the equation $x=-1+4t$ for $t$.

    We get

    $\begin{aligned} x&= -1+4t \\ 4t&=x+1 \\ t&= \dfrac{x+1}{4} \end{aligned}$

    and then we substitute this into the parametric equation for $y$ and simplify.

    Since it's the same value $t$ in both of the $x$ and $y$-coordinates, then we're able to do this. And we simplify it down into $y = mx + b$ form again.

    $\begin{aligned} y&= 3-2t \\ y&= 3-2\left(\dfrac{x+1}{4}\right) \\ y&= 3 - \frac12 x-\frac12 \\ y&= -\frac 12 x +\frac 52 \end{aligned}$

    Therefore, the equation of the line is $y = -\dfrac 12 x +\dfrac 52$.

    So we get this equation once we substitute in $t = \dfrac{x+1}{4}$. And sure enough, we get the exact same equation that we did from the first method.

### Check Your Understanding B

#### Question

Find the parametric equations of the line that passes through the point $P(2,-1)$ with direction vector $\vec{d}=(1,-4)$.

Your answer should be of the form $(x, y)=(a+b t, c+d t)$.

??? success "Answer"

    $(x, y)=(2+t, -1-4t)$

    **Feedback**

    To form the parametric equation for $x$, add the general scalar multiple of the $x$ component of the direction vector, $t$, to the $x$ coordinate of $P$. This gives us $x=2+t$. Similary, the parametric equation for $y$ is $y=-1-4 t$.

    Hence **one** possible solution is $x=2+t$, $y=-1-4 t$.

    Note: Parametric equations are **not** unique!

    e.g., $x=3+2 t$, $y=-5-8 t$ is also a solution to this problem.

## Lesson Part 4

### Examples

#### Example 3

By placing suitable restrictions on the parameter, use parametric equations to describe the line segment from $A\,$($-3, -1)$ to $B\,$ ($4, 2)$.

So notice that word “segment” in there. We're not talking about the equation of a line now. We're talking about a line segment.

??? success "Solution"

    First, we'll proceed to find the equation of the line. The entire line. Forget the word segment for a moment.

    We determine the direction of the line. Well, we have two points on the line. So a direction vector would be given by $\overrightarrow{AB}$, which is given by $\overrightarrow{AB}=(7,3)$.

    And we have a point on the line. Take your pick. Two choices here. Choose $(4, 2)$. The line passing through the point $(4,2)$ with direction $(7,3)$ has parametric equations

    $\begin{aligned} x&= x_0 + at = 4+7t \\ y&= y_0 + bt=2+3t, t\in \mathbb{R} \end{aligned}$

    We require the segment of this line for which $-3 \leq x\leq 4$. Again, I get that from the $x$-coordinates of points $A$ and $B$ in the question.

    That is, we have a line with a fixed domain: $[-3,\ 4]$. Well, we return to the parametric equation for $x$, that is $x = 4 + 7t$. So I substitute $4 + 7t$ in for $x$ into this inequality. And I solve for $t$.

    $\begin{aligned} -3 &\leq 4+7t \leq 4 \\ -7 &\leq 7t \leq 0 & \text{subtract 4 from all parts of the inequality}\\ -1 &\leq t \leq 0 & \text{divide by 7} \end{aligned}$

    Since I'm dividing by a positive, the inequality signs maintain their current direction.

    Notice that the restriction on $y$, $-1\leq y\leq2$, gives the same restriction on $t$.

    That is, repeat this process with $y$:

    $\begin{aligned} -1 &\leq 2+3t \leq 2 \\ -3 &\leq 3t \leq 0 \\ -1 &\leq t \leq 0 \end{aligned}$

    So while this provides a way to check our restriction on $t$ to make sure that we have it correct, it is not necessary for us to solve both of these inequalities.

    The parametric equations for the line segment from $A\,(-3,-1)$ to $B\,(4,2)$ are

    $\begin{aligned} x&= 4+7t \\ y&=2+3t \text{ for }-1\leq t \leq 0, t\in \mathbb{R}\end{aligned}$

    So these $t$ values are restricting our domain and range so that we just get the segment from $A$ to $B$.

## Lesson Part 5

### The Vector Equation of a Line in $\mathbb{R}^2$

So next we move on to a different form of the equation of a line. It's called the vector equation of a line.

The parametric description of a line

$\begin{aligned} x &= x_0 + at \\ y &= y_0 + bt, \ t \in \mathbb{R} \end{aligned}$

can be combined into a single vector equation

$$
(x, y) = (x_0, y_0) + t(a, b), \ t \in \mathbb{R}
$$

where $(a, b)$ is a direction vector for the line.

Vector Equation of a Line in $\mathbb{R}^2$

In general, the vector equation of a straight line in a plane is

$$
\vec{r} = (x_0, y_0) + t(a, b), \ t\in \mathbb{R}
$$

where $\vec{r} = (x, y)$ is the position vector of any point on the line, $(x_0, y_0)$ is the position vector of a specific point on the line, and $(a, b)$ is a direction vector of the line, and the parameter $t \in \mathbb{R}$.

So geometrically, what just happened? Well, the vector equation of the line gives the position vector, $\overrightarrow{OP}$, of any point, $P$, on the line (having direction $\vec{d}=(a, b)$).

![Point O is at the origin. Point P not is at x not, y not. Point P is at (x, y). t times vector d crosses through P and P not.](../../../assets/cemc/calculus-and-vectors/1e912b7b-geometricveceqn.png)

So looking at the diagram here,

$\begin{aligned} \overrightarrow{OP} & = \overrightarrow{OP_0} + \overrightarrow{P_0P} & \text{triangle law of vector addition} \\ \overrightarrow{OP} &= \overrightarrow{OP_0} + t\vec{d} \\ (x, y) &= (x_0, y_0) + t(a, b) \\ \vec{r} &= (x_0, y_0) + t(a, b),\ t\in \mathbb{R} \end{aligned}$

$\overrightarrow{P_0P}$ is just some appropriate scalar multiple of the direction vector of the line, $t \vec{d}$.

For which $t$? So I mentioned that $\overrightarrow{OP}= \overrightarrow{OP_0} + t\vec{d}$, so some scalar multiple of $\vec{d}$, but which scalar multiple of $\vec{d}$? What is $t$? Well, the truth is $t$ is any real number. And as we change the value of $t$, the location of $P$ changes. And this is the whole idea. $P$ will stay on the same line, because all we are doing is scaling $\vec{d}$. But by allowing $t$ to be all real numbers, we get all possible points $(x, y)$, giving us this entire line.

## Lesson Part 6

### Examples

#### Example 4

State a vector equation of the line passing through $P\, (-4, 6)$ and $Q\, (2, 3)$.

??? success "Solution"

    Well, we need a direction vector. So $\overrightarrow{PQ}$ will work. $\overrightarrow{PQ} = (6, -3)$ is a direction vector of the line.

    We need a point on the line. We have our choice of two. Choose $P\,(-4, 6)$ as a point on the line.

    Substitute them into the general form for a vector equation, and a vector equation for the line is

    $$
    \vec{r} = (-4, 6) + t(6, -3),\ t \in \mathbb{R}
    $$

    Notice that we may also choose $Q$ as a point on the line.

    And in fact, there was no requirement that we use $(6, -3)$ as the direction vector. That was just convenient as we had two points on the line. We could have chosen any non-zero scalar multiple of $\overrightarrow{PQ}$, say $\frac13(6, -3)=(2, -1)$, to describe the line.

    This gives a completely different looking equation

    $$
    \vec{r} = (2, 3) + s(2, -1),\ s \in \mathbb{R}
    $$

    which is an equally valid vector equation of the exact same line passing through $P\, (-4, 6)$ and $Q\, (2, 3)$.

    **Note:** This demonstrates that the vector equation of a line is not unique; there are infinitely many ways to write a line as a vector equation. And so, too, then are there infinitely many ways to write a line in parametric form.

#### Check Your Understanding C

##### Question

Find the vector equation of the line that passes through the point $P(3,-2)$ with direction vector $\vec{d}=(-2,4)$.

Your answer should be of the form $\vec{r}=\left(x_0, y_0\right)+t(a, b)$.

??? success "Answer"

    $\vec{r}=(3,-2)+t(-2,4)$

    **Feedback**

    To form the vector equation, simply multiply the direction vector by $t$ and add it to the position vector for point $P$.

    Hence **one** possible solution is $\vec{r}=(3,-2)+t(-2,4)$.

    Note: Vector equations are **not** unique!

    e.g., $\vec{r}=(1,2)+t(-4,8)$ is also a solution to this problem.

#### Example 5

Are the lines $l_1: \vec{u} = (-1, 1) + s(6, 9)$ and $l_2: \vec{v} = (-9, -11) + t(-2, -3)$ coincident? (That means are they the exact same line?)

??? success "Solution"

    First, check if the direction vectors are parallel. Clearly, if they aren't parallel, then we don't have to go any further. These lines can't possibly be coincident if they're not parallel.

    By inspection, the direction vector for $l_1$ is $(6, 9) = -3(-2, -3)$, so they are scalar multiples of one another and thus the lines are at least parallel to each other.

    So now we must continue on. To determine if they are coincident, check if the lines share a common point. Well, they share lots of common points given that they're parallel, but we have to show that they share at least one common point.

    The point $(-1, 1)$ is on $l_1$. So the question is does $(-1, 2)$ lie on $l_2$? We substitute this point into $l_2$ to check if it satisfies the equation.

    $\begin{aligned} (-1, 1)&= (-9, -11) + t(-2, -3) \\ -1&= -9 - 2t & (1) & \hspace{1cm}\text{by equating x-components} \\ 1&= -11 - 3t & (2) & \hspace{1cm}\text{by equating y-components} \end{aligned}$

    From this, we solve equation $(1)$ to get $t = -4$.

    And I guess given our previous example, you're probably guessing that you know what needs to happen here for these two lines to be coincident. That is, we need to solve $(2)$ and get that exact same value for $t$.

    We do this, and sure enough, from equation $(2)$, we also solve to get $t=-4$.

    Hence, there is a value of $t$ for which $(-1, 1) = (-9, -11) + t(-2, -3)$, and so $(-1, 1)$ also lies on $l_2$.

    Since $l_1$ and $l_2$ are parallel and share a common point, then they must be coincident.

    Well, that's the end of this module. I thank you for listening. We will move on in the next module and have a look at the scalar equation of a line in $\mathbb{R}^2$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 02—Version 1 |
| Lesson Part 3: Check Your Understanding B | Question 01 |
| Lesson Part 6: Check Your Understanding C | Question 03 |

## Review

### Question 01

Find the parametric equations of the line that passes through the point $P(2,-1)$ with direction vector $\vec{d}=(1,-4)$.

Your answer should be of the form $(x, y)=(a+b t, c+d t)$.

??? success "Answer"

    $(x, y)=(2+t, -1-4t)$

    **Feedback**

    To form the parametric equation for $x$, add the general scalar multiple of the $x$ component of the direction vector, $t$, to the $x$ coordinate of $P$. This gives us $x=2+t$. Similary, the parametric equation for $y$ is $y=-1-4 t$.

    Hence **one** possible solution is $x=2+t$, $y=-1-4 t$.

    Note: Parametric equations are **not** unique!

    e.g., $x=3+2 t$, $y=-5-8 t$ is also a solution to this problem.

### Question 02—Version 1

State a direction vector for a line parallel to $x=9-3 t$, $y=-9-t$.

Note: Answer in the form $\left(x_0, y_0\right)$.

#### Answer—Version 1

$(-3,-1)$

#### Feedback—Version 1

Any non-zero scalar multiple of the vector $(-3,-1)$ is a direction vector for a line parallel to $x=9-3 t$, $y=-9-t$.

Note: You may be required to first find the slope of the line.

### Question 02—Version 2

State a direction vector for a line parallel to the line through $(-1,7)$ and $(7,-1)$.

Note: Answer in the form $\left(x_0, y_0\right)$.

#### Answer—Version 2

$(-2,2)$

#### Feedback—Version 2

Any non-zero scalar multiple of the vector $(-2,2)$ is a direction vector for a line parallel to $(-1,7)$ and $(7,-1)$.

Note: You may be required to first find the slope of the line.

### Question 03

Find the vector equation of the line that passes through the point $P(3,-2)$ with direction vector $\vec{d}=(-2,4)$.

Your answer should be of the form $\vec{r}=\left(x_0, y_0\right)+t(a, b)$.

??? success "Answer"

    $\vec{r}=(3,-2)+t(-2,4)$

    **Feedback**

    To form the vector equation, simply multiply the direction vector by $t$ and add it to the position vector for point $P$.

    Hence **one** possible solution is $\vec{r}=(3,-2)+t(-2,4)$.

    Note: Vector equations are **not** unique!

    e.g., $\vec{r}=(1,2)+t(-4,8)$ is also a solution to this problem.

## Exercises

1.  Determine if the following points are on the line $\ell : (-4, 3) + t(3, 2)$.

    <!-- -->

    a.  $(-1, 5)$
    b.  $(10, 7)$
    c.  $(-16, -5)$
    d.  $(8.5, 0)$
    e.  $(4, -3)$

2.  For the line defined by $\ell : \begin{cases} x = -3 - t \\ y = 2 + 2t \end{cases}$, state the coordinates of

    <!-- -->

    a.  the $y$-intercept
    b.  the $x$-intercept
    c.  the point where $x = 12$
    d.  the point where $y = 38$

3.  Rewrite each of the equations below into the specified form.

    <!-- -->

    a.  $\ell_1: (7, 2) + t(3, -2) ~$ into parametric form
    b.  $\begin{cases} x = 32 - 3t \\ y = 26 + 4t \end{cases} ~$ into vector form

4.  Find the equation of the line and write in the specified form:

    <!-- -->

    a.  the line parallel to $\vec{d} = (2, 3)$ that hits the point $(1, 4)$, in parametric form.
    b.  the line that passes through the points $(2, 4)$ and $(5, 13)$, in vector form.
    c.  the vertical line through $(4, -2)$, in parametric form.
    d.  the line with the same $x$-intercept as $\ell_1 : (3, 6) + t(1, -2)$, and the same $y$-intercept as $\ell_2 : (8, 4) + s(-1, 3)$, in vector form.

5.  For the following, determine if the two lines given are parallel, perpendicular, or neither, and explain your reasoning.

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (7, 12) + t(5, 8) \newline \ell_2 &: (-19, 3) + s(8, 5) \end{aligned}$
    b.  $\ell_1 : \begin{cases} x = -31 - 3t \\ y = 17 + t \end{cases} \qquad \qquad ~~~ \ell_2 : \begin{cases} x = 31 + 12s \\ y = -17 - 4s \end{cases}$
    c.  $\ell_1 : (23, 18) + t(-5, 4) \qquad \qquad \ell_2 : \begin{cases} x = -18 + 6s \\ y = 22 + \frac{15}{2}s \end{cases}$

6.  Determine if the two given equations represent two different lines or the same line.

    <!-- -->

    a.  $\ell_1 : (7, 1) + t(-3, 1) \qquad \qquad \ell_2 : \begin{cases} x = 7 - 3s \\ y = 1 + s \end{cases}$
    b.  $\begin{aligned} \ell_1 &: (5, 2) + t(3, 1) \newline \ell_2 &: (14, 6) + s(6, 2) \end{aligned}$
    c.  $\ell_1 : \begin{cases} x = 2 + 4t \\ y = 5 - t \end{cases} \qquad \qquad \ell_2 : \begin{cases} x = 3 + 8s \\ y = 9 - 4s \end{cases}$
    d.  $\ell_1 : \begin{cases} x = 12 + 3t \\ y = 6 - t \end{cases} \qquad \qquad \ell_2 : \begin{cases} x = 3 - 6s \\ y = 9 + 2s \end{cases}$

7.  Points $A~(5, 2), B~(-3, 6)$, and $C~(13, 14)$ are the vertices of a triangle. By placing suitable restrictions on the parameters, use vector equations to describe each of the three line segments that make up the three sides of $\triangle{ABC}$.

8.  Find the angle between each pair of lines.

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (16, 12) + t(2, 3) \newline \ell_2 &: (15, -4) + s(7, -1) \end{aligned}$
    b.  $\ell_1 : \begin{cases} x = 12 + 4t \\ y = 15 + 3t \end{cases} \qquad \qquad \ell_2 : \begin{cases} x = 32 + 6s \\ y = -12 + 5s \end{cases}$

9.  Find the value(s) of $a$ so that each of the following pairs of lines intersect exactly at a single point.

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (4, 5) + t(5, 3) \newline \ell_2 &: (11, -3) + s(a, -12) \end{aligned}$
    b.  $\ell_1 : \begin{cases} x = 20 + 3t \\ y = -10 + at \end{cases} \qquad \qquad \ell_2 : \begin{cases} x = 6 + s \\ y = 14 + 5s \end{cases}$

10. A line with vector equation $\vec{r} = (-2, -9) + t(1, 8)$ intersects the parabola $y = 2x^2 - 3x + 1$ at the points $A$ and $B$. Determine the length of $AB$.

??? success "Answers"

    1.  <!-- -->

        a.  On $\ell$
        b.  Not on $\ell$
        c.  On $\ell$
        d.  Not on $\ell$
        e.  Not on $\ell$

    2.  <!-- -->

        a.  $(0, -4)$
        b.  $(-2, 0)$
        c.  $(12, -28)$
        d.  $(-21, 38)$

    3.  <!-- -->

        a.  $\begin{cases} x = 7 + 3t \\ y = 2 - 2t \end{cases}$
        b.  $\vec{r} = (32, 26) + t(-3, 4), t \in \mathbb{R}$

    4.  Answers may vary.

        <!-- -->

        a.  $\begin{cases} x = 1 + 2t \\ y = 4 + 3t \end{cases}, t \in \mathbb{R}$
        b.  $\vec{r} = (2, 4) + t(1, 3), t \in \mathbb{R}$
        c.  $\begin{cases} x = 4 \\ y = -2 + t \end{cases}, t \in \mathbb{R}$
        d.  $\vec{r} = (6, 0) + t(3, -14), t \in \mathbb{R}$

    5.  <!-- -->

        a.  Neither; direction vectors not scalar multiples and their dot product is non-zero
        b.  Parallel; direction vectors are scalar multiples of each other
        c.  Perpendicular; dot product of direction vectors is $0$

    6.  <!-- -->

        a.  Same line; direction vectors parallel and they share a common point
        b.  Different line; direction vectors parallel but no points of intersection
        c.  Different line; direction vectors not parallel
        d.  Same line; direction vectors parallel and they share a common point

    7.  Note: restrictions on the parameter will vary as the equation of the line varies.

        $$
        \begin{aligned} \overrightarrow{AB} &: \vec{r_{AB}} = (5, 2) + t(-8, 4), 0 \leq t \leq 1 \newline \overrightarrow{AC} &: \vec{r_{AC}} = (5, 2) + s(8, 12), 0 \leq s \leq 1 \newline \overrightarrow{BC} &: \vec{r_{BC}} = (13, 14) + u(16, 8), -1 \leq u \leq 0 \end{aligned}
        $$

    8.  <!-- -->

        a.  $\theta \approx 64.4^\circ$
        b.  $\theta \approx 2.9^\circ$

    9.  <!-- -->

        a.  $a \neq -20, a \in\mathbb{R}$
        b.  $a \neq 15$

    10. $\dfrac{\sqrt{10985}}{2}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  At $x = 0$, $0 = -3 - t$ so $t = -3$. Then $y = 2 + 2(-3) = -4$, so the $y$-intercept is $(0, -4)$.
        b.  At $y = 0$, $0 = 2 + 2t$ so $t = -1$. Then $x = -3 - (-1) = -2$, so the $x$-intercept is $(-2, 0)$.
        c.  At $x = 12$, $12 = -3 - t$ so $t = -15$. Then $y = 2 + 2(-15) = -28$, so the point is $(12, -28)$.
        d.  At $y = 38$, $38 = 2 + 2t$ so $t = 18$. Then $x = -3 - (18) = -21$, so the point is $(-21, 38)$.

    3.  There is no solution provided for this question.

    4.  Answers may vary.

        <!-- -->

        a.  The line has vector equation $\vec{r} = (1, 4) + t(2, 3), t \in \mathbb{R}$. In parametric form, this is $\begin{cases} x = 1 + 2t \\ y = 4 + 3t \end{cases}, t \in \mathbb{R}$.
        b.  The direction vector of a line is given by $\vec{d} = (5, 13) - (2, 4) = (3, 9)$, or equivalently, $(1, 3)$. Since $(2, 4)$ is a point on the line, the line has vector equation $\vec{r} = (2, 4) + t(1, 3), t \in \mathbb{R}$.
        c.  Since the line is vertical, its direction vector is $(0, 1)$ and hence it has vector equation $\vec{r} = (4, -2) + t(0, 1), t \in \mathbb{R}$. In parametric form, this is $\begin{cases} x = 4 \\ y = -2 + t \end{cases}, t \in \mathbb{R}$.
        d.  For $\ell_1$, at $y = 0$, $0 = 6 - 2t$ so $t = 3$. Then, $x = 3 + (3) = 6$ and the $x$-intercept is $(6, 0)$.\
            For $\ell_2$, at $x = 0$, $0 = 8 - s$ so $s = 8$. Then, $y = 4 + 3(8) = 28$ and the $y$-intercept is $(0, 28)$.\
            The direction vector of the line is then $\vec{d} = (6, 0) - (0, 28) = (6, -28)$, or equivalently, $(3, -14)$. Since $(6, 0)$ is a point on the line, the line has vector equation $\vec{r} = (6, 0) + t(3, -14), t \in \mathbb{R}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Writing $\ell_2$ in vector form as $\vec{r} = (7, 1) + t(-3, 1)$, we see the two lines are the same as they share a common point and have the same direction vector.

        b.  We note that the direction vectors of the lines are scalar multiples and hence parallel, so the lines are at the very least parallel.\
            $(5, 2)$ lies on $\ell_1$, so if it also lies on $\ell_2$, then $5 = 14 + 6s$ and $2 = 6 + 2s$.

            From the first equation, $s = -\frac{3}{2}$. But then, $2 \neq 6 + 2(-\frac{3}{2}) = 3$, so $(5, 2)$ does not lie on $\ell_2$. Thus, the lines are parallel, but distinct.

        c.  The direction vector for $\ell_1$ is $\vec{d_1} = (4, -1)$, which is not a scalar multiple of the direction vector for $\ell_2$, $\vec{d_2} = (8, -4)$. Hence, the lines must be different.

        d.  The direction vector of $\ell_1$ is $\vec{d_1} = (3, -1)$ and the direction vector of $\ell_2$ is $\vec{d_2} = (-6, 2) = -2(3, -1)$, so the lines are parallel. Note that $(12, 6)$ lies on $\ell_1$ (by letting $t = 0$), and $(12, 6)$ lies on $\ell_2$ (by letting $s = -\frac{3}{2}$). Thus, the two lines share a common point; therefore, they are the same line.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  $\ell_1$ has direction vector $\vec{d_1} = (2, 3)$ and $\ell_2$ has direction vector $\vec{d_2} = (7, -1)$. Then

            $$
            \begin{aligned} \vec{d_1} \cdot \vec{d_2} &= \left\lvert \vec{d_1} \right\rvert \left\lvert \vec{d_2} \right\rvert \cos{(\theta)} \newline (2, 3) \cdot (7, -1) &= \sqrt{2^2 + 3^2} \sqrt{7^2 + (-1)^2} \cos{(\theta)} \newline 11 &= \sqrt{13}\sqrt{50}\cos{(\theta)} \newline \cos{(\theta)} &= \dfrac{11}{\sqrt{650}} \newline \therefore ~ \theta &\approx 64.4^\circ \end{aligned}
            $$

        b.  $\ell_1$ has direction vector $\vec{d_1} = (4, 3)$ and $\ell_2$ has direction vector $\vec{d_2} = (6, 5)$. Then

            $$
            \begin{aligned} \vec{d_1} \cdot \vec{d_2} &= \left\lvert \vec{d_1} \right\rvert \left\lvert \vec{d_2} \right\rvert \cos{(\theta)} \newline (4, 3) \cdot (6, 5) &= \sqrt{4^2 + 3^2} \sqrt{6^2 + 5^2} \cos{(\theta)} \newline 39 &= 5\sqrt{61}\cos{(\theta)} \newline \cos{(\theta)} &= \dfrac{39}{5\sqrt{61}} \newline \therefore ~ \theta &\approx 2.9^\circ \end{aligned}
            $$

    9.  There is no solution provided for this question.

    10. The parametric equations for the line are given by $\begin{cases} x = -2 + t \\ y = -9 + 8t \end{cases}$. Substituting these into the equation of the parabola,

        $$
        \begin{aligned} y &= 2x^2 - 3x + 1 \newline -9 + 8t &= 2(-2 + t)^2 - 3(-2 + t) + 1 \newline -9 + 8t &= 2(t^2 - 4t + 4) + 6 - 3t + 1 \newline -9 + 8t &= 2t^2 - 8t + 8 + 6 - 3t + 1 \newline -9 + 8t &= 2t^2 - 11t + 15 \newline 0 &= 2t^2 - 19t + 24 \newline 0 &= (2t - 3)(t - 8) \newline t &= \frac{3}{2}, 8 \end{aligned}
        $$

        So, the points on the line that intersect the parabola occur when $t = \frac{3}{2}, 8$. Substituting these into the parametric equations,

        $$
        \begin{aligned} x ~&= -2 + \frac{3}{2} \newline &= -\frac{1}{2} \newline y ~&= -9 + 8\left( \frac{3}{2} \right) \newline &= 3 \end{aligned}
        $$

        $$
        \begin{aligned} x ~&= -2 + 8 \newline &= 6 \newline y~ &= -9 + 8(8) \newline &= 55 \end{aligned}
        $$

        Let $A = \left( -\frac{1}{2}, 3 \right)$ and $B = (6, 55)$. Then the length of $AB$ is

        $$
        \begin{aligned} \left\lvert AB \right\rvert &= \sqrt{\left( 6 - \left(-\frac{1}{2}\right) \right)^2 + (55 - 3)^2 } \newline &= \sqrt{ \left( \frac{13}{2} \right)^2 + 52^2 } \newline &= \dfrac{\sqrt{10985}}{2} \end{aligned}
        $$
