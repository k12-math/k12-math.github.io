---
title: "Lesson 4: Completing the Square"
source: "https://courseware.cemc.uwaterloo.ca/43/147/assignments/1165"
course: "Quadratic Relations"
---

# Lesson 4: Completing the Square

## Let's Start Thinking

### Changing the Form of a Quadratic Relation

At this point in your study of quadratic relations you should be quite familiar with the standard, factored, and vertex forms of the equations of these relations.

![](../../../assets/cemc/quadratic-relations/1533eaca-Diagram-FormsOfAQuadratic-1.svg)

All of these forms tell us different things about the relation, and so it is useful to be able to change an equation from one form into another.

We can expand and simplify an equation to write it in standard form.

![Expanding and simplifying either vertex form or factored form will give the standard form of an equation.](../../../assets/cemc/quadratic-relations/f53191e0-Diagram-FormsOfAQuadratic-2.svg)

We can factor an equation to convert it from standard form to factored form where it is easy to identify the zeros or the zeros can be used to find the vertex.

![](../../../assets/cemc/quadratic-relations/3d17444f-Diagram-FormsOfAQuadratic-3.svg)

In addition to the zeros, another important feature of a quadratic relation is its vertex.

It is very common in mathematics to need to find the maximum or minimum of a particular relation.

For a quadratic relation, this maximum or minimum occurs at the vertex. As such, it is very helpful to have a method that allows us to change the equation of quadratic relation from standard form to vertex form.

![The zeros found using factored form can be used to find the vertex.](../../../assets/cemc/quadratic-relations/b2e9106c-Diagram-FormsOfAQuadratic-4.svg)

The method that we will be discussing in this lesson is called completing the square.

![Completing the square allows us to convert a standard form equation to a vertex form equation.](../../../assets/cemc/quadratic-relations/7fa96a68-Diagram-FormsOfAQuadratic-5.svg)

!!! abstract "Lesson goals"

    <!-- -->

    -   Select an appropriate constant to create a trinomial that is a perfect square.
    -   Write the equation of a quadratic relation in vertex form by completing the square.
    -   Apply the process of completing the square to answer questions involving the vertex, maximum, or minimum of a quadratic relation.

## Creating a Perfect Square

### Explore This 1

#### Question

When can $x^2 + bx +c$ be factored as a perfect square?

#### Instructions

First select a value for $b$, where $b$ is an even integer between $2$ and $20$. Then select the value of $c$ that, together with your value of $b$, makes the diagram a complete square. When the diagram is a complete square, $x^2 + bx + c$ can be factored as a perfect square.

#### Case 1: $b = 2$

**Attempt 1**

If $b = 2$ and $c = 0$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/0c3c1aca-ET1-Case1-Image1.png)

This value of $c$ is too small for the given value of $b$ to form a complete square.

**Attempt 2**

If $b = 2$ and $c = 1$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/482fef5f-ET1-Case1-Image2.png)

This value of $c$ makes a square with side length $x + 1$.

$x^2 + 2x + 1 = (x + 1)^2$

**Attempt 3**

If $b = 2$ and $c = 9$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/605b666c-ET1-Case1-Image3.png)

This value of $c$ is too large for the given value of $b$ to form a complete square.

#### Case 2: $b = 8$

**Attempt 1**

If $b = 8$ and $c = 9$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/4024711c-ET1-Case2-Image1.png)

This value of $c$ is too small for the given value of $b$ to form a complete square.

**Attempt 2**

If $b = 8$ and $c = 16$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/a5487ec4-ET1-Case2-Image2.png)

This value of $c$ makes a square with side length $x + 4$.

$x^2 + 8x + 16 = (x + 4)^2$

**Attempt 3**

If $b = 8$ and $c = 25$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/873303e2-ET1-Case2-Image3.png)

This value of $c$ is too large for the given value of $b$ to form a complete square.

#### Case 3: $b = 20$

**Attempt 1**

If $b = 20$ and $c = 49$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/091d21e3-ET1-Case3-Image1.png)

This value of $c$ is too small for the given value of $b$ to form a complete square.

**Attempt 2**

If $b = 20$ and $c = 100$ we get the following diagram

![](../../../assets/cemc/quadratic-relations/94b7f6e0-ET1-Case3-Image2.png)

<small>Created with GeoGebra. Author: University of Waterloo. CC BY-NC-SA 4.0.</small>

This value of $c$ makes a square with side length $x + 10$.

$x^2 + 20x + 100 = (x + 10)^2$

#### Interactive Version

[Perfect square trinomials](https://www.geogebra.org/m/bapwxpqy)

### Explore This 1 Summary

Let's start by summarizing what you may have noticed in the Explore This activity.

Here is an example of a situation you may have come across.

$x^2+16x+c$

When $b = 16$, the $c$-value must be $64$ in order to make the diagram a perfect square.

![A square with side lengths x plus 8, has an area of open brackets x plus 8 close brackets to the exponent 2.](../../../assets/cemc/quadratic-relations/cb54d7f0-XT1-summary-1.svg)

The other $c$-values either did not fill enough space or they caused the diagram to extend beyond the square.

![](../../../assets/cemc/quadratic-relations/843744e5-XT1-summary-2.svg)

![](../../../assets/cemc/quadratic-relations/9e23ae7b-XT1-summary-3.svg)

Notice in this activity:

<!-- -->

-   The $b$-value is always even; this was so the $b$ values could be divided in half to create equal side lengths on the square.

    <!-- -->

    -   e.g., $b=16$.

-   The $c$-value had to be a perfect square to complete the diagram;

    <!-- -->

    -   e.g., $c=64$ or $8^2$.

-   The dimensions of the square were always $x+\dfrac b2$;

    <!-- -->

    -   e.g., $x+8$; $8$ is $\dfrac{1}{2}$ of $16$, which is the chosen $b$-value.

-   The factored expression for the area of the square was $\left(x+\dfrac b2\right)^2$;

    <!-- -->

    -   e.g., $\left(x + \dfrac{16}{2}\right)^2$ or $(x+8)^2$.

-   For $x^2+bx+c$ to complete the square, the $c$-value had to be $\left(\dfrac b2 \right)^2$;

    <!-- -->

    -   e.g., $c=\left(\dfrac{16}{2}\right)^2=8^2=64$.

![A square with side lengths x+8, has an area of open brackets x+8 close brackets squared.](../../../assets/cemc/quadratic-relations/74480858-XT1-summary-4.svg)

### Creating a Perfect Square

!!! info ""

    $x^2+bx+c$ is a perfect square if $c = \left(\dfrac{b}{2} \right)^2$. This is true for any real values of $b$.

    Note that the coefficient of $x^2$ must be $1$ for the relationship between $b$ and $c$ to work.

    $c \geq 0$ because we obtain it by squaring a number.

If $c= \left(\dfrac b2 \right)^2$, then $x^2+bx+c$ can be factored as $\left(x+\dfrac b2 \right)^2$.

This is what makes the expression a perfect square. It can be factored as a binomial squared.

The area model here can help us see that the two expressions are equivalent.

![A square divided into 4 parts, with sides equal to open brackets x plus b over 2 close brackets.](../../../assets/cemc/quadratic-relations/b986ece0-AreaModel.svg)

Since the side lengths of the square are both $x + \dfrac{b}{2}$, the area of the square can be represented as $\left(x + \dfrac{b}{2}\right)^2$ .

We can also define the area using the smaller rectangles $A_1$, $A_2$, $A_3$, and $A_4$ as seen in the diagram.

![A1 is the area of the rectangle with side length x and x. A2 is the area of the rectangle with side length x and b over 2. A3 is the area of the rectangle with side length b over 2 and x. A4 is the area of the rectangle with side length b over 2 and b over 2.](../../../assets/cemc/quadratic-relations/b986ece0-AreaModel.svg)

<!-- -->

-   $A_1=x^2$
-   $A_2=\dfrac b2 x$
-   $A_3= \dfrac b2 x$
-   $A_4 = \left(\dfrac b2 \right)^2=c$

We can also express the area by adding the areas of the smaller rectangles together.

$\begin{aligned} A &=A_{1}+A_{2}+A_{3}+A_{4} \\ &=x^{2}+\frac{b}{2} x+\frac{b}{2} x+c \\ &=x^{2}+b x+c \end{aligned}$

This expression simplifies to $A = x^2 + bx + c$.

### Example 1

!!! info ""

    Determine the value of $c$ that makes the expression $x^2-12x+c$ a perfect square.

??? success "Solution"

    Looking at the expression we can see that $b= -12$.

    Since the coefficient of the $x^2$ term is $1$, we can use the fact that $c = \left(\dfrac{b}{2}\right)^2$.

    $\begin{aligned} c &=\left(\frac{b}{2}\right)^{2} \\ &=(-6)^{2} \\ &=36 \end{aligned}$

    Thus, $c=36$, and the expression is $x^2-12x+36$.

    **Check by Factoring:**

    To factor $x^2-12x+36$, find two numbers that

    <!-- -->

    -   add to $-12$, and
    -   multiply to $36$.

    The two numbers are $-6$ and $-6$.

    Then

    $\begin{aligned} x^{2}-12 x+36 &=(x-6)(x-6) \\ &=(x-6)^{2} \end{aligned}$

    It should not be surprising that this expression factors as a binomial square since we purposely chose $c = 36$ so that this would happen.

### Check Your Understanding 1

#### Question — Version 1

Determine the value of $c$ that makes the following expression a perfect square.

$x^2 + 20x +c$

#### Answer — Version 1

$c = 100$

#### Feedback — Version 1

$\begin{aligned} c &= \left(\dfrac{b}{2}\right)^2 \\ &= \left(\dfrac{20}{2}\right)^2 \\ &= \left(10\right)^2 \\ &= 100 \end{aligned}$

#### Question — Version 2

Determine the value of $c$ that makes the following expression a perfect square.

$x^2 - 10x +c$

#### Answer — Version 2

$c = 25$

#### Feedback — Version 2

$\begin{aligned} c &= \left(\dfrac{b}{2}\right)^2 \\ &= \left(\dfrac{-10}{2}\right)^2 \\ &= \left(-5\right)^2 \\ &= 25 \end{aligned}$

## Completing the Square

### Explore This 2

#### Question

Where does the equivalent expression come from?

#### Instructions

Consider the expression $x^2 +bx + c$. Select any value for $b$ and $c$. Notice the equivalent expression. Can you determine where it comes from? What happens when $c$ is too small to fill the perfect square? What happens when $c$ is too large?

#### Case 1: $b = 6$

**Attempt 1**

If $b = 6$ and $c = 4$ we get the following diagram

![A square with side length open brackets x plus 3 close brackets will not be filled by a c value of 4.](../../../assets/cemc/quadratic-relations/7b0dbbb9-ET2-Case1-Image1.png)

$x^2+6x+4 = (x+3)^2 -5$

$5$ squares less than needed to complete a square with side length $x + 3$.

**Attempt 2**

If $b = 6$ and $c = 9$ we get the following diagram

![A square with side length open brackets x plus 3 close brackets will be filled by a c value of 9.](../../../assets/cemc/quadratic-relations/af7ad1a5-ET2-Case1-Image2.png)

$x^2+6x+9 = (x+3)^2$

Exact number of squares needed to complete a square with side length $x + 3$.

**Attempt 3**

If $b = 6$ and $c = 28$ we get the following diagram

![A square with side length open brackets x plus 3 close brackets will have too many squares when the c value is 28.](../../../assets/cemc/quadratic-relations/7378e2f6-ET2-Case1-Image3.png)

$x^2+6x+28 = (x+3)^2 +19$

$19$ squares more than needed to complete a square with side length $x + 3$.

#### Case 2: $b = 12$

**Attempt 1**

If $b = 12$ and $c = 28$ we get the following diagram

![A square with side length open brackets x plus 6 close brackets will have too few squares when the c value is 28.](../../../assets/cemc/quadratic-relations/0c179236-ET2-Case2-Image1.png)

$x^2+12x+28 = (x+6)^2 -8$

$8$ squares less than needed to complete a square with side length $x + 6$.

**Attempt 2**

If $b = 12$ and $c = 36$ we get the following diagram

![A square with side length open brackets x plus 6 close brackets will form a perfect square when the c value is 36.](../../../assets/cemc/quadratic-relations/5413f5fc-ET2-Case2-Image2.png)

$x^2+12x+36 = (x+6)^2$

Exact number of squares needed to complete a square with side length $x + 6$.

**Attempt 3**

If $b = 12$ and $c = 59$ we get the following diagram

![A square with side length open brackets x plus 6 close brackets will have too many squares when the c value is 59.](../../../assets/cemc/quadratic-relations/8e69e0d6-ET2-Case2-Image3.png)

<small>Created with GeoGebra. Author: University of Waterloo. CC BY-NC-SA 4.0.</small>

$x^2+12x+59 = (x+6)^2 +23$

$23$ squares more than needed to complete a square with side length $x + 6$.

#### Interactive Version

[Completing the square](https://www.geogebra.org/m/aaxegf2f)

### Explore This 2 Summary

You may have noticed that the second expression was given in the form $(x+h)^2+k$.

<!-- -->

-   If $c = \left(\dfrac b2 \right)^2$, the diagram was a perfect square and the second expression was in the form $(x+h)^2$, (or $(x+h)^2+0$).

<!-- -->

-   If $c$ was too large to be a perfect square, the second expression was in the form $(x+h)^2+k$ with $k \gt 0$.

    <!-- -->

    -   e.g., $(x+3)^2+1$

-   If $c$ was too small to make the expression a perfect square, the second expression was in the form $(x+h)^2+k$ with $k \lt 0$.

    <!-- -->

    -   e.g., $(x+5)^2-7$

### Completing the Square

The Explore This activities in this lesson have both involved trying to complete a diagram of a square based on a particular algebraic expression.

!!! info ""

    Completing the square is the process of rearranging a trinomial $x^2+bx+c$ to the form $(x-h)^2+k$ (i.e., an expression containing a perfect square).

You've likely seen algebraic expressions similar to these before.

**Quadratic Relations in Standard Form**

$y = x^2+bx+c$

**Quadratic Relations in Vertex Form**

$y=a(x-h)^2+k$

The first looks like what we see in the standard form of a quadratic relation, and the second looks like what we see when a quadratic relation is in vertex form.

An equation in vertex form takes the form $y = a(x - h)^2 + k$ or $y = (x - h)^2 + k$ if $a = 1$.

We will use the process of completing the square to convert the equation of a quadratic relation from standard form to vertex form.

### Example 2

!!! info ""

    Write each equation in vertex form by completing the square.

    <!-- -->

    a.  ​​​$y=x^2-6x$
    b.  $y=x^2+2x+7$

#### Solution — Part A

The expression $y=x^2-6x$ is not a perfect square on its own.

First, determine a constant $u$ so that $x^2 -6x + u$ is a perfect square.

If $b=-6$, then $\dfrac b2 = -3$.​​​​​

To make the expression a perfect square,

$\begin{aligned} u &=\left(\frac{b}{2}\right)^{2} \\ &=(-3)^{2} \\ &=9 \end{aligned}$

So, part of the equation needs to be $x^2-6x+9$, which will then factor to $(x-3)^2$.

Now, you might be thinking, we can't just add a $9$ to an equation because we feel like it.

That's true. That would change the equation and represent an entirely different quadratic relation.

However, we can add a $9$ as long as we also subtract a $9$. This is the same as adding $0$ and maintains the original quadratic relation.

Add and subtract $9$ from the equation:

$\begin{aligned} y &= x^{2}-6 x \\ y &= x^{2}-6 x+9-9 \end{aligned}$

Now, consider the first three terms on the righthand side.

As we saw earlier, $x^2 - 6x + 9$ is a perfect square.

We can factor these three terms

$\begin{aligned} y &= x^{2}-6 x+9-9 \\ y &=(x-3)^{2}-9 \end{aligned}$

The equation in vertex form is $y=(x-3)^2-9$.

There are a few quick ways to check the answer.

To check that $y=(x-3)^2-9$ is equivalent to $y=x^2-6x$:

<!-- -->

-   Expand and simplify the vertex form equation.

    <!-- -->

    -   This is essentially the reverse of the steps that we just completed, but you should get back the equation $y = x^2 - 6x$.

-   Graph $y=x^2-6x$.

    ![The graph of the relation with vertex at (3, negative 9).](../../../assets/cemc/quadratic-relations/684708b3-Ex2.svg)

    Note that the vertex of this graph lies at $(3, -9)$.

    This is consistent with the equation in vertex form.

    Although there are multiple parabolas with a vertex of $(3, -9)$, there is only one parabola with this vertex and an equation with $a = 1$.

-   Graph both the standard form equation, $y=x^2-6x$, and the vertex form equation, $y=(x-3)^2-9$. They should produce the same parabola.

#### Solution — Part B

Recall part b): Write the equation $y=x^2+2x+7$ in vertex form by completing the square.

The expression $y=x^2+2x+7$ is also not a perfect square.

**Steps to creating a perfect square:**

<!-- -->

1.  **Find the value that creates a perfect square with the $x^2$ and $x$ terms. Add and subtract this value.**

    The coefficient of $x$ or $b$-value, $b=2$, then $\dfrac b2 = 1$.

    To make the expression $y=x^2+2x+7$ a perfect square, begin by determining $u$ so that $x^2+2x+u$ is a perfect square.

    Thus, ‌ $u= \left( \dfrac{b}{2} \right)^2= \left( {1} \right)^2=1$.

    We would like to rewrite the original equation so that contains $x^2 + 2x + 1$, which factors to $(x + 1)^2$.

    There are a couple of ways to achieve this. One way is to do exactly what we did in part a).

    Add $1$ to the equation while also subtracting $1$ so as not to change the relation. I'm not going to worry too much about the $7$ that is already part of the equation, at least not right away.

    $\begin{aligned} y &= x^{2}+2 x+7 \\ y &= x^{2}+2 x {+1-1}+7 \end{aligned}$

    We've chosen our numbers carefully so that the first three terms on the right-hand side form a perfect square.

    $y = {x^{2}+2 x+1}-1+7$

2.  **Factor the perfect square as $(x + 1)^2$ and combine the remaining constants.**

    $y ={(x+1)^2}+6$

Thus, the vertex-form equation is $y =(x+1)^2+6$.

This result can be checked using any of the methods suggested in part a).

Notice the significance of the $6$ in the vertex-form equation.

To create a perfect square, we needed a constant of $1$.

The original equation actually had a constant of $7$.

The constant in the original equation was too large to make a perfect square by a difference of $6$.

### Special Cases

There are two special cases that might come up when starting with an equation of the form $y = x^2 + bx + c$.

<!-- -->

1.  The equation is already a perfect square.

    Example: $y=x^2+14x+49$

    This can be factored to $y=(x+7)^2$.

    $y=(x+7)^2$ is in both factored form and vertex form.

    The vertex is $(-7, 0)$, which is also the only zero.

2.  The equation has no $x$-term (i.e., $b=0$).

    Example: $y = x^2+4$

    This equation is already in vertex form.

    The vertex is $(0, 4)$, which is also the $y$-intercept.

### Check Your Understanding 2

#### Question

Write the following equations in vertex form by completing the square. Remember to include both the left and right sides of the equation.

<!-- -->

a.  $y = x^2 - 12x$
b.  $y = x^2 - 14x + 52$

??? success "Answer"

    <!-- -->

    a.  $y = (x-6)^2 - 36$
    b.  $y = (x - 7)^2 + 3$

    **Feedback**

    <!-- -->

    a.  $\begin{aligned} y &= x^2 - 12x \\ y &= x^2 - 12x + 36 - 36 \\ y &= (x - 6)^2 - 36 \end{aligned}$
    b.  $\begin{aligned} y &= x^2 - 14x +52 \\ y &= x^2 - 14x + 49 - 49 + 52 \\ y &= (x - 7)^2 + 3 \end{aligned}$

### What Counts as Vertex Form?

Before we move on to more complicated cases of completing the square, it might be helpful to remind ourselves of what standard form and vertex form look like.

Take a look at the general equations for standard form and vertex form.

**Standard Form**

$y=ax^2+bx+c$, $a \neq 0$

**Vertex Form**

$y=a(x-h)^2+k$, $a \neq 0$

It is important to remember that the $a$-value for standard form is the same as the $a$-value for vertex form.

Notice the following:

<!-- -->

1.  The $a$-value is the same for both equations.

    If, when completing the square, we come up with a vertex form equation that does not have the same $a$-value, we've made a mistake somewhere. So far we've only dealt with cases where $a = 1$.

    We will see some other cases shortly.

2.  The perfect square in vertex form is always of the form $(x-h)^2$.

    That means that $x$ should always have a coefficient of $1$ inside the bracket.

**Example**

It is possible to write $y=4x^2-24x+16$ as $y=(2x-6)^2-20$.

However, this equation is not in vertex form. Since the $a$-value of the standard form equation is $4$, there should be a $4$ in front of the bracket.\
The coefficient of $x$ should not be $2$. So while this equation is equivalent to the original, it is not in vertex form.

The correct vertex form equation is $y=4(x-3)^2-20$.

Here the $a$-value matches the standard form equation, and $x$ has a coefficient of $1$ inside the bracket.

We will keep these features in mind as we discuss how to complete the square in cases where $a \ne 1$.

### Example 3

!!! info ""

    Write each equation in vertex form by completing the square.

    <!-- -->

    a.  ​​$y=-3x^2-30x$
    b.  $y=5x^2-20x+14$

#### Solution — Part A

**Goal**: Vertex Form $y=a(x-h)^2+k$

$y=-3x^2-30x$

The coefficient of $x^2$ in this equation is $-3$.

Recall that in vertex form, the $a$-value appears in front of the bracket.

So start by common factoring the $a$-value from the $x^2$ and $x$ terms.

In this case, those are the only terms in the equation. So we common factor $-3$ from both.

$y=-3(x^2+10x)$

Next, we find the value that will create a perfect square within the bracket.

The $x^2$ term now has a coefficient of $1$, so we can square half of the coefficient of $x$, just as we did in cases where the original $a$-value was $1$.

The new coefficient of $x$ is $10$​​​, so add and subtract $5^2=25$.

This number will be added and subtracted within the brackets.

$y = -3\left(x^{2}+10 x {+25-25}\right)$

Now, the first three terms inside the bracket form a perfect square, which we can factor

$\begin{aligned} y &= -3\left({x^{2}+10 x +25}-25\right) \\ y &= -3\left({(x+5)^{2}}-25\right) \end{aligned}$

The remaining $-25$ inside the bracket stays as is.

The final step is to distribute or multiply the $-3$ throughout the bracket.

$\begin{aligned} y &= -3\left((x+5)^{2}-25\right) \\ y &= -3(x+5)^{2}+75 \end{aligned}$

This leaves us with an equation in vertex form of $y = -3(x + 5)^2 + 75$.

**Summarizing these steps:**

<!-- -->

1.  Common factor the $a$-value from the $x^2$ and $x$ terms.
2.  Find the value that creates a perfect square within the bracket. Add and subtract this value **inside** the bracket.
3.  Factor the perfect square within the brackets.
4.  Distribute the $a$-value.

#### Solution — Part B

Recall part b): Write $y=5x^2-20x+14$ in vertex form by completing the square.

**Goal**: Vertex Form $y=a(x-h)^2+k$

Although this question is a little different since there is a constant term, we still start by common factoring the $a$-value from the $x^2$ and $x$ terms.

$y=5x^2-20x+14$

Common factor $5$ from both terms and leave the $14$ outside the bracket.

$y=5(x^2-4x)+14$

Next, we find the value that will create a perfect square within the bracket.

The $x^2$ term now has a coefficient of $1$. So we can square half of the new coefficient of $x$.

The new coefficient of $x$ is $-4$. So add and subtract $(-2)^2=4$.

Add and subtract this value inside the brackets

$y = 5\left(x^{2}-4 x{+4-4}\right)+14$

The first three terms inside the bracket now form a perfect square and can be factored as $(x - 2)^2$.

$\begin{aligned} y &= 5\left({x^{2}-4 x+4}-4\right)+14 \\ y &= 5\left({(x-2)^{2}}-4\right)+14 \end{aligned}$

Notice that the $14$ outside the bracket is still part of the equation. We will deal with it eventually.

For now, just make sure you include it in every step.

Next, distribute the $5$ throughout the bracket.

Both $(x - 2)^2$ and the leftover $-4$ need to be multiplied by $5$.

$\begin{aligned} y &= 5\left((x-2)^{2}-4\right)+14 \\ y &= 5(x-2)^{2}-20+14 \end{aligned}$

The equation we started with was a bit more complicated, there is one more small step to complete.

We need to combine the two constant terms, $-20$ and $14$, that are now outside of the bracket.

$\begin{aligned} y &= 5(x-2)^{2}-20+14 \\ y &= 5(x-2)^{2}-6 \end{aligned}$

This gives us the final equation in vertex form $y = 5(x-2)^{2}-6$.

**Summarizing these steps**:

<!-- -->

1.  Common factor the $a$-value from the $x^2$ and $x$ terms.
2.  Find the value that creates a perfect square within the bracket. Add and subtract this value **inside** the bracket.
3.  Factor the perfect square within the brackets.
4.  Distribute the $a$-value.
5.  Combine the remaining constants.

#### Check Our Work — Part B

Check by expanding and simplifying $y=5(x-2)^2-6$ to standard form.

The resulting equation should be $y=5x^2-20x+14$.

Another possible check is to examine the graph generated by $y=5x^2-20x+14$.

![A graph of the relation with vertex at (2,negative 6).](../../../assets/cemc/quadratic-relations/d09982ac-Ex3.svg)

The vertex of this parabola is at $(2, -6)$, which is consistent with the equation we found in vertex form.

There is only one parabola that has an $a$-value of $5$ and a vertex of $(2, -6)$.

Since we have found this to be true for both of our equations, the equations must represent equivalent relations.

Therefore, $y=5x^2-20x+14$ and $y=5(x-2)^2-6$ are equivalent.

### Common Errors

It might be helpful to look at some common errors that are made when completing the square.

<!-- -->

1.  Using the coefficient of $x$ to determine which value completes the square, before $a$ is factored out. **Example**: $y=-3x^2-30x$

    It would have been a mistake to use $\left(\dfrac{-30}{2}\right)^2$ or $(-15)^2 = 225$ to complete the square.

    $y=-3x^2-30x+225-225$ ✘

    If you do this, the first three terms do not form a perfect square in this case!

2.  Forgetting to both add and subtract the perfect square within the brackets.

    **Example: $y=5x^2-20x+14$**

    Here, you can see the difference between this error on the left and the correct version on the right.

    $y=5(x^2-4x+4)-4+14$ ✘ instead of $y=5(x^2-4x+4-4)+14$ ✔

    If you make this mistake, the equation you end up with will not represent the same relation as the original.

3.  Forgetting to distribute $a$ across all of the contents of the brackets.

    **Example: $y=5x^2-20x+14$**

    Here, we can see how this would have affected our solution to the example we just saw.

    $\begin{aligned} y&=5\big((x-2)^2-4\big)+14 \\ y &= 5(x-2)^2 {-4}+14 \\ y &= 5(x-2)^2+10 \end{aligned}$ ✘ instead of $\begin{aligned} y&=5\big((x-2)^2-4\big)+14 \\ y &= 5(x-2)^2 {-20}+14 \\ y &= 5(x-2)^2-6 \end{aligned}$ ✔

    You would notice this if you expanded and simplified both equations.

Expanding and simplifying is still a great way of checking your work.

Graphing both the original standard form equation and the vertex equation also works well, especially if you have access to a graphing calculator.

### Example 4

!!! info ""

    Write $y=-x^2+18x-85$ in vertex form by completing the square.

??? success "Solution"

    <!-- -->

    1.  Start by factoring $-1$ from the $x^2$ and $x$ terms. The only time you do not need to complete this step is if $a=1$.
    2.  $y=-(x^2-18x)-85$
    3.  Add and subtract the same value within the brackets to create a perfect square. This value must be half of the new coefficient of $x$, squared. Half of $-18$ is $-9$, and $(-9)^2=81$.
    4.  $y=-(x^2-18x+81-81)-85$
    5.  Factor the perfect square that now appears within the brackets.
    6.  $y=-\big((x-9)^2-81\big)-85$
    7.  Distribute the $-1$ throughout the bracket. Note that $-(-81)=81$.
    8.  $y=-(x-9)^2+81-85$
    9.  Add the two constants outside of the bracket.
    10. $y=-(x-9)^2-4$

    This equation is in vertex form. Note that this represents a quadratic relation with vertex at $(9, -4)$.

### Check Your Understanding 3

#### Question

Write the following equations in vertex form by completing the square. Remember to include both the left and right sides of the equation.

<!-- -->

a.  $y = -x^2-12x$
b.  $y = -2x^2 - 12x - 27$

??? success "Answer"

    <!-- -->

    a.  $y = -(x+6)^{2}+36$
    b.  $y = -2(x+3)^{2}-9$

    **Feedback**

    <!-- -->

    a.  $\begin{aligned} y &=-x^{2}-12 x \\ y &= -\left(x^{2}+12 x\right) \\ y &= -\left(x^{2}+12 x+36-36\right) \\ y &= -\left((x+6)^{2}-36\right) \\ y &= -(x+6)^{2}+36 \end{aligned}$
    b.  $\begin{aligned} y &= -2 x^{2}-12 x-27 \\ y &= -2\left(x^{2}+6 x\right)-27 \\ y &= -2\left(x^{2}+6 x+9-9\right)-27 \\ y &= -2\left((x+3)^{2}-9\right)-27 \\ y &= -2(x+3)^{2}-9 \end{aligned}$

## Applying Completing the Square

### Example 5

!!! info ""

    A stone is launched up into the air from a slingshot and then returns to the ground. The height of the stone, $h$ in metres, after $t$ seconds, is given by the equation $h=-5t^2+20t$.

    What is the maximum height of the stone?

??? success "Solution"

    Before we start solving this problem, we can make the following observations.

    <!-- -->

    -   We can see from the equation that the relation between time and height is quadratic.

    -   The coefficient of $t^2$ is less than $0$, so

        <!-- -->

        -   the parabola opens down, with
        -   the maximum at the vertex.

    In order to solve for the maximum height, we need to find the vertex.

    There are two ways to solve for the maximum height.

    **Method 1: Factor**

    This involves factoring, finding the zeros, and then using the zeros to calculate the vertex.

    $h=-5t^2+20t$

    Since there is no constant, we can factor this equation by common factoring out the term $-5t$.

    $h=-5t(t-4)$

    The zeros are $0$ and $4$, since that both of these times the height is $0$.

    The vertex occurs halfway between the zeros.

    The maximum height, at the vertex, occurs after $2$ seconds.

    Sub in $t=2$.

    $\begin{aligned} h&=-5(2)(2-4) \\ &= -5(2)(-2) \\ &= 20 \end{aligned}$

    I have used the factored version of the equation here, but you could also substitute $t = 2$ into the standard form version.

    Either way the maximum height of the stone is $20$ m.

    **Method 2: Complete the square**

    This involves completing the square to change the equation to vertex form.

    Then we can see what the vertex is directly.

    $h=-5t^2+20t$

    Start by factoring $-5$ from the $t^2$ and $t$ terms, which in this case are the only two terms.

    $h =-5\left(t^{2}-4 t\right)$

    Then add and subtract $4$ within the bracket, since half of the new coefficient of $t$ is $-2$ and$(-2)^{2}=4$.

    $h =-5\left(t^{2}-4 t+4-4\right)$

    Finish the process by factoring the perfect square that is now within the bracket and distributing the $-5$ throughout the bracket.

    $\begin{aligned} h &=-5\left(t^{2}-4 t+4-4\right)\\ h &=-5\left((t-2)^{2}-4\right) \\ h &=-5(t-2)^{2}+20 \end{aligned}$

    The equation in vertex form is $h = -5(t-2)^{2}+20$.

    The vertex is at $(2, 20)$. The maximum height of the stone is $20$ m.

    If we look at the graph generated by the equation $h=-5t^2+20t$, we can see how the height of the stone changes over time.

    ![The relation graphed with vertex at (2, 20) and zeros at (0, 0) and (4, 0).](../../../assets/cemc/quadratic-relations/1b22bad0-Ex5.svg)

    Zeros are at $0$ and $4$, as we expected And the maximum height is $20$.

    We can see both here and in our algebraic solution that the zeros of this relation are integers.

    It was possible to factor because the zeros are integers.

    We can factor the equation of any quadratic relation with rational zeros and integers are a particular case of rationals.

    If their relation had irrational zeros or no zeros at all, we would not have been able to factor the equation and would not have been able to find the maximum using the first method.

    On the other hand, every quadratic relation and every parabola has a vertex.

    It is always possible to change the equation of a quadratic relation into vertex form.

    This means that the method of completing the square will always work.

    This is something to keep in mind whenever you are deciding how to solve a problem involving the vertex.

### Example 6

!!! info ""

    Sumaya is starting a small business making T-shirts. She figures that the more T-shirts she makes, the less they will cost per T-shirt. However, she also realizes that if she makes too many T-shirts, her shipping and storage costs will go up and the cost per T-shirt will start to increase again. The relation between cost per T-shirt, $C$ in dollars, and number of T-shirts produced in a week, $n$, is

    $$
    C=0.005n^2-0.9n+50
    $$

    How many T-shirts should Sumaya make in one week to minimize the cost per T-shirt? What is the minimum cost per T-shirt?

??? success "Solution"

    We could try to factor to find the zeros, and then use the zeros to find the vertex. However, this doesn't look like a fun equation to try to factor (and in fact, it can't actually be factored).

    So, find the vertex by completing the square.

    **Step 1**: Factor $0.005$ from the $n^2$ and $n$ terms.

    $C=0.005(n^2-180n)+50$

    Note that we obtained $-180n$ by dividing $-0.9$ by $0.005$.

    **Step 2**: Add and subtract $\left(\dfrac{-180}2\right)^2=8100$, inside the bracket.

    $C=0.005(n^2-180n+8100-8100)+50$

    **Step 3**: Factor the perfect square.

    $C = 0.005((n-90)^2-8100)+50$

    **Step 4**: Distribute $0.005$ throughout the bracket.

    $C = 0.005(n-90)^2-40.5+50$

    **Step 5**: Combine the remaining constants.

    $C=0.005(n-90)^2+9.5$

    Thus, the equation for cost in vertex form is $C=0.005(n-90)^2+9.5$.

    The vertex of this quadratic relation is at $(90, 9.5)$.

    Since $0.005 \gt 0$, this parabola opens **up** and so the vertex represents a **minimum**.

    Sumaya should produce $90$ T-shirts in one week to minimize the cost per T-shirt. If she produces $90$ T-shirts, the cost per T-shirt will be $\$9.50$.

    We can visualize this minimum by examining the graph of Cost vs. Number of T-Shirts.

    ![The relation which starts at (0, 50) and opens upwards with minimum at (90, 9.5).](../../../assets/cemc/quadratic-relations/e64887c6-Ex6.svg)

## Completing the Square and Fractions

### Review of Steps for Completing the Square

In this part of the lesson, we are going to be applying the process of completing the square of two equations involving fractions.

!!! info ""

    Recall

    The purpose of completing the square is to change an equation that is in standard form, $y=ax^2+bx+c$, to vertex form, $y=a(x-h)^2+k$.

Take a moment to remind yourselves of the steps in completing the square.

If $a=1$:

<!-- -->

1.  Find the value that creates a perfect square with the $x^2$ and $x$ terms. Add and subtract this value.
2.  Factor the perfect square and combine the remaining constants.

If $a \neq 1$:

<!-- -->

1.  Common factor the $a$-value from the $x^2$ and $x$ terms.
2.  Find the value that creates a perfect square within the bracket. Add and subtract this value inside the bracket.
3.  Factor the perfect square within the brackets.
4.  Distribute the $a$-value.
5.  Combine the remaining constants.

### Example 7

!!! info ""

    Write each equation in vertex form by completing the square.

    <!-- -->

    a.  $y=\dfrac14x^2+2x+9$
    b.  $y=x^2-3x+7$
    c.  $y=-2x^2+5x-4$

#### Solution — Part A

The process of completing the square will not change.

We just need to take a bit of extra care in dealing with any fractions.

$y = \dfrac{1}{4} x^{2}+2 x+9$

Start by factoring $\dfrac{1}{4}$ from the $x^2$ and $x$ terms.

$y = \dfrac{1}{4}\left(x^{2}+8 x\right)+9$

This maybe surprising that the new coefficient of $x$ is larger than it was before, but remember that dividing $2$ by $\dfrac{1}{4}$ is equivalent to multiplying $2$ by $4$.

It may help to picture what the result would be if you were to expand the bracket back out again. You should get the original equation back.

The next step is to determine what value is needed to create a perfect square within the bracket.

Remember, this is half of the new coefficient of $x^2$. In this case, that value is $16$.

We add and subtract $16$ within the bracket.

$\begin{aligned} y &= \frac{1}{4}\left(x^{2}+8 x\right)+9 \\ y &= \frac{1}{4}\left(x^{2}+8 x {+16-16}\right)+9 \\ \end{aligned}$

It is important to both add and subtract the same number so as not to change the relation at all.

There is now a perfect square in the bracket that can be factored as $(x + 4)^2$.

$\begin{aligned} y &= \frac{1}{4}\left({x^{2}+8 x+16}-16\right)+9 \\ y &= \frac{1}{4}\left({(x+4)^{2}}-16\right)+9 \\ \end{aligned}$

Next, distribute the $\dfrac{1}{4}$ through the bracket by multiplying both $(x +4)^2$ by $\dfrac{1}{4}$ and multiplying $-16$ by $\dfrac{1}{4}$.

$\begin{aligned} y &= \frac{1}{4}\left((x+4)^{2}-16\right)+9 \\ y &= \frac{1}{4}(x+4)^{2}-4+9 \\ \end{aligned}$

The last step is to combine the two constants that are left outside the bracket.

$y = \dfrac{1}{4}(x+4)^{2}+5$

This gives us our final answer in vertex form, $y = \dfrac{1}{4}(x+4)^{2}+5$.

#### Solution — Part B

Recall part b): Write $y=x^2-3x+7$ in vertex form by completing the square.

Although, this equation does not have any fractions to start with, they will come into play as part of the solution.

$y=x^2-3x+7$

Since the coefficient of $x^2$ is $1$, we do not need to common factor to start.

We can go straight to finding the constant that is needed to make a perfect square.

Half of $-3$ is $\dfrac{-3}2$, or $-\dfrac32$. **$\left(-\dfrac32 \right)^2=\dfrac94$.**

Add and subtract $\dfrac{9}{4}$ to the original equation.

$\begin{aligned} y &=x^{2}-3 x+7 \\ y &= x^{2}-3 x+\frac{9}{4}-\frac{9}{4}+7 \end{aligned}$

The first three terms make a perfect square that can be factored as $\left(x - \dfrac{3}{2}\right)^2$.

$\begin{aligned} y &= x^{2}-3 x+\frac{9}{4}-\frac{9}{4}+7 \\ y &=\left(x-\frac{3}{2}\right)^{2}-\frac{9}{4}+7 \end{aligned}$

You can check this by expanding.

We end by combining the two remaining constants.

$y = \left(x-\dfrac32\right)^2+\dfrac{19}4$

The equation and vertex form is $y = \left(x-\dfrac32\right)^2+\dfrac{19}4$.

#### Solution — Part C

Recall part c): Write $y=-2x^2+5x-4$ in vertex form by completing the square.

$y=-2x^2+5x-4$

We start by factoring $-2$ out of the $x^2$ and $x$ terms.

It is possible to do this, even though $5$ is not divisible by $2$.

$\begin{aligned} y &=-2 x^{2}+5 x-4 \\ &=-2\left(x^{2}-\frac{5}{2} x\right)-4 \end{aligned}$

The new coefficient of $x$ will be $-\dfrac{5}{2}$.

To determine which value we are going to add and subtract, we need to find half of $-\dfrac{5}{2}$ and square it.

Half of $-\dfrac52$ is $-\dfrac52\times \dfrac12$, or $- \dfrac54$

$\left(-\dfrac54 \right)^2=\dfrac{25}{16}$

Add and subtract $\dfrac{25}{16}$ inside the bracket.

$\begin{aligned} y &=-2\left(x^{2}-\frac{5}{2} x\right)-4 \\ &=-2\left(x^{2}-\frac{5}{2} x {+\frac{25}{16}-\frac{25}{16}}\right)-4 \\ \end{aligned}$

Factor the resulting perfect square as $\left(x - \dfrac{5}{4}\right)^2$

$\begin{aligned} y &=-2\left({x^{2}-\frac{5}{2} x+\frac{25}{16}}-\frac{25}{16}\right)-4 \\ &=-2\left({\left(x-\frac{5}{4}\right)^{2}}-\frac{25}{16}\right)-4 \\ \end{aligned}$

Then distribute the $-2$ throughout the bracket.

Remember to multiply both the square and the leftover $-\dfrac{25}{16}$ by $-2$.

$\begin{aligned} y&=-2\left(\left(x-\frac{5}{4}\right)^{2}-\frac{25}{16}\right)-4 \\ &=-2\left(x-\frac{5}{4}\right)^{2}+\frac{25}{8}-4 \end{aligned}$

Finally, we add the constants that end up outside the bracket.

$\begin{aligned} y &=-2\left(x-\frac{5}{4}\right)^{2}+\frac{25}{8}-4 \\ &=-2\left(x-\frac{5}{4}\right)^{2}-\frac{7}{8} \end{aligned}$

The equation in vertex form is $y =-2\left(x-\dfrac{5}{4}\right)^{2}-\dfrac{7}{8}$.

### Example 8

!!! info ""

    Write $y=6x^2+8x$ in vertex form by completing the square.

??? success "Solution"

    <!-- -->

    1.  Start by factoring $6$ from the $x^2$ and $x$ terms. (In this case, the only two terms.)

    $y=6\left(x^2+ \dfrac43x \right)$

    **Note:** $8 \div 6 = \dfrac86$, or $\dfrac43$.

    <!-- -->

    2.  Add and subtract the same value within the brackets to create a perfect square. This value must be half of the new coefficient of $x$, squared.

    $y=6\left(x^2+ \dfrac43x+\dfrac49-\dfrac49 \right)$

    **Note:** Half of $\dfrac43$ is $\dfrac23$, and $\left(\dfrac23\right)^2=\dfrac49$.

    <!-- -->

    3.  Factor the perfect square that now appears within the brackets.

    $y=6\left(\left(x+ \dfrac23 \right)^2-\dfrac49 \right)$

    <!-- -->

    4.  Distribute the $6$ throughout the bracket.

    $y=6\left(x+\dfrac23\right)^2-\dfrac83$

    **Note:** $6 \left(-\dfrac49 \right)= - \dfrac{24}9 = -\dfrac83$.

    The equation, $y=6\left(x+\dfrac23\right)^2-\dfrac83$, is in vertex form. It represents a quadratic relation with vertex at $\left(-\dfrac23,-\dfrac83 \right)$.

    **Check by Graphing:**

    Here is the graph of the relation $y=6x^2+8x$. Remember that $-\dfrac83= -2 \dfrac23$, when noting the location of the vertex.

    ![The relation opens upwards with the vertex marked and zeros at (0,0) and another between negative 1 and negative 1.5.](../../../assets/cemc/quadratic-relations/9567cf33-Ex8.svg)

### Check Your Understanding 4

#### Question

Write the following equations in vertex form by completing the square. Remember to include both the left and right sides of the equation.

<!-- -->

a.  $y = \dfrac{1}{2}x^2 - 7x + 25$
b.  $y = 3x^2+2x + 1$

??? success "Answer"

    <!-- -->

    a.  $y = \dfrac{1}{2}(x-7)^{2}+\dfrac{1}{2}$
    b.  $y = 3\left(x+\dfrac{1}{3}\right)^{2}+\dfrac{2}{3}$

    **Feedback**

    <!-- -->

    a.  $\begin{aligned} y &= \frac{1}{2} x^{2}-7 x+25 \\ y &= \frac{1}{2}\left(x^{2}-14 x\right)+25 &&&\text{Note: }{-7} \div \frac{1}{2}=-14 \\ y &= \frac{1}{2}\left(x^{2}-14 x+49-49\right)+25 &&&\text{Note: }{\left(\dfrac{-14}{2}\right)^2 = (-7)^2 = 49}\\ y &= \frac{1}{2}\left((x-7)^{2}-49\right)+25 \\ y &= \frac{1}{2}(x-7)^{2}-\frac{49}{2}+25 \\ y &= \frac{1}{2}(x-7)^{2}+\frac{1}{2} &&&\text{Note: }{-\frac{49}{2}}+25 = -\frac{49}{2}+\frac{50}{2} = \frac{1}{2} \end{aligned}$
    b.  $\begin{aligned} y &= 3 x^{2}+2 x+1 \\ y &= 3\left(x^{2}+\frac{2}{3} x\right)+1 \\ y &= 3\left(x^{2}+\frac{2}{3} x+\frac{1}{9}-\frac{1}{9}\right)+1 &&\text { Note: Half of } \frac{2}{3} \text { is } \frac{1}{3} \text { and }\left(\frac{1}{3}\right)^{2}=\frac{1}{9} \\ y &= 3\left(\left(x+\frac{1}{3}\right)^{2}-\frac{1}{9}\right)+1 \\ y &= 3\left(x+\frac{1}{3}\right)^{2}-\frac{1}{3}+1 \\ y &= 3\left(x+\frac{1}{3}\right)^{2}+\frac{2}{3} \end{aligned}$

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A trinomial $x^2+bx+c$ is a perfect square if $c= \left(\dfrac b2 \right)^2$. This trinomial then factors to $\left(x+\dfrac b2 \right)^2$.
    -   Completing the square can be used to change the equation of a quadratic relation from standard form $y=ax^2+bx+c$, to vertex form $y=a(x-h)^2+k$.

    **![](../../../assets/cemc/quadratic-relations/56f0ec0c-Diagram-FormsOfAQuadratic-1.svg)**

    <!-- -->

    -   The key step in completing the square consists of adding and subtracting the same value within a standard form equation. This value is carefully selected so that a perfect square is created within the equation.
    -   Here are the steps to completing the square.

    If $a=1$:

    <!-- -->

    1.  Find the value that creates a perfect square with the $x^2$ and $x$ terms. Add and subtract this value.
    2.  Factor the perfect square and combine the remaining constants.

    If $a \neq 1$:

    <!-- -->

    1.  Common factor the $a$-value from the $x^2$ and $x$ terms.
    2.  Find the value that creates a perfect square within the bracket. Add and subtract this value inside the bracket.
    3.  Factor the perfect square within the brackets.
    4.  Distribute the $a$-value.
    5.  Combine the remaining constants.

    <!-- -->

    -   Completing the square works for the standard form equation of any quadratic relation. It can be used in contexts where you are trying to find the maximum or minimum, by allowing you to find the vertex.

### Take It With You

The diagram in the Lesson Summary shows how you can find equivalent equations in standard, factored, and vertex form.

However, it is missing one scenario: changing an equation from vertex form to factored form.

![](../../../assets/cemc/quadratic-relations/0f9dc4b9-Diagram-FormsOfAQuadratic-2.svg)

<!-- -->

a.  Try writing the equation $y=3(x-2)^2-48$ in factored form. Will the method you used always work?
b.  Consider the quadratic relations $y=-2(x+3)^2+15$ and $y=(x+5)^2+10$. Why is it not possible to write these equations in factored form?

## Explore This 1

### Explore This 1

#### This review item is taken from* Creating a Perfect Square.

<div class="applet" style="aspect-ratio: 760 / 600"><iframe src="https://www.geogebra.org/material/iframe/id/bapwxpqy/width/760/height/600/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/bapwxpqy)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/bapwxpqy](https://ggbm.at/bapwxpqy)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Creating a Perfect Square.

## Explore This 2

### Explore This 2

#### This review item is taken from* Completing the Square.

<div class="applet" style="aspect-ratio: 720 / 635"><iframe src="https://www.geogebra.org/material/iframe/id/aaxegf2f/width/720/height/635/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/aaxegf2f)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/aaxegf2f](https://ggbm.at/aaxegf2f)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Completing the Square.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Completing the Square.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Completing the Square and Fractions.

## Exercises

1.  Determine the value of $c$ that will make each of the following trinomials a perfect square.

    <!-- -->

    a.  $x^2+10x+c$
    b.  $x^2-200x+c$
    c.  $x^2+5x+c$
    d.  $x^2-\dfrac12 x +c$

2.  Write the following in vertex form by completing the square.

    <!-- -->

    a.  $y=x^2+8x+1$
    b.  $y=2x^2+12x$
    c.  $y=-x^2-4x+9$
    d.  $y=5x^2-50x+132$
    e.  $y=x^2-3x+9$
    f.  $y=\dfrac34 x^2-9x+5$

3.  Complete the chart.

    | Quadratic | Vertex Form | Axis of Symmetry | Vertex |
    | --- | --- | --- | --- |
    | $y=x^2-9$ |   |   |   |
    | $y=x^2-12x+36$ |   |   |   |
    | $y=9x^2+18x+4$ |   |   |   |

4.  Change each of the following vertex form equations to factored form.

    <!-- -->

    a.  $y=(x+3)^2-16$
    b.  $y=-3 (x-1)^2+12$

5.  For the relation $y=(2x-5)(x+3)$,

    <!-- -->

    a.  find the zeros.
    b.  find the $x$-coordinate of the vertex.
    c.  find the $y$-coordinate of the vertex.
    d.  write the equation in vertex form using your answers in parts b) and c).

6.  At a Canada Day fireworks show, the height of one of the rockets after it is launched is given by the equation $h=-4.9t^2+78.4t+10$, where $h$ is in metres and $t$ is the time, in seconds, after the launch.

    The rocket explodes when it reaches its maximum height above the ground.

    <!-- -->

    a.  Complete the square on this quadratic relation to find the time when the rocket will explode.
    b.  How many metres above the ground is the rocket at that time?

7.  A lifeguard has used $620$ m of marker buoys to rope off a safe swimming area. One side of the swimming area is adjacent to the beach.

    <!-- -->

    a.  Write an equation in standard form relating the area and the length of the swimming area (i.e., the length of the swimming area that is parallel to the beach).
    b.  Complete the square to write the relation in vertex form.
    c.  Identify the maximum area and the dimensions that produce it.

8.  <!-- -->

    a.  Complete the square on the general form $y=ax^2+bx+c$ to create the vertex form: $y=a(x-h)^2+k$.
    b.  What is the relationship between the value of $h$ and the values of $a$ and $b$?
    c.  Check your answers to Exercises 2b and 2d using this relationship.

??? success "Answers"

    1.  <!-- -->

        a.  $c=25$
        b.  $c=10~000$
        c.  $c=\dfrac{25}{4}$
        d.  $c=\dfrac{1}{16}$

    2.  <!-- -->

        a.  $y=(x+4)^2-15$
        b.  $y=2(x+3)^2-18$
        c.  $y=-(x+2)^2+13$
        d.  $y=5(x-5)^2+7$
        e.  $y=\left(x-\dfrac32\right)^2+\dfrac{27}4$
        f.  $y=\dfrac34(x-6)^2-22$

    3.  &nbsp;

        | Quadratic | Vertex Form | Axis of Symmetry | Vertex |
        | --- | --- | --- | --- |
        | $y=x^2-9$ | $y=x^2-9$ | $x=0$ | $(0,-9)$ |
        | $y=x^2-12x+36$ | $y=(x-6)^2$ | $x=6$ | $(6,0)$ |
        | $y=9x^2+18x+4$ | $y=9(x+1)^2-5$ | $x=-1$ | $(-1,-5)$ |

    4.  <!-- -->

        a.  $y=(x+7)(x-1)$
        b.  $y=-3(x-3)(x+1)$

    5.  <!-- -->

        a.  $\dfrac52$ and $-3$
        b.  $-\dfrac14$
        c.  $-\dfrac{121}8$ or $-15 \dfrac18$
        d.  $y=2\left(x+\dfrac14\right)^2-\dfrac{121}{8}$

    6.  <!-- -->

        a.  $h=-4.9(t-8)^2+323.6$. The rocket will explode after $8$ s.
        b.  The height of the rocket will be $323.6$ m at that time.

    7.  <!-- -->

        a.  $A=-\dfrac12\ell^2+310\ell$, where $\ell$ represents the length of the swimming area (parallel to the beach) in metres and $A$ represents the area in m<sup>2</sup>.
        b.  $A=-\dfrac12(\ell-310)^2+48~050$
        c.  The maximum area is $48~050$ m<sup>2</sup>, which occurs when the length of the swimming area is $310$ m and the width is $155$ m.

    8.  <!-- -->

        a.  $y=a\left(x+\dfrac b{2a}\right)^2-\dfrac{b^2}{4a}+c$
        b.  $h=-\dfrac b{2a}$
        c.  Answers will vary. Please see solutions.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\begin{aligned}y&=x^2+8x+1 \\ y &= x^2+8x+16-16+1 \\ y &= (x+4)^2-16+1 \\ y &= (x+4)^2-15\end{aligned}$
        b.  $\begin{aligned} y&=2x^2+12x \\ y &= 2(x^2+6x) \\ y &= 2(x^2+6x+9-9) \\ y &= 2((x+3)^2-9) \\ y &= 2(x+3)^2-18\end{aligned}$
        c.  $\begin{aligned} y&=-x^2-4x+9 \\ y &= -(x^2+4x)+9 \\ y &= -(x^2+4x+4-4)+9 \\ y &= -((x+2)^2-4)+9 \\ y &= -(x+2)^2+4+9 \\ y &= -(x+2)^2 + 13\end{aligned}$
        d.  $\begin{aligned} y&=5x^2-50x+132 \\ y &= 5(x^2-10x)+132 \\ y &= 5(x^2-10x+25-25)+132 \\ y &= 5((x-5)^2-25)+132 \\ y &= 5(x-5)^2-125+132 \\ y &= 5(x-5)^2+7 \end{aligned}$
        e.  $\begin{aligned} y&=x^2-3x+9 \\ y &= x^2-3x+\dfrac94-\dfrac94+9 \\ y &= \left(x-\dfrac32\right)^2-\dfrac94+9 \\ y &= \left(x-\dfrac32\right)^2+\dfrac{27}4 \end{aligned}$
        f.  $\begin{aligned} y&=\dfrac34 x^2-9x+5 \\ y &= \dfrac34(x^2-12x)+5 \\ y &= \dfrac34(x^2-12x+36-36)+5 \\ y &= \dfrac34((x-6)^2-36)+5 \\ y &= \dfrac34(x-6)^2-27+5 \\ y &= \dfrac34(x-6)^2-22 \end{aligned}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Expand and simplify to write in standard form:

            $\begin{aligned} y&=(x+3)^2-16 \\ y &= x^2+6x+9-16 \\ y &= x^2+6x-7 \end{aligned}$

            Then factor: $y=(x+7)(x-1)$

            **Alternate Solution**

            We can treat the expression as a difference of squares.

            $\begin{aligned} y&=(x+3)^2-16 \\ y &= ((x+3)+4)((x+3)-4) \\ y &= (x+7)(x-1) \end{aligned}$

        b.  Expand and simplify to standard form, then factor:

            $\begin{aligned} y&=-3 (x-1)^2+12 \\ y &= -3(x^2-2x+1)+12 \\ y &= -3x^2+6x-3+12 \\ y &= -3x^2+6x+9 \\ y &= -3(x^2-2x-3) \\ y &= -3(x-3)(x+1) \end{aligned}$

            **Alternate Solution**

            Common factor the expression by $-3$:

            $\begin{aligned} y&=-3 (x-1)^2+12 \\ y &=-3[(x-1)^2-4] \end{aligned}$

            Then, the expression in the square brackets can be treated as a difference of squares:

            $\begin{aligned} y &=-3[(x-1)^2-4] \\ y &= -3[(x-1)+2][(x-1)-2] \\ y &= -3(x+1)(x-3) \end{aligned}$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Completing the square:

            $\begin{aligned} h&=-4.9t^2+78.4t+10 \\ h &= -4.9(t^2-16t)+10 \\ h &= -4.9(t^2-16t+64-64)+10 \\ h &= -4.9((t-8)^2-64)+10 \\ h &= -4.9(t-8)^2+313.6+10 \\ h &= -4.9(t-8)^2+323.6 \end{aligned}$

            The vertex of this relation is $(8, 323.6)$.

            The $t$-coordinate of the vertex is $8$. So the rocket will explode after $8$ s (since it explodes when it reaches its maximum height).

        b.  Use the vertex $(8, 323.6)$ that we found in part a).

            The $h$-coordinate of the vertex is $323.6$. Thus, the height of the rocket will be $323.6$ m after $8$ s.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Recall

            $\begin{aligned} y&=ax^2+bx+c \\ y &= a\left(x^2+\dfrac bax\right)+c \\ \end{aligned}$

            To complete the square, we need to add and subtract the square of half of $\dfrac ba$.

            Half of $\dfrac ba$ is $\dfrac b{2a}$, so we add and subtract $\left(\dfrac b{2a}\right)^2$within the brackets.

            $\begin{aligned} y &= a \left(x^2+\dfrac bax +\left(\dfrac b{2a}\right)^2-\left(\dfrac b{2a}\right)^2 \right)+c \\ y &= a \left(\left(x+\dfrac b{2a}\right)^2- \dfrac{b^2}{4a^2}\right)+c \\ y &= a \left(x+\dfrac b{2a}\right)^2- \dfrac{b^2}{4a}+c \\ \end{aligned}$

        b.  Compare $y = a \left(x+\dfrac b{2a}\right)^2- \dfrac{b^2}{4a}+c$ to $y=a(x-h)^2+k$.

            Since both equations are now in vertex form, it means that $h=-\dfrac b{2a}$.

        c.  The answer to Exercise 2b is $y=2(x+3)^2-18$.

            This relation is in the form $y=a(x-h)^2+k$, with $h=-3$.

            The standard form of the relation was $y=2x^2+12x$, with $a=2$ and $b=12$.

            According to the result in Exercise 8b, $h = -\dfrac b{2a}$. So for this relation,

            $\begin{aligned} h &=- \dfrac{12}{2(2)} \\ &= -\dfrac{12}{4} \\ &= -3 \end{aligned}$

            This is consistent with our answer to Exercise 2b.

            The answer to Exercise 2d is $y=5(x-5)^2+7$.

            This relation is in the form $y=a(x-h)^2+k$, with $h=5$.

            The standard form of the relation was $y=5x^2-50x+132$, with $a=5$ and $b=-50$.

            Using the result $h = -\dfrac b{2a}$, we find that

            $\begin{aligned}h &=- \dfrac{-50}{2(5)} \\ &= \dfrac{50}{10} \\ &= 5\end{aligned}$

            This is consistent with our answer to Exercise 2d.

            **Note**: We still cannot be completely certain that our answers were correct, since we did not also check the $k$-value.
