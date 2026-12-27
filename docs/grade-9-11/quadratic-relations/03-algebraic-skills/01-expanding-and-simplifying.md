---
title: "Lesson 1: Expanding and Simplifying"
source: "https://courseware.cemc.uwaterloo.ca/43/147/assignments/1162"
course: "Quadratic Relations"
---

# Lesson 1: Expanding and Simplifying

## Let's Start Thinking

### Three Forms of a Quadratic Relation

So far in your study of quadratic relations, you may have seen the equation of the relation written in the following three forms, standard form, factored form, and vertex forms.

![](../../../assets/cemc/quadratic-relations/db88e12c-Diagram-FormsOfAQuadratic-1.svg)

Each of these forms provides different information about the relation. And some of them are more useful in certain contexts than others.

For example, in a context where we want to know when a projectile hits the ground, it would be most useful to have an equation in **factored form** so we can identify the zeros.

If, in the same context, we want to know the maximum height of the projectile, an equation in **vertex form** would be better.

Later on, you may wish to compare two equations in different forms to see if they represent the same relation or perform a more complex algebraic calculation with the equation. In those cases, an equation in **standard form** might be best.

We summarize our results in the following table:

<table> <thead> <tr> <th>Standard Form</th> <th>Factored Form</th> <th>Vertex Form</th> </tr> </thead> <tbody> <tr> <td> <p>Best for:</p> <ul> <li>Comparing two relations for equivalency</li> <li>More complex algebraic calculations</li> </ul> </td> <td> <p>Best for:</p> <ul> <li>Finding the zeros</li> </ul> </td> <td> <p>Best for:</p> <ul> <li>Finding the vertex, maximum, or minimum</li> </ul> </td> </tr> </tbody> </table>

### Changing the Form of an Equation

Because of these differences, it is important to be able to convert an equation from one form into another without having to derive the new equation from scratch.

A previous lesson described how you can move from **factored form** to **vertex form** by using the zeros to find the vertex.

In this lesson, we will discuss an algebraic technique that can be used to change equations into **standard form**. This technique is a process known as expanding.

![A diagram showing the process of changing three forms: standard, factored, and vertex forms of an equation.](../../../assets/cemc/quadratic-relations/c0f6b2d2-Diagram-FormsOfAQuadratic-3.svg)

!!! info ""

    Expanding is the process of multiplying an algebraic expression in order to write it without brackets.

!!! abstract "Lesson goals"

    <!-- -->

    -   Review the distributive property in the context of quadratic relations.
    -   Expand an expression by multiplying or squaring binomials.
    -   Expand and simplify equations of quadratic relations so that they are in standard form.
    -   Extend the distributive property beyond multiplying two binomials.

### Try This

A square has side lengths of $w$ units. The square's side lengths are then increased by $3$ units on each side.

**Square 1**

![A square with width w.](../../../assets/cemc/quadratic-relations/2400c03a-TryThis-1.svg)

**Square 2**

![A square with width w plus 3.](../../../assets/cemc/quadratic-relations/112bd04b-TryThis-2.svg)

Let $\Delta A$ represent the difference in the areas of the two squares (Square 2 minus Square 1).

For example when $w=2$, the area of Square 1 is $2^2=4$.

The side lengths of Square 2 are $5$ units, and the area of this square is $5^2=25$.

So, for $w=2$, then $\Delta A = 25-4$ , or $\Delta A = 21$.

Determine a simplified equation expressing $\Delta A$ in terms of $w$.

That is, find an equation that allows you to calculate the difference in areas directly from the original side length without having to find the two areas first.

## Review of Multiplying a Monomial and a Polynomial

### Example 1

!!! info ""

    Which of the following represent the same relation as $y=12x^2$?

    <!-- -->

    a.  $y=2(6x^2)$
    b.  $y=-x(12x)$
    c.  $y=5x(7x)$
    d.  $y=-4x(-3x)$
    e.  $y=-12x(-x^2)$

??? success "Solution"

    Recall that $x(x) = x^2$.

    Multiplication is commutative and associative, so when we have a series of multiplications, multiply any pair of values in any order.

    !!! info ""

        An operation is commutative if the result is the same regardless of the order.

        For example,

        $a+b= b+a$

        or

        $c \times d = d \times c$

    !!! info ""

        An operation is associative if the result is the same regardless of how the values are grouped.

        For example,

        $(a+b)+c = a+(b+c)$

        or

        $(pq)r=p(qr)$

    Note that a lot of intermediate steps are shown here. Ideally you would be able to simplify these all in one step.

    <!-- -->

    a.  $\begin{aligned} y &= 2(6x^2) \\ &= 2(6)(x^2) \\ &= 12x^2 \end{aligned}$
    b.  $\begin{aligned} y &= -x(12x) \\ &=-1(x)(12)(x)\\ &= -1(12)(x)(x)\\ &= -12x^2 \end{aligned}$
    c.  $\begin{aligned} y &= 5x(7x) \\ &= (5)(7)(x)(x) \\ &= 35x^2 \end{aligned}\\$
    d.  $\begin{aligned} y &= -4x(-3x) \\ &= -4(-3)(x)(x) \\ &= 12x^2 \end{aligned}$
    e.  $\begin{aligned} y &= -12x(-x^2 ) \\ &= -12(-1)(x)(x^2)\\ &= 12x^3 \end{aligned}$

    Parts a) and d) represent the same relation. Parts b) and c) are both different quadratic relations.

    Part e) is not a quadratic relation at all.

### Multiplying a Monomial and a Polynomial

An expression involving the multiplication of a monomial and a polynomial can be expanded using the distributive property.

!!! info ""

    **The Distributive Property**

    Multiplication distributes over addition and subtraction. Multiply each term in the bracket by the term in front.

    ![a multiplied by quantity b plus c equals ab plus ac.](../../../assets/cemc/quadratic-relations/0e3109e0-DistribProp.svg)

    where $a$, $b$, and $c$ can be any monomials.

!!! info ""

    **Numerical Example**

    $\begin{aligned} 4(35)& =4(30+5) \\ &= 4(30) + 4(5) \\ &= 120 + 20 \\ &= 140 \end{aligned}$

### Example 2

!!! info ""

    Expand each of the following expressions:

    <!-- -->

    a.  $\dfrac14 \left(8x^2-4x+20 \right)$
    b.  $-7x(x-3)$
    c.  $2x(x-3y)$

??? success "Solution"

    Remember that expanding means to write without brackets. This will be done by applying the distributive property.

    <!-- -->

    a.  $\begin{aligned} \frac14 \left(8x^2-4x+20 \right)&= \frac14(8x^2) + \frac14(-4x) + \frac14(20) \\ &= 2x^2-x+5 \end{aligned}$ \
        Note that this expression can't be simplified any further, since the $x^2$ term, the $x$ term, and the constant term, $5$, are all unlike terms.
    b.  $\begin{aligned} -7x(x-3) &= -7x(x) -7x(-3) \\ &= -7x^2+21x \end{aligned}$
    c.  $\begin{aligned} 2x(x-3y)&= 2x(x)+2x(-3y) \\ &= 2x^2 - 6xy\end{aligned}$

### Check Your Understanding 1

#### Question

Expand each of the following expressions.

<!-- -->

a.  $5(-2x^2-x-3)$
b.  $\dfrac{1}{4}(36x^2+8)$
c.  $-5x(-6x+7)$

??? success "Answer"

    <!-- -->

    a.  $-10x^2-5x-15$
    b.  $9x^2+2$
    c.  $30x^2-35x$

    **Feedback**

    <!-- -->

    a.  $\begin{aligned} 5(-2x^2-x-3)&=5(-2x^2)+5(-x)+5(-3)\\ &=-10x^2-5x-15 \end{aligned}$
    b.  $\begin{aligned} \dfrac{1}{4}(36x^2+8)&=\dfrac{1}{4}(36x^2)+\dfrac{1}{4}(8)\\ &=9x^2+2 \end{aligned}$​​​
    c.  $\begin{aligned} -5x(-6x+7)&=\dfrac{1}{4}(36x^2)+\dfrac{1}{4}(8)\\ &=9x^2+2 \end{aligned}$

### Example 3

!!! info ""

    A farmer has $20$ m to create a three-sided rectangular enclosure for her chickens.

    ![A rectangle where one side is a barn has two sides labelled l and one side labelled w.](../../../assets/cemc/quadratic-relations/c4ccc9c3-Ex3-Field-1.svg)

    Create an equation, in standard form, relating the area of the enclosure, $A$, to the width of the enclosure, $w$.

??? success "Solution"

    Recall that the **standard form** of a quadratic relation is written as:

    $$
    y=ax^2+bx+c
    $$

    Or in this case,

    $$
    A=aw^2+bw+c
    $$

    <!-- -->

    -   If $w=0$, there will be no space between the two sides, so $A=0$.
    -   If $w=20$, there is no fencing left to create the links, so again $A=0$.

    Because $A$ equals $0$ for both of those $w$ values, the zeros of the relation are $0$ and $20$.

    We could create a table of possible widths, lengths, and areas to create a graph of the relation between $A$ and $w$. However, all we need for now is a rough sketch.

    We can plot the two zeros that we just discussed, so we know that the maximum area should occur halfway between $0$ and $20$.

    ![A parabola that opens downward with a maximum at w equals 10 and roots at 0 and 20.](../../../assets/cemc/quadratic-relations/838134fb-Ex3-3.svg)

    From this sketch, we can see that the parabola opens down, and so $a \lt 0$.

    We can also see from the sketch the $y$-intercept is $0$.

    In fact, one of the zeros is also the $y$-intercept. This means that the $c$ value of the equation will be $0$.

    From this information, we now know that our equation in standard form will take the form $A=aw^2+bw$, with $a\lt 0$, and $c=0$.

    However, the values of $a$ and $b$ still need to be calculated.

    **Approach to Solving**

    To find $a$ and $b$, determine the equation of the relation in factored form and then expand.

    This equation is well suited to factored form, since area is the product of two dimensions, just as factored form is the product of two factors. We know that the width will be represented by $w$.

    The area of a rectangle is calculated by $A=lw$ or $A=wl$.

    However, the equation we are trying to find is only in terms of the width.

    This means that we need to find an expression for the length in terms of the width.

    This is possible because for a given perimeter the length of a rectangle does depend on the width.

    Once the width of the enclosure, or $w$, is decided upon, there are $20-w$ meters of fencing left to divide between the two lengths.

    $\begin{aligned} 2l &= 20-w \\ {l} & \; {= \frac{20-w}{2}} \\ {l} & \; {= 10 - \frac12w} \end{aligned}$

    Now, we return to our formula $A = wl$.

    Replacing $l$ in $A = wl$ with the expression above gives:

    $$
    A=w\left(10-\frac12w \right)
    $$

    This equation is written as a product. We can expand the right hand side of the equation to obtain standard form.

    Using the distributive property, expand $A=w\left(10-\dfrac{1}{2}w \right)$to convert to standard form.

    The equation is:

    $\begin{aligned} A&=10w-\frac{1}{2}w^2 \\ \end{aligned}$

    Reordering the equation gives:

    $\begin{aligned} {A} & = -\frac{1}{2}w^2+10w \end{aligned}$

    As we predicted earlier in the example, the $A$ value is, in fact, negative.

    And there is no constant at the end of the equation, as the $y$-intercept is $0$. This is a good sign that our equation is correct.

    We can check this result in more depth by testing various widths and areas.

    ![A rectangle where one side is a barn has two sides labelled l and one side labelled w.](../../../assets/cemc/quadratic-relations/c4ccc9c3-Ex3-Field-1.svg)

    I'm going to check another point, when $w$ equals $6$. If the width of the enclosure is $6$ metres, the other two sides will each be $7$ metres long (since $6+7+7 = 20$ metres) in order to use $20$ meters of fencing in total.

    ![A rectangle where one side is a barn, the side opposite the barn is marked 6 m and the other two sides are marked 7 m.](../../../assets/cemc/quadratic-relations/c5de87c0-Ex3-Field-2.svg)

    Thus, we can directly calculate the area. $A=lw$ or $A=6(7)=42$. The area is $42$ m<sup>2</sup>.

    Substituting $w=6$ into the equation should give the same result.

    $\begin{aligned} A &= -\frac12(6)^2+10(6) \\ &= -\frac12 (36) + 60 \\ &= -18 + 60 \\ &= 42 \end{aligned}$

    Again, the area is $42$ m<sup>2</sup>. You may choose to check other widths, but if we know that this equation produces the correct zeros, this one additional check is enough to confirm that the equation is right.

### Example 4

!!! info ""

    Determine the standard form equation of the parabola that has zeros at $0$ and $-4$ and passes through the point $(2, 36)$.

??? success "Solution"

    Recall that standard form looks like $y=ax^2+bx+c$.

    Start by plotting the two zeros and the given point on a grid.

    **![The three points (negative 4, 0), (0, 0), and (2, 36) are plotted with a parabola passing through all three points. The parabola opens upwards.](../../../assets/cemc/quadratic-relations/4a23d0e0-Ex4.svg)**

    **Observations from the Graph**

    <!-- -->

    -   There is only one parabola that passes through all three of these points, and it opens up. This means that the equation will have $a \gt 0$.
    -   One of the zeros occurs at $(0, 0)$. This is also the $y$-intercept, so $c=0$.

    With this information, we know that the equation will be of the form $y=ax^2+bx$ with $a \gt 0$.

    The values of $a$ and $b$ still need to be determined.

    Since we know the zeros of the relation, it is easier to start in factored form and then expand.

    The equation will be of the form $y=ax(x+4)$.

    It satisfies the condition that $y=0$ for $x=0$ and for $x=-4$.

    To determine the value of $a$, substitute the coordinates of the other known point, $(2, 36)$, and solve the resulting equation.

    Substitute in $x=2$ and $y=36$:

    $\begin{aligned} 36&=a(2)(2+4)\\ 36 &=a(2)(6) \\ 36 &= 12a \\ a&= 3\end{aligned}$

    Thus, the equation in factored form is $y=3x(x+4)$.

    After expanding, the standard form equation is $y=3x^2+12x$.

## Multiplying Binomials and Squaring Binomials

### Example 5

!!! info ""

    Use an area model to multiply $22 \times 86$.

An area model can be useful in trying to expand more complicated algebraic expressions.

We'll use it here for multiplying two digit numbers in order to become more familiar with how it works.

!!! info ""

    **Area of a Rectangle**

    $A = lw$

Let's look at a rectangle with length $86$ units and width $22$ units.

![An 86 by 22 rectangle.](../../../assets/cemc/quadratic-relations/bda3099e-Ex5-1.svg)

**Total Area**

$22 \times 86$

So if we find the area of this rectangle, we've found that answer to our original multiplication question.

??? success "Solution"

    To make the area calculation a little easier, we can split the width into $20$ and $2$ and split the length into $80$ and $6$. We divide the rectangle into four smaller portions. In fact, you can break the dimensions as much as you want, but we'll stick with the two divisions on each dimension for now.

    This divides the rectangle into four sections whose areas are a bit easier to calculate, especially if you are attempting this without a calculator.

    Since the smaller pieces are still rectangles, we will still use length times width, just with smaller numbers.

    ![We split the 86 by 22 rectangle in four smaller rectangles labelled A sub 1 through A sub 4. A sub 1 is 80 by 20. A sub 2 is 6 by 20. A sub 3 is 80 by 2. A sub 4 is 6 by 2.](../../../assets/cemc/quadratic-relations/77d2978f-Ex5-2B-0.svg)

    The top-left portion of the rectangle has a width of $20$ and a length of $80$.

    ![A sub 1 is 80 by 20 and is highlighted](../../../assets/cemc/quadratic-relations/a26ce78e-Ex5-2B-1.svg)

    $\begin{aligned} A_1 & = 20 \times 80 \\ &\;{= 1600} \end{aligned}$

    ![A sub 2 is 6 by 20 and is highlighted](../../../assets/cemc/quadratic-relations/78ae5a8a-Ex5-2B-2.svg)

    $\begin{aligned} A_2& = 20 \times 6 \\ &\;{= 120} \end{aligned}$

    ![A sub 3 is 80 by 2 and is highlighted](../../../assets/cemc/quadratic-relations/cb776f5a-Ex5-2B-3.svg)

    $\begin{aligned} A_3 & = 2 \times 80 \\ & = 160 \end{aligned}$

    ![A sub 4 is 6 by 2 and is highlighted](../../../assets/cemc/quadratic-relations/263fcc03-Ex5-2B-4.svg)

    $\begin{aligned} A_4 & = 2 \times 6 \\ & = 12 \end{aligned}$

    If we add these four areas together, we get the overall area of the rectangle, which is $1892$.

    ![We split the 86 by 22 rectangle in four smaller rectangles labelled A sub 1 through A sub 4. A sub 1 is 80 by 20. A sub 2 is 6 by 20. A sub 3 is 80 by 2. A sub 4 is 6 by 2.](../../../assets/cemc/quadratic-relations/9b27cafa-Ex5-2B-5.svg)

    **Total Area**\
    $1600+120+160+12=1892$

    The area of the rectangle is the solution to $22 \times 86$.

    Therefore, $22 \times 86 = 1892$. You can verify this by checking on a calculator.

    Alternative Solution

    The way we split the larger rectangle is not the only way to use an area model.

    We could have split the width into $19$ and $3$ and the length into $59$ and $27$.

    ![](../../../assets/cemc/quadratic-relations/79c6f321-Ex5-3.svg)

    We would still get the same final answer. But we would have to multiply $59$ by $19$, which is more difficult to do without a calculator.

    We can also divide the rectangle into more than four sections.

    We could keep this width split into $20$ and $2$ but split the length into $40$, $40$, and $6$.

    ![](../../../assets/cemc/quadratic-relations/07ac5670-Ex5-4.svg)

    Then there would be $6$ smaller area calculations to complete.

    In each case, the total area would be the same.

### Explore This 1

#### Description

What is the relationship between the dimensions of the rectangle and the two expressions representing the rectangle's area? The slider values are $r$ and $s$.

**Option 1**

<!-- -->

-   $r=8$
-   $s=4$

![A rectangle with length x plus 8 and width x plus 4. The top left rectangle has area x^2. The top right rectangle has area 8x. The bottom left rectangle has area 4x. The bottom right rectangle has area 32](../../../assets/cemc/quadratic-relations/ae554d3a-XTsummary-1.png)

The two expressions representing the rectangles total area is a **factored** and **expanded** version.

**Factored expression** representing the total area:

$(x+8)(x+4)$

**Expanded expression** representing the total area:

$x^2+12x+32$

**Option 2**

<!-- -->

-   $r=3$
-   $s=7$

![A rectangle with length x plus 3 and width x plus 7. The top left rectangle has area x^2. The top right rectangle has area 3x. The bottom left rectangle has area 7x. The bottom right rectangle has area 21](../../../assets/cemc/quadratic-relations/dde0e1b9-XTsummary-2.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

The two expressions representing the rectangles total area is a **factored** and **expanded** version.

**Factored expression** representing the total area:

$(x+3)(x+7)$

**Expanded expression** representing the total area:

$x^2+10x+21$

#### Interactive Version

[Area Model](https://ggbm.at/kxjvajt2)

### Explore This Summary

In this activity, you may have noticed the following:

<!-- -->

-   The dimensions of the rectangle were always $x+r$, and $x+s$.

    <!-- -->

    -   $r$ and $s$ were the values on the sliders.

-   Since the area of a rectangle is calculated by multiplying the length by the width, one way of expressing the total area was by multiplying $x+r$ and $x+s$, i.e., $(x+r)(x+s)$.

    <!-- -->

    -   This was the **factored** version of the area.

-   The area could also be calculated by multiplying the lengths and widths of the four smaller rectangles and adding them together.

    <!-- -->

    -   This was the **expanded** version of the area.

![A rectangle with length x plus 4 and width x plus 2. The total area can be found by summing the areas of the divided rectangle.](../../../assets/cemc/quadratic-relations/ae960dcb-XTSummary.svg)

### Multiplying Two Binomials

We are now going to discuss multiplying or expanding to binomials.

Let's start by considering the expression $(a+b)(c+d)$.

Since it is a product, we can visualize this expression as the area of a rectangle with length $(a+b)$ and width $(c+d)$.

**![](../../../assets/cemc/quadratic-relations/fa1a1d27-MultBinomialsGeneral-1.svg)**

**Area**: $(a+b)(c+d)$

Instead of considering the whole rectangle all at once, the length can be broken into segments of size $a$ and $b$ and the width can be broken into segments of size $c$ and $d$, creating four smaller rectangles.

![The length of a and b has a as the left-most rectangle and b as the right-most rectangle. The width of c and d is split up with c as the width of the two top rectangles, and d as the width of the two bottom rectangles.](../../../assets/cemc/quadratic-relations/95b46317-MultBinomialsGeneral-2.svg)

The top left part of the rectangle has length $a$ and width $c$ and an area of $ac$. Similarly, the top right part of the rectangle has an area of $bc$, the bottom left part has an area of $ad$, and the bottom right part has an area of $bd$. The total area of the original rectangle is obtained by adding the areas of the four smaller rectangles together.

![](../../../assets/cemc/quadratic-relations/3e8dcd40-MultBinomialsGeneral-6.svg)

**Area**: $ac+ad+bc+bd$

Since the two expressions both represent the area of the same rectangle then,

$(a+b)(c+d) = ac+ad+bc+bd$

This is known as the distributive property for two binomials.

!!! info ""

    **Distributive Property for Two Binomials**

    ![](../../../assets/cemc/quadratic-relations/371b3538-DistribProp.svg)

    Each term in the first set of brackets is multiplied by each term in the second set of brackets, then the results are added.

### Example 6

!!! info ""

    Expand and simplify the following:

    <!-- -->

    a.  $(x+3)(x+6)$
    b.  $(3x-1)(2x-5)$

#### Solution — Part A

**Area Model**

Let's use an area model again and visualize this expression as a rectangle with length $(x+6)$ and width $(x+3)$. The length can be broken into segments of size $x$ and $6$, and the width can be broken into segments size $x$ and $3$, creating four smaller rectangles.

The area of the top left part of the rectangle is $x$ times $x$, or $x^2$. The other parts have areas of $3x$, $6x$, and $18$. The total area is then $x^2+3x+6x+18$.

![The length of x and 6 has x as the left-most rectangle and 6 as the right-most rectangle. The width of x and 3 is split up with x as the width of the two top rectangles, and 3 as the width of the two bottom rectangles.](../../../assets/cemc/quadratic-relations/e46cdc80-Ex6a-area-5.svg)

**Total Area**

$x^2+3x+6x+18$

Each term in the first set of brackets is multiplied by each term in the second set of brackets.

**Distributive Property**

Each term in the first set of brackets is multiplied by each term in the second set of brackets.

So we have $x$ times $x$,

![An arrow is drawn from the x in the first set of brackets to the x in the second set of brackets.](../../../assets/cemc/quadratic-relations/37e0a9ad-Ex6a-algebra-2.svg)

$x$ times ‌$6$,

![Now an arrow is drawn from the x in the first set of brackets to the 6 in the second set of brackets.](../../../assets/cemc/quadratic-relations/0be95585-Ex6a-algebra-3.svg)

‌‌$3$ times ‌‌$x$, and

![Now an arrow is drawn from the 3 in the first set of brackets to the x in the second set of brackets.](../../../assets/cemc/quadratic-relations/ef971b90-Ex6a-algebra-4.svg)

‌‌‌$3$ times ‌‌‌$6$.

![Now an arrow is drawn from the 3 in the first set of brackets to the 6 in the second set of brackets.](../../../assets/cemc/quadratic-relations/78b516b2-Ex6a-algebra-5.svg)

This gives us the expression ‌$x^2+3x+6x+18$.

![](../../../assets/cemc/quadratic-relations/8e7b3c5d-Ex6a-algebra-6.svg)

Both the area model and the algebraic method generate two $x$ terms that can be added together and simplify to the same result.

Both methods simplify to,

$(x+3)(x+6)= x^2+9x+18$

#### Solution — Part B

**Area Model**

It does not make as much sense to use an area model here, since the expressions involve negative segments.

We can still use the general idea of the area model to create a table that will organize our thinking.

On one side of the table, split the binomial $(3x-1)$ into the terms $3x$ and $-1$. And on the other, split the binomial $(2x-5)$.

The entries in the table will be the products of the term to the left of that cell and the term above it.

For example, the product of $3x$ and $2x$ is $6x^2$ , and so on.

|   | $2x$ | $-5$ |
| --- | --- | --- |
| $3x$ | $3x(2x) =6x^2$ | $3x(-5) =-15x$ |
| $-1$ | $-1(2x) =-2x$ | $-1(-5) =5$ |

**Algebraic Solution**

If you don't want to use a table, you can expand directly by multiplying each term in the first bracket by each term in the second bracket.

So we have $3x$ times $2x$,

![](../../../assets/cemc/quadratic-relations/98ba0f2a-Ex6b-algebra-2.svg)

$3x$ times ‌$-5$,

![](../../../assets/cemc/quadratic-relations/d76d57e1-Ex6b-algebra-3.svg)

$-1$ times ‌‌$2x$, and

![](../../../assets/cemc/quadratic-relations/b427a4cc-Ex6b-algebra-4.svg)

$-1$ times ‌‌$-5$.

![](../../../assets/cemc/quadratic-relations/f092ec84-Ex6b-algebra-5.svg)

Adding these products leads to the expanded expression $6x^2-15x-2x+5$.

![](../../../assets/cemc/quadratic-relations/1e8a5e02-Ex6b-algebra-6.svg)

Notice that these are the same terms that appear in the table.

This expression simplifies to $6x^2-17x+5$.

![](../../../assets/cemc/quadratic-relations/91099446-Ex6b-algebra-7.svg)

### Example 7

!!! info ""

    Expand and simplify $(7x+4)(7x-4)$.

??? success "Solution"

    A table can help organize which pairs of terms need to be multiplied.

    |   | $7x$ | $-4$ |
    | --- | --- | --- |
    | $7x$ | $7x(7x)=49x^2$ | $7x(-4)=-28x$ |
    | $4$ | $4(7x)=28x$ | $4(-4)=-16$ |

    You can also go straight to the algebraic solution:

    **$\begin{aligned} ({7x} + {4})({7x}- {4}) & = {7x}({7x}) + {7x}({-4}) + {4}({7x}) +{4}({-4}) \\ &= 49x^2 -28x+28x -16 \\ &= 49x^2 -16 \end{aligned}$**

    Notice that the $x$-terms added to $0x$, or cancelled each other out.

### Check Your Understanding 2

#### Question

Expand and simplify the following expression.

$(3x+2)(10x-10)$

??? success "Answer"

    $(3x+2)(10x-10)=30x^2-10x-20$

    **Feedback**

    A table can help organize which pairs of terms need to be multiplied.

    |   | $1x$ | $-10$ |
    | --- | --- | --- |
    | $7x$ | $7x(1x)=7x^2$ | $7x(-10)=-70x$ |
    | $9$ | $9(1x)=9x$ | $9(-10)=-90$ |

    You can also go straight to the algebraic solution:

    $\begin{aligned} (7x+9)(x-10)&=7x(x)+7x(-10)+9(x)+9(-10)\\ &=7x^2-70x+9x-90\\ &=7x^2-61x-90 \end{aligned}$

### Example 8

!!! info ""

    Expand and simplify $(x+9)^2$.

??? success "Solution"

    $(x+9)^2$ is just the factor $(x+9)$ multiplied by itself.

    So we can use the distributive property as we did for two binomials.

    ![](../../../assets/cemc/quadratic-relations/545da173-Ex8-2.svg)

    Multiplying each term in the first bracket by each term in the second bracket we get:

    $\begin{aligned} (x+9)(x+9)&= x(x)+9(x)+9(x)+9(9)\\ &= x^2+9x + 9x +81\\ &= x^2+18x+81 \end{aligned}$

    You may choose to do this with or without a table.

    |   | $x$ | $9$ |
    | --- | --- | --- |
    | $x$ | $x^2$ | $9x$ |
    | $9$ | $9x$ | $81$ |

    Notice that the numbers $18$ and $81$, which appear in our final simplified expression, are closely related to the number $9$ from the original expression. This is because the square of a binomial always takes a particular form.\
    Therefore,

    $(x+9)^2=x^2+18x+81$

### Squaring Any Binomial

We are now going to explore what happens when we square any binomial. Let's consider the general binomial $(a+b)^2$.

We can expand this as:

$(a+b)(a+b) = a^2 + ab + ba + b^2$

Since the term $ab$ is equivalent to $ba$, this expression simplifies to:

$(a+b)^2= a^2 + 2ab + b^2$

This is true for any binomial squared.

This gives us a formula that we can apply to any binomial squared.

!!! info ""

    Squaring a Binomial

    $\begin{aligned} (a+b)^2 &= a^2 + 2ab + b^2 \end{aligned}$

    where $a$ and $b$ can be any monomial.

    Square the first term in the binomial, double the product of the two terms, and square the last term.

The previous example, $(x+9)^2$ is just an expression of this form with $a=x$ and $b=9$.

This means that we can expand $(x+9)^2$ by squaring $x$, doubling the product of $x$ and $9$, and squaring $9$.\
Therefore,

$(x+9)^2= (x)^2+ 2(x)(9) +(9)^2$

We obtain the same simplified expression as earlier,

$(x+9)^2= x^2 + 18x + 81$

### Example 9

!!! info ""

    Expand and simplify $(3x-2)^2$.

??? success "Solution"

    We've now discussed two different ways to square a binomial. Choose whichever one of them makes the most sense to you.

    **Method 1: Multiply the two factors**

    $\begin{aligned} (3x-2)^2 &= (3x-2)(3x-2) &&&& \text{Apply the distributive property }\\ &= 9x^2 -6x -6x +4 &&&& \text{Simplify }\\ &= 9x^2 -12x + 4 \end{aligned}$

    **Method 2: Use $(a+b)^2 = a^2+2ab+b^2$**

    We have $a=3x$ and $b=-2$.

    $\begin{aligned} (3x-2)^2 &= (3x)^2 {+2(3x)(-2)} {+ (-2)^2} &&&& \text{Simplify }\\ &= 9x^2 -12x + 4 \end{aligned}$

    As with the distributive property, you may become comfortable enough with these expressions that you can write the final simplified answers down directly. However, don't worry if you need to write down some additional steps to help you organize your thinking.

### Check Your Understanding 3

#### Question

Expand and simplify the following expression $(9x-2)^2$.

??? success "Answer"

    $81x^2-36x+4$

    **Feedback**

    **Method 1: Multiply the two factors**

    $\begin{aligned} (-9x-10)^2&=(-9x-10)(-9x-10)\\ &=81x^2+90x+90x+100\\ &=81x^2+180x+100 \end{aligned}$

    **Method 2: Use $(a+b)^2=a^2+2ab+b^2$**

    We have $a=-9x$ and $b=-10$.

    $\begin{aligned} (-9x-10)^2&=(-9x-10)(-9x-10)\\ &=81x^2+180x+100 \end{aligned}$

### Try This Revisited

A square has side lengths of $w$ units. The square's side lengths are then increased by $3$ units on each side.

**Square 1**

![A square with width w.](../../../assets/cemc/quadratic-relations/2400c03a-TryThis-1.svg)

**Square 2**

![A square with width w plus 3.](../../../assets/cemc/quadratic-relations/112bd04b-TryThis-2.svg)

Let $\Delta A$ represent the difference in the areas of the two squares (Square 2 minus Square 1).

For example, when $w=2$, the area of Square 1 is $2^2=4$.

Then, the side lengths of Square 2 are $5$ units, and the area of this square is $5^2=25$.

So, for $w=2$, $\Delta A = 25-4$ , or $\Delta A = 21$.

!!! info ""

    Determine a simplified equation expressing $\Delta A$ in terms of $w$.

    That is, find an equation that allows you to calculate the difference in areas directly from the original side length without having to find the two areas first.

??? success "Solution"

    The area of Square 1 is $w \times w$, or $w^2$.

    The area of Square 2 is $(w+3)^2$.

    Thus, we can express the difference in the areas as $\Delta A = (w+3)^2 - w^2$.

    This equation can be simplified by following order of operations. We will expand $(w+3)^2$ first, then subtract $w^2$.

    $\begin{aligned} \Delta A &= (w+3)^2 - w^2 \\ \Delta A &= w^2 + 6w + 9 - w^2 \\ \Delta A &= 6w+9 \end{aligned}$

    Note that $w^2-w^2$ simplified to $0w^2$.

    Our simplified equation relating the difference in area to the width is $\Delta A = 6w+9$.

    We can substitute any width into this equation, and it will tell us how much the area of the square will increase if this width is increased by $3$.

    **Check:**

    Earlier, we calculated $\Delta A$ directly for $w=2$, and arrived at an answer of $\Delta A = 21$. Let's check if our new equation also gives this result.

    Substitute $w=2$ into $\Delta A = 6w+9$:

    $\begin{aligned} \Delta A &= 6(2)+9 \\ &= 12 + 9 \\ &= 21 \end{aligned}$

    The result from the equation is consistent with our earlier calculation.

### Example 10

!!! info ""

    Expand the following:

    <!-- -->

    a.  $(2x-y)(x+3y)$
    b.  $(4x-5y)^2$

#### Solution — Part A

Use the distributive property to multiply the two binomials.

Recall that $x \times y = xy$. So, $(2x)(3y)=6xy$.

$\begin{aligned}(2x-y)(x+3y) &= 2x^2+6xy-xy-3y^2 \\ &= 2x^2+5xy-3y^2\end{aligned}$

**Optional Table**

|   | $x$ | $3y$ |
| --- | --- | --- |
| $2x$ | $2x^2$ | $6xy$ |
| $-y$ | $-xy$ | $-3y^2$ |

#### Solution — Part B

Use $(a+b)^2 = a^2+2ab+b^2$ with $a=4x$ and $b=-5y$.

$\begin{aligned}(4x-5y)^2 &= (4x)^2+2(4x)(-5y) + (-5y)^2 \\ &= 16x^2-40xy+25y^2\end{aligned}$

Alternate solution: Write $(4x-5y)^2 = (4x-5y)(4x-5y)$ and expand using the distributive property.

### Check Your Understanding 4

#### Question

Expand and simplify the following expressions.

<!-- -->

a.  $(3x-5y)(2x-y)$
b.  $(x+7y)^2$
c.  $(6x-4y)(6x+4y)$

??? success "Answer"

    <!-- -->

    a.  $6x^2-13xy+5y^2$
    b.  $x^2+14xy+49y^2$
    c.  $36x^2-16y^2$

    **Feedback**

    <!-- -->

    a.  $\begin{aligned}(3x-5y)(2x-y)&=6x^2-3xy-10xy+5y^2\\ &=6x^2-13xy+5y^2 \end{aligned}$
    b.  $\begin{aligned} (x+7y)^2&=(x^2)+2(x)(7y)+(7y)^2\\ &=x^2+14xy+49y^2 \end{aligned}$
    c.  $\begin{aligned} (6x-4y)(6x+4y)&=36x^2+24xy-24xy-16y^2\\ &=36x^2-16y^2 \end{aligned}$

## Converting Equations to Standard Form

### Example 11

!!! info ""

    Write each equation in standard form.

    <!-- -->

    a.  $y=\dfrac34 (x+2)(x-6)$
    b.  $y=-5(x+4)^2+15$

#### Solution — Part A

!!! info ""

    Recall

    Multiplication is associative.

**Method 1: Multiply the two binomials first**

$\begin{aligned} y&=\dfrac34 (x+2)(x-6) &&&&\text{Apply distributive property to the binomials first}\\ &= \dfrac34(x^2-4x-12) &&&&\text{Multiply the result by }\dfrac{3}{4}\\ &= \dfrac34x^2 - 3x - 9 \end{aligned}$

**Method 2: Multiply $\frac34$ into one of the factors first**

$\begin{aligned} y&=\dfrac34 (x+2)(x-6) &&&&\text{Multiply the first factor by}\dfrac{3}{4}\\ &= \left(\dfrac34x+\dfrac32\right)(x-6) &&&&\text{Apply the distributive property } \\ &= \dfrac34x^2 - \dfrac92 x +\dfrac32 x- 9 \\ &= \dfrac34x^2-3x-9 \end{aligned}$

$y=\dfrac34x^2-3x-9$ is the equation in standard form.

Let's look at a graph based on the original factored form equation, **$y=\frac34(x+2)(x-6)$**.

**Graph of $y=\frac34(x+2)(x-6)$**

![The graph of the function which opens up and has a y-intercept of negative 9.](../../../assets/cemc/quadratic-relations/eeb08108-Ex11.svg)

Notice that the $y$-intercept of this parabola is at $-9$.

This is consistent with a standard form equation of $y=\dfrac34x^2-3x-9$. Since the constant, or $c$-value in standard form is the $y$-intercept.

**To check:**

Having the correct $y$-intercept in our standard form equation is a good sign. But it is still possible that there is a mistake somewhere else. To be absolutely certain that we are correct, we could create graphs based on both equations. The two graphs should be identical.

Create a graph using both equations and verify that they both produce the same parabola.

Solution — Part B

The equation $y=-5(x+4)^2+15$ is in vertex form.

Do not multiply $-5$ into the bracket first, as we must follow proper order of operations. Exponents are dealt with before multiplication, which is completed before addition.

Be sure to follow the proper order of operations.

$\begin{aligned} y&=-5(x+4)^2+15&&&\text{Start by squaring }(x+4)\\ &=-5(x^2+8x+16)+15 &&&\text{Multiply the expression by }-5\\ &= -5x^2-40x-80+15&&&\text{Add the constants }\\ &= -5x^2-40x-65 \end{aligned}$

Now the equation $y= -5x^2-40x-65$ is in standard form.

Again, it is possible to check this answer. The best way to do this is to create a graph using both the vertex form and the standard form equations and verify that they produce the same parabola.

### Check Your Understanding 5

#### Question

Write the following equations in standard form. Remember to include both the left and right sides of the equation.

<!-- -->

a.  $y=-6(x-1)(x+1)$
b.  $y=3(x+6)^2-50$

??? success "Answer"

    <!-- -->

    a.  $y=-6x^2+6$
    b.  $y=3x^2+36x+58$

#### Feedack

<!-- -->

a.  $\begin{aligned} y&=-6(x-1)(x+1)\\ y&=-6(x^2-1)\\ y&=-6x^2+6\\ \end{aligned}$
b.  $\begin{aligned} y&=3(x+6)^2-50\\ y&=3(x^2+12x+36)-50\\ y&=3x^2+36x+58\\ \end{aligned}$

### Example 12

!!! info ""

    Determine the equation of the parabola in standard form.

??? success "Solution"

    Let's start by stating what we know about this parabola.

    We can see that the **$y$**-intercept is somewhere between $-40$ and $-45$. The vertex is at $(-10,-3)$, and another point on the parabola is $(-5,-13)$.

    ![A parabola that opens downwards and has the vertex labelled as (negative 10, negative 3) and another point on the parabola (negative 5, negative 13).](../../../assets/cemc/quadratic-relations/f970c3a0-Ex12.svg)

    Because we know the vertex, it makes the most sense to determine the equation of this parabola in vertex form, then convert the equation to standard form by expanding.

    Given that the vertex is $(-10, -3)$, the equation is of the form $y=a(x+10)^2-3$.

    Use another known point, $(-5, -13)$ to determine the value of $a$.

    Substitute in $x=-5$ and $y=-13$. Follow the order of operations.

    $\begin{aligned} -13&=a(-5+10)^2-3&&&\text{Evaluate the sum in the brackets}\\ -13&= a(5)^2 - 3 &&&\text{Square the result}\\ -13&= 25a - 3 &&&\text{Add }3\\ -10&= 25a &&&\text{Divide by }25\\ a&=\dfrac{-10}{25} \end{aligned}$

    Or when simplified $a=-\dfrac25$.

    ![A parabola that opens downwards and has the vertex labelled as (negative 10, negative 3) and another point on the parabola (negative 5, negative 13).](../../../assets/cemc/quadratic-relations/f970c3a0-Ex12.svg)

    We now know the equation in vertex form is:

    $y=-\dfrac25(x+10)^2-3$

    Expand and simplify to determine the equation in standard form.

    $\begin{aligned} y&=-\dfrac{2}{5}(x+10)^2-3&&&\text{Square }(x+10)\text{ first}\\ &=-\dfrac{2}{5}(x^2+20x+100)-3 &&&\text{Multiply the result by}-\dfrac{2}{5}\\ &=-\dfrac{2}{5}x^2-8x-40-3 &&&\text{Add the constants}\\ &=-\dfrac{2}{5}x^2-8x-43 \\ \end{aligned}$

    Remember our initial observation — the $y$-intercept is somewhere between $-40$ and $-45$. Our equation in standard form is consistent with this observation, as the constant or $c$ value is $-43$, meaning that the $y$-intercept is $-43$. This doesn't fully confirm that our equation is correct, but it is a good sign.

### Example 13

!!! info ""

    Determine algebraically whether the following relations are equivalent to ‌$y=3x^2+6x-24$.

    <!-- -->

    a.  $y=3(x-2)(x+4)$
    b.  $y=3(x+1)^2-28$

??? success "Solution"

    The fastest way to check equivalence is to use graphing technology to generate graphs based on all three of the equations. However, that is not an algebraic method.

    Instead, let's expand both equations to write them both in standard form.

    <!-- -->

    a.  $\begin{aligned} y &= 3(x-2)(x+4) \\ y &= 3(x^2+2x-8) \\ y &= 3x^2 + 6x - 24 \end{aligned}$\
        The relation $y=3(x-2)(x+4)$ is equivalent to $y=3x^2+6x-24$.
    b.  $\begin{aligned} y &= 3(x+1)^2-28 \\ y &= 3(x^2+2x+1)-28 \\ y &= 3x^2+6x+3-28 \\ y &= 3x^2+6x-25\end{aligned}$\
        The relations $y=3(x+1)^2-28$ and $y=3x^2+6x-24$ are not equivalent.

    **Note**: We could have also used the fact that the equation in part b) is in vertex form with a vertex of $(-1, -28)$. This point is not on the relation $y=3x^2+6x-24$ (since when $x=-1$, $y=-27$), so the relations are not the same.

## Extending the Distributive Property

### Example 14

!!! info ""

    Consider a cube with side lengths of $r$ units. Another cube has side lengths $1$ unit larger than the first cube. Determine a simplified equation for the difference in volume, $\Delta V$ in terms of $r$, the side lengths of the smaller cube.

??? success "Solution"

    A cube is a special type of rectangular prism whose volume is calculated by multiplying length times width times height.

    ![A cube with length r.](../../../assets/cemc/quadratic-relations/ccc10f36-Ex15-1.svg)

    For the first cube, the length, width, and height are all $r$.

    The volume of the smaller cube is $r(r)(r) = r^3$.

    ![A larger cube with length r plus 1.](../../../assets/cemc/quadratic-relations/455fa7f4-Ex15-2.svg)

    The volume of the larger cube is $(r+1)^3$.

    In general, the difference in volumes is $\Delta V = (r+1)^3-r^3$.

    To simplify $\Delta V = (r+1)^3-r^3$, we need to be able to expand $(r+1)^3$.

    $\begin{aligned} (r+1)^3&=(r+1)(r+1)(r+1)\\ \end{aligned}$

    Multiply the first two binomials together.

    $\begin{aligned} (r+1)^3&=(r^2+2r+1)(r+1)\\ \end{aligned}$

    Apply the distributive property.

    Each term in the first bracket gets multiplied by each term in the second bracket and the results are added.

    (Note: This is the same as $(r+1)^2(r+1)$).

    Since there are more terms to deal with, it may be helpful to set up a table to help keep track of the terms that need to be multiplied.

    |   | $r^2$ | $2r$ | $1$ |
    | --- | --- | --- | --- |
    | $r$ |   |   |   |
    | $1$ |   |   |   |

    The **three columns** represent the three terms in the first bracket, $r^2$, $2r$, and $1$.

    The **two rows** represent the two terms in the second bracket, $r$, and $1$. Each space in the table represents a multiplication that needs to take place.

    For example, $r^2(r) = r^3$. So we can enter that term in the top left of the table (in column $r^2$ and row $r$). Next to that entry we have, $2r(r) = 2r^2$, and so on.

    |   | $r^2$ | $2r$ | $1$ |
    | --- | --- | --- | --- |
    | $r$ | $r^2(r) = r^3$ | $2r(r) = 2r^2$ | $1(r) = r$ |
    | $1$ | $r^2(1) = r^2$ | $2r(1) = 2r$ | $1(1) = 1$ |

    Once all of the multiplication has been completed, add all of the terms together.

    $(r+1)^3= {r^3}+{r^2}+{2r^2}+{2r}+{r}+{1}$

    There are two $r^2$ terms and two $r$ terms that can be added.

    $(r+1)^3= r^3+3r^2+3r +1$

    Now we can write $\Delta V$ as:

    $\begin{aligned} \Delta V &= (r+1)^3-r^3\\ &= r^3+3r^2+3r+1-r^3 \end{aligned}$

    Simplifying we have $\Delta V= 3r^2+3r+1$. Notice that $\Delta V$ is a quadratic relation representing the difference in volume of the cubes. And its equation is written in standard form here.

    ![A cube with length r.](../../../assets/cemc/quadratic-relations/ccc10f36-Ex15-1.svg)

    ![A cube with length r.](../../../assets/cemc/quadratic-relations/455fa7f4-Ex15-2.svg)

    Remember that this equation predicts the difference in volume for two cubes whose side lengths differ by $1$.

    **To check validity of** $\Delta V=3r^2+3r+1$**:**

    <!-- -->

    -   Choose a value for $r$. The other cube will have side lengths $r+1$.
    -   Calculate the difference in volumes directly.
    -   Compare this difference to the result for $\Delta V$when the $r$-value is substituted into the equation.

    The two results should be the same. If not, we know there is an error somewhere in our calculation.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   To expand a factored expression, use the **distributive property**. \
        For two binomials, this looks like:

        $(a+b)(c+d) = ac+ad+bc+bd$

        This can also be illustrated by an area model:

        ![A rectangle with length of a plus b and width of c plus d has areas a times c plus b times c plus a times d plus b times d.](../../../assets/cemc/quadratic-relations/9737cd3d-MultBinomialsGeneral.svg)

    -   It is possible to square a binomial using the distributive property, or using the fact that

        $$
        (a+b)^2=a^2+2ab+b^2
        $$

    -   Equations of quadratic relations that are in factored form or vertex form can be changed to standard form by expanding and simplifying:

        ![](../../../assets/cemc/quadratic-relations/4a85fc40-Diagram-FormsOfAQuadratic-3.svg)

    -   The distributive property can be extended to expand expressions involving polynomials with more than two terms. These expressions may be associated with relations that are not quadratic.

### Take It With You

Use what you've learned about the distributive property to expand and simplify the expression

$$
(x^3-5x^2-3x+2)^2
$$

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Review of Multiplying a Monomial and a Polynomial.

## Explore This 1

### Explore This 1

#### This review item is taken from* Multiplying Binomials and Squaring Binomials.

<div class="applet" style="aspect-ratio: 700 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/kxjvajt2/width/700/height/500/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/kxjvajt2)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/kxjvajt2](https://ggbm.at/kxjvajt2)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Multiplying Binomials and Squaring Binomials.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Multiplying Binomials and Squaring Binomials.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Multiplying Binomials and Squaring Binomials.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Converting Equations to Standard Form.

## Exercises

1.  Expand and simplify the following expressions.

    <!-- -->

    a.  $-4x(x+5)$
    b.  $(3x+4)(2x-7)$
    c.  $(2x+1)^2$
    d.  $\dfrac12(x-6)(x-8)$

2.  Write each pair of quadratic relations in standard form. Which of the pairs represent the same relation?

    <!-- -->

    a.  $y=-2(x-1)^2+8$ and $y=-2(x-3)(x+1)$
    b.  $y=\dfrac13(x+3)^2-12$ and $y=\dfrac13(x-3)(x+6)$

3.  Write the equation, in standard form, of the quadratic relation with:

    <!-- -->

    a.  Zeros of $2$ and $6$, and a $y$-intercept of $3$.

    b.  Vertex $(-5, 0)$, passing through the point $(5, -300)$.

    c.  A minimum of $-3$ and the following graph:

        ![A parabola that opens upwards with points (negative 6, 2) and (4, 2) marked.](../../../assets/cemc/quadratic-relations/0d4d7503-Q3.svg)

4.  <!-- -->

    a.  Let three consecutive positive integers be $x-1$, $x$, and $x+1$. Show that the square of the smallest integer subtracted from the square of the largest integer equals four times the middle integer.

    b.  Using the fact found in part a), evaluate the following.

        <!-- -->

        i.  $251^2-249^2$
        ii. $2001^2-1999^2$

5.  Expand and simplify the following expressions.

    <!-- -->

    a.  $3x(x+1)(x-2)$
    b.  $(2x+1)(x-1)(3x+2)$

6.  A spherical balloon has a volume of $V=\dfrac43 \pi r^3$.

    <!-- -->

    a.  Write a simplified expression for the difference in volume, if the radius of the balloon decreases by $3$ units. Let $\Delta V$ represent the larger volume minus the smaller volume, and let $r$ represent the larger radius.
    b.  A balloon has a radius of $8$ units. The radius then decreases by $3$ units. What is $\Delta V$ in this case? (Provide an exact answer.)

7.  <!-- -->

    a.  Expand and simplify $(x+1)^4$. Hint: Write the expression as $(x+1)^4=(x+1)^2(x+1)^2$.
    b.  How many terms will be in the expansion of $(x+1)^5$?

??? success "Answers"

    1.  <!-- -->

        a.  $-4x^2-20x$
        b.  $6x^2-13x-28$
        c.  $4x^2+4x+1$
        d.  $\dfrac12x^2-7x+24$

    2.  <!-- -->

        a.  The relations in standard form are both $y = -2x^2+4x+ 6$. The relations are the same.
        b.  The relations in standard form are $y = \dfrac13x^2+2x-9$ and $y = \dfrac13x^2+x-6$. The relations are not the same.

    3.  <!-- -->

        a.  $y=\dfrac14x^2-2x+3$
        b.  $y=-3x^2-30x-75$
        c.  $y=\dfrac15x^2+\dfrac25x-\dfrac{14}5$

    4.  <!-- -->

        a.  Answers may vary.

        b.  <!-- -->

            i.  $1000$
            ii. $8000$

    5.  <!-- -->

        a.  $3x^3-3x^2-6x$
        b.  $6x^3+x^2-5x-2$

    6.  <!-- -->

        a.  $\Delta V = 12 \pi r^2 -36 \pi r+ 36 \pi$
        b.  $516\pi$ units<sup>3</sup>

    7.  <!-- -->

        a.  $x^4+4x^3+6x^2+4x+1$
        b.  Six terms

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Expand to write the relations in standard form.

            **First Relation**

            $\begin{aligned}y&=-2(x-1)^2+8 \\ y &= -2(x^2-2x+1)+8 \\ y &= -2x^2+4x-2+8 \\ y &= -2x^2+4x+ 6\end{aligned}$

            **Second Relation**

            $\begin{aligned} y&=-2(x-3)(x+1) \\ y &= -2(x^2-2x-3) \\ y &= -2x^2+4x+6\end{aligned}$

            The relations are the same.

        b.  Expand to write the relations in standard form.

            **First Relation**

            $\begin{aligned} y&=\dfrac13(x+3)^2-12 \\ y &= \dfrac13(x^2+6x+9)-12 \\ y &= \dfrac13x^2+2x+3-12 \\ y &= \dfrac13x^2+2x-9\end{aligned}$

            **Second Relation**

            $\begin{aligned} y& =\dfrac13(x-3)(x+6) \\ y &= \dfrac13(x^2+3x-18) \\ y &= \dfrac13x^2+x-6\end{aligned}$

            The relations are not the same.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $x-1$ represents the smallest integer; $x$ represents the middle integer; $x+1$ represents the largest integer.

            The square of the smallest integer subtracted from the square of the largest is represented by

            $(x+1)^2-(x-1)^2$

            Expand and simplify this expression:

            $\begin{aligned} (x+1)^2-(x-1)^2 &= x^2+2x+1-(x^2-2x+1) \\ &= x^2+2x+1 -x^2 +2x -1 \\ &= 4x\end{aligned}$

            $4x$ is four times the middle integer, as required.

        b.  <!-- -->

            i.  Consider the consecutive integers $249$, $250$, and $251$.

                $251^2-249^2$ is the square of the smallest integer subtracted from the square of the largest, so, from our result in part a), it must be equal to four times the middle number.

                Thus, $251^2-249^2=4(250)=1000$.

            ii. Consider the consecutive integers $1999$, $2000$, and $2001$. Similar to part i), $2001^2-1999^2 = 4(2000)=8000$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  An expression for the larger volume is $V_L=\dfrac43 \pi r^3$.

            If the radius is decreased by $3$ units, the new radius is $r-3$.

            Thus, an expression for the smaller volume is: $V_S=\dfrac43\pi (r-3)^3$.

            $\Delta V = V_L-V_S$, or $\Delta V= \dfrac43 \pi r^3 - \dfrac43\pi(r-3)^3$.

            To simplify this expression, we need to expand $(r-3)^3$.

            $\begin{aligned}(r-3)^3 &= (r-3)(r-3)(r-3) \\ &= (r^2-6r+9)(r-3) \\ &= r^3 -3r^2-6r^2+18r+9r-27 \\ &= r^3-9r^2+27r-27 \end{aligned}$

            Returning to our formula for $\Delta V$, we get:

            $\begin{aligned} \Delta V &= \dfrac43\pi r^3-\dfrac43\pi(r-3)^3 \\ &=\dfrac43\pi r^3 -\dfrac43\pi(r^3-9r^2+27r-27) \\ &=\dfrac43\pi r^3 - \dfrac43\pi r^3 + 12 \pi r^2 -36 \pi r+ 36 \pi \\ &= 12 \pi r^2 -36 \pi r+ 36 \pi \end{aligned}$

            Therefore, $\Delta V = 12 \pi r^2-36 \pi r+36 \pi$.

        b.  Substitute $r=8$ into the formula from part a).

            Then,

            $\begin{aligned} \Delta V &= 12 \pi r^2 -36 \pi r+ 36 \pi \\ &= 12 \pi (8)^2 - 36 \pi (8) + 36 \pi \\ &= 12 \pi (64) - 36 \pi (8) + 36 \pi \\ &= 768 \pi-288 \pi + 36 \pi \\ &= 516 \pi \end{aligned}$

            The exact difference in volumes is $516\pi$ units<sup>3</sup>.

    7.  There is no solution provided for this question.
