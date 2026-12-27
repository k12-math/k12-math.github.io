---
title: "Lesson 4: Graphing and Equations in Standard Form"
source: "https://courseware.cemc.uwaterloo.ca/43/148/assignments/1170"
course: "Quadratic Relations"
---

# Lesson 4: Graphing and Equations in Standard Form

## Let's Start Thinking

### Graphing Different Types of Equations

Graphs of quadratic relations help us visualize and check our work.

In your study of quadratic relations, you've likely seen how to graph a quadratic relation whose equation is given in **vertex form** by identifying the vertex, the direction of opening, and the shape of the parabola from the equation.

You may have also seen how to sketch the graph of a quadratic relation that is in **factored form** by first identifying the zeros and then using these zeros to determine the vertex.

In this lesson, we will discuss how to sketch the graph of a quadratic relation whose equation is given in standard form by changing the equation to vertex form or factored form first.

| Vertex Form | Factored Form | Standard Form |
| --- | --- | --- |
| $y=a(x-h)^2+k$ | $y=a(x-s)(x-t)$ | $y=ax^2+bx+c$ |
| Graph by identifying the vertex, direction of opening, and shape. | Graph by identifying the zeros and determine the vertex. | Change the equation to vertex form or factored form first. |

!!! abstract "Lesson goals"

    <!-- -->

    -   Sketch the graph of a quadratic relation whose equation is given in standard form, $y=ax^2+bx+c$, by either:

        <!-- -->

        -   Writing the equation in vertex form, $y=a(x-h)^2+k$ first, or
        -   Factoring the equation first.

    -   Select an appropriate strategy for sketching the graph of a quadratic relation whose equation is given in standard form.

## Sketching Graphs From Standard Form

### Example 1

!!! info ""

    Sketch the graph of the quadratic relation $y=-3x^2-24x-42$ by re-writing the equation in vertex form. Plot at least five points.

??? success "Solution"

    **Step 1**: Write in vertex form by completing the square. We can write the equation in vertex form by completing the square. This is not the only way to find the vertex of a relation given its equation, but it is a method that will always work.

    It may be helpful to keep in mind what vertex form looks like so that we have a goal for our calculations.

    **Vertex Form**: $y=a(x-h)^2+k$

    !!! info ""

        **Recall:** Steps for completing the square

        <!-- -->

        1.  Common factor the $a$-value from the $x^2$ and $x$ terms.

    In this case, we common factor $-3$ from those two terms.

    $\begin{aligned} y &=-3\left(x^{2}+8 x\right)-42 \\ \end{aligned}$

    !!! info ""

        **Recall:** Steps for completing the square

        <!-- -->

        2.  Find the value that creates a perfect square within the bracket. Add and subtract this number inside the bracket.

    In this example, this value is $16$. The $16$ comes from squaring half of the coefficient of $x$, or in this case, squaring $4$. Remember that the $16$ is added and subtracted within the bracket so that the relation doesn't change.

    $\begin{aligned} y &=-3\left(x^{2}+8 x\right)-42 \\ &=-3\left(x^{2}+8 x+16-16\right)-42 \\ \end{aligned}$

    !!! info ""

        **Recall:** Steps for completing the square

        <!-- -->

        3.  Factor the perfect square within the brackets.

    The first three terms within the brackets, $x^2+8x+16$, can be factored as $(x+4)^2$.

    $\begin{aligned} y &=-3\left(x^{2}+8 x\right)-42 \\ &=-3\left(x^{2}+8 x+16-16\right)-42 \\ &=-3\left((x+4)^{2}-16\right)-42 \\ \end{aligned}$

    !!! info ""

        **Recall:** Steps for completing the square

        <!-- -->

        4.  Distribute the $a$-value.

    That is, we need to multiply all of the contents of the bracket by $-3$. Notice the constants $48$ and $-42$ are left outside the bracket.

    $\begin{aligned} y &=-3\left(x^{2}+8 x\right)-42 \\ &=-3\left(x^{2}+8 x+16-16\right)-42 \\ &=-3\left((x+4)^{2}-16\right)-42 \\ &=-3(x+4)^{2}+48-42 \\ \end{aligned}$

    !!! info ""

        **Recall:** Steps for completing the square

        <!-- -->

        5.  Combine the remaining constants.

    The final step is to combine these remaining constants for a final answer in vertex form of $y=-3(x+4)^2+6$.

    $\begin{aligned} y &=-3\left(x^{2}+8 x\right)-42 \\ &=-3\left(x^{2}+8 x+16-16\right)-42 \\ &=-3\left((x+4)^{2}-16\right)-42 \\ &=-3(x+4)^{2}+48-42 \\ &=-3(x+4)^{2}+6 \end{aligned}$

    **Step 2**: Sketch the graph of the relation.

    Now that the equation is in vertex form, you have a lot more information with which to sketch the graph of the relation. From the equation $y=-3(x+4)^2+6$, we can tell the **vertex** of the parabola is $(-4,6)$.

    From the equation $y=-3(x+4)^2+6$, we can tell the **vertex** of the parabola is $(-4, 6)$.

    Begin the sketch by plotting this point.

    ![Vertex is plotted at (negative 4, 6)](../../../assets/cemc/quadratic-relations/0c73694d-Example1-2.svg)

    We can also see that the value of $a=-3$. In fact, we could have already identified this $a$ value from standard form. Knowing the value of $a$ gives us some information about the shape of the graph that we can use to plot some more points.

    Because $a$ is negative, the parabola opens down and all other points are below the vertex.

    ![](../../../assets/cemc/quadratic-relations/2e89a146-Example1-3.svg)

    Remember the points that are horizontally $1$ unit from the vertex have a vertical distance of $a$ units from the vertex. In this case that vertical distance is $-3$, meaning that the points are $3$ units below the vertex.

    | Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
    | --- | --- |
    | $1$ | $a=-3$ |

    We can plot one of these points by starting at the vertex, moving to the left by $1$ unit, and down $3$ units. Do the same thing one unit to the right.

    ![Additional points (negative 5, 3) and (negative 3, 3) are plotted](../../../assets/cemc/quadratic-relations/3dbd4974-Example1-5.svg)

    Points that are two units to the left or right of the vertex have a vertical distance of $4a$ from the vertex. For this graph that distance will be $-12$, meaning that these points are $12$ units below the vertex.

    | Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
    | --- | --- |
    | $2$ | $4a=-12$ |

    Plot one of these points by starting at the vertex, moving to the left by $2$ units, and then down $12$ units. Do the same for the point two units to the right of the vertex.

    ![More points are plotted at (negative 6, negative 6) and (negative 2, negative 6)](../../../assets/cemc/quadratic-relations/0a8b767a-Example1-7.svg)

    We now have five points that we can join to produce the graph of the relation $y=-3x^2-24x-42$.

    ![](../../../assets/cemc/quadratic-relations/cf7c57f5-Example1-8.svg)

### Example 2

!!! info ""

    Sketch the graph of the quadratic relation $y=\dfrac12x^2-2x+3$ by first writing its equation in vertex form. The graph should include at least five points.

#### Solution:

**Step 1**: Write in vertex form by completing the square.

$y = \dfrac12(x^2-4x)+3$

Find the value that will create a perfect square within the bracket, and then add and subtract that number inside the bracket. In this example, this value is $4$. Remember that the $4$ is added and subtracted within the bracket so that the relation doesn't change.

$y = \dfrac12(x^2-4x {+4-4}) +3$

Next, factor the perfect square within the bracket. The first three terms, $x^2-4x+4$, can be factored as $(x-2)^2$.

$y = \dfrac12\left({(x-2)^2}-4\right) + 3$

The next step is to distribute the $a$-value, or $\dfrac{1}{2}$, through the bracket. That is, we need to multiply all of the contents of the bracket by $\dfrac{1}{2}$. Notice the constants $-2$ and $3$ are left outside of the bracket.

$y = \dfrac12(x-2)^2{-2}+3$

The final step is to combine these remaining constants, for a final answer in vertex form of:

$y = \dfrac12(x-2)^2+1$

**Step 2**: Sketch the graph.

The vertex is at $(2, 1)$ with $a= \dfrac12$.

Start with the vertex, and graph the other points using the following pattern.

| Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
| --- | --- |
| $1$ | $\dfrac12$ |
| $2$ | $4\left(\dfrac12\right)=2$ |

Since $a \gt 0$, these points will be above the vertex.

Points that are $1$ unit to the left or right of the vertex are a $\dfrac12$ unit above the vertex. Try to draw this point as close to a $\dfrac12$ unit as possible. Points that are $2$ units to the left or right of the vertex are $2$ units above the vertex.

![Points (0,3), (1,1.5), (2,1), (3,1.5) and (4, 3)](../../../assets/cemc/quadratic-relations/1c83fe47-Example2.svg)

!!! info ""

    Recall that for a quadratic relation $y=ax^2+bx+c$, the $y$-intercept is given by the constant, $c$. So for the relation $y=\dfrac12x^2-2x+3$, the $y$-intercept is $3$. Notice that this point appears on the graph above.

### Check Your Understanding 1

#### Question — Version 1

Graph the quadratic relation, $y=-2x^2-16x-33$, by first writing the equation in vertex form. Then plot the vertex and the points with horizontal distances of $1$ and $2$ from the vertex.

#### Answer — Version 1

**Vertex Form: $y=-2(x+4)^2-1$,** with **$a=-2$**, **$h=-4$**, and **$k=-1$.**

![Graph of the quadratic relation with points plotted at (negative 4, negative 1), (negative 3, negative 3), (negative 5, negative 3), (negative 6, negative 9), and (negative 2, negative 9)](../../../assets/cemc/quadratic-relations/2a412850-CYU1.png)

#### Feedback — Version 1

The vertex is at $(-4,-1)$ and $a=-2$.

| Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
| --- | --- |
| $1$ | $2$ unit(s) below |
| $2$ | $8$ unit(s) below |

$\begin{aligned} y&=-2 x^{2}-16 x-33 \\ y&=-2\left(x^{2}+8 x\right)-33 \\ y&=-2\left(x^{2}+8 x+16-16\right)-33 \\ y&=-2(x+4)^{2}+32-33 \\ y&=-2(x+4)^{2}-1 \end{aligned}$

#### Question — Version 2

Graph the quadratic relation, $y=4x^2-40x+93$, by first writing the equation in vertex form. Then plot the vertex and the points with horizontal distances of $1$ and $2$ from the vertex.

#### Answer — Version 2

**Vertex Form: $y=4(x-5)^2-7$,** with **$a=4$**, **$h=5$**, and **$k=-7$.**

![Graph of the quadratic relation with points plotted at (5, negative 7), (4, negative 3), (6, negative 3), (negative 6, negative 9), and (7, negative 9)](../../../assets/cemc/quadratic-relations/dac9896a-CYU1-version-2.png)

#### Feedback — Version 2

The vertex is at $(5,-7)$ and $a=4$.

| Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
| --- | --- |
| $1$ | $4$ unit(s) below |
| $2$ | $16$ unit(s) below |

$\begin{aligned} y&=4 x^{2}-40 x+93\\ y&=4\left(x^{2}-10 x\right)+93 \\ y&=4\left(x^{2}-10 x+25-25\right)+93 \\ y&=4(x-5)^{2}-100+93 \\ y&=4(x-5)^{2}-7 \end{aligned}$

#### Interactive Version

[Graphing Parabolas in Standard Form Using Vertex Form](https://www.geogebra.org/m/xwkkqpav)

### Example 3

!!! info ""

    Sketch the graph of the quadratic relation $y=2x^2-6x-8$ by factoring its equation, then plotting the zeros and vertex.

??? success "Solution"

    **Step 1:** Factor

    It is most efficient to start by common factoring if possible. All of the terms in the original relation have a greatest common factor of $2$, and so it is possible to write it as $y=2(x^2-3x-4)$.

    Notice that the $x^2$ term of the new trinomial inside the bracket has a coefficient of $1$. So to factor this trinomial, we can find two integers that add to $-3$ and multiply to $-4$. These integers are $-4$ and $1$.

    The fully factored version of the equation is $y=2(x-4)(x+1)$.

    **Step 2**: Find the zeros and vertex of $y=2(x-4)(x+1)$

    When the equation of a quadratic relation is in factored form, as it is here, it is quite easy to identify the zeros.

    In this case, zeros are $4$ and $-1$. Since if we were to substitute either $4$ or $-1$ into the equation for $x$, $y$ would turn out to be $0$. The vertex is the other point we would like to include in our sketch.

    Once we know the zeros, it is possible to find the vertex since the $x$-coordinate of the vertex is halfway between the zeros. In this case, the $x$-coordinate of the vertex is $x=\dfrac32$. Since both the standard form in factored form equations represent the same relation, you can choose which one you like to use.

    (The average of $4$ and $-1$ is $\dfrac{4+(-1)}{2}=\dfrac32$.)

    Substitute $x=\dfrac32$ to find the $y$-coordinate of the vertex. Since both the standard form in factored form equations represent the same relation, you can choose which one you like to use.

    Here I've substituted $x=\dfrac32$ into the factored equation.

    $\begin{aligned} y&=2\left(\frac{3}{2}-4\right)\left(\frac{3}{2}+1\right) \\ \end{aligned}$

    After evaluating the expressions in the brackets and multiplying, we obtain a $y$-coordinate of $-\dfrac{25}{2}$.

    $\begin{aligned} y&=2\left(-\frac{5}{2}\right)\left(\frac{5}{2}\right) \\ y&=-\frac{25}{2} \end{aligned}$

    The vertex is $\left(\dfrac32,-\dfrac{25}2 \right)$.

    **Step 3**: Sketch the graph.

    Start by plotting the zeros at $4$ and $-1$.

    ![](../../../assets/cemc/quadratic-relations/e5921404-Example3-2.svg)

    Then plot the vertex at $\left(\dfrac32, -\dfrac{25}2 \right)$. It might not be as clear where to place the vertex with the coordinates that are improper fractions so it may help to rewrite them as decimals or mixed fractions, such as $(1.5, -12.5)$.

    ![](../../../assets/cemc/quadratic-relations/305b6df1-Example3-3.svg)

    If it is not possible to plot the vertex at exactly these coordinates on your grid, try to place it as close as possible.

    One additional point that we can add to the graph other than the zeros in vertex, is the $y$-intercept. We can tell from the equation of the relation in standard form that the $y$-intercept is $-8$. Plot this point then draw the parabola through the four points.

    ![](../../../assets/cemc/quadratic-relations/526b83a7-Example3-5.svg)

### Example 4

!!! info ""

    Sketch the graph of the quadratic relation $y=4x^2-16x+7$ by factoring, then plotting the zeros and vertex.

??? success "Solution"

    **Step 1: Factor**

    There are no common factors. However, the relation can be factored using decomposition.

    Find two integers that add to $-16$ and multiply to $28$ (since $4 \times 7 = 28$).

    These integers are $-14$ and $-2$. Split the $x$ term into $-14x$ and $-2x$.

    This factors as:

    $\begin{aligned} y&=4x^2-16x+7 \\ y &= 4x^2-14x-2x+7 \\ y &= 2x(2x-7)-(2x-7) \\ y &= (2x-7)(2x-1) \end{aligned}$

    **Step 2: Find the zeros and vertex of $y=(2x-7)(2x-1)$**

    The zeros of this quadratic relation are $\dfrac72$ and $\dfrac12$. (Since when $x=\dfrac72$ or $x=\dfrac12$, $y=0$.)

    The $x$-coordinate of the vertex is halfway between the zeros, i.e., at $x=2$.

    Substitute this value into the equation to find the $y$-coordinate of the vertex.

    $\begin{aligned} y &= \left(2(2)-7\right)\left(2(2)-1\right)\\ &= (4-7)(4-1) \\ &= (-3)(3) \\ &= -9 \end{aligned}$

    The vertex is $(2, -9)$.

    **Step 3: Sketch the graph by plotting the zeros and the vertex**

    We can also plot the $y$-intercept, which can be identified from the constant in the relation.

    The $y$-intercept is $7$.

    **![Sketch the graph of y equals 4 times open bracket x squared closed bracket minus open bracket 16 times x closed bracket plus 7](../../../assets/cemc/quadratic-relations/a6443ae4-Example4.svg)**

### Check Your Understanding 2

#### Question — Version 1

Graph the quadratic relation, $y=-2x^2-16x-33$, by first writing the equation in factored form. Then plot the vertex and the zeros.

#### Answer — Version 1

**Factored Form: $y=2x^2+4x-6$,** with **$a=1$**, **$r_1=1$**, and **$r_2=1$.**

![Graph of the quadratic relation with points plotted at (negative 1, negative 8), (1, 0), (negative 3, 0)](../../../assets/cemc/quadratic-relations/045094b1-CYU2.png)

#### Feedback — Version 1

Start by plotting the zeros, $1$ and $-3$. The $x$-coordinate of the vertex is halfway between the zeros, so $-1$. The $y$-coordinate is obtained by substituting $-1$ into the equation. Therefore, the vertex is $(-1,-8)$.

To write the equation in fatored form, remove the common factor. Then find two integers that add to $2$ and multiply to $-3$.

$\begin{aligned} y&=2 x^{2}+4 x-6 \\ y&=2\left(x^{2}+2 x-3\right) \\ y&=2(x-1)(x+3) \end{aligned}$

#### Question — Version 1

Graph the quadratic relation, $y=-x^2+10x-24$, by first writing the equation in factored form. Then plot the vertex and the zeros.

#### Answer — Version 2

**Factored Form: $y=-(x-6)(x-4)$,** with **$a=-1$**, **$r_1=6$**, and **$r_2=4$.**

![Graph of the quadratic relation with points plotted at (5, 1), (4, 0), (6, 0)](../../../assets/cemc/quadratic-relations/454c4622-CYU2-version2.png)

#### Feedback — Version 2

Start by plotting the zeros, $6$ and $4$. The $x$-coordinate of the vertex is halfway between the zeros, so $5$. The $y$-coordinate is obtained by substituting $5$ into the equation. Therefore, the vertex is $(5, 1)$.

To write the equation in factored form, remove the common factor. Then find two integers that add to $-10$ and multiply to $24$.

$\begin{aligned} y&=-x^{2}+10 x-24 \\ y&=-\left(x^{2}-10x+24\right) \\ y&=-(x-6)(x-4) \end{aligned}$

#### Interactive Version

[Graphing Parabolas in Standard Form Using Factored Form](https://www.geogebra.org/m/xd6qeugt)

## Selecting a Graphing Strategy

### Graphing Strategies for Equations in Standard Form

In previous examples, we have seen some strategies that you can use to sketch a quadratic relation whose equation is given in standard form.

<!-- -->

1.  Sketching by Hand (without the use of a graphing calculator)

    <!-- -->

    -   Complete the square first, which will allow you to graph from the equation in vertex form

        <!-- -->

        -   This method always works
        -   Although the process for completing the square can be difficult for more complex equations, and graphing by hand can be tricky if the coordinates of the vertex aren't integers.

    -   Factor the equation, and then graph using the zeros and the vertex

        <!-- -->

        -   It is important to remember, however, that this is not always possible, since not all equations can be factored

    -   Create a table of values for the relation and plot the points in this table

        <!-- -->

        -   This may not generate meaningful points, such as the vertex. The graph of a quadratic relation does not usually have a lot of significance if it doesn't include the vertex.

There are times that you might encounter an equation in standard form that you would not even want to attempt to sketch by hand. In this case, it may be an option to use graphing technology, such as a graphing calculator.

<!-- -->

2.  Use Graphing Technology

    <!-- -->

    -   For a more complicated equation, such as $h=-4.9t^2+22.78t+1$. This equation could be rather difficult to convert to vertex form or to factor, if it even factors at all. And even if we were able to write the equation in a different form, it is difficult to graph this relation with any precision. This is a relation that we should probably graph using a graphing calculator instead of by hand.

### Example 5

!!! info ""

    Sketch the graph of $y=-x^2-4x+5$.

??? success "Solution"

    There are two different ways to try to sketch this parabola by hand. The first method is by factoring the equation first.

    Method: Factoring first.

    We can common factor out $-1$ and then find two numbers that add to $4$ and multiply to $-5$.

    $\begin{aligned} y&=-\left(x^{2}+4 x-5\right) \\ \end{aligned}$

    The factored equation is $y=-(x+5)(x-1)$. From this, we can see that the zeros of relation are $-5$ and $1$.

    ![Points ( negative 5, 0) and (1, zero) are listed](../../../assets/cemc/quadratic-relations/a5ba67bb-Example5-2.svg)

    The $x$-coordinate of the vertex is halfway between these two zeros. So the vertex is at $x=-2$. This value can be substituted into either the factored or the original equation. Here I have chosen to substitute into the factoring equation.

    $\begin{aligned} y &=-(-2+5)(-2-1) \\ &=-(3)(-3) \\ &=9 \end{aligned}$

    And the $y$-coordinate is found to be $9$.

    So the vertex is $(-2,9)$.

    ![](../../../assets/cemc/quadratic-relations/f63bdab4-Example5-3.svg)

    We can now sketch the graph of this relation by plotting the zeros at $-5$ and $1$. Plotting the vertex and $(-2,9)$ and then joining these points with a curve.

    ![](../../../assets/cemc/quadratic-relations/5dedcfa1-Example5-4.svg)

    Method: Another way to sketch this graph is by using the vertex and the $a$-value.

    Normally, we would do this by completing the square to write the equation in vertex form, but here we can use some of the work we have already done. We've already found that the vertex is $(-2, 9)$.

    We also know that the value of $a$ in the equation should be $-1$, since this is the $a$ value in both the standard and factored form versions of the equation. This is enough information to draw an accurate sketch.

    Start by plotting the vertex. Since $a$ is negative, all of the other points are below the vertex.

    ![](../../../assets/cemc/quadratic-relations/f0608edf-Example5-Alternative-3.svg)

    And since $a=-1$, points that are $1$ unit to the left or right of the vertex are $1$ unit below the vertex.

    We also know that points that are horizontally $2$ units from the vertex are $4$ units below the vertex.

    | Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
    | --- | --- |
    | $1$ | $a=-1$ |
    | $2$ | $4a=-4$ |

    Plot these ‌$4$ points as well. Add a curve to join them.

    ![Points plotted are (negative 4, 5), (negative 3, 8), (negative 2, 9) (negative 1,8) and (0,5)](../../../assets/cemc/quadratic-relations/9deaba07-Example5-Alternative-5.svg)

    Let's examine the two graphs side by side. They both represent the same relation, but they all contain different information.

    **Graph 1**

    ![Graph of the zeros at ‌−5 and ‌1 and vertex at ‌(−2,9).](../../../assets/cemc/quadratic-relations/5dedcfa1-Example5-4.svg)

    <!-- -->

    -   The first graph is the only one that includes the zeros, although it would be possible to extend the pattern of points on the second graph until it reaches the $x$-axis.
    -   Consider if it is important for your graph to show the zeros before selecting a graphing strategy.

    **Graph 2**

    ![Graph of the points (negative 4, 5), (negative 3, 8), (negative 2, 9), (negative 1, 8) and (0,5)](../../../assets/cemc/quadratic-relations/9deaba07-Example5-Alternative-5.svg)

    <!-- -->

    -   Although the second graph does not include the zeros, the shape may be more accurate since more points have been plotted.
    -   Consider if it is important to include this many points before you decide how you are going to sketch your graph.

### Cases That Don't Factor

There are some cases where we have less of a choice in our graphing strategy. Here are a couple of cases where it is not possible to factor the equation.

**Case 1**: $y=x^2+6x+11$

In order to factor this we would need to find two integers that add to $6$ and multiply to $11$. This is not possible since the only two factors of $11$ are $1$ and $11$. The equivalent equation in vertex form is $y=(x+3)^2+2$.

When we consider the sketch created from this equation, we can see that this relation has no zeros.

![Points plotted at (negative 3, 2), (negative 4, 3), (negative 2, 3), (5, 6) and (1,6)](../../../assets/cemc/quadratic-relations/73b3bddd-Case1.svg)

That is why it was not possible to factor the equation. This relation has no zeros.

**Case 2**: $y=-3x^2+24x-39$

This is another equation that cannot be factored beyond the common factor of $-3$. The equivalent equation in vertex form is $y=-3(x-4)^2+9$. When we look at the sketch of this relation, we can see that there are two zeros, but they are not easy to identify.

![Points plotted at (4, 9), (3,6), (5,6), (2, negative 3) and (6, negative 3)](../../../assets/cemc/quadratic-relations/626acb45-Case2.svg)

It turns out that the zeros are not rational numbers and so, again, it is not possible to factor the equation.

### Choosing a Graphing Strategy

!!! info ""

    Your choice of a graphing strategy will depend on whether it is possible to factor the equation, whether it is important for the graph to include the zeros, and whether it is important to identify key points other than the vertex and the zeros.

Here are three questions you can ask yourself that will help you select the best way to graph a relation that is presented to you in standard form:

<!-- -->

1.  Is it possible to factor the equation?

    <!-- -->

    -   If not, change the relation to vertex form.

2.  Is it important for the graph to include the zeros?

    <!-- -->

    -   If so, factor the equation first or ensure that the graph extends far enough.

3.  Is it important to identify key points other than the vertex and zeros?

    <!-- -->

    -   If so, use a graphing method that allows you to plot more points (i.e., use the information the $a$-value gives about the shape of the parabola).

## Wrap-Up

!!! abstract "Lesson summary"

    To sketch the graph of a parabola whose equation is given in standard form (without using a graphing calculator), you can choose from the following options:

    **Option 1: Plot the Vertex and Other Key Points**

    <!-- -->

    1.  Write the equation in vertex form. Completing the square is one way to do this that will always work.

    2.  Graph by plotting the vertex, and then use the value of $a$ to determine the location of additional points.

        <!-- -->

        -   If $a\gt 0$, the other points are above the vertex.
        -   If $a \lt 0$, the other points are below the vertex.

    | Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
    | --- | --- |
    | $1$ | $a$ |
    | $2$ | $4a$ |

    **Option 2: Plot the Zeros and Vertex**

    <!-- -->

    1.  Factor the equation fully and identify the zeros.
    2.  Calculate the $x$- and $y$- coordinates of the vertex based on the location of the zeros.
    3.  Sketch by plotting the zeros and vertex.

    Remember that factoring **(Option 2)** is not always possible!

    **Choosing an Option**

    Your choice of a graphing strategy will depend on the following questions.

    <!-- -->

    1.  Is it possible to factor the equation?
    2.  Is it important for the graph to include the zeros?
    3.  Is it important to identify key points other than the vertex and the zeros?

### Take It With You

The graph of the quadratic relation $y=-3(x-4)^2+9$ is shown here.

![](../../../assets/cemc/quadratic-relations/626acb45-Case2.svg)

This relation has two zeros, although it is difficult to identify their exact values on the graph.

Can you calculate the values of the zeros algebraically?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Sketching Graphs From Standard Form.

<div class="applet" style="aspect-ratio: 870 / 610"><iframe src="https://www.geogebra.org/material/iframe/id/xwkkqpav/width/870/height/610/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/xwkkqpav)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/xwkkqpav](https://ggbm.at/xwkkqpav)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Sketching Graphs From Standard Form.

<div class="applet" style="aspect-ratio: 880 / 610"><iframe src="https://www.geogebra.org/material/iframe/id/xd6qeugt/width/880/height/610/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/xd6qeugt)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/xd6qeugt](https://ggbm.at/xd6qeugt)</small>

## Exercises

1.  Graph the following relations by hand, by first completing the square **or** by factoring first.

    <!-- -->

    a.  $y=x^2-14x+52$
    b.  $y=-4x^2-8x+5$
    c.  $y=2x^2-5x+3$

2.  Graph the following relations by hand, using any of the methods discussed in this unit.

    <!-- -->

    a.  $y=\dfrac15(x-2)(x+8)$
    b.  $y=-(x+6)^2-4$
    c.  $y=3x^2-18x+15$

3.  List the transformations (in an appropriate order) that need to be applied to $y=x^2$ to obtain the graph of $y=\dfrac12x^2-8x-3$.

4.  <!-- -->

    a.  Draw the graph of the relation that results after $y=x^2+10x+14$ is translated $5$ units right and $7$ units up.
    b.  State the equation of the relation that you graphed in part a).

5.  A theatre typically sells $5000$ tickets when the ticket price is set at $\$20$. They find that changing the ticket price affects sales, such that fewer tickets are sold as the price is raised (although the revenue may still go up). Revenue, $R$, is given by $R=-100x^2+3000x+100~000$, where $x$ is the amount of the ticket price increase, in dollars.

    <!-- -->

    a.  Graph the revenue function.
    b.  The equation for revenue, $R=-100x^2+3000x+100~000$, is valid only for some values of $x$, since revenue cannot be negative. For what values of $x$ is the revenue equation valid?
    c.  Determine the vertex and describe its significance for the theatre.

6.  The graphs and equations representing four quadratic relations are provided.

    **Relation A**

    $y=2.5x^2-20x+33$

    ![The parabola opens upwards with vertex (4, negative 7) and zeros (2.32..., 0) and (5.67..., 0).](../../../assets/cemc/quadratic-relations/e18e0408-Q6a.svg)

    **Relation B**

    $y=2.5x^2-20x+30$

    ![The parabola opens upwards with vertex (4, negative 10) and zeros (2, 0) and (6, 0).](../../../assets/cemc/quadratic-relations/1d12eb66-Q6b.svg)

    **Relation C**

    $y=2.5x^2-21x+32$

    ![The parabola opens upwards with vertex (4.2, negative 12.1) and zeros (2, 0) and (6.4, 0).](../../../assets/cemc/quadratic-relations/4781694a-Q6c.svg)

    **Relation D**

    $y=2.5x^2-20x+41$

    ![The parabola opens upwards with vertex (4, 1).](../../../assets/cemc/quadratic-relations/95811787-Q6d.svg)

    <!-- -->

    a.  Use the graphs to identify which of the relations can be expressed in factored form and which cannot. How do you know?
    b.  Identify which of the graphs would be most difficult to produce by hand, using the method of plotting the vertex and using the $a$-value to plot more points. Why?

7.  <!-- -->

    a.  Graph the parabolas $y=x^2-8x+7$ and $y=x^2-8x+15$.

    b.  A new parabola is created using the graphs of $y=x^2-8x+7$ and $y=x^2-8x+15$. The points on this new parabola are determined as follows:

        <!-- -->

        -   Select one point on $y=x^2-8x+7$ and one point on $y=x^2-8x+15$ with the **same** $x$-coordinate.
        -   To obtain a point on the new parabola (with the same $x$-coordinate), take **the average of the $y$-coordinates** of the two points selected above.

        For example, since $(-3, 40)$ lies on $y=x^2-8x+7$ and $(-3, 48)$ lies on $y=x^2-8x+15$, the point $(-3, 44)$ will lie on the new parabola.

        Sketch the graph of this parabola and determine its equation.

8.  A parabola passes through the points $(-8,8)$, $(2,-12)$, and $(6,-6)$.

    <!-- -->

    a.  Sketch the parabola.
    b.  Determine the standard form equation of the parabola.
    c.  Determine the vertex and compare it to the vertex of the graph from part a).

??? success "Answers"

    1.  <!-- -->

        a.  Completing the square: $y=(x-7)^2+3$. This relation cannot be factored.

            ![A parabola that opens upwards with vertex (7,3). Points are located at (5, 7), (6, 4), (7, 3), (8, 4), and (9, 7).](../../../assets/cemc/quadratic-relations/9f3ce624-Q1a.svg)

        b.  Factoring: $y=(2x+5)(-2x+1)$ or $y=-(2x+5)(2x-1)$

            Completing the square: $y=-4(x+1)^2+9$

            ![A parabola that opens down with vertex (negative 1, 9). Zeros are (negative 2.5, 0) and (0.5, 0). Other points are marked at x = negative 2 and 0.](../../../assets/cemc/quadratic-relations/6ffa0422-Q1b.svg)

        c.  Factoring: $y=(2x-3)(x-1)$

            Completing the square: $y=2\left(x-\dfrac54\right)^2-\dfrac18$

            ![A parabola that opens upwards with vertex (1.25, negative 0.125). Zeros are (1, 0) and (1.5, 0). Other points are marked at x = negative 0.75 0.25, 2.25, and 3.25.](../../../assets/cemc/quadratic-relations/6128866f-Q1c.svg)

    2.  <!-- -->

        a.  ![The parabola opens upwards with vertex (negative 3, negative 5) and zeros (negative 8, 0) and (2, 0).](../../../assets/cemc/quadratic-relations/75852c08-Q2a.svg)
        b.  ![The parabola opens upwards with vertex (negative 6, negative 4) points marked at x = negative 8, negative 7, negative 5, and negative 4,](../../../assets/cemc/quadratic-relations/c8385613-Q2b.svg)
        c.  ![The parabola opens upwards with vertex (2, negative 12), zeros (1, 0) and (5, 0) and other points marked when x = 2 and x = 4.](../../../assets/cemc/quadratic-relations/38b784df-Q2c.svg)

    3.  <!-- -->

        -   Vertical compression by a factor of $2$ (or a vertical stretch by a factor of $\dfrac12$)

        -   Translations:

            <!-- -->

            -   $8$ units right
            -   $35$ units down

    4.  <!-- -->

        a.  ![The parabola y = x squared + 10x +14 opens up, has vertex (negative 5, 11), and marked points at x = negative 7, negative 6, negative 4, and negative 3. Another parabola opens upwards and has vertex (-4,0), roots (negative 2, 0) and (2, 0). Points are also marked at x= negative 1 and 1.](../../../assets/cemc/quadratic-relations/5a21ddc5-Q4a.svg)
        b.  $y=x^2-4$

    5.  <!-- -->

        a.  Recall $R=-100x^2+3000x+100~000$:

            ![The parabola R of x opens down with maximum at (15, 122500) and roots at (negative 20, 0) and (50, 0).](../../../assets/cemc/quadratic-relations/d72df2fd-Q5.svg)

        b.  The values of $x$ for which the revenue equation is valid are all real $x$ such that $-20 \le x \le 50$.

        c.  The vertex is $(15, 122~500)$. If the theatre raises their ticket prices by $\$15$, they will achieve their maximum revenue of $\$122~500$.

    6.  <!-- -->

        a.  Relation A **cannot** be expressed in factored form

            Relation B **can** be expressed in factored form

            Relation C **can** be expressed in factored form

            Relation D **cannot** be expressed in factored form

        b.  Relation C

    7.  <!-- -->

        a.  ![The graphs of y = x squared minus 8x + 7 and y = x squared minus 8x + 15.](../../../assets/cemc/quadratic-relations/81ecd4da-Q7-1.svg)

        b.  ![The graphs of y = x squared minus 8x + 7 and y = x squared minus 8x + 15. A third parabola, y = x squared minus 8x + 11, is added.](../../../assets/cemc/quadratic-relations/36b915a6-Q7-2.svg)

            Answers may vary in form; the standard form of equation is $y=x^2-8x+11$.

    8.  <!-- -->

        a.  ![An upward opening parabola passing through the points (negative 8, 8), (2, negative 12), and (6, negative 6).](../../../assets/cemc/quadratic-relations/a177a593-Q8.svg)
        b.  $y=\dfrac14x^2-\dfrac12x-12$
        c.  The vertex is $\left(1, -\dfrac{49}4\right)$, or $(1, -12.25)$.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  This equation is in factored form. We can quickly identify the zeros and use them to determine the vertex.

            The zeros are $2$ and $-8$.

            The $x$-coordinate of the vertex is halfway between the zeros, at $x=-3$.

            Substitute $x=-3$ into the equation to find the $y$-coordinate:

            $\begin{aligned} y&=\dfrac15(-3-2)(-3+8) \\ &= \dfrac15(-5)(5) \\ &= -5 \end{aligned}$

            So, the vertex is $(-3, -5)$.

            Graph the relation by plotting both the zeros and the vertex:

            ![A curve connects the two zeroes and the vertex. The parabola opens upward.](../../../assets/cemc/quadratic-relations/75852c08-Q2a.svg)

        b.  The equation is already in vertex form.

            The vertex is $(-6, -4)$ and $a=-1$.

            Start by plotting the vertex, then use the $a$-value to plot more points according to the following pattern.

            | Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
            | --- | --- |
            | $1$ | $-1$ |
            | $2$ | $-4$ |

            ![A curve connects the points (negative 8, negative 8), (negative 7, negative 5), (negative 6, negative 4), (negative 5, negative 5), and (negative 4, negative 8). The parabola opens upward.](../../../assets/cemc/quadratic-relations/c8385613-Q2b.svg)

        c.  There are two ways to graph this relation:

            **Method 1: Complete the square so that the relation is in vertex form**

            $\begin{aligned} y&=3x^2-18x+15\\ y &= 3(x^2-6x)+15 \\ y &= 3(x^2-6x+9-9)+15 \\ y &= 3((x-3)^2-9)+15 \\ y &= 3(x-3)^2-27+15 \\ y &= 3(x-3)^2-12 \end{aligned}$

            The vertex is $(3, -12)$ and $a=3$.

            Start by plotting the vertex, then use the $a$-value to plot more points according to the following pattern:

            | Horizontal Distance from the Vertex | Vertical Distance from the Vertex |
            | --- | --- |
            | $1$ | $3$ |
            | $2$ | $12$ |

            ![The parabola opens upward and other plotted points are (2, negative 9), (4, negative 9), (1, 0), and (5, 0).](../../../assets/cemc/quadratic-relations/38b784df-Q2c.svg)

            **Method 2: Factor first and graph using the zeros**

            $\begin{aligned} y&=3x^2-18x+15\\ y &= 3(x^2-6x+5) \\ y &= 3(x-1)(x-5) \end{aligned}$

            The zeros are $1$ and $5$.

            The $x$-coordinate of the vertex is halfway between the zeros, at $x=3$.

            Substitute $x=3$ into the equation to find the $y$-coordinate:

            $\begin{aligned} y&=3(3-1)(3-5) \\ &= 3(2)(-2) \\ &= -12 \end{aligned}$

            So, the vertex is $(3, -12)$.

            Graph the relation by plotting both the zeros and the vertex:

            ![A curve connects the vertex and zeros. The parabola opens upward.](../../../assets/cemc/quadratic-relations/9af385e0-Q2c-2.svg)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Start by graphing $y=x^2+10x+14$:

            <!-- -->

            -   Complete the square to write the equation in vertex form.

                $\begin{aligned} y &= x^2+10x+14 \\ y &= x^2+10x+25-25 + 14 \\ y &=(x+5)^2-25+14 \\ y &= (x+5)^2-11 \end{aligned}$

            -   Graph using the vertex, $(-5, -11)$ and $a=1$.

            ![A curve that opens upward connects the points (negative 7, negative 7), (negative 6, negative 10), (negative 5, negative 11), (negative 4, negative 10), and (negative 3, negative 7)](../../../assets/cemc/quadratic-relations/7355ee8e-Q4a2.svg)

            For the final answer, translate each of the points on the graph $5$ units right and $7$ units up:

            ![The vertex of the new parabola is (0, negative 4) and roots (2, 0) and (negative 2, 0).](../../../assets/cemc/quadratic-relations/5a21ddc5-Q4a.svg)

        b.  Both parabolas in part a) have the same $a$-value, $a=1$.

            The new relation has vertex $(0, -4)$.

            Therefore, the equation of the new relation, in vertex form is $y=x^2-4$.

            (Note that $y=1(x-0)^2-4$ simplifies to $y=x^2-4$.)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  **Relation A**: The zeros of this relation are not rational. Thus, it is not possible to factor this relation — that is, it **cannot** be expressed in factored form.

            **Relation B**: The zeros of this relation are whole numbers ($6$ and $2$). Thus, it is possible to factor the relation — that is, it **can** be expressed in factored form.

            **Relation C**: The zeros of this relation are rational numbers ($2$ and $6.4$). Thus, it is possible to factor the relation — that is, it **can** be expressed in factored form.

            **Relation D**: This relation has no zeros. Thus, it is not possible to factor the relation — that is, it **cannot** be expressed in factored form.

        b.  Each of the relations has the same $a$-value, $a=2.5$.

            However, three of the relations have a vertices that have integer coordinates:

            <!-- -->

            -   Relation A has vertex $(4, -7)$,
            -   Relation B has vertex $(4, -10)$, and
            -   Relation D has vertex $(4, 1)$.

            These vertices are all easier to plot than the vertex of Relation C (which is $(4.2, 12.1)$).

            It is also easier to use $a=2.5$ to plot other points based on the vertex, if the vertex has integer coordinates to start with.

            Thus, the graph of **Relation C** would be the most difficult to produce, using the method of plotting the vertex and using the $a$-value to plot more points.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  ![A parabola passing through the points (negative 8, 8), (2, negative 12), and (6, negative 6).](../../../assets/cemc/quadratic-relations/a177a593-Q8.svg)

        b.  Standard form is written as $y=ax^2+bx+c$.

            Substitute each known point into $y=ax^2+bx+c$:

            <!-- -->

            -   $(-8, 8)$ gives $8=a(-8)^2+b(-8)+c$, which simplifies to $8=64a-8b+c$.
            -   $(2, -12)$ gives $-12=a(2)^2+b(2)+c$, which simplifies to $-12=4a+2b+c$.
            -   $(6, -6)$ gives $-6=a(6)^2+b(6)+c$, which simplifies to $-6=36a+6b+c$.

            We now have a system of three equations in three variables:

            $$
            \begin{align*} 64a-8b+c &= 8 \tag{1} \\ 4a+2b+c &= -12 \tag{2} \\ 36a+6b+c &= -6 \tag{3} \end{align*}
            $$

            This system can be solved using the method of **elimination**.

            Subtracting Equation $(1) -$ Equation $(2)$ results in $60a-10b=20$, which can be reduced to $6a-b=2$.

            Subtracting Equation $(1)-$ Equation $(3)$ results in $28a-14b=14$, which can be reduced to $2a-b=1$.

            There is a now a simpler system of two equations in only two variables:

            $$
            \begin{align*} 6a-b &= 2 \tag{4} \\ 2a-b &= 1 \tag{5} \end{align*}
            $$

            Subtract Equation $(4)-$Equation $(5)$ to obtain $4a=1$, or $a=\dfrac14$.

            Substitute $a=\dfrac14$ in Equation $(5)$ to find $b$:

            $\begin{aligned} 2\left(\dfrac14\right)-b &= 1 \\ \dfrac12 -b &= 1 \\ -b &= \dfrac12 \\ b &= -\dfrac12\end{aligned}$

            Substitute $a = \dfrac14$ and $b=-\dfrac12$ into Equation $(2)$ to find $c$:

            $\begin{aligned}4 \left(\dfrac14\right)+2\left(-\dfrac12\right)+c &= -12 \\ 1 -1 + c &= -12 \\ c &= -12\end{aligned}$

            Therefore, the equation of the relation is $y=\dfrac14x^2-\dfrac12x-12$.

        c.  This equation that was found in part b) can be factored:

            $\begin{aligned} y&=\dfrac14x^2-\dfrac12x-12 \\ y &= \dfrac14(x^2-2x-48) \\ y &= \dfrac14 (x-8)(x+6)\end{aligned}$

            Thus, the zeros of the relation are $8$ and $-6$.

            The $x$-coordinate of the vertex is halfway between the zeros, at $x=1$.

            Substitute $x=1$ into the equation to find the $y$-coordinate:

            $\begin{aligned} y&=\dfrac14(1-8)(1+6) \\ \\ &= \dfrac14(-7)(7) \\ &= -\dfrac{49}4 \end{aligned}$

            So, the vertex is $\left(1, -\dfrac{49}4\right)$, or $(1, -12.25)$.

            The vertex on your sketch in part a) may have been close to this point, although it is hard to draw the parabola accurately from just the three given points.
