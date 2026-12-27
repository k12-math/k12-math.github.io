---
title: "Lesson 3: Domain and Range"
source: "https://courseware.cemc.uwaterloo.ca/44/151/assignments/1182"
course: "Introduction to Functions"
---

# Lesson 3: Domain and Range

## Let's Start Thinking

### Three Different Functions?

Consider the function $f(x)=6+1.5x$.

This function can arise in different contexts.

<!-- -->

-   $f(x)$ could be the cost of a pizza with $x$ toppings.

    <!-- -->

    -   The graph has $y$-intercept of $6$ and every additional topping the graph goes up by $1.5$. The graph would stop at some point depending on the number of toppings offered by the pizza store.

    -   You cannot have a decimal number of types of toppings, the graph is a line of individual points.

    -   You cannot have a negative number of toppings, so the graph starts at $x = 0$.

        ![The graph of the integer points representing the function, f of x equals 6 plus 1.5x.](../../../assets/cemc/introduction-to-functions/65e8e0c2-Introduction-1.svg)

-   $f(x)$ could be the cost of a taxi ride of $x$ km.

    <!-- -->

    -   Graph is a line with $y$-intercept $6$ and slope $1.5$.

    -   Now the graph is drawn as a full line, not just a sequence of points lying on the line since $x$ no longer has to be a whole number.

    -   As before, though, the graph starts at $x=0$ since you can't travel a negative number of kilometers.

        ![The graph of the continuous function, f of x equals 6 plus 1.5x starting at x equals zero and proceeding in the positive direction.](../../../assets/cemc/introduction-to-functions/b1116436-Introduction-2.svg)

-   $f(x)$ could be the price of a $\$6$ item after $x$ price adjustments of $\$1.50$.

    <!-- -->

    -   If the price can be adjusted by any amount, not just multiples of $\$1.50$, then a line is drawn not individual points.

    -   This time the graph can include negative $x$-values representing a price decrease.

        ![The graph of the continuous function, f of x equals 6 plus 1.5x starting at f of x equals zero and proceeding in the positive direction.](../../../assets/cemc/introduction-to-functions/4a005ad0-Introduction-3.svg)

So for a given function, there is a set of allowable $x$-values or inputs that yield a set of possible $y$-values or outputs.

In this lesson, we will study these sets for a variety of functions.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine the domain and range of a function containing only a few points.
    -   Use set notation to describe the domain and range of a given function.
    -   Determine the domain and range of quadratic functions.

## Domain and Range

### Definition of Domain and Range

Throughout this lesson, we will make use of the following two definitions.

!!! info ""

    The domain of a function $f(x)$ is the set of all values of the independent variable for which the function is defined.

    The range of a function $f(x)$ is the set of all values that the dependent variable can take.

In other words,

<!-- -->

-   the domain is the set of all possible inputs into a function, and
-   the range is the set of all possible outputs of the function.

![A function machine takes in an input and produces an output.](../../../assets/cemc/introduction-to-functions/c31314d5-FunctionMachine.svg)

Here's an example of finding domain and range.

### Example 1

!!! info ""

    The mapping diagram lists all ordered pairs belonging to a function $g$.

    <!-- -->

    a.  Explain why this is a function.
    b.  Determine the domain of $g$.
    c.  Determine the range of $g$.

??? success "Solution"

    ![The mapping diagram shows 0 mapping to 9, 1 mapping to 4, 2 mapping to 1, 3 mapping to 0, 4 mapping to 1, 5 mapping to 4, and 6 mapping to 9.](../../../assets/cemc/introduction-to-functions/a6c2d841-MappingDiagram.svg)

    <!-- -->

    a.  Notice that each input has only one output.

        Therefore, $g$ is a function.

    b.  **Domain**: the set of all valid inputs

        $D=\{0,~1,~2,~3,~4,~5,~6\}$

        We write this list in curly brackets or braces to indicate that these numbers are elements of a set.

    c.  **Range**: the set of all possible outputs

        $R=\{0,~1,~4,~9\}$

### Example 2

!!! info ""

    Determine the domain and range of $y=f(x)$.

![A function consists of the points (negative 4, negative 3), (negative 2, 0), (negative 1, 1), (2, 3), and (3, negative 3).](../../../assets/cemc/introduction-to-functions/512c9421-Example2.svg)

??? success "Solution"

    The domain of a function is the set of all valid inputs.

    <!-- -->

    -   In other words, the domain is the set of all $x$-values of the function.
    -   This graph exists at these $x$-values: $-4$, $-2$, $-1$, $2$, and $3$.

    Therefore, the domain is $D=\{-4,~{-2},~{-1},~2,~3\}$.

    The range of a function is the set of all possible output values.

    <!-- -->

    -   In other words, the range is the set of all $y$-values of the function.
    -   This graph has points with $y$-values $-3$, $0$, $1$, and $3$.

    Therefore, the range is $R=\{-3,~0,~1,~3\}$.

    Note that, while the $y$-value of $-3$ appears twice on the graph, we list it only once when writing the range.

    Further, we normally list the elements in increasing order, though that is not a requirement when listing the elements of a set.

### Check Your Understanding 1

#### Question — Version 1

Determine the domain and range of $y = f(x)$.

| $x$ | $y$ |
| --- | --- |
| $-2$ | $-4$ |
| $0$ | $4$ |
| $1$ | $-5$ |
| $2$ | $-1$ |
| $3$ | $-6$ |

#### Answer — Version 1

$D = \{-2, 0, 1, 2, 3\}$

$R = \{-6, -5, -4, -1, 4\}$

#### Feedback — Version 1

The domain of a function is the set of all valid input values.

The only valid $x$-values of this function are: $-2$, $0$, $1$, $2$, $3$.

Therefore, $D = \{-2, 0, 1, 2, 3\}$.

The range of a function is the set of all possible output values.

The only valid $y$-values of this function are: $-6$, $-5$, $-4$, $-1$, $4$.

Therefore, the range is $R = \{-6, -5, -4, -1, 4\}$.

#### Question — Version 2

Determine the domain and range of $y = f(x)$.

![The mapping diagram shows the independent variable negative 6 point to the dependent variable 2, the independent variable negative 4 point to the dependent variable negative 3, the independent variable negative 2 point to the dependent variable 3, the independent variable 4 point to the dependent variable 0, and the independent variable 6 point to the dependent variable 2.](../../../assets/cemc/introduction-to-functions/888f80b3-CYU1-VersionB.png)

#### Answer — Version 2

$D = \{-6, -4, -2, 4, 6\}$

$R = \{-3, 0, 2, 3\}$

#### Feedback — Version 2

The domain of a function is the set of all valid input values.

The only valid $x$-values of this function are: $-6$, $-4$, $-2$, $4$, $6$.

Therefore, $D = \{-6, -2, 0, 4, 5\}$.

The range of a function is the set of all possible output values.

The only valid $y$-values of this function are: $-3$, $0$, $2$, $3$.

Therefore, the range is $R = \{-3, 0, 2, 3\}$.

#### Question — Version 3

Determine the domain and range of $y = f(x)$.

![The function has the points (negative 5, negative 5), (negative 3, 5), (negative 2, negative 2), (0, 2), and (3, 4).](../../../assets/cemc/introduction-to-functions/8673dd0f-CYU1-VersionC.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Answer — Version 3

$D = \{-5, -3, -2, 0, 3\}$

$R = \{-5, -2, 2, 4, 5\}$

#### Feedback — Version 3

The domain of a function is the set of all valid input values.

The only valid $x$-values of this function are: $-5$, $-3$, $-2$, $0$, $3$.

Therefore, $D = \{-5, -3, -2, 0, 3\}$.

The range of a function is the set of all possible output values.

The only valid $y$-values of this function are: $-5$, $-2$, $2$, $4$, $5$.

Therefore, the range is $R = \{-5, -2, 2, 4, 5\}$.

#### Interactive Version

[Domain and Range](https://www.geogebra.org/m/zrvzxxrx)

### Revisiting Several Definitions

!!! info ""

    Recall

    A relation is a set of ordered pairs.

Previously, you may have encountered definitions of *function*, *one-to-one*, and *many-to-one*. These terms can be defined using the terms *domain* and *range*.

!!! info ""

    A function is a relation in which each element of the domain corresponds to exactly one element of the range.

    A function is one-to-one if each element of the range corresponds to exactly one element of the domain.

    A function is many-to-one if there exists at least one element in the range that corresponds to different elements in the domain.

For example, $f(x)=x^2$ is a many-to-one function but $f(x)=x^3$ is a one-to-one function:

![The quadratic function y equals x squared has two x values, 2 and negative 2, which result in a y value of 4.](../../../assets/cemc/introduction-to-functions/e70b2179-RevisitingDefinitions-1.svg)

$f(x)=x^2$ is many-to-one since there exists an element of the range that corresponds to different elements in the domain. For instance, $y=4$ corresponds to two different input values, namely, $x=2$ and $x=-2$.

![The cubic function y equals x to the exponent 3 has a unique x value for every value of y.](../../../assets/cemc/introduction-to-functions/c718d6b9-RevisitingDefinitions-2.svg)

$f(x)=x^3$ is one-to-one since each element of the range corresponds to exactly one element of the domain. There are no $y$-values that correspond to more than one $x$-value.

## Set Notation

### The Number System

The numbers used thus far in your study of mathematics can be categorized into several sets of numbers: natural, whole, integer, rational, irrational and real.

!!! info ""

    Did You Know?

    In the time of Pythagoras, mathematicians thought that all numbers could be written as a ratio of two whole numbers (or, as rational numbers); the discovery of the irrational numbers necessitated a change to their known number system.

    A similar development happened in the 1600s. The discovery of the complex numbers, a set that includes the square roots of negative numbers, necessitated a change to the known number system at that time. Numbers other than the real numbers existed.

    In this part of the courseware, we will limit our analysis to the real numbers.

Previously you may have been introduced to these sets:

Natural numbers: $\{1,~2,~3,~4,~5, \ldots\}$ The natural numbers are the counting numbers. The set of natural numbers is denoted by $\mathbb{N}$. Some definitions include $0$ as a natural number; in this courseware, we will use the definition given here. Whole Numbers: $\{0,~1,~2,~3,~4, \ldots\}$ The whole numbers are all the natural numbers together with $0$. The set of whole numbers is denoted by $\mathbb{W}$. Integers: $\{\ldots,~{-4},~{-3},~{-2},~{-1},~0,~1,~2,~3,~4, \ldots\}$ The integers are all the natural numbers and their negatives, as well as $0$. The set of integers is denoted by $\mathbb{Z}$ or $\mathbb{I}$. The most common notation, and the one we will use, is $\mathbb{Z}$. Rational numbers The rational numbers are numbers that can be written as fractions of two integers. These are numbers whose decimal form is either terminating or periodic (repeating). This includes all integers since integers can be written as fractions using a denominator of $1$. The set of rational numbers is denoted by $\mathbb{Q}$. Irrational numbers The irrational numbers are numbers that cannot be written as a fraction of two integers. These are numbers whose decimal form is non-terminating and non-repeating. Examples include $\pi$ and $\sqrt{5}$. The set of irrational numbers is denoted by $\mathbb{\bar{Q}}$, a symbol that stands for "not $\mathbb{Q}$." Real numbers The real numbers consist of any number that is either rational or irrational. The set of real numbers is denoted by $\mathbb{R}$.

This Venn diagram gives a visual representation of how these number sets relate.

![See adjacent image description.](../../../assets/cemc/introduction-to-functions/6430dc9a-VennDiagram.svg)

A Venn diagram showing that the real numbers are made up of the irrational and rational numbers. The rational numbers include all integers. Integers include all whole numbers. Whole numbers include all natural numbers.

!!! info ""

    Did You Know?

    The use of the symbol "$\mathbb{Z}$" for the set of the integers seems to date back to the 1930s when it was used because of the German word "Zahlen", meaning "numbers."

    The symbol "$\mathbb{Q}$" is used for the set of rational numbers because of the word "quotient", the result of a ratio of two integers.

### Set Notation

!!! info ""

    A set is a collection of distinct items.

When the elements of a set can be listed, there will be no repeated elements and the order of the list does not matter. The elements of a set are listed inside braces, $\{ ~ \}$, often called "curly brackets".

E.g., the set of single digit prime numbers is $\{2,~3,~5,~7\}$.

Things become trickier when there is no clear way to list the elements of a set.

Consider,

<!-- -->

-   the set of real numbers between $0$ and $1$, or
-   the set of rational numbers, $\mathbb{Q}$.

It is not obvious to see how to list the elements of these sets, and, in fact, for one of these sets it is not even possible to do so.

How do you describe a set without listing its elements?

It is often possible to describe a set without listing its elements directly using mathematical symbols.

Here are some of those symbols and what they represent.

<!-- -->

-   $\{ ~ \} ~ \rightarrow$ stands for "The set of all …"
-   $\in ~\rightarrow$ stands for "is an element of"
-   ​​$\mid ~ \rightarrow$ stands for "such that"

Using these symbols, we can describe sets like,

<!-- -->

-   the set of real numbers between $0$ and $1$, and
-   the set of rational numbers.

Let $A$ be the set of real numbers between $0$ and $1$, not including $0$ or $1$.

Using these symbols, we can now describe this set.

We start by writing

$A = \{$

This is read "$A$ is the set of all."

Next, we want to describe a list of numbers. We need a variable.

We write an $x$, though any letter other than $A$ could be used.

$A = \{x$

Then we need to say what types of numbers are included. In this case, we want all real numbers.

So we put the "element of" symbol followed by the symbol for real numbers.

$A = \{x \in \mathbb{R}$

We now have $A$ is the set of all $x$ that are elements of the real numbers.

Next we need to describe which of the real numbers we want to include.

We use the vertical bar for such that and then we write and $0 \lt x \lt 1$.

$A = \{x \in \mathbb{R} \mid 0 \lt x \lt 1$

Finally indicate that this is the complete description of the set by writing the closing brace.

$A = \{x \in \mathbb{R} \mid 0 \lt x \lt 1\}$

So we have written $A$ is the set of all $x$ that are elements of the real numbers, such that $0$ is less than $x$, which is less than $1$.

One thing to note is that the element of symbol, $\in$, is often read just as "in" or "are" depending on the readability of the sentence.

The set of rational numbers, $\mathbb{Q}$ (i.e., all numbers that can be written as fractions of integers):

$\mathbb{Q}=\Big\{\dfrac{a}{b}\mid a,b \in \mathbb{Z}, b \ne 0\Big\}$

$\mathbb{Q}$ is the set of all $a$ over $b$ such that $a$ and $b$ are integers and $b$ is not equal to $0$.

### Check Your Understanding 2

#### Question

Determine which of the following is the correct set notation to describe the set of points indicated on the number line.

![A number line has points at 5, 6, and 7.](../../../assets/cemc/introduction-to-functions/764df584-CYU2.png)

<!-- -->

a.  $y = \{n \in \mathbb{Z} \mid 5 \le n \le 7\}$
b.  $y = \{n \in \mathbb{R} \mid 5 \le n \le 7\}$
c.  $y = \{n \in \mathbb{Z} \mid 4 \lt n \lt 7\}$

??? success "Answer"

    $y = \{n \in \mathbb{Z} \mid 5 \le n \le 7\}$ is the only correct solution.

    **Feedback**

    <!-- -->

    -   $y = \{n \in \mathbb{Z} \mid 5 \le n \le 7\}$ is correct set notation for this example.
    -   $y = \{n \in \mathbb{R} \mid 5 \le n \le 7\}$ is incorrect set notation for this example since it includes real numbers, including decimal values.
    -   $y = \{n \in \mathbb{Z} \mid 4 \lt n \lt 7\}$ is incorrect set notation for this example since the inequality symbols are not correct. The correct notation would have been $y = \{n \in \mathbb{Z} \mid 4 \lt n \le 7\}$.

### Example 3

!!! info ""

    Doyle owns a summer company aerating lawns. He charges customers based on the size of their lawn:

    <!-- -->

    -   Less than $650$ m<sup>2</sup>: $\$25$.
    -   From $650$ m<sup>2</sup> up to, but not including, $900$ m<sup>2</sup>: $\$30$.
    -   From $900$ m<sup>2</sup> to $1200$ m<sup>2</sup>, inclusive: $\$35$.
    -   He charges a non-refundable deposit of $\$25$ for any advanced bookings.

    Larger equipment is needed for large lawns, so Doyle does not aerate any lawns over $1200$ m<sup>2</sup>.

    <!-- -->

    a.  Why should the relationship between lawn size and cost be a function?
    b.  Graph the function.
    c.  Determine the domain.
    d.  Determine the range.

#### Solution — Part A

Recall part a): Why should the relationship between lawn size and cost be a function?

A function is a relation in which each input has exactly one output.

In this case, the inputs are the lawn sizes.

Two customers with the same size lawn should be charged the same amount, so this relationship is a function.

#### Solution — Part B

Recall part b): Graph the function.

Let $l$ be the lawn size in square metres.

Let $C$ be the customer's cost, in dollars, to have their lawn aerated by Doyle.

![](../../../assets/cemc/introduction-to-functions/975330d4-Example3-1.svg)

Doyle's pricing:

<!-- -->

-   Non-refundable deposit of $\$25$.
-   Less than $650$ m<sup>2</sup>: $\$25$.
-   From $650$ m<sup>2</sup> up to, but not including, $900$ m<sup>2</sup>: $\$30$.
-   From $900$ m<sup>2</sup> to $1200$ m<sup>2</sup>, inclusive: $\$35$.

According to Doyle's pricing, the graph will start at $L = 0$ and $C = 25$.

Recall when graphing:

<!-- -->

-   Closed dot $\implies$ point is included in the function.
-   Open dot $\implies$ point is not included in the function.

While a lawn of $0$ m<sup>2</sup> may seem unreasonable to include, we include it because it represents the times that Doyle collects his non-refundable deposit.

![The point (0, 25) is a closed point on this function.](../../../assets/cemc/introduction-to-functions/b6cdc3bb-Example3-2.svg)

From $0$ to $650$ m<sup>2</sup>, the line stays at cost $\$25$.

![A horizontal line runs from the point (0, 25) to the point (650, 25).](../../../assets/cemc/introduction-to-functions/a6af6baf-Example3-3.svg)

Then we draw an open dot at $(650, 25)$ to indicate that this point is not included.

![An open dot lies at the point (625, 25).](../../../assets/cemc/introduction-to-functions/3d809523-Example3-4.svg)

Instead, when a lawn is $650$ m<sup>2</sup>, Doyle charges $\$30$. So there is a closed dot here.

![A closed dot lies at the point (625, 30).](../../../assets/cemc/introduction-to-functions/a9771999-Example3-5.svg)

Then a horizontal line at $C = 30$ with an open circle at $900$.

![A horizontal line runs from the closed dot at (650, 30) to the open dot at (900, 30).](../../../assets/cemc/introduction-to-functions/b6b39988-Example3-6.svg)

Finally, a line from $900$ to $1200$ at cost $35$ and two closed circles are used because both $900$ and $1200$ m<sup>2</sup> lawns cost $\$35$ to aerate.

![The graph of this piecewise function has a closed dot (0, 25) with a horizontal line connecting an open dot at (650, 25). The next piece has a closed dot at (650, 30) with a horizontal line to an open dot at (900, 30). The last piece of the function has a horizontal line connecting closed dots at (900, 35) and (1200, 35).](../../../assets/cemc/introduction-to-functions/2114254e-Example3-7.svg)

#### Solution — Part C

Recall part c): Determine the domain.

!!! info ""

    Recall

    The domain is the set of all values of the independent variable for which the function is defined.

The independent variable for this function is $l$, the lawn size in m<sup>2</sup>.

![The graph of this piecewise function has a closed dot (0, 25) with a horizontal line connecting an open dot at (650, 25). The next piece has a closed dot at (650, 30) with a horizontal line to an open dot at (900, 30). The last piece of the function has a horizontal line connecting closed dots at (900, 35) and (1200, 35).](../../../assets/cemc/introduction-to-functions/2114254e-Example3-7.svg)

The function is defined for all $l \in \mathbb{R}$ from $0$ to $1200$ inclusive.

Therefore, the domain is $D=\{l\in\mathbb{R} \mid 0 \le l \le 1200 \}$.

#### Solution — Part D

Recall part d): Determine the range.

!!! info ""

    Recall

    The range is the set of all values that the dependent variable can take.

The dependent variable for this function is $C$, the cost in $\$$.

From the graph, we can notice that $C$ can only equal $25$, $30$, or $35$.

![The graph of this piecewise function has a closed dot (0, 25) with a horizontal line connecting an open dot at (650, 25). The next piece has a closed dot at (650, 30) with a horizontal line to an open dot at (900, 30). The last piece of the function has a horizontal line connecting closed dots at (900, 35) and (1200, 35).](../../../assets/cemc/introduction-to-functions/2114254e-Example3-7.svg)

Therefore, the range is $R=\{25,~30,~35\}$.

## Domain and Range of Linear and Quadratic Functions

Let's take a look at the domain and range of some linear functions and some quadratic functions.

### Domain and Range of $f(x)=x$ and $f(x)=x^2$

![The graph of the linear function f of x equals x.](../../../assets/cemc/introduction-to-functions/4c3f4c33-DomainAndRange-1.svg)

From the graph, we note that for $f(x)=x$:

<!-- -->

-   $f(x)$ is defined for all $x \in \mathbb{R}$

    <!-- -->

    -   Therefore, the domain is $\{x \mid x\in\mathbb{R}\}$. Alternatively, we can write: the domain is $\mathbb{R}$.

-   Every real number is an ouput of $f(x)$

    <!-- -->

    -   Therefore, the range is $\mathbb{R}$.

![The graph of the quadratic function f of x equals x squared.](../../../assets/cemc/introduction-to-functions/4807e49b-DomainAndRange-2.svg)

From the graph, we note that for $f(x)=x^2$:

<!-- -->

-   $f(x)$ is defined for all $x \in \mathbb{R}$

    <!-- -->

    -   Therefore, the domain is $\mathbb{R}$.

-   Every real number greater than or equal to $0$ is an output of $f(x)$

    <!-- -->

    -   Therefore, the range is $\{y\in\mathbb{R} \mid y\ge0\}$.

!!! info ""

    Recall

    The set $\{y\in\mathbb{R} \mid y\ge0\}$ is read as: "The set of all $y$ in $\mathbb{R}$ such that $y$ is greater than or equal to $0$".

### Example 4

!!! info ""

    Determine the domain and range.

    <!-- -->

    a.  $f(x)=-3x(x-2)$
    b.  $g(x)=-\dfrac{3}{4}(x-5)^2-1$
    c.  $h(x)=3x^2-3x-18$

#### Solution — Part A

Determine the domain and range of $f(x)=-3x(x-2)$.

Since this quadratic function is written in factored form, we can note that:

<!-- -->

-   The zeros are $0$ and $2$.
-   The axis of symmetry, which lies halfway between the zeros, is $x=1$.
-   The $y$-coordinate of the vertex is $f(1)=-3(1)(1-2)=3$.

The graph of this parabola is:

![The graph of the function y equals negative 3x times open bracket x minus 2 close bracket.](../../../assets/cemc/introduction-to-functions/076cf3df-Example2A.svg)

We note from the graph that

<!-- -->

-   $f(x)$ is defined for all $x \in \mathbb{R}$, and
-   all possible $y$-values are $y\le 3$.

Therefore,

<!-- -->

-   $D=\mathbb{R}$ (since the domain is all real numbers), and
-   $R=\{y\in\mathbb{R} \mid y\le3\}$.

#### Solution — Part B

Determine the domain and range of $g(x)=-\dfrac{3}{4}(x-5)^2-1$.

Since this quadratic function is written in vertex form, we can note that:

<!-- -->

-   The vertex is $(5,-1)$.
-   The parabola opens down since $a=-\dfrac{3}{4}$ is negative.
-   The parabola has a maximum $y$-value since it opens down.
-   The maximum, which occurs at the vertex, is $y=-1$.

The graph verifies these details.

![](../../../assets/cemc/introduction-to-functions/402f24ee-Example2B.svg)

We note that

<!-- -->

-   $g(x)$ is defined for all $x \in \mathbb{R}$, and
-   all possible $y$-values are $y\le -1$.

Therefore,

<!-- -->

-   $D=\mathbb{R}$, and
-   $R=\{y\in\mathbb{R}|y\le-1\}$.

#### Solution — Part C

Determine the domain and range of $h(x)=3x^2-3x-18$.

You may have begun to gather from the other parts in this example that

<!-- -->

-   the domain of a quadratic function is $\mathbb{R}$ since quadratic functions are defined for all $x\in\mathbb{R}$, and
-   the range of a quadratic function is determined by the $y$-coordinate of the vertex and whether the parabola opens up or down.

We require the vertex of $h(x)=3x^2-3x-18$.

**Method 1: Find the vertex by first factoring**

$\begin{aligned} h(x) &= 3x^2-3x-18 \\ &= 3(x^2-x-6) &\text{Remove a common factor of}~3\\ &= 3(x-3)(x+2) &\text{Determine a pair of integers with product}~{-6}~\text{and sum}~{-1}\\ \end{aligned}$

Since this quadratic relation is written in factored form, we can note that:

<!-- -->

-   The zeros are $3$ and $-2$.
-   The axis of symmetry, which lies halfway between the zeros, is $x=\dfrac{1}{2}$.
-   The $y$-coordinate of the vertex is $h\left(\dfrac{1}{2}\right)=3\left(\dfrac{1}{2}-3\right)\left(\dfrac{1}{2}+2\right)=\dfrac{-75}{4}$.

Therefore, the vertex is $\left(\dfrac{1}{2}, \dfrac{-75}{4}\right)$.

**Method 2: Find the vertex by first completing the square**

$\begin{aligned} h(x) &= 3x^2-3x-18 \\[.5em] &= {3}(x^2-x)-18 &\text{Common factor the}~a\text{-value from the first two terms.} \\ &= 3\left(x^2-x{+\dfrac{1}{4}-\dfrac{1}{4}}\right)-18 &\text{Find the value that creates a perfect square} \\[.5em] &&\text{(take half of the}~x\text{-coefficient and square it).} \\ &&\text{Add and subtract that value.} \\[.5em] &= 3\left[{\left(x-\dfrac{1}{2}\right)^2}-\dfrac{1}{4}\right]-18 &\text{Factor the perfect square.} \\[.5em] &= 3\left(x-\dfrac{1}{2}\right)^2{-\dfrac{3}{4}}-18 &\text{Distribute the}~a\text{-value.} \\[.5em] &= 3\left(x-\dfrac{1}{2}\right)^2{-\dfrac{75}{4}} &\text{Combine the remaining constants.} \end{aligned}$

Therefore, the vertex is $\left(\dfrac{1}{2}, \dfrac{-75}{4}\right)$.

**Method 3: Find the vertex by determining and applying a formula**

!!! info ""

    Recall

    The zeros of $y=ax^2+bx+c$, where $a \ne 0$, are given by

    $x = \dfrac{-b \pm \sqrt{b^2-4ac}}{2a}$

Recall how we can use this formula to remember the vertex formula, $x_\text{vertex}=-\dfrac{b}{2a}$:

<!-- -->

-   The zeros are $\dfrac{-b}{2a} + \dfrac{\sqrt{b^2-4ac}}{2a}$ and $\dfrac{-b}{2a} - \dfrac{\sqrt{b^2-4ac}}{2a}$.
-   The $x$-coordinate of the vertex is halfway between the two zeros.
-   Since the zeros are of the form $\dfrac{-b}{2a}+k$ and $\dfrac{-b}{2a}-k$, halfway between the two zeros is $\dfrac{-b}{2a}$.

Therefore, a formula for the $x$-coordinate of the vertex is $x_\text{vertex}=\dfrac{-b}{2a}$.

Applying this formula to find the $x$-coordinate of the vertex of $h(x)=3x^2-3x-18$:

$\begin{aligned} x_\text{vertex} &= \dfrac{-b}{2a}\\ &= \dfrac{3}{2(3)}\\ &= \dfrac{1}{2} \end{aligned}$

Therefore, the $y$-coordinate of the vertex is $h\left(\dfrac{1}{2}\right)=3\left(\dfrac{1}{2}\right)^2 -3\left(\dfrac{1}{2}\right) -18=\dfrac{-75}{4}$.

Therefore, the vertex is $\left(\dfrac{1}{2}, \dfrac{-75}{4}\right)$.

**Method 4: Find the vertex by partial factoring**

**Step 1: Partially Factor**

$\begin{aligned} h(x)&=3x^2-3x-18\\ &=3x(x-1)-18 \end{aligned}$

**Step 2: Identify two points with the same $y$-coordinate**

If we set each factored part equal to $0$, we will find the input values that have output $-18$:

$\begin{aligned} x = 0 && \text{ or } && x-1=0\\ &&&& x=1 \end{aligned}$

So the points $(0,-18)$ and $(1,-18)$ satisfy the relation.

**Step 3: Determine the $x$-coordinate of the vertex**

Since the points found in Step 2 share the same $y$-coordinate, the $x$-coordinate of the vertex is halfway between $0$ and $1$, at $x=\dfrac{1}{2}$.

**Step 4: Determine the $y$-coordinate of the vertex**

Therefore, the $y$-coordinate of the vertex is $h\left(\dfrac{1}{2}\right)=3\left(\dfrac{1}{2}\right)^2 -3\left(\dfrac{1}{2}\right) -18=\dfrac{-75}{4}$.

**Determine the domain and range**

We can observe that:

<!-- -->

-   Each method determined that the vertex is $\left(\dfrac{1}{2}, \dfrac{-75}{4}\right)$.
-   The parabola opens up since $a=3$ is positive.
-   The parabola has a minimum $y$-value since it opens up.
-   The minimum, which occurs at the vertex, is $y=\dfrac{-75}{4}$.

The graph verifies these details.

![](../../../assets/cemc/introduction-to-functions/9eb61b87-Example2C.svg)

We note that

<!-- -->

-   $h(x)$ is defined for all $x \in \mathbb{R}$, and
-   all possible $y$-values are $y\ge \dfrac{-75}{4}$.

Therefore, for $h(x)=3x^2-3x-18$,

<!-- -->

-   $D=\mathbb{R}$, and
-   $R=\left\{y\in\mathbb{R} \mid y\ge \dfrac{-75}{4}\right\}$.

#### Remarks about Notation

In this question, when calculating the range of $f(x)$, $g(x)$, and $h(x)$, we used $y$ to represent each function without formally letting $y$ equal the function. In this courseware, $y$ always represents the output of a function unless $y$ is explicitly defined in some other way.

Further, we will use $D$ and $R$ to denote the domain and range of a function, respectively.

### Domain and Range of a Quadratic Function Defined for all $x\in\mathbb{R}$

!!! info ""

    Suppose a quadratic function $f(x)=ax^2+bx+c$, where $a \ne 0$, defined for all $x \in\mathbb{R}$ has vertex $(h,k)$. Then,

    <!-- -->

    -   the domain is $D=\mathbb{R}$, and

    -   the range is

        <!-- -->

        -   $R=\{y\in\mathbb{R} \mid y \ge k\}$ if $a \gt 0$, and
        -   $R=\{y\in\mathbb{R} \mid y \le k\}$ if $a \lt 0$.

To determine the range of a parabola, the vertex needs to be found. The method to find the vertex of a parabola differs depending on the given form:

<!-- -->

-   **Vertex Form**: $f(x)=a(x-h)^2+k$ has vertex $(h,k)$.

-   **Factored Form**: Determine the zeros, then the axis of symmetry (halfway between the zeros) and then the $y$-coordinate of the vertex.

-   **Standard Form**: Determine the vertex in one of four ways:

    <!-- -->

    -   Change to factored form by factoring.
    -   Change to vertex form by completing the square.
    -   Use the formula $x_\text{vertex}=\dfrac{-b}{2a}$ and then use the function to determine the $y$-coordinate of the vertex.
    -   Partially factor to determine a pair of points symmetric about the axis of symmetry.

### Check Your Understanding 3

#### Question — Version 1

Find the domain and range of $f(x) = \dfrac{4}{3}(x-4)(x+2)$.

#### Answer — Version 1

The domain is $D = \mathbb{R}$.

The range is $R = \{y \in \mathbb{R} \mid y \ge -12\}$.

#### Feedback — Version 1

![An upward facing parabola with the vertex at the point (1, negative 12).](../../../assets/cemc/introduction-to-functions/7a7481d8-CYU3-VersionA.png)

Because this is a quadratic function, the domain is $D = \mathbb{R}$.

Since this quadratic function is written in factored form we note that:

The zeros are $-2$ and $4$.

The $x$-coordinate of the vertex is $\dfrac{-2 + 4}{2} = 1$.

The $y$-coordinate of the vertex is $f(1) = -12$.

There is a minimum $y$-value since the parabola opens up.

The minimum, which occurs at the vertex, is $y = -12$.

Therefore, the range is $R = \{y \in \mathbb{R} \mid y \ge -12\}$.

#### Question — Version 2

Find the domain and range of $f(x) = -x^2 + 2x + 15$.

#### Answer — Version 2

The domain is $D = \mathbb{R}$.

The range is $R = \{y \in \mathbb{R} \mid y \le 16\}$.

#### Feedback — Version 2

![A downward facing parabola with the vertex at the point (1, 16).](../../../assets/cemc/introduction-to-functions/621059e7-CYU3-VersionB.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Because this is a quadratic function, the domain is $D = \mathbb{R}$.

Since this quadratic function is written in standard form, find the zeros by factoring, completing the square, or using the quadratic formula.

The zeros are $-3$ and $5$.

The $x$-coordinate of the vertex is $\dfrac{-3 + 5}{2} = 1$.

The $y$-coordinate of the vertex is $f(1) = 16$.

The parabola opens down since the $a$-value is negative.

There is a maximum $y$-value since the parabola opens down.

The maximum, which occurs at the vertex, is $y = 16$.

Therefore, the range is $R = \{y \in \mathbb{R} \mid y \le 16\}$.

#### Interactive Version

[Finding Domain and Range](https://www.geogebra.org/m/zvsdvfez)

### Example 5

!!! info ""

    At a basketball game, promotional T-shirts are given away by launching them into stands from a specially designed air cannon. The flight of a T-shirt is given by $h(t)=-5(t-3)^2+47$ where $h(t)$ is the height of the T-shirt above the ground, in metres, at $t$ seconds.

    Determine

    <!-- -->

    a.  the height from which the T-shirt is launched.
    b.  the domain and range if the T-shirt is in the air for exactly $4$ seconds.
    c.  the domain and range if the T-shirt is in the air for exactly $1$ second.

#### Solution — Part A

Determine the height from which the T-shirt was launched.

The starting height of the T-shirt is the height when $t=0$:

$\begin{aligned} h (t) &= -5(t-3)^2+47\\ h(0) &= -5(0-3)^2+47\\ &= 2 \end{aligned}$

Therefore, the T-shirt is launched from a height of $2$ metres.

#### Solution — Part B

Determine the domain and range if the T-shirt is in the air for exactly $4$ seconds.

To determine the domain, note that

<!-- -->

-   $t \ge 0$ since we cannot have negative time, and
-   $t \le 4$ since the T-shirt lands or is caught at $4$ seconds.

Therefore, the domain is $D=\{t\in\mathbb{R} \mid 0 \le t \le 4 \}$.

A graph of the flight of this T-shirt is:

![The function has endpoints (0, 2) and (4, 42) with the vertex occurring at the point (3, 47).](../../../assets/cemc/introduction-to-functions/9a16098d-Example5-1.svg)

Notice that the graph has an endpoint at $(4,42)$ since

<!-- -->

-   the largest value of $t$ is $t=4$, and
-   $h(4)=-5(4-3)^2+47=42$.

To determine the range, note that:

<!-- -->

-   the smallest $y$-value for this domain is $2$, and
-   the largest $y$-value for this domain is $47$ as it occurs at the vertex (since the parabola opens down and the $x$-coordinate of the vertex is in the domain).

Therefore, the range is $R = \{y\in\mathbb{R} \mid 2 \le y \le 47 \}$.

#### Solution — Part C

Determine the domain and range if the T-shirt is in the air for exactly $1$ second.

To determine the domain, note that

<!-- -->

-   $t \ge 0$ since we cannot have negative time, and
-   $t \le 1$ since the T-shirt lands or is caught at $1$ second.

Therefore, the domain is $D=\{t\in\mathbb{R} \mid 0 \le t \le 1 \}$.

A graph of the flight of this T-shirt is:

![The function has endpoints (0, 2) and (1, 27).](../../../assets/cemc/introduction-to-functions/9e1a0e29-Example5-2.svg)

Notice that the graph has an endpoint at $(1,27)$ since

<!-- -->

-   the largest value of $t$ is $t=1$, and
-   $h(1)=-5(1-3)^2+47=27$.

To determine the range, note that:

<!-- -->

-   the smallest $y$-value for this domain is $2$, and
-   the largest $y$-value for this domain is $27$ since the T-shirt is caught or lands before it reaches its maximum potential height (the graph does not continue all the way to the vertex).

Therefore, the range is $R = \{y\in\mathbb{R}\mid 2 \le y \le 27 \}$.

### Domain and Range of a Quadratic Function with a Restricted Domain

Suppose a quadratic function $f(x)=ax^2+bx+c$, where $a \ne 0$, defined on the domain $D=\{x\in\mathbb{R} \mid p \le x \le q \}$ has vertex $(h,k)$. To determine the range, first determine if the domain contains the vertex of the parabola and then sketch the parabola. From your sketch, determine the range.

For example, consider parabolas that open up.

![A parabola that opens up. It has start point (p, f of p), vertex (h, k) and end point (q, f of q).](../../../assets/cemc/introduction-to-functions/22956bc1-RestrictedDomain-1.svg)

For this parabola that opens up:

<!-- -->

-   Since the domain contains the vertex, the range will contain $y \ge k$.
-   The upper bound of the range will be the larger of $f(p)$ and $f(q)$.

![A parabola that opens up. It has start point (p, f of p), and an end point (q, f of q).](../../../assets/cemc/introduction-to-functions/42552264-RestrictedDomain-2.svg)

For this parabola that opens up:

<!-- -->

-   Since the domain does not contain the vertex, the range is all $y\in\mathbb{R}$ with $y$ between $f(p)$ and $f(q)$ inclusive.

Similar reasoning can be performed to determine the range when the parabola opens down.

### Check Your Understanding 4

#### Question — Version 1

Find the range of $y = 2x^2$ on the domain $D = \{x \in \mathbb{R} \mid -4 \le x \le 2\}$.

#### Answer — Version 1

$R = \{y \in \mathbb{R} \mid 0 \le y \le 32\}$

#### Feedback — Version 1

![](../../../assets/cemc/introduction-to-functions/389f8e45-CYU4-VersionA.png)

The vertex of the parabola is $(0,0)$.

Note that the vertex is in the domain.

The $y$-coordinate of the endpoints of the domain are $f(-4) = 32$ and $f(2) = 8$.

Therefore, the range of the function is $R = \{y \in \mathbb{R} \mid 0 \le y \le 32\}$.

#### Question — Version 2

Find the range of $y = -2(x+1)^2-2$ on the domain $D = \{x \in \mathbb{R} \mid -5 \le x \le -3\}$.

#### Answer — Version 2

$R = \{y \in \mathbb{R} \mid 0 \le y \le 32\}$

#### Feedback — Version 2

![](../../../assets/cemc/introduction-to-functions/389f8e45-CYU4-VersionA.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

The vertex of the parabola is $(-1,-2)$.

Note that the vertex is not in the domain.

The $y$-coordinate of the endpoints of the domain are $f(-5) = -34$ and $f(-3) = -10$.

Therefore, the range of the function is $R = \{y \in \mathbb{R} \mid -34 \le y \le -10\}$.

#### Interactive Version

[Finding Range when Domain Restricted](https://www.geogebra.org/m/cc24hsje)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we were introduced to the ideas of domain and range.

    <!-- -->

    -   The domain of a function $f(x)$ is the set of all values of the independent variable for which the function is defined.

    -   The range of a function $f(x)$ is the set of all values that the dependent variable can take.

    -   Set notation is used to describe domain and range. The symbols are:

        <!-- -->

        -   $\{ ~ \} ~ \rightarrow$ "The set of all …
        -   $\in ~ \rightarrow$ "is an element of" or "in"
        -   $\mid ~ \rightarrow$ "such that"

    -   To determine the range of a quadratic function, first visualize the graph by considering:

        <!-- -->

        -   the endpoints (if there are any) and vertex of the parabola, and
        -   whether the parabola opens up or down.

### Take It With You

In this lesson, we saw that the domain of a quadratic function is all real numbers, unless otherwise stated or demanded by the context. There are some functions that never have all real numbers as their domains, regardless of the context. Can you think of an example of such a function?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Domain and Range.

<div class="applet" style="aspect-ratio: 820 / 471"><iframe src="https://www.geogebra.org/material/iframe/id/zrvzxxrx/width/820/height/471/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/zrvzxxrx)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/zrvzxxrx](https://ggbm.at/zrvzxxrx)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Set Notation.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Domain and Range of Linear and Quadratic Functions.

<div class="applet" style="aspect-ratio: 800 / 580"><iframe src="https://www.geogebra.org/material/iframe/id/zvsdvfez/width/800/height/580/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/zvsdvfez)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/zvsdvfez](https://ggbm.at/zvsdvfez)</small>

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Domain and Range of Linear and Quadratic Functions.

<div class="applet" style="aspect-ratio: 785 / 461"><iframe src="https://www.geogebra.org/material/iframe/id/cc24hsje/width/785/height/461/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/cc24hsje)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/cc24hsje](https://ggbm.at/cc24hsje)</small>

## Exercises

1.  Write the following using set notation.

    <!-- -->

    a.  The set of all natural numbers that are greater than or equal to $4$.
    b.  The set of all real numbers that are greater than or equal to $-3$ and less than $7$.

2.  Determine the domain and range of the following functions.

    <!-- -->

    a.  $\{(-2,3),~ (3,4),~ (8,5),~ (12, 6)\}$
    b.  ![1 maps to negative 3, 4 maps to 5, 9 maps to negative 4, 16 maps to 5, and 7 maps to 11.](../../../assets/cemc/introduction-to-functions/5482634d-Q2b.svg)
    c.  ![A graph with the following points plotted: (negative 2, 0), (negative 1, 3), (0, 1), (1, 3), and (2, 0).](../../../assets/cemc/introduction-to-functions/2adc5c84-Q2c.svg)
    d.  ![An open dot at (negative 3, 0). A line segment from (negative 3, 0) to (0, 3) inclusive. An open dot at (4, 0) connected to a line that passes through (4, 0).](../../../assets/cemc/introduction-to-functions/79b358f1-Q2d.svg)
    e.  ![Part of a parabola that opens upwards and has end points (negative 2, 6) and (4, 0) with vertex (2, negative 2).](../../../assets/cemc/introduction-to-functions/a48936f0-Q2e.svg)
    f.  ![A line segment from (negative 3, negative 3) to (0, negative 3) where (0, negative 3) is an open dot. Another line segment exists between (0, 2) and (3, 2). There is an open dot at (3, 2).](../../../assets/cemc/introduction-to-functions/aedc21b4-Q2f.svg)

3.  Determine the domain and range of the following linear relations.

    <!-- -->

    a.  $y=x+4$
    b.  $y=5$
    c.  $x=7$

4.  Consider the linear function $f(x)=-x+2$.

    <!-- -->

    a.  If the domain of this function is $\mathbb{R}$, determine the range.
    b.  If the domain of this function is $\mathbb{W}$, determine the range.
    c.  If the domain of this function is restricted to $\{x \in \mathbb{R} \mid x \lt -1\}$, determine the range.
    d.  If the range of this function is $\{y \in \mathbb{R} \mid y \le 4\}$, determine the domain.

5.  Determine the domain and range of the following quadratic functions.

    <!-- -->

    a.  $y=(x-4)^2+5$
    b.  $y=-(x-1)^2-3$
    c.  $y=(x-4)(x+2)$
    d.  $y=-2(x+1)(x-1)$

6.  <!-- -->

    a.  Determine the vertex of $f(x)=x^2+10x+16$ using the indicated method.

        <!-- -->

        i.  Factoring.
        ii. Completing the square.
        iii. Using the vertex formula.
        iv. Partial factoring.

    b.  State the range.

7.  Consider the quadratic function $f(x)=2x^2+3$.

    <!-- -->

    a.  Determine the domain and range.
    b.  If the domain is restricted to $\{x \in \mathbb{R} \mid x \ge -2\}$, determine the range.
    c.  If the domain is restricted to $\{x \in \mathbb{R} \mid x \le -2\}$, determine the range.

8.  In a compressor, the pressure of air, measured in pounds per square inch (psi), is given by the function

    $P(t)=\dfrac{25}8t^2-25t+100$

    where $t$ is the time the compressor is running, in minutes.

    While the compressor is being used, the pressure of air inside the compressor decreases. Once the compressor stops being used, the pressure of air inside the compressor increases until it reaches $250$ psi, at which time the compressor stops running. The function $P(t)=\dfrac{25}8t^2-25t+100$ describes the pressure in the compressor from $t=0$ until the compressor stops running.

    <!-- -->

    a.  Determine $P(0)$ and $P(2)$.
    b.  At what time is the pressure the lowest? What is the lowest pressure?
    c.  At what time does the pressure reach $250$ psi?
    d.  Determine the domain of $P(t)$.
    e.  Determine the range of $P(t)$.
    f.  Sketch a graph of this function.

9.  Recall that the square root of a negative value is not a real number.

    <!-- -->

    a.  Determine the domain of $f(x)=\sqrt{x}$.
    b.  Determine the domain of $g(x)=\sqrt{x-5}$.
    c.  Determine the domain of $h(x)=\sqrt{(x-5)(x-1)}$. *(Hint: When using set notation, the word 'or' can be used to indicate that either of two conditions can be satisfied for an element to be part of the set).*

??? success "Answers"

    1.  <!-- -->

        a.  $\{n \in \mathbb{N} \mid n \ge 4 \}$
        b.  $\{x \in \mathbb{R} \mid -3 \le x \lt 7\}$

    2.  <!-- -->

        a.  $D=\{-2,~3,~8,~12 \}$; $R=\{3,~4,~5,~6 \}$
        b.  $D=\{1,~4,~7,~9,~16 \}$; $R=\{-4,~-3,~5,~11 \}$
        c.  $D=\{-2,~-1,~0,~1,~2 \}$; $R=\{0,~1,~3 \}$
        d.  $D=\{x \in \mathbb{R} \mid x \gt -3 \}$; $R=\{y \in \mathbb{R} \mid y \lt 4 \}$
        e.  $D=\{x \in \mathbb{R} \mid -2 \le x \le 4 \}$; $R=\{y \in \mathbb{R} \mid -2 \le y \le 6\}$
        f.  $D=\{x \in \mathbb{R} \mid -3 \le x \lt 3 \}$; $R=\{-3,~2\}$

    3.  <!-- -->

        a.  $D=\mathbb{R}$; $R=\mathbb{R}$
        b.  $D=\mathbb{R}$; $R=\{5\}$
        c.  $D=\{7 \}$; $R=\mathbb{R}$

    4.  <!-- -->

        a.  $R=\mathbb{R}$
        b.  Answers may vary; two possible answers are $R=\{2,~1,~0,~-1,\ldots \}$ or $R = \{y \in \mathbb{Z} \mid y \le 2 \}$.
        c.  $R=\{y \in \mathbb{R} \mid y \gt 3 \}$
        d.  $D=\{x \in \mathbb{R} \mid x \ge -2 \}$

    5.  <!-- -->

        a.  $D=\mathbb{R}$; $R=\{y \in \mathbb{R} \mid y \ge 5 \}$
        b.  $D=\mathbb{R}$; $R=\{y \in \mathbb{R} \mid y \le -3\}$
        c.  $D=\mathbb{R}$; $R=\{y \in \mathbb{R} \mid y \ge -9 \}$
        d.  $D=\mathbb{R}$; $R=\{y \in \mathbb{R} \mid y \le 2\}$

    6.  <!-- -->

        a.  The vertex is $(-5,-9)$.
        b.  The range is $R=\{y \in \mathbb{R} \mid y \ge -9 \}$.

    7.  <!-- -->

        a.  $D=\mathbb{R}$; $R=\{y \in \mathbb{R} \mid y \ge 3 \}$
        b.  $D=\mathbb{R}$; $R=\{y \in \mathbb{R} \mid y \ge 3 \}$
        c.  $D=\mathbb{R}$; $R=\{y \in \mathbb{R} \mid y \ge 11 \}$

    8.  <!-- -->

        a.  $P(0)=100$ psi; $P(2)=62.5$ psi
        b.  The pressure is the lowest at $4$ minutes. The minimum pressure is $50$ psi.
        c.  The compressor reaches a pressure of $250$ psi at $12$ minutes.
        d.  $D=\{t \in \mathbb{R} \mid 0 \le t \le 12 \}$
        e.  $R= \{y \in \mathbb{R} \mid 50 \le y \le 250 \}$
        f.  ![Part of a parabola that opens upwards with end points (0, 100) and (12, 250) and vertex (4, 50).](../../../assets/cemc/introduction-to-functions/470fbab6-Q8f.svg)

    9.  <!-- -->

        a.  $D=\{ x \in \mathbb{R} \mid x \ge 0 \}$
        b.  $D=\{ x \in \mathbb{R} \mid x \ge 5 \}$
        c.  $D=\{ x \in \mathbb{R} \mid x \le 1 \text{ or }x \ge 5 \}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The domain is the list of all inputs, or $x$-values, of the function. Therefore, $D=\{-2,~3,~8,~12 \}$.

            The range is the list of all outputs, or $y$-values, of the function. Therefore, $R=\{3,~4,~5,~6 \}$.

        b.  The domain is the list of all inputs, or $x$-values, of the function. Therefore, $D=\{1,~4,~7,~9,~16 \}$.

            The range is the list of all outputs, or $y$-values, of the function. Therefore, $R=\{-4,~-3,~5,~11 \}$.

        c.  The domain is the list of all inputs, or $x$-values, of the function. Therefore, $D=\{-2,~-1,~0,~1,~2 \}$.

            The range is the list of all outputs, or $y$-values, of the function. Therefore, $R=\{0,~1,~3 \}$.

        d.  The function is defined for all real $x$ greater than $-3$ (recall that the open circle at $(-3,0)$ indicates that that point is not part of the function). Therefore, $D=\{x \in \mathbb{R} \mid x \gt -3 \}$.

            The function takes as outputs all real $y$ less than $4$. Therefore, $R=\{y \in \mathbb{R} \mid y \lt 4 \}$.

        e.  The function is defined for all real $x$ from $-2$ to $4$, inclusive. Therefore, $D=\{x \in \mathbb{R} \mid -2 \le x \lt 4 \}$.

            The function takes as outputs all real $y$ between $-2$ and $6$, inclusive. Therefore, $R=\{y \in \mathbb{R} \mid -2 \le y \le 6\}$.

        f.  The function is defined for all real $x$ from $-3$ to $3$, including $-3$ but excluding $3$. Therefore, $D=\{x \in \mathbb{R} \mid -3 \le x \lt 3 \}$.

            The function takes as outputs only two $y$-values: $-3$ and $2$. Therefore, $R=\{-3,~2\}$.

    3.  There is no solution provided for this question.

    4.  Here is the graph of $y=f(x)=-x+2$:

        ![](../../../assets/cemc/introduction-to-functions/256455ca-Q4-1.svg)

        <!-- -->

        a.  If the domain of this function is $\mathbb{R}$, the function takes as ouputs all real $y$. Therefore, the range is $\mathbb{R}$.

        b.  The set $\mathbb{W}$ is $\mathbb {W} = \{0,~1,~2,~,~3,\ldots \}$. Evaluating the function at the first several points in the domain yields $2, ~1, ~0, -1, \ldots$ Since the function is linear, this pattern continues. Therefore, the range is $R=\{2,~1,~0,-1,\ldots \}$. Equivalently, we could write this as $R=\{y \in \mathbb{Z} \mid y \le 2 \}$ or $R= \{y \in \mathbb{Z} \mid y \lt 3 \}$.

        c.  If the domain is restricted to $\{x \in \mathbb{R} \mid x \lt -1\}$, the graph of the function is:

            ![](../../../assets/cemc/introduction-to-functions/c6e69127-Q4-2.svg)

            Therefore, the range is $R=\{y \in \mathbb{R} \mid y \gt 3 \}$.

        d.  If the range of the function is $\{y \in \mathbb{R} \mid y \le 4\}$, the graph of the function is:

            ![](../../../assets/cemc/introduction-to-functions/73e1658f-Q4-3.svg)

            Therefore, the domain is $D=\{x \in \mathbb{R} \mid x \ge -2 \}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  <!-- -->

            i.  Factoring yields

                $\begin{aligned} f(x)&=x^2+10x+16\\ &= (x+2)(x+8) \end{aligned}$

                Thus:

                <!-- -->

                -   The zeros are $-2$ and $-8$.
                -   The axis of symmetry, which is halfway between the zeros, is $x=-5$.
                -   The $y$-coordinate of the vertex is $f(-5)=(-5+2)(-5+8)=-9$.

                Therefore, the vertex is $(-5,-9)$.

            ii. Completing the square yields:

                $\begin{aligned} f(x) &= x^2+10x+16\\ &= x^2+10x+25-25+16\\ &= (x+5)^2-9 \end{aligned}$

                Therefore, the vertex is $(-5,-9)$.

            iii. Using the vertex formula:

                $\begin{aligned} x_\text{vertex} &= \dfrac{-b}{2a}\\ &= \dfrac{-10}{2(1)}\\ &= -5 \end{aligned}$

                The $y$-coordinate of the vertex is $f(-5)=(-5)^2 + 10(-5) + 16 = -9$.

                Therefore, the vertex is $(-5,-9)$.

            iv. Partial factoring yields:

                $\begin{aligned} f(x) &= x^2+10x+16\\ &= x(x+10)+16 \end{aligned}$

                Thus, a pair of symmetric points on the parabola is $(0,16)$ and $(-10,16)$.

                The axis of symmetry is halfway between these points, at $x=-5$.

                The $y$-coordinate of the vertex is $f(-5)=(-5)^2 + 10(-5) + 16 = -9$.

                Therefore, the vertex is $(-5,-9)$.

        b.  The graph of $y=f(x)=x^2+10x+16$ is a parabola opening up with vertex $(-5,-9)$. Therefore, the range is $\{y \in \mathbb{R} \mid y \ge -9 \}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Substituting $t=0$ and $t =2$:

            $\begin{aligned} P(t)&=\dfrac{25}8t^2-25t+100\\ P(0) &= \dfrac{25}8(0)^2-25(0)+100\\ &= 100\\ \end{aligned}$

            and

            $\begin{aligned} P(t)&=\dfrac{25}8t^2-25t+100\\ P(2) &= \dfrac{25}8(2)^2-25(2)+100\\ &= 62.5\\ \end{aligned}$

            Therefore, $P(0)=100$ psi and $P(2)=62.5$ psi.

        b.  The graph of $P(t)=\dfrac{25}8t^2-25t+100$ is a parabola opening up. The lowest pressure occurs at the vertex, provided the vertex is part of the domain.

            Using the vertex formula:

            $\begin{aligned} x_\text{vertex} &= \dfrac{-b}{2a}\\ &= \dfrac{25}{2(25/8)}\\ &= \dfrac{25}{(25/4)}\\ &= 4 \end{aligned}$

            The air pressure is at its minimum after the compressor has run for $4$ minutes.

            We know that the vertex is part of the domain since the problem indicates that $P(t)$ describes the pressure from $t=0$ until the compressor stops running. From $t=0$ until $t=4$, the compressor is being used so that the air pressure inside the compressor decreases. After $t=4$, the compressor repressurizes.

            The minimum pressure is $P(4)$:

            $\begin{aligned} P(t)&=\dfrac{25}8t^2-25t+100\\ P(4) &= \dfrac{25}8(4)^2-25(4)+100\\ &= 50\\ \end{aligned}$

            The minimum pressure is $50$ psi.

        c.  Since the vertex is $(4,50)$ and since $a=\dfrac{25}{8}$, the vertex form of $P(t)$ is $P(t)=\dfrac{25}{8}(t-4)^2+50$.

            To determine when the pressure is $250$ psi, we determine $t$ such that $P(t)=250$.

            $\begin{aligned} P(t)&=250\\ \dfrac{25}{8}(t-4)^2+50 &= 250\\ \dfrac{25}{8}(t-4)^2&= 200\\ (t-4)^2 &= 200 \times \dfrac{8}{25}\\ (t-4)^2 &= 64 \end{aligned}$

            There are two solutions to this equation:

            $\begin{aligned} t-4 &= 8\\ t &= 12 \end{aligned}$

            or

            $\begin{aligned} t-4 &= -8\\ t &= -4 \end{aligned}$

            Since $t \ge 0$, the only solution is $t=12$.

            Therefore, the compressor reaches a pressure of $250$ psi at $12$ minutes.

        d.  The compressor runs from $t=0$ until it reaches a pressure of $250$ psi. Therefore, the compressor runs from $t=0$ to $t=12$ so that the domain is $\{t \in \mathbb{R} \mid 0 \le t \le 12 \}$.

        e.  Since the vertex is included in the domain, and since $P(12) \gt P(0)$, the range is $\{y \in \mathbb{R} \mid 50 \le y \le 250 \}$.

        f.  We have determined the following about this function:

            <!-- -->

            -   The domain is $\{t \in \mathbb{R} \mid 0 \le t \le 12 \}$.
            -   $P(0)=100$.
            -   $P(12)=250$.
            -   The vertex is $(4,50)$.

            Therefore, the graph is:

            ![Part of a parabola that opens upwards with end points (0, 100) and (12, 250) and vertex (4, 50).](../../../assets/cemc/introduction-to-functions/470fbab6-Q8f.svg)

    9.  There is no solution provided for this question.
