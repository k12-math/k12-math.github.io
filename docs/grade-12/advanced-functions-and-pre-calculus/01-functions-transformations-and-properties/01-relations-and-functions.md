---
title: "Relations and Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/43"
course: "Advanced Functions and Pre-Calculus"
---

# Relations and Functions

## Lesson Part 1

### In This Module

In this module, we will be looking at a variety of topics. Some of the topics will be review for you and other topics may be topics you've never seen before. So for some students, you may wish to go right to the end and look at the Maple quiz and the exercises. For other students, you may want to just jump ahead to things that you're not familiar with. For other students, just for the general sake of review, you may want to just progress through the module.

<!-- -->

-   We will introduce relations and functions.
-   We will represent relations and functions using set notation, mapping diagrams, and graphs.
-   We will introduce the vertical line test.
-   We will introduce domain and range.
-   We will introduce function notation.
-   We will introduce composite functions.

A relation is a set of ordered pairs.

Two possible sets of ordered pairs are listed. I've entitled one A and I've entitled the other B.\
Let $A = \{(9, -3), (4, -2), (1, -1), (0, 0), (1, 1), (4, 2), (9, 3)\}$.\
Let $B = \{(1, 5), (2, 4), (3, 3), (4, 2), (5, 1), (6, 0)\}$.

The elements in each set have been listed using set notation. We enclose the ordered pairs in brace brackets and we list either the entire set or a description of the entire set. In this case, we've listed the entire set.

A function is a relation, a set of ordered pairs $(x,y)$, in which for every $x$ value, there is only one $y$ value.

By definition, $A$ is not a function, whereas $B$ is a function.

We can represent $A$ and $B$ using mapping diagrams.

![x and y values of the relation A are grouped seperately, using arrows to show pairs in the relation.](../../../assets/cemc/advanced-functions-and-pre-calculus/8b8e5699-mappingA.png)

Since at least one $x$-value maps to more than one $y$-value, $A$ is not a function. For example, the $x$-coordinate $9$ gives the $y$-coordinates $-3$ and $3$.

![x and y values of the relation B are grouped seperately, using arrows to show pairs in the relation.](../../../assets/cemc/advanced-functions-and-pre-calculus/771ce173-mappingB.png)

Since each $x$-value maps to exactly one $y$-value, $B$ is a function.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Representing Relations and Functions Graphically

We have represented $A$ and $B$ using set notation and mapping diagrams for each set.

We can also represent both sets, $A$ and $B$, on a graph.

$A=\{(9,-3),(4,-2),(1,-1),(0,0),(1,1),(4,2),(9,3)\}$

$B=\{(1,5),(2,4),(3,3),(4,2),(5,1),(6,0)\}$

![A graph plotting the seven points in the relation A.](../../../assets/cemc/advanced-functions-and-pre-calculus/03ab732d-a.png)

![A graph plotting the seven points in the function B.](../../../assets/cemc/advanced-functions-and-pre-calculus/4ddbff07-b.png)

How can we tell graphically whether or not a relation is a function?

### The Vertical Line Test

If a vertical line can be drawn anywhere on a graph so that it passes through two or more points on a relation, then the relation **is not** a function.\
However, if no vertical line can be drawn that passes through more than one point on a relation, then the relation **is** a function.\
This is called the vertical line test.

$A=\{(9,-3),(4,-2),(1,-1),(0,0),(1,1),(4,2),(9,3)\}$

![A plot of the set A. A vertical line at x=1 passes through two points in the set.](../../../assets/cemc/advanced-functions-and-pre-calculus/ed51d8f0-avlt.png)

A vertical line can be drawn through the two points, $(1,-1)$ and $(1,1)$. Therefore, $A$ is not a function.

$B=\{(1,5),(2,4),(3,3),(4,2),(5,1),(6,0)\}$

![A plot of the set B. Vertical lines are drawn at each point; none pass through more than one point.](../../../assets/cemc/advanced-functions-and-pre-calculus/15b79ac8-bvlt.png)

No vertical line can be drawn through any two points on $B$. Therefore, $B$ is a function.

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Domain and Range

$A=\{(9,-3),(4,-2),(1,-1),(0,0),(1,1),(4,2),(9,3)\}$

![x and y values of the relation A are grouped seperately, using arrows to show pairs in the relation.](../../../assets/cemc/advanced-functions-and-pre-calculus/09d1e092-mappingAsmall.png) ![A graph plotting the seven points in the relation A.](../../../assets/cemc/advanced-functions-and-pre-calculus/8ba399b8-asmall.png)

$B=\{(1,5),(2,4),(3,3),(4,2),(5,1),(6,0)\}$

![x and y values of the relation B are grouped seperately, using arrows to show pairs in the relation.](../../../assets/cemc/advanced-functions-and-pre-calculus/78ce1267-mappingBsmall.png)![A graph plotting the seven points in the relation B.](../../../assets/cemc/advanced-functions-and-pre-calculus/41a01475-bsmall.png)

The set of all possible values of the independent variable, $x$, is called the domain.

The set of all possible values of the dependent variable, $y$, is called the range.

For $A=\{(9, -3), (4, -2), (1, -1), (0, 0), (1, 1), (4, 2), (9, 3)\}$ the domain is $\{0,1,4,9\}$, and the range is $\{-3,-2,-1,0,1,2,3\}$.

For $B=\{(1, 5), (2, 4), (3, 3), (4, 2), (5, 1), (6, 0)\}$ the domain is $\{1,2,3,4,5,6\}$, and the range is $\{0,1,2,3,4,5\}$.

Using the terminology of domain and range, a function is a relation in which each element in the domain corresponds to exactly one element in the range.

#### Example 1

State the domain and range of the following. State, with justification, whether or not each relation is a function.

#### Part A

![A graph of the function y=2x.](../../../assets/cemc/advanced-functions-and-pre-calculus/4b38c8de-ex1.png)

??? success "Solution"

    This relation is a function since it passes the vertical line test.

    The domain is the set of real numbers. We write this as follows:

    Domain is $\{x\mid x\in \mathbb{R}\}$

    We read this, “The domain is the set of $x$ values such that $x$ is an element of the set of real numbers.”

    The range is the set of real numbers. We write this as follows:

    Range is $\{y\mid y\in \mathbb{R}\}$

    In set notation, the symbol, “$\mid$”, is a mathematical short form for “such that” and the symbol, “$\in$”, stands for “element of.”

    The reason we make the note here about the symbol which is the vertical line is, in different contexts, this symbol means other things. But in sets, the vertical line means "such that."

#### Part B

![A graph of the function y=x^2.](../../../assets/cemc/advanced-functions-and-pre-calculus/471514ba-ex2.png)

??? success "Solution"

    This relation is a function since it passes the vertical line test.

    The domain is the set of real numbers. There is no real number which cannot be squared. We write this as follows:

    Domain is $\{x\mid x\in \mathbb{R}\}$

    The range is the set of real numbers which are greater than or equal to zero since squaring any real number results in a real number that is positive or zero. We write this as follows:

    Range is $\{y\mid y \ge 0, y\in \mathbb{R}\}$

#### Part C

![A graph of a parabola. It appears to go from (-6,-9), up to the line y=1, down to (-3,-6)](../../../assets/cemc/advanced-functions-and-pre-calculus/813f0593-ex3.png)

??? success "Solution"

    This relation is a function since it passes the vertical line test.

    This example is different from the previous example in that there are definite starting and ending points on the graph.

    I will use the phrase “it would appear,” because we're not quite sure if the point shown on the graph is $(-6, -9)$, or if it's $-6.1$ and a slightly different $y$ coordinate. So rather than say that it is $-6$ to $-3$ for the domain, we just add that little phrase “it would appear.”

    It would appear from the graph that the domain is the set of real numbers from $-6$ to $-3$, inclusive. We write this as follows:

    Domain is $\{x\mid -6\le x\le -3,x\in \mathbb{R}\}$

    It would appear from the graph that the range is also restricted to real numbers between $-9$ and $1$, inclusive. We write this as follows:

    Range is $\{y\mid -9\le y\le 1, y\in \mathbb{R}\}$

#### Part D

![A graph of an ellipse. It appears to have a domain from -5 to 4 and a range from 0 to 4.](../../../assets/cemc/advanced-functions-and-pre-calculus/a153a3b4-ex4.png)

??? success "Solution"

    This relation is not a function since it fails the vertical line test. For example, a vertical line drawn along the $y$-axis intersects the relation twice.

    It would appear from the graph that the domain is the set of real numbers from $-5$ to $4$, inclusive. We write this as follows:

    Domain is $\{x\mid -5\le x\le 4,x\in \mathbb{R}\}$

    It would appear from the graph that the range is also restricted to real numbers between $0$ and $4$, inclusive. We write this as follows:

    Range is $\{y\mid 0\le y\le 4, y\in \mathbb{R}\}$

### Check Your Understanding C and D

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

At this point, we will introduce a special notation used with functions, function notation.

### Function Notation

Think of a function as a machine. The machine inputs acceptable values from the domain, and then performs some operation to produce an output value in the range.

In the function machine illustrated below, an input is provided and the function cubes the input to produce an output. We use a special notation called function notation to represent this. In this case, $f(x)=x^3$.

We read $f(x)$ as “$f$ at $x$” or “$f$ of $x$”.

![x and y values of the relation B are grouped seperately, using arrows to show pairs in the relation.](../../../assets/cemc/advanced-functions-and-pre-calculus/4246a56a-inputoutput.png)

So, $f(8)$ tells the function to cube $8$ producing an output of $512$. Therefore, $f(8)=512$.

$f(x)=x^3$ can be written as the equation $y=x^3$; $f(x)$ and $y$ are interchangeable.

Function notation is helpful in illustrating the value that is being substituted in the function for $x$ or for the independent value.

If $f(x)=x^3$, then we know that $f(3.5)$ is asking us to evaluate the function when $x=3.5$. It follows that $f(3.5)=3.5^3=42.875$.

#### Example 2 — Part A

Let $f(x)=2x+3$ and $g(x)=x^2+4x$.

**i.** Evaluate $f(-6)$

**ii.** Evaluate $g(-3)$

??? success "Solution"

    **i.** Since $f(x)=2x+3$,

    $$
    \begin{align*} f(-6) &= 2(-6)+3 \\ &= -9 \end{align*}
    $$

    **ii.** Since $g(x)=x^2+4x$,

    $$
    \begin{align*} g(-3) &= (-3)^2+4(-3) \\ &= 9-12 \\ &= -3 \end{align*}
    $$

#### Check Your Understanding E

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2 — Part B

Let $f(x)=2x+3$ and $g(x)=x^2+4x$.

For what value(s) of $x$ does $f(x)=-8$?

??? success "Solution"

    We are looking for the value of $x$ which, when substituted into the function, produces an output value of $-8$.

    Since $f(x)=-8$,

    $$
    \begin{align*} 2x+3 &= -8 \\ 2x &= -11 \\ x &= -\frac{11}{2} \end{align*}
    $$

    Therefore, when $x=-\dfrac{11}{2}$, $f\left(-\dfrac{11}{2}\right)=-8$.

#### Example 2 — Part C

Let $f(x)=2x+3$ and $g(x)=x^2+4x$.

For what value(s) of $x$ does $f(x)=g(x)$?

??? success "Solution"

    $$
    \begin{align*} f(x) &= g(x) \\ 2x+3 &= x^2+4x \\ 0 &= x^2+2x-3 \\ 0 &= (x+3)(x-1) \end{align*}
    $$

    Therefore, $x=-3$ or $x=1$.

    It follows that $f(-3)=g(-3)=-3$ and $f(1)=g(1)=5$.

#### Example 2 — Part D

Let $f(x)=2x+3$ and $g(x)=x^2+4x$.

Evaluate $f(g(5))$.

??? success "Solution"

    We always evaluate the work inside brackets first.

    So in this case, we evaluate $g(5)$ by substituting $5$ for $x$ into $g(x)$, and then substitute that result for $x$ into $f(x)$.

    Since $g(x)=x^2+4x$,

    $$
    \begin{align*} g(5) &= (5)^2+4(5) \\ &= 25+20 \\ &= 45 \end{align*}
    $$

    Now,

    $$
    \begin{align*} f(g(5)) &= f(45) \\ &= 2(45)+3 \\ &= 93 \end{align*}
    $$

    Therefore, $f(g(5))=93$.

#### Example 2 — Part E

Let $f(x)=2x+3$ and $g(x)=x^2+4x$.

Simplify $f(g(x))$.

??? success "Solution"

    Since $f(x)=2x+3$ and $g(x)=x^2+4x$,

    $$
    \begin{align*} f(g(x)) &= f(x^2+4x) \\ &= 2(x^2+4x)+3 \\ &= 2x^2+8x+3 \end{align*}
    $$

#### Example 2 — Part F

Let $f(x)=2x+3$ and $g(x)=x^2+4x$.

Simplify $g(f(x))$.

??? success "Solution"

    Since $g(x)=x^2+4x$ and $f(x)=2x+3$,

    $$
    \begin{align*} g(f(x)) &= g(2x+3) \\ &= (2x+3)^2+4(2x+3) \\ &= 4x^2+12x+9+8x+12 \\ &= 4x^2+20x+21 \end{align*}
    $$

    Generally speaking, $f(g(x))\not = g(f(x))$.

    However, there are functions $f(x)$ and $g(x)$ for which $f(g(x)) = g(f(x))$.

    These will be investigated in future modules.

## Lesson Part 4

The last three examples lead us to a topic in mathematics, which will be pursued in this course or in this set of modules, a topic called composite functions.

### Composite Functions

$$
f(x)=2x+3
$$

$$
g(x)=x^2+4x
$$

$$
f(g(x))=2x^2+8x+3~~\text{and}~~g(f(x))=4x^2+20x+21
$$

$f(g(x))$ and $g(f(x))$ are examples of composite functions.

Composition of functions is the process of combining two or more functions where one function is performed first and the result is substituted in place of $x$ into the next function, and so on. When we substitute one function into another function, we create a composite function.

$f(g(x))$ is read “$f$ of $g$ of $x$,” or again, we could say “$f$ at $g$ at $x$”. It is also written $(f\circ g)(x)$.

The idea of composite functions will be developed in other modules of this course.

We will answer questions like, “When is it possible to compose two functions?”, and, “Do two functions exist such that $f(g(x))=g(f(x))$?”

### Check Your Understanding F

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

The concepts introduced in this module may not have been totally new, but they provide some of the basic building blocks for further study of functions.

<!-- -->

-   We introduced relations and functions.
-   We represented relations and functions using set notation, mapping diagrams, and graphs.
-   We introduced the vertical line test.
-   We introduced domain and range.
-   We introduced function notation.
-   We introduced composite functions.

## Exercises

1.  For each relation given,

    <!-- -->

    a.  state the domain and range;
    b.  identify whether the relation is a function or not.

    <!-- -->

    i.  $\{ (1, 1), (2, 1), (3, 2), (4, 3), (5, 5), (6, 8) \}$
    ii. $x = -3$
    iii. $y = (x + 3)^2 - 4$
    iv. $y = -2x^2 + 3x - 5$
    v.  $x^2 + y^2 = 16$
    vi. $y = 2\sqrt{x + 1}$
    vii. $y = \sqrt{9 - x^2}$

2.  The graph of $y = f(x)$ is shown. ![Piecewise function passing through (-6, -1), (-4, -1), (-2, -2), (0, -2), (4, 3), (5, 3)](../../../assets/cemc/advanced-functions-and-pre-calculus/0eee6e9d-exercise2-solution2.png)

    Determine the following:

    <!-- -->

    a.  the value of $f(0)$
    b.  the value of $x$ such that $f(x) = 0$
    c.  the value of $f(4) - f(-4)$

3.  Given $g(x) = 3x^2 - 7x$, determine the following:

    <!-- -->

    a.  <!-- -->

        i.  $g(-3)$
        ii. $g(\frac{1}{3})$
        iii. $5g(1)$

    b.  an expression for $g(a + 4)$ in simplest form

    c.  the value(s) of $x$ such that $g(x) = 20$

    d.  the value(s) of $x$ such that $g(x) = x^2 + 4x - 5$

4.  Given $f(x) = 2x - 3$ and $g(x) = x^2 - 4x + 5$, determine the value of

    <!-- -->

    a.  $-2f(0)$
    b.  $g(-2) + 6$
    c.  $f(1) - g(4)$
    d.  $f(-1)g(2)$
    e.  $f(g(1))$
    f.  $g(f(1))$
    g.  $f(f(0))$
    h.  $g(g(-1))$

5.  If $f(x) = 2x - 3$ and $g(x) = 6x^2 + 3x - 18$, determine the value(s) of $x$ such that $f(x) = g(x)$.

6.  Given $f(x) = (x - 3)^2$ and $g(x) = 4x + 3$, determine in simplest form

    <!-- -->

    a.  $f(x) - g(x)$
    b.  $g(x) - f(x)$
    c.  $2f(x)$
    d.  $f(x)g(x)$
    e.  $f(g(x))$
    f.  $g(f(x))$
    g.  $f(f(x))$
    h.  $g(g(x))$
    i.  $[g(x)]^2$

7.  If $f(x) = 5 - 2x + k$ and $f(f(k)) = 13$, determine the value of $f(-4)$.

8.  If $g(x) = 1 - 3x$ and $f(g(x)) = 9x^2 - 6x + 5$, determine the value of $f(5)$.

9.  Let $f(x) = 3x + 5$ and $g(x) = ax + b, a, b \in \mathbb{Z}, 1 \leq a \leq 10$. If $f(x) \neq g(x)$, determine all possible pairs $(a, b)$ such that

    $$
    f(g(x)) = g(f(x))
    $$

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  Domain: $\{ 1, 2, 3, 4, 5, 6 \}$\
                Range: $\{ 1, 2, 3, 5, 8 \}$
            ii. Domain: $\{x \mid x= -3 \}$\
                Range: $\{ y ~ \lvert ~ y \in \mathbb{R} \}$
            iii. Domain: $\{ x ~ \lvert ~ x \in \mathbb{R} \}$\
                Range: $\{ y ~ \lvert ~ y \geq -4,\ y \in \mathbb{R} \}$
            iv. Domain: $\{ x ~ \lvert ~ x \in \mathbb{R} \}$\
                Range: $\{ y ~ \lvert ~ y \leq -\frac{31}{8},\ y \in \mathbb{R} \}$
            v.  Domain: $\{ x ~ \lvert ~ -4 \leq x \leq 4,\ x \in \mathbb{R} \}$\
                Range: $\{ y ~ \lvert ~ -4 \leq y \leq 4,\ y \in \mathbb{R} \}$
            vi. Domain: $\{ x ~ \lvert ~ x \geq -1,\ x \in \mathbb{R} \}$\
                Range: $\{ y ~ \lvert ~ y \geq 0,\ y \in \mathbb{R} \}$
            vii. Domain: $\{ x ~ \lvert ~ -3 \leq x \leq 3,\ x \in \mathbb{R} \}$\
                Range: $\{ y ~ \lvert ~ 0 \leq y \leq 3,\ y \in \mathbb{R} \}$

        b.  <!-- -->

            i.  Function
            ii. Not a function
            iii. Function
            iv. Function
            v.  Not a function
            vi. Function
            vii. Function

    2.  <!-- -->

        a.  $-2$
        b.  $x = 1.5$
        c.  $4$

    3.  <!-- -->

        a.  <!-- -->

            i.  $48$
            ii. $-2$
            iii. $-20$

        b.  $3a^2 + 17a + 20$

        c.  $x = -\frac{5}{3}, 4$

        d.  $x = \frac{1}{2}, 5$

    4.  <!-- -->

        a.  $6$
        b.  $23$
        c.  $-6$
        d.  $-5$
        e.  $1$
        f.  $10$
        g.  $-9$
        h.  $65$

    5.  $x = -\frac{5}{3}, \frac{3}{2}$

    6.  <!-- -->

        a.  $x^2 - 10x + 6$
        b.  $-x^2 + 10x - 6$
        c.  $2x^2 - 12x + 18$
        d.  $4x^3 - 21x^2 + 18x + 27$
        e.  $16x^2$
        f.  $4x^2 - 24x + 39$
        g.  $x^4 - 12x^3 + 48x^2 - 72x + 36$
        h.  $16x + 15$
        i.  $16x^2 + 24x + 9$

    7.  $19$

    8.  $29$

    9.  $\{ (1, 0), (5, 10), (7, 15), (9, 20)\}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  From the graph, ![Piecewise function passing through (-6, -1), (-4, -1), (-2, -2), (0, -2), (4, 3), (5, 3)](../../../assets/cemc/advanced-functions-and-pre-calculus/0eee6e9d-exercise2-solution2.png)

        <!-- -->

        a.  The value of $f(0)$ will be the $y$-coordinate of the function at $x = 0$. By inspection, this is $-2$.
        b.  We are looking for the $x$-coordinate of the point on the graph where $y = 0$. This is where the graph crosses the $x$-axis. By inspection, this occurs at $( 1.5, 0)$ so the value of $x$ such that $f(x) = 0$ is $x = 1.5$.
        c.  From the graph, we see that $f(4) = 3$ and $f(-4) = -1$. Thus $f(4) - f(-4) = 3-(-1)=4$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $f(0) = 2(0) - 3 = -3$. Hence $-2f(0) = -2(-3) = 6$.
        b.  $g(-2) = (-2)^2 - 4(-2) + 5 = 17$. Hence $g(-2) + 6 = 17 + 6 = 23$.
        c.  $f(1) = 2(1) - 3 = -1$ and $g(4) = 4^2 - 4(4) + 5 = 5$. Hence $f(1) - g(4) =(-1)-(5)=-6$.
        d.  $f(-1) = 2(-1) - 3 = -5$ and $g(2) = 2^2 - 4(2) + 5 = 1$. Hence $f(-1)g(2) = (-5)(1) = -5$.
        e.  $g(1) = 1^2 - 4(1) + 5 = 2$. Hence $f(g(1)) = f(2) = 2(2) - 3 = 1$.
        f.  $f(1) = 2(1) - 3 = -1$. Hence $g(f(1)) = g(-1) = (-1)^2 - 4(-1) + 5 = 10$.
        g.  $f(0) = 2(0) - 3 = -3$. Hence $f(f(0)) = f(-3) = 2(-3) - 3 = -9$.
        h.  $g(-1) = (-1)^2 - 4(-1) + 5 = 10$. Hence $g(g(-1)) = g(10) = 10^2 - 4(10) + 5 = 65$.

    5.  There is no solution provided for this question.

    6.  In expanded form, $f(x) = x^2 - 6x + 9, g(x) = 4x + 3$

        <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} f(x) - g(x) &= x^2 - 6x + 9 - (4x + 3) \newline &= x^2 - 10x + 6 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} g(x) - f(x) &= -(f(x) - g(x)) \newline &= -x^2 + 10x - 6 \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} 2f(x) &= 2(x^2 - 6x + 9) \newline &= 2x^2 - 12x + 18 \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} f(x) \cdot g(x) &= (x^2 - 6x + 9)(4x + 3) \newline &= 4x^3 - 24x^2 + 36x + 3x^2 - 18x + 27 \newline &= 4x^3 - 21x^2 + 18x + 27 \end{align*}
            $$

        e.  &nbsp;

            $$
            \begin{align*} f(g(x)) &= g(x)^2 - 6g(x) + 9 \newline &= (4x + 3)^2 - 6(4x + 3) + 9 \newline &= 16x^2 + 24x + 9 - 24x - 18 + 9 \newline &= 16x^2 \end{align*}
            $$

            Alternatively,

            $$
            \begin{align*} f(g(x)) &= (g(x) - 3)^2 \newline &= ((4x + 3) - 3)^2 \newline &= (4x)^2 \newline &= 16x^2 \end{align*}
            $$

        f.  &nbsp;

            $$
            \begin{align*} g(f(x)) &= 4f(x) + 3 \newline &= 4(x^2 - 6x + 9) + 3 \newline &= 4x^2 - 24x + 36 + 3 \newline &= 4x^2 - 24x + 39 \end{align*}
            $$

        g.  &nbsp;

            $$
            \begin{align*} f(f(x)) &= (x^2 - 6x + 9)^2 - 6(x^2 - 6x + 9) + 9 \newline &= x^4 - 6x^3 + 9x^2 - 6x^3 + 36x^2 - 54x + 9x^2 - 54x + 81 - 6x^2 + 36x - 54 + 9 \newline &= x^4 - 12x^3 + 48x^2 - 72x + 36 \end{align*}
            $$

            Alternatively,

            $$
            \begin{align*} f(f(x) &= (f(x) - 3)^2 \newline &= ((x - 3)^2 - 3)^2 \newline &= (x^2 - 6x + 9 - 3)^2 \newline &= (x^2 - 6x + 6)^2 \newline &= x^4 - 6x^3 + 6x^2 - 6x^3 + 36x^2 - 36x + 6x^2 - 36x + 36 \newline &= x^4 - 12x^3 + 48x^2 - 72x + 36 \end{align*}
            $$

        h.  &nbsp;

            $$
            \begin{align*} g(g(x)) &= 4(g(x)) + 3 \newline &= 4(4x + 3) + 3 \newline &= 16x + 12 + 3 \newline &= 16x + 15 \end{align*}
            $$

        i.  &nbsp;

            $$
            \begin{align*} [g(x)]^2 &= (4x + 3)^2 \newline &= 16x^2 + 24x + 9 \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  Observe that since

        $$
        f(g(x)) = 9x^2 - 6x + 5
        $$

        and

        $$
        g(x) = 1 - 3x
        $$

        then

        $$
        f(1 - 3x) = 9x^2 - 6x + 5
        $$

        To find $f(5)$, we must first find the value of $x$ such that $1 - 3x = 5$:

        $$
        \begin{align*} 1 - 3x &= 5 \newline -3x &= 4 \newline x &= -\frac{4}{3} \end{align*}
        $$

        Thus

        $$
        \begin{align*} f\left(1 - 3\left(-\frac{4}{3}\right)\right) &= 9\left(-\frac{4}{3}\right)^2 - 6\left(-\frac{4}{3}\right) + 5 \newline f(1 + 4) &= 9\left(\frac{16}{9}\right)^2 + 8 + 5 \newline f(5) &= 16 + 13 \newline f(5) &= 29 \end{align*}
        $$

    9.  There is no solution provided for this question.
