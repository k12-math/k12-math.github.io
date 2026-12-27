---
title: "Lesson 1: Solving Quadratic Equations"
source: "https://courseware.cemc.uwaterloo.ca/43/149/assignments/1178"
course: "Quadratic Relations"
---

# Lesson 1: Solving Quadratic Equations

## Let's Start Thinking

### Solving Equations

Solving equations is something that we spend a lot of time doing in math.

A common problem solving strategy is to create an equation that represents a given situation and solve it.

!!! info ""

    Recall

    A solution of an equation is a value that satisfies the equation.

    That is, a solution is a value that, if substituted into the equation, will make the equation true.

So far in your study of math, you have probably encountered linear equations, which have only one solution.

For example: **​​**​​​​​​

$3x-7=8$

Solution:

$x=5$, since $3(5)-7=8$.

This lesson will introduce the idea of quadratic equations, which are more complicated than linear equations.

These types of equations often have more than one solution, and so solving them requires some more complicated algebraic techniques.

In this lesson, we will also see some contexts and problems that lead to quadratic equations.

!!! abstract "Lesson goals"

    <!-- -->

    -   Recognize quadratic equations.
    -   Solve quadratic equations in various forms by graphing, by applying inverse operations, and by factoring.
    -   Check solutions to quadratic equations by graphing or by performing a formal check.
    -   Solve application problems that involve solving a quadratic equation.

### Try This

The graph of the quadratic relation $y=-3(x-4)^2+9$ is shown here.

![The quadratic relation goes through points (2,-3), (3, 6), (4, 9), (5, 6), and (6, -3).](../../../assets/cemc/quadratic-relations/75cefe51-Case2.svg)

This relation has two zeros, although it is difficult to identify their exact values on the graph. Can you calculate the values of the zeros algebraically?

## What Is a Quadratic Equation?

### Quadratic Equations

!!! info ""

    Recall

    A quadratic relation can be written as $y=ax^2+bx+c$, where $a$, $b$, and $c$ are real numbers and $a \neq 0$.

This equation describes the relationship between the two variables $x$ and $y$, where $x$ can take on any value. Although it looks quite similar, this is different from a quadratic equation in $x$. We say "in $x$" to signify that the variable in this equation is $x$.

!!! info ""

    A quadratic equation in $x$ can be written as $ax^2+bx+c = 0$, where $a$, $b$, and $c$ are real numbers and $a \neq 0$.

Notice that this differs from a quadratic relation, in that this equation contains only one variable, $x$. In order for this equation to be true, there are limited values that $x$ can take on.

Here are some examples of quadratic equations in $x$:

<!-- -->

-   $x^2+x=1$
-   $(3x-4)(2x+5)=0$
-   $-4(x+1)^2+7=2$
-   $x^2=9x$
-   $x^2-6=10$

Even though they are not all currently in the form $ax^2+bx+c = 0$, they could be written in that form, either by expanding and simplifying, or rearranging the equation so that one side of the equation equals $0$.

Notice that the value of $b$ is allowed to be $0$. That is, the equation does not have to have an $x$-term to be quadratic.

Here are some examples that use the variable $y$ or $t$ instead.

<!-- -->

-   $y^2-6y+8=0$
-   $-4.9t^2+22.78t+1=0$

Here are some equations that are **not** quadratic equations.

<!-- -->

-   $2x-8=6$
-   $x^3-x^2+x-1=0$

As mentioned earlier, an equation must have an $x^2$ term to be quadratic. So the equation $2x - 8 = 6$ is not a quadratic equation. In fact, it is linear. $x^3-x^2+x-1=0$ is also not a quadratic equation, because it contains an $x^3$.

### Solutions to Quadratic Equations

It was mentioned earlier that, for a quadratic equation, there are limited values of $x$ that satisfy the equation.

The values of $x$ that satisfy a quadratic equation ​​​are called the solutions, or roots.

!!! info ""

    A quadratic equation can have $0$,$1$, or $2$ real roots (i.e., solutions that are real numbers).

Sometimes quadratic equations have imaginary solutions, but we won't worry about that for now.

e.g., $x^2-7x+16=6$ is a quadratic equation.

This equation has two solutions: $x=2$ and $x=5$.

We can check these solutions by substituting them into the left side of the equation for $x$. If the solutions are correct, they should evaluate to a value of $6$, since the right-hand side of the equation equals $6$.

**Check $x=2$:**

Substitute $x = 2$ into $x^2-7x+16$:

$\begin{aligned} x^{2}-7 x+16 &=2^{2}-7(2)+16 \\ &=4-14+16 \\ &=6 \end{aligned}$

**Check $x=5$**:

Substitute $x=5$ into $x^2-7x+16$:

$\begin{aligned} x^{2}-7 x+16 &=5^{2}-7(5)+16 \\ &=25-35+16 \\ &=6 \end{aligned}$

This means that the values of $x = 2$ and $x = 5$ satisfy the equation properly.

One way to solve a quadratic equation is by graphing. We will discuss how to use this method in the next example.

### Example 1

!!! info ""

    Use graphing technology to produce the graph of the relation $y=-2.5x^2+11.25x-0.65625$, and use the graph to solve the equations (to three decimal places):

    <!-- -->

    a.  $-2.5x^2+11.25x-0.65625=0$
    b.  $-2.5x^2+11.25x-0.65625=12$
    c.  $-2.5x^2+11.25x-0.65625=13$

??? success "Solution"

    Here is the graph of $y=-2.5x^2+11.25x-0.65625$.

    ![](../../../assets/cemc/quadratic-relations/650b1893-Example1-1.svg)

#### Solution — Part A

Solving $-2.5x^2+11.25x-0.65625=0$ is equivalent to finding the $x$-coordinates of the points on $y=-2.5x^2+11.25x-0.65625$ where $y=0$. These are the zeros.

![The function intersects the x-axis at x equals 0.059 and x equals 4.441.](../../../assets/cemc/quadratic-relations/32205b5f-Example1-2.svg)

Because we are using graphing technology, we can find the zeros to a high degree of accuracy. They are approximately $0.059$ and $4.441$.

So the solutions to $-2.5x^2+11.25x-0.65625=0$ are $x \approx 0.059$ and $x\approx4.441$.

#### Solution — Part B

Solving $-2.5x^2+11.25x-0.65625=12$ is equivalent to finding the $x$-coordinates of the points on $y=-2.5x^2+11.25x-0.65625$ where $y=12$.

Use the graphing technology to find these points. (This is typically done using the "Trace" function, or by adding the horizontal line $y=12$, as has been done here.)

![The function intersects the line, y equals 12 only once when x equals 2.25.](../../../assets/cemc/quadratic-relations/7fec5322-Example1-3.svg)

There is only one point where $y=12$: when $x=2.25$.

So the solution to $-2.5x^2+11.25x-0.65625=12$ is $x =2.25$.

#### Solution — Part C

Solving $-2.5x^2+11.25x-0.65625=13$ is equivalent to finding the $x$-coordinates of the points on $y=-2.5x^2+11.25x-0.65625$ where $y=13$.

![The function does not intersect the line y equals 13.](../../../assets/cemc/quadratic-relations/b9775d56-Example1-4.svg)

There are no points on this graph that have $y=13$.

So the equation $-2.5x^2+11.25x-0.65625=13$ has no real solutions.

!!! info ""

    **Reminder for solving by graphing:** It is only possible to get such accurate solutions from a graph by using some kind of graphing technology. If we were graphing by hand, we would not be able to achieve this level of accuracy, both in the sketch of the graph and in the solutions to the equation.

### Check Your Understanding 1

#### Question

Here is the graph of $y = 3.7x^2 - 9.54x + 1$. Use the graph to solve the equation $3.7x^2 - 9.54x + 1 = 7$.

![The points (negative 0.532, 7), (0.109, 0), (0.732, negative 4), (1.847, negative 4), (2.469, 0), and (3.101, 7) are highlighted on the function. There are horizontal lines at y equals 7, y equals 0, and y equals negative 4.](../../../assets/cemc/quadratic-relations/aa94a1e6-CYU1-DTT.svg)

??? success "Answer"

    The solutions are $x \approx -0.523$ and $x \approx 3.101$.

    **Feedback**

    The solutions to $3.7x^2 - 9.54x + 1 = 7$ are the same as the $x$-coordinates of the points on the graph $y = 3.7x^2 - 9.54x + 1$ when $y = 7$.

    When the horizontal line passes through $y = 7$, we can read the $x$-coordinates from the points of intersection. The solutions are $-0.523$ and $3.101$.

## Solving Quadratic Equations Using Inverse Operations

It is possible to alter an equation without changing the solution, as long as the same operation is performed on both sides of the equation.

For example, $x+17=3x-5$ has the same solution as ${10}(x+17)={10}(3x-5)$, which simplifies to $10x+170=30x-50$.

Usually, our purpose for performing any operations like this is to solve the equation by isolating $x$.

### Inverse Operations

The idea of inverse operations is very helpful in solving equations.

!!! info ""

    Recall

    Inverse operations are opposite operations, or operations that undo each other.

Pairs of inverse operations:

<!-- -->

-   Addition and Subtraction

-   Multiplication and Division

    Multiplying an expression by a number other than $0$ and then dividing the expression by the same number returns the original expression.

-   Square and Square Root

    If you square a number, $x$, and then take the square root of the result, this leaves you with the original number, $x$, if $x \ge 0$.

    The same thing happens if you square $\sqrt{x}$ first and then square the results.

!!! info ""

    $\sqrt{x^2}=x$ and $(\sqrt x)^2=x$ for $x \geq 0$

    Squaring a number and taking the square root are inverse operations.

Knowing this will help us solve equations that contain an $x^2$ term.

### Taking the Square Root in an Equation

Consider the equation $x^2= 16$.

This is a quadratic equation, and so it might have $0$, $1$, or $2$ real solutions. Let's try to find these solutions in two different ways.

**Method 1:** Solving by inspection

$4^2=16$ and $(-4)^2=16$

So the solutions are $x=4$ and $x=-4$.

**Method 2:** Applying inverse operations to isolate $x$

$\begin{aligned} x^{2} &=16 \\ \sqrt{x^{2}} &=\sqrt{16} \\ x &=4 \end{aligned}$

We are missing a solution!

The problem here is that when we refer to the $\sqrt{16}$, we are only talking about $+\sqrt{16}$. We need to consider that there is also a $-\sqrt{16}$.

!!! info ""

    When $k \geq 0$, $\sqrt k$ refers to the positive square root of $k$.

    If $x^2=k$, $x= \sqrt{k}$ or $x=-\sqrt{k}$. This is also written as $x= \pm \sqrt k$.

So there are two solutions to include whenever square rooting both sides of an equation, as you can see in the corrected solution.

Corrected Solution Using Method 2:

$\begin{aligned} x^2&= 16\\ x&=\pm \sqrt{16} \\ x &= \pm 4 \end{aligned}$

### Example 2 — Part A

!!! info ""

    <!-- -->

    a.  Solve $4x^2-11=14$ by applying inverse operations to isolate $x$. If the solution is not a rational number, round to two decimal places.

#### Solution — Part A

Remember that our goal is to isolate $x$.

At some point, we will need to square root both sides of the equation.

However, it is not helpful to do this as a first step.

$\begin{aligned} 4x^2-11 &=14 \\ \sqrt{4 x^{2}-11} &=\sqrt{14} \end{aligned}$

As you can see here, this equation is no easier to solve than the original.

Instead, we can add $11$ to both sides of the equation,

$\begin{aligned} 4 x^{2}-11 &=14 \\ 4 x^{2} &=25 \end{aligned}$

Next, we can divide both sides of the equation by $4$,

$x^{2} =\dfrac{25}{4}$

Finally, we can square root both sides, as long as we remember to include both roots.

$\begin{aligned} x &=\pm \sqrt{\dfrac{25}{4}} \\ x &=\pm \dfrac{5}{2} \end{aligned}$

Square root the numerator and denominator individually to obtain a simplified answer of $x =\pm \dfrac{5}{2}$.

### Example 2 — Part B

!!! info ""

    <!-- -->

    b.  Solve $-3(x+1)^2=-15$ by applying inverse operations to isolate $x$. If the solution is not a rational number, round to two decimal places.

#### Solution — Part B

First, divide both sides of the equation by $-3$

$\begin{aligned} -3(x + 1)^2 &= -15 \\ (x + 1)^2 &= 5 \end{aligned}$

We can now square root both sides,

$x + 1 = \pm \sqrt{5}$

Subtract $1$ from both sides of the equation

$x = -1 \pm \sqrt 5$

Since $\sqrt{5}$ is not a rational number, this is how we would leave the answer if we wanted the exact, or unrounded, roots of the equation.

To find the rounded answers, we can evaluate each of the solutions individually.

Use a calculator to evaluate the values of $-1 + \sqrt{5}$ and $-1 - \sqrt{5}$ to two decimal places.

$\begin{aligned} x &= -1 + \sqrt{5} \\ &\approx -1 + 2.24 \\ &\approx 1.24 \end{aligned}$

$\begin{aligned} x &= -1 - \sqrt{5} \\ &\approx -1 - 2.24 \\ &\approx -3.24 \end{aligned}$

Here, $x \approx 1.24$, or $x \approx -3.24$.

### Example 2 — Part C

!!! info ""

    <!-- -->

    c.  Solve $2(x-3)^2-72=0$ by applying inverse operations to isolate $x$. If the solution is not a rational number, round to two decimal places.

#### Solution — Part C

The steps to solving this equation are very similar to the other examples we've tried.

Start by adding $72$ to both sides of the equation,

$\begin{aligned} 2(x-3)^2-72 &= 0 \\ 2(x-3)^2 &= 72 \end{aligned}$

Divide both sides of the equation by $2$

$(x-3)^2 = 36$

This is then an appropriate time to square root both sides of the equation,

$x-3 = \pm 6$

This gives us two equations that we can solve individually

$\begin{aligned} x-3 &= 6 \\ x &= 9 \end{aligned}$

or

$\begin{aligned} x-3 &= -6 \\ x &= -3 \end{aligned}$

These are the two roots of the equation.

### Checking Solutions by Graphing

!!! info ""

    Check that $x=\pm \dfrac52$ ​are the roots of $4x^2-11=14$.

??? success "Solution"

    We can check solutions to quadratic equations by interpreting the equation graphically.

    We can use graphing technology to produce the graph of the relation $y = 4x^2-11$.

    ![The graph of the quadratic relation y equals 4 times x squared minus 11.](../../../assets/cemc/quadratic-relations/0fbb895d-Example2-2.svg)

    The roots of the equation are equivalent to the $x$-values of the relation $y = 4x^2-11$ where $y = 14$.

    ![A horizontal line at y equals 14 crosses the function twice.](../../../assets/cemc/quadratic-relations/95b4154b-Example2-3.svg)

    Notice that the graph contains the points $(-2.5, 14)$ and $(2.5, 14)$.

    ![The quadratic relation intersects the horizontal line y equals 14 at x equals negative 2.5 and x equals 2.5.](../../../assets/cemc/quadratic-relations/98027178-Example2-4.svg)

    The solution is correct.

### Formal Checks of Solutions

!!! info ""

    Check that $x=9$ and $x=-3$ are the solutions to $2(x-3)^2-72=0$.

??? success "Solution"

    We can also check solutions to quadratic equations by performing a left side, right side check. Because there are two solutions, we need to do two checks, one for each root.

    We'll start by checking the solution $x=9$ by substituting this value into the left and right sides of the equation separately.

    $\begin{aligned} \text{LS} &= 2(9-3)^2 - 72 \\ &= 2(6)^2 - 72 \\ &= 2(36) - 72 \\ &= 72 - 72 \\ &= 0 \end{aligned}$

    $\text{RS} = 0$

    The left side of the equation is equal to the right side when $x = 9$, it means that $x = 9$ is a solution.

    The other check is identical, except $x = -3$ is substituted instead.

    $\begin{aligned} \text{LS} &= 2(-3-3)^2 - 72 \\ &= 2(-6)^2 - 72 \\ &= 2(36) - 72 \\ &= 72 - 72 \\ &= 0 \end{aligned}$

    $\text{RS} = 0$

    Since the left side equals the right side again, $x = -3$ is also a solution of the equation.

### Try This Revisited

!!! info ""

    The graph of the quadratic relation $y=-3(x-4)^2+9$ is shown here.

    This relation has two zeros, although it is difficult to identify their exact values on the graph. Can you calculate the values of the zeros algebraically?

    ![A downward facing quadratic function with 5 points highlighted. The points are (2, negative 3), (3, 6), (4, 9), (5, 6), and (6, negative 3).](../../../assets/cemc/quadratic-relations/75cefe51-Case2.svg)

**Solution**

The zeros are the points at which $y=0$.

So to find them, we need to solve the equation $0=-3(x-4)^2+9$, or $-3(x-4)^2+9=0$.

Solve by applying inverse operations:

$\begin{aligned} -3(x-4)^2+9& =0 \\ -3(x-4)^2 &= -9 \\ (x-4)^2 &= 3 \\ x-4 &= \pm \sqrt 3 \\ x &= 4 \pm \sqrt 3 \end{aligned}$

Either $x = 4 + \sqrt 3$ or $x = 4 - \sqrt 3$.

So $x \approx 5.73$ or $x \approx 2.27$.

The zeros of the relation are approximately $5.73$ and $2.27$. This is consistent with what we can see on the graph.

### Check Your Understanding 2

#### Question

Identify the two solutions of the following equation. Round the solutions to two decimal places.

$-6(x + 7)^2 + 4 = -8$

??? success "Answer"

    The solutions are $x \approx -5.59$ or $x \approx -8.41$.

    **Feedback**

    The equation can be solved by applying inverse operations:

    $\begin{aligned} -6(x + 7)^2 + 4 &= -8 \\ -6(x + 7)^2 &= -12 \\ (x + 7)^2 &= 2 \\ x + 7 &= \pm \sqrt{2} \\ x &= -7 \pm \sqrt{2} \end{aligned}$

    Either $x = -7 + \sqrt{2}$ or $x = -7 - \sqrt{2}$.

    Therefore, $x \approx -5.59$ or $x \approx -8.41$.

## Solving by Factoring

!!! info ""

    If $ab=0$, then $a=0$ or $b=0$. (This includes the possibility that they are both $0$.)

    That is, if two factors multiply to $0$, at least one of the factors must be equal to $0$.

### Example 4

!!! info ""

    Solve $(3x+5)(7x-4)=0$.

**Solution**

This is a quadratic equation, since it can be expanded and written in the form $ax^2+bx+c=0$.

However, the equation is easier to solve in its current, factored form.

If $(3x+5)(7x-4)=0$, then $3x+5=0$ or $7x-4=0$ (one of the factors must equal $0$).

Solve each equation separately.

$\begin{aligned}3x+5 &= 0 \\ 3x &= -5 \\ x &= -\frac53\end{aligned}$

or

$\begin{aligned} 7x-4&=0 \\ 7x &= 4 \\ x &= \frac47 \end{aligned}$

The two solutions to $(3x+5)(7x-4)=0$ or $x=-\dfrac53$ and $x=\dfrac47$.

In this example, we saw another method for solving a quadratic equation:

!!! info ""

    It is possible to solve a quadratic equation if one side of the equation is factored. For this to be effective, the other side **must** equal $0$.

Once these conditions are met, set each of the factors equal to $0$ and solve the resulting equations. These equations should be simpler to solve than the original one.

Let's look at some more examples.

### Solving a Quadratic Equation by Factoring

Another way to solve a quadratic equation of the form $ax^2 +bx +c = 0$:

<!-- -->

-   Factor one side of the equation. For this to be effective, the other side **must** equal $0$.
-   Set each of the factors equal to $0$ and solve the resulting equations. These equations should be simpler to solve than the original one.

### Example 5

!!! info ""

    Solve $x^2+11x+24=0$.

??? success "Solution"

    **Step 1:** Factor.

    $(x+3)(x+8)=0$

    **Step 2:** Set each factor equal to $0$ and solve.

    $\begin{aligned} x + 3 &= 0 \\ x &= -3 \end{aligned}$

    or

    $\begin{aligned} x + 8 &= 0 \\ x &= -8 \end{aligned}$

### Checking Example 5

!!! info ""

    Check that $x=-3$ and $x=-8$ are the solutions to $x^2+11x+24=0$.

??? success "Solution"

    Check $x=-3$:

    $\begin{aligned} \text{LS} &= (-3)^2 + 11(-2) + 24 \\ &= 9 -33 + 24 \\ &= 0 \end{aligned}$

    $\text{RS} =0$

    Since $\text{LS}=\text{RS}$, $x=-3$ is a solution.

    Check $x=-8$:

    $\begin{aligned} \text{LS} &= (-8)^2 + 11(-8) + 24 \\ &= 64 -88 + 24 \\ &= 0 \end{aligned}$

    $\text{RS} =0$

    Since $\text{LS}=\text{RS}$, $x=-8$ is a solution.

    Notice that I used the original equation for this check, not the factored version. It is important to go back to the first version of the equation when checking solutions. Otherwise, you won't catch any factoring errors you might have made.

### Check Your Understanding 3

#### Question

Identify the two solutions of the following equation by factoring.

$x^2 + 13x + 42 = 0$

??? success "Answer"

    $x = -7$, or $x = -6$.

    **Feedback**

    The equation can be solved by factoring:

    $\begin{aligned} x^2 + 13x + 42 &= 0 \\ (x + 7)(x + 6) &= 0 \end{aligned}$

    Either $x + 7 = 0$ or $x + 6 = 0$.

    Therefore, $x = -7$, or $x = -6$.

### Why One Side Needs to Equal $0$

Let's explore why one side of the equation has to equal $0$ when solving by factoring.

Consider $(x+1)(x-3)=45$.

Unfortunately, there are many different ways that the two factors can multiply to $45$.

The factors could be:

<!-- -->

-   $1 \times 45 =45$

    <!-- -->

    -   Then $x+1=1$ and $x-3=45$ \
        This is a contradiction, $x$ can't equal two different numbers at the same time.

So we would need to consider other options.

<!-- -->

-   $-45 \times -1 =45$
-   $3 \times 15 =45$

Both of these options lead to contradictions as well.

The factors don't need to be whole numbers, either.

<!-- -->

-   $-\dfrac{45}7 \times -7 =45$
-   $60 \times \dfrac34=45$

There are an infinite number of possibilities. We might be trying combinations for a very long time before finding an answer for $x$ that works, if we even find it at all.

On the other hand, if $(x+1)(x-3)=0$, there are not nearly as many options to choose from.

We can be certain that $x+1=0$ or $x-3=0$.

When $x+1=0$, it doesn't matter what $x-3$ is equal to, and vice versa. The product will still be $0$.

!!! info ""

    It is important to ensure that one side of the equation equals $0$ when solving by factoring.

### Check Your Understanding 3

#### Question — Version 1

Identify the two solutions of the following equation by factoring.

$x^2 + 16x + 60 = 0$

#### Answer — Version 1

The solutions are $x = -6$ or $x = -10$.

#### Feedback — Version 1

The equation can be solved by factoring:

$\begin{aligned} x^2 + 16x + 60 &= 0 \\ (x + 6)(x + 10) &= 0 \end{aligned}$

Either $x + 6 = 0$ or $x + 10 = 0$.

Therefore, $x = -6$ or $x = -10$.

#### Question — Version 2

Identify the two solutions of the following equation by factoring.

$x^2 -49 = 0$

#### Answer — Version 2

The solutions are $x = 7$ or $x = -7$.

#### Feedback — Version 2

The equation can be solved by factoring:

$\begin{aligned} x^2 - 49 &= 0 \\ (x -7)(x + 7) &= 0 \end{aligned}$

Either $x - 7 = 0$ or $x + 7 = 0$.

Therefore, $x = 7$ or $x = -7$.

### Example 6 — Part A

!!! info ""

    <!-- -->

    a.  Solve $2x^2=9x+5$ by factoring.​​​

#### Solution — Part A

In order to factor, one side of the equation must equal $0$.

$2x^2=9x+5$

So we can subtract $9x + 5$ from both sides of the equation

$2x^2-9x-5 = 0$

This expression can be factored by inspection or by decomposition.

To factor by decomposition, find two numbers that

<!-- -->

1.  multiply to $2 \times -5 =-10$, and
2.  add to $-9$.

These numbers are ​​​$1$ and $-10$.

Write $-9x$ as $x-10x$.

$\begin{aligned} 2x^2-9x-5 &= 0 \\ 2x^2 + x - 10x - 5 &= 0\end{aligned}$

After rewriting the equation, there is a common factor of $x$ in the first two terms and a common factor of $-5$ in the last two terms.

$\begin{aligned} 2x^2 + x - 10x - 5 &= 0 \\ x(2x + 1) - 5(2x + 1) &= 0 \end{aligned}$

We notice that this leaves us with the factor $2x + 1$ twice, and so we can factor the equation.

$(2x+1)(x-5) = 0$

In order for $2x + 1 = 0$, $x = -\dfrac{1}{2}$.

In order for $x - 5 = 0$, $x = 5$.

Therefore, $x= -\dfrac12$ or $x=5$.

### Example 6 — Part B

!!! info ""

    <!-- -->

    b.  Solve $4x^2-36x+56=0$ by factoring. ​​​​​​

#### Solution — Part B

All of the terms in this equation are divisible by $4$.

So we can common factor **or** divide both sides of the equation by $4$ first.

$4x^2-36x+56=0$

Dividing both sides by $4$ gives a slightly simpler equation,

$x^{2}-9 x+14 =0$

This equation factors as

$(x-7)(x-2) =0$

Therefore,

$x=7 \quad \text { or } \quad x=2$

Note, common factoring the $4$ in the first step instead of dividing it out still eventually produces the same factors

$\begin{array}{l}{4\left(x^{2}-9 x+14\right)=0} \\ {4(x-7)(x-2)=0}\end{array}$

So it produces the same solutions, $x = 7$ and $x = 2$.

#### Check

As usual, we can check the solutions, $x=7$ or $x=2$ by graphing.

![The function y equals 4 times x squared minus 36x plus 56 crosses the x axis at x equals 2 and x equals 7.](../../../assets/cemc/quadratic-relations/ef0ddaab-Example6b.svg)

These solutions are equivalent to the $x$-values of the relation $y=4x^2-36x+56$, where $y=0$.

These are the zeros.

If we examine the graph of the relation, we can see that the zeros are $7$ and $2$.

So, $x=7$ and $x=2$ are the solutions of the equation.

### Example 6 — Part C

!!! info ""

    <!-- -->

    c.  Solve $x^2+10x=0$ by factoring.

#### Solution — Part C

This equation can be common factored

$\begin{aligned} x^{2}+10 x &=0 \\ x(x+10) &=0 \end{aligned}$

So by setting each factor equal to $0$, we find that the two solutions are $x=0$, or $x=-10$.

You may have thought of dividing both sides of the equation by $x$, just as we did with $4$ in the previous example.

Then, the equation becomes $x + 10 = 0$ with a solution of $x = -10$.

That is one of the solutions that we found, but the solution $x = 0$ is missing. This is because we shouldn't be dividing both sides of an equation by $0$.

!!! info ""

    We can only divide both sides of the equation by $x$ if we are sure that $x \neq 0$.

Since we are usually solving the equation because we don't know what $x$ is, this practice is best avoided unless absolutely necessary.

### Example 7

!!! info ""

    Solve $25x^2-64=0$ using inverse operations **and** by factoring.

??? success "Solution"

    **Method 1:** Using inverse operations

    Add $64$ to both sides of the equation,

    $\begin{aligned} 25 x^{2}-64 &=0 \\ 25 x^{2} &=64 \end{aligned}$

    Then divide both sides by $25$,

    $x^{2} =\dfrac{64}{25}$

    Square rooting both sides of the equation,

    $x =\pm \dfrac{8}{5}$

    **Method 2:** Factoring

    $25 x^{2}-64 =0$

    The left-hand side of the equation is a difference of squares,

    $(5 x+8)(5 x-8) =0$

    Setting each factor equal to $0$, we get the two solutions, $x= - \dfrac85$, or $x = \dfrac85$.

    It is important that we get the same solution using both methods. If not, it is a sign that something has gone wrong.

### Example 8

!!! info ""

    Solve $16x^2+9=24x$.

??? success "Solution"

    To factor, ensure one side of the equation is equal to $0$. In this case, subtract $24x$ from both sides.

    $16x^2-24x+9=0$

    This equation factors as $(4x-3)^2=0$.

    The two factors are the same, so there will only be **one** solution to the equation. It will satisfy $4x-3=0$.

    Therefore, the solution to the equation is $x = \dfrac34$.

    Solving $16x^2-24x+9=0$ is equivalent to finding the zeros of the relation $y=16x^2-24x+9$.

    Here is the graph of that relation:

    ![The vertex of the graph occurs at the point (0.75, 0).](../../../assets/cemc/quadratic-relations/e8ec0557-Example8.svg)

    There is only one zero, at $x=\dfrac34$, which is consistent with our solution.

### Check Your Understanding 4

#### Question

Identify the two solutions of the following equation by factoring.

$6x^2 + 28x = -16$

??? success "Answer"

    $x = -\dfrac{2}{3}$ or $x = -4$.

    **Feedback**

    To factor, ensure one side of the equation is equal to $0$. In this case, add $16$ to both sides.

    $\begin{aligned} 6x^2 + 28x &= -16 \\ 6x^2 + 28x + 16 &= 0 \end{aligned}$

    A common factor of $2$ can also be removed.

    $\begin{aligned} 6x^2 + 28x + 16 &= 0 \\ 2(3x^2 + 14x + 8) &= 0 \\ 3x^2 + 14x + 8 &= 0 \end{aligned}$

    To factor by decomposition, find two numbers that multiply to $3 \times 8 = 24$ and add to $14$.

    $\begin{aligned} 3x^2 + 14x + 8 &= 0 \\ 3x^2 + 12x + 2x + 8 &= 0 \\ 3x(x + 4) + 2x(x + 4) &= 0 \\ (x + 4)(3x + 2) &= 0 \end{aligned}$

    Either $x+4=0$ or $3x+2=0$.

    Therefore, $x=-4$ or $x=-\dfrac{2}{3}$.

## Application of Quadratic Equations

### Example 9

!!! info ""

    Denny is at the Grand Canyon (a steep, v-shaped valley created by a river in Arizona, USA). He leans a bit too far over the edge and accidentally drops his cellphone into the canyon.

    [:material-image-outline: Figure: A photo of the Grand Canyon. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9002/QR5/QR5-01/QR5-01-P5/QR5-01-title-page-cropped.jpg){ .figure-link }

    <small>Source: Grand Canyon - franckreporter/E+/Getty Images</small>

    The equation $h=-4.9t^2+1402$ describes the height of his phone above the bottom of the canyon, $h$ in metres, $t$ seconds after being dropped. How long does it take for his phone to reach the bottom of the canyon (and break)?

??? success "Solution"

    When the phone hits the bottom of the canyon, $h=0$.

    So we need to solve the equation $0=-4.9t^2+1402$, or $-4.9t^2+1402=0$.

    This does not look like the kind of equation that will be easy to factor (if it is even possible).

    However, we can apply inverse operations to isolate $t$.

    <!-- -->

    -   Subtract $1402$ from both sides of the equation.

        $-4.9t^2=-1402$

    -   Divide both sides of the equation by $-4.9$.

        $t^2=286.122 \dots$

    -   Square root both sides of the equation.

        $t \approx \pm16.92$

    Only the positive solution for $t$ makes sense in this case.

    Therefore, it takes approximately $17$ seconds for the phone to reach the bottom of the canyon.

### Example 10

!!! info ""

    A right-angled triangle has a hypotenuse with length $13$ units. The triangle's second longest side is $7$ units longer than the shortest side.

    What is the length of the shortest side in this triangle?

??? success "Solution"

    Let the shortest side length be $x$.

    Start by creating a labelled diagram. If the shortest side length is $x$, the next longest side length is $x+7$.

    ![An image of a right angle triangle where the hypotenuse has length 13 and the side lengths have length, x, and x plus 7.](../../../assets/cemc/quadratic-relations/83cae959-Example10.svg)

    According to the Pythagorean Theorem, $x^2+(x+7)^2=13^2$.

    <!-- -->

    -   Expand and simplify the equation first.

    $\begin{aligned} x^2+(x+7)^2&=13^2 \\ {x^2} + {x^2} + 14x+ 49 &= 169 \\ {2x^2} + 14x + 49 &=169 \end{aligned}$

    <!-- -->

    -   Subtract $169$ from both sides of the equation.

        $2x^2+14x-120=0$

    -   Divide both sides of the equation by $2$.

        $x^2+7x-60=0$

    -   Factor and solve.

        $(x+12)(x-5)=0$

    Therefore,

    $x=-12$

    or

    $x=5$

    Since side lengths can't be negative, a solution of $x=-12$ does not make sense in this context.

    Therefore, the shortest side length in this triangle is $5$ units.

    !!! abstract "Lesson summary"

        <!-- -->

        -   A quadratic equation in $x$ is an equation that can be written in the form $ax^2+bx+c=0$, where $a$, $b$ and $c$ are all real numbers with $a \neq 0$.

        -   A quadratic equation can have $0$, $1$, or $2$ real solutions, or roots.

        -   It is possible to solve a quadratic equation by:

            <!-- -->

            -   **Graphing**

                <!-- -->

                -   The solutions to the equation $ax^2+bx+c=p$ are equivalent to the $x$-coordinates of points on the graph of $y=ax^2+bx+c$ where $y=p$.

            -   **Applying Inverse Operations**

                <!-- -->

                -   This works best when the equation is in the form $a(x-h)^2+k=p$ (similar to vertex form).
                -   It is possible to perform an operation on an equation without changing the solution, as long as it is done to both sides.

            -   **Factoring**

                <!-- -->

                -   Ensure that one side of the equation is equal to $0$.
                -   Factor the other side.
                -   Set each factor equal to $0$ and solve.

        -   It is possible to **check** your solution by:

            <!-- -->

            -   Graphing
            -   Performing a Formal Check (i.e., $\text{LS}$, $\text{RS}$ check)

### Take It With You

Solve the equation $x^2+5x-19=0$ algebraically.

**Note:** Even though it is not possible to factor or apply inverse operations to the equation in its current form, this equation has two real roots. You will need to find a different method!

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* What Is a Quadratic Equation?

<div class="applet" style="aspect-ratio: 850 / 540"><iframe src="https://www.geogebra.org/material/iframe/id/hvag8d8d/width/850/height/540/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/hvag8d8d)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/hvag8d8d](https://ggbm.at/hvag8d8d)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Solving Quadratic Equations Using Inverse Operations.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Solving by Factoring.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Solving by Factoring.

## Exercises

1.  Solve by using inverse operations. Find exact answers and then round any irrational numbers to two decimal places.

    <!-- -->

    a.  $(x-4)^2=49$
    b.  $-3(x+5)^2+60=0$

2.  Solve by factoring.

    <!-- -->

    a.  $16x^2-9=0$
    b.  $x^2=300-20x$

3.  Solve using an appropriate algebraic method. Express your answers exactly.

    <!-- -->

    a.  $(7d-10)^2-3=17$
    b.  $r^2-5r-84=0$
    c.  $9v^2-45v=0$
    d.  $9=25(d-4)^2$
    e.  $4x^2-4x-3=0$
    f.  $(3x-5)(x-5)=32$

4.  Check your answers to Exercises 3b) and 3f) using a formal $\text{LS}$, $\text{RS}$ check.

5.  Identify if the following are quadratic equations or not.

    <!-- -->

    a.  $2x^2-7=-3$
    b.  $x(3x^2-x-2)=0$
    c.  $8x+6=4$
    d.  $(x-11)(x+11)=1-4x$
    e.  $\sqrt x=9$

6.  Find a quadratic equation (in the form $ax^2+bx+c=0$, where $a$, $b$, and $c$ are integers) with roots:

    <!-- -->

    a.  $\dfrac23$ and $-5$
    b.  $-3 \pm \sqrt{28}$

7.  The sum of the squares of two consecutive multiples of $3$ is $549$. Find the numbers.

8.  A rectangle's length is two metres longer than twice its width. If both length and width are increase by $3$ metres, the original area is doubled. Determine the area of the original rectangle.

9.  Solve for $x$.

    <!-- -->

    a.  $ax^2+bx=0$
    b.  $ax^2+c=0$
    c.  $a(x-h)^2+k=p$

10. Solve by factoring. (Note that some of the equations will have more than two solutions, since they are not quadratic.)

    <!-- -->

    a.  $2x^2-5x-12=0$
    b.  $2x^3-5x^2-12x=0$
    c.  $2x^4-11x^2+12=0$

??? success "Answers"

    1.  <!-- -->

        a.  $x=11$ or $x=-3$
        b.  Exact answer: $x=-5\pm\sqrt{20}$. Rounded answer: $x \approx -0.53$ or $x \approx -9.47$.

    2.  <!-- -->

        a.  $x=-\dfrac34$ or $x=\dfrac34$
        b.  $x=-30$ or $x=10$

    3.  <!-- -->

        a.  $d=\dfrac{10 \pm \sqrt{20}}{7}$
        b.  $r=12$ or $r=-7$
        c.  $v=0$ or $v=5$
        d.  $d=\dfrac{23}5$ or $d=\dfrac{17}5$
        e.  $x=-\dfrac12$ or $x=\dfrac32$
        f.  $x=-\dfrac13$ or $x=7$

    4.  Answer is a formal $\text{LS}$, $\text{RS}$ check. Please see solutions.

    5.  <!-- -->

        a.  Quadratic
        b.  Not quadratic
        c.  Not quadratic
        d.  Quadratic
        e.  Not quadratic

    6.  <!-- -->

        a.  $3x^2+13x-10=0$ (or any multiples of this equation, such as $6x^2+26x-20=0$)
        b.  $x^2+6x-19=0$ (or any multiples of this equation)

    7.  $15$ and $18$, or $-18$ and $-15$

    8.  $60$ m<sup>2</sup>

    9.  <!-- -->

        a.  $x=0$ or $x=-\dfrac ba$
        b.  $x=\pm \sqrt{-\dfrac ca}$
        c.  $x=h \pm \sqrt{\dfrac{p-k}a}$

        Note that the expressions in part b) and c) only produce solutions when the quantity under the square root is non-negative. For example, in part b), there will be solutions when $a$ is positive and $c$ is negative, when $a$ is negative and $c$ is positive, or when $c=0$.

    10. <!-- -->

        a.  $x=-\dfrac32$ or $x=4$
        b.  $x=0$, $x=-\dfrac32$, or $x=4$
        c.  $x= \pm \sqrt{\dfrac32}= \pm \dfrac{\sqrt6}{2}$ or $x=\pm 2$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  This can be factored as a difference of squares.

            $\begin{aligned} 16x^2-9 &= 0 \\ (4x+3)(4x-3) &= 0 \end{aligned}$

            Solve $4x+3=0$ and $4x-3=0$ separately to get $x=-\dfrac34$ or $x=\dfrac34$.

        b.  Rearrange $x^2=300-20x$ so that one side equals $0$:

            $\begin{aligned} x^2&=300-20x \\ x^2+20x-300 &= 0 \end{aligned}$

            Factor by finding two numbers with a sum of $20$ and a product of $-300$:

            $(x+30)(x-10)=0$

            So $x=-30$ or $x=10$.

    3.  There is no solution provided for this question.

    4.  **Check for Exercise 3b)**

        Check $r=12$:

        $\begin{aligned} \text{LS} &= 12^2-5(12)-84 \\ &= 144-60-84 \\ &= 0 \end{aligned}$

        $\text{RS}=0$

        Since $\text{LS} = \text{RS}$, $r=12$ is a solution to the equation.

        Check $r=-7$:

        $\begin{aligned} \text{LS} &= (-7)^2-5(-7)-84 \\ &= 49+35-84 \\ &= 0 \end{aligned}$

        $\text{RS} = 0$

        Since $\text{LS} = \text{RS}$, $r=-7$ is a solution to the equation.

        **Check for Exercise 3f)**

        Check $x=7$:

        $\begin{aligned} \text{LS} &= (3(7)-5)(7-5) \\ &= (21-5)(2) \\ &= (16)(2) \\ &= 32 \end{aligned}$

        $\text{RS} =32$

        Since $\text{LS} = \text{RS}$, $x=7$ is a solution to the equation.

        Check $x=-\dfrac13$:

        $\begin{aligned} \text{LS} &= \left(3\left(-\dfrac13\right)-5\right)\left(-\dfrac13-5\right) \\ &= (-1-5)\left(-\dfrac{16}3\right) \\ &= (-6)\left(-\dfrac{16}3\right) \\ &= 32 \end{aligned}$

        $\text{RS}=32$

        Since $\text{LS}=\text{RS}$, $x=-\dfrac13$ is a solution to the equation.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  To have solutions of $x=\dfrac23$and $x=-5$, the equation in factored form could be $(3x-2)(x+5)=0$.

            Expand to write the equation in the form $ax^2+bx+c=0$.

            Therefore, an equation with roots of $\dfrac23$ and $-5$ is $3x^2+13x-10=0$.

        b.  To have solutions of $x=-3+\sqrt{28}$ and $x=-3-\sqrt{28}$, the equation in factored form could be

            $(x-(-3+\sqrt{28}))(x-(-3-\sqrt{28}))=0$

            This can be re-written as $((x+3)-\sqrt{28})((x+3)+\sqrt{28})=0$.

            Expand and simplify to write the equation in the form $ax^2+bx+c=0$.

            $\begin{aligned} ((x+3)-\sqrt{28})((x+3)+\sqrt{28})&=0 \\ (x+3)^2+(x+3)\sqrt{28}-(x+3)\sqrt{28}-(\sqrt{28})^2&=0 \\ (x+3)^2-(\sqrt{28})^2&= 0\\ x^2+6x+9-28 &= 0 \\ x^2+6x-19&= 0 \end{aligned}$

            Therefore, an equation with roots of $-3 \pm \sqrt{28}$ is $x^2+6x-19=0$.

    7.  There is no solution provided for this question.

    8.  Let $w$ represent the width of the original rectangle (in metres).

        Then, the length of the original rectangle is $2w+2$.

        The original area is $w(2w+2)=2w^2+2w$.

        After increasing each of the length and width by $3$ metres, the new width is $w+3$.

        The new length is $2w+2+3=2w+5$.

        So the area of the new rectangle is $(w+3)(2w+5)=2w^2+11w+15$.

        The new area is two times the original area, which gives us the following equation.

        $2w^2+11w+15=2(2w^2+2w)$

        This equation can be simplified and solved by factoring:

        $\begin{aligned} 2w^2+11w+15&=2(2w^2+2w) \\ 2w^2+11w+15 &= 4w^2+4w \\ 2w^2-7w-15&=0 \\ (2w+3)(w-5)&= 0 \\ \end{aligned}$

        Thus, $w=-\dfrac32$ or $w=5$.

        Since the width cannot be negative, $w=5$ and the original width of the rectangle must have been $5$ m.

        Then, the length of the original rectangle was $2(5)+2=12$, or $12$ m.

        Therefore, the area of the original rectangle was $5 \times 12$, or $60$ m<sup>2</sup>.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  $\begin{aligned} 2x^2-5x-12&=0 \\ (2x+3)(x-4)&=0 \end{aligned}$

            Thus, $x=-\dfrac32$ or $x=4$.

        b.  This equation is not quadratic, but we can still factor it. Start by common factoring $x$.

            $\begin{aligned} 2x^3-5x^2-12x&=0 \\ x(2x^2-5x-12)&=0 \end{aligned}$

            The factor in the bracket is quadratic, and can be factored further.

            This gives the equation $x(2x+3)(x-4)=0$.

            There are three factors, and each of these factors can be set equal to $0$ to find the solutions.

            Therefore, $x=0$, $x=-\dfrac32$, or $x=4$.

        c.  This is not a quadratic equation, but we can write it as a quadratic equation by performing a substitution.

            Let $u=x^2$.

            Then $u^2=(x^2)^2=x^4$.

            Re-write the equation, replacing $x^4$ with $u^2$ and replacing $x^2$ with $u$.

            $2x^4-11x^2+12=0$ becomes $2u^2-11u+12=0$.

            This is a quadratic equation in $u$, which we can factor and solve.

            $\begin{aligned} 2u^2-11u+12&=0 \\ (2u-3)(u-4)&=0 \end{aligned}$

            Thus, $u=\dfrac32$ or $u=4$.

            Recall that $u=x^2$. So $x^2=\dfrac32$ or $x^2=4$.

            Each of these equations can be solved by applying inverse operations (square rooting both sides).

            <!-- -->

            -   $x^2=\dfrac32$ has solutions of $x= \pm \sqrt{\dfrac32}$.
            -   $x^2=4$ has solutions of $x=\pm 2$.

            Therefore, the solutions to $2x^4-5x^2-12=0$ are $x= \pm \sqrt{\dfrac32}$ and $x=\pm 2$.
