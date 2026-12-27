---
title: "Composition of Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/38/assignments/303"
course: "Advanced Functions and Pre-Calculus"
---

# Composition of Functions

## Lesson Part 1

### Introduction

Consider a situation where a hybrid car consumes at a rate of $5.2$ L per $100$ km, and gas sells at $\$ 1.35$ per litre.

If $x$ is the number of kilometers driven, $C$ is the cost of the gas in dollars, and $n$ is the number of litres, then:

<!-- -->

-   The cost in dollars for $n$ litres of fuel is given by $C(n) = 1.35n$. (This is found by multiplying the cost per litre by the number of litres.)
-   The number of litres required to drive $x$ kilometres is $n(x) = \dfrac{5.2x}{100} = 0.052x$. (This is found by multiplying the litres per kilometre by the number of kilometres.)
-   The cost of the fuel to travel $x$ kilometres depends on the number of litres required. Thus, the cost of the fuel as a function of the distance travelled is given by $C(n(x))$.

Thus, the cost of the fuel as a function of the distance travelled is given by $C(n(x))$.

$$
\begin{align*} C(n(x)) & = C(0.052x)\\ & = 1.35(0.052x)\\ C(x) & = 0.0702x \end{align*}
$$

Thus, $C(x) = 0.0702x$.

This situation demonstrates another way in which functions can be combined, a process referred to as the composition of functions.

Consider a function, $g(x)$.

![A chart which shows the domain of the function g at x.](../../../assets/cemc/advanced-functions-and-pre-calculus/7f114907-comp_functions_1.png)

When the output of one function is used as the input for another function, the resulting function is called a composite of the two functions.

![A chart that shows g of x as input for a function f.](../../../assets/cemc/advanced-functions-and-pre-calculus/48eb95eb-comp_functions_2.png)

The function, $f$ composed with $g$, is denoted by

$$
\left(f\circ g\right)(x)
$$

Think of the open circle as “of.” This composition is defined by $\left(f\circ g\right)(x)=f(g(x))$ using function notation. This can also be read as “$f$ at $g$ at $x$.” Some might even say “$f$ of $g$ of $x$.”

The function $f \circ g$ is obtained by substituting $g(x)$ for all occurrences of $x$ in $f(x)$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/92db0251-comp_functions_3.png)

The domain of $\left(f \circ g\right)(x)$ is the set of all values of $x$ in the domain of $g$ that produce an output, $g(x)$, which is a value in the domain of $f$. Take a moment now to study the diagram shown here that illustrates the relationship between the domains of $f$, $g$, and $f \circ g$. We will discuss this in more detail later.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/9ddef698-comp_functions_4.png)

#### In This Module

The concept of composite functions was introduced earlier in the first unit of study, Functions: Transformations and Properties. In this module, we will:

<!-- -->

-   expand our understanding of composite functions, combining a variety of functions studied in this course,
-   determine the composition of two functions numerically, algebraically and graphically,
-   identify when the value of a composite function exists by identifying its domain, and
-   look at ways of expressing a given function as a composition of two or more functions.

### Examples

#### Example 1

In our first example, we are given two functions, $f(x)$ and $g(x)$, defined only by a table of values. Remember, a function can be defined in many ways: by ordered pairs, a table, an equation, or a graph, to name a few.

| $x$ | $f(x)$ | $g(x)$ |
| --- | --- | --- |
| $1$ | $5$ | $6$ |
| $2$ | $3$ | $5$ |
| $3$ | $1$ | $4$ |
| $4$ | $3$ | $3$ |
| $5$ | $5$ | $2$ |

#### Example 1—Part A

Given the table of values for $f(x)$ and $g(x)$, find $(g \circ f)(3)$.

??? success "Solution"

    In the first part of the question, we must find the value of $(g \circ f)(x)$ when $x=3$. This “g of f” notation can sometimes be confusing. It may be helpful to convert to the function notation, $g(f(3))$. Notice that the order of the functions does not change.

    Now, we want to find $g(f(3))$ so we start with $f(3)$. From the table, we know that $f(3) = 1$, so we must find $g(1)$:

    $$
    \begin{align*} (g \circ f)(3) & g(f(3))\\ & = g(1)\\ & = 6 \end{align*}
    $$

    Again from the table, we see that $g(1)=6$. So $(g \circ f)(3)=6$. It's that simple. Now, try the next two.

#### Example 1—Part B

Given the table of values for $f(x)$ and $g(x)$, find $f(g(2))$.

??? success "Solution"

    Since $g(2) = 5$,

    $$
    \begin{align*} \left(f \circ g\right)(2) & = f\left(g(2)\right)\\ & = f(5)\\ & = 5 \end{align*}
    $$

#### Example 1—Part C

Given the table of values for $f(x)$ and $g(x)$, find $\left(f \circ f\right)(4)$.

??? success "Solution"

    Since $f(4) = 3$,

    $$
    \begin{align*} \left(f \circ f\right)(4) & = f\left(f(4)\right)\\ & = f(3)\\ & = 1 \end{align*}
    $$

    Take a look at these solutions. How did you do? Notice that a function can be composed with itself. We found $\left(f \circ f\right)(4)$. Check these solutions out before proceeding.

    Now before leaving this example, consider $f(g(1))$.

    Recall the table of values for $f(x)$ and $g(x)$.

    | $x$ | $f(x)$ | $g(x)$ |
    | --- | --- | --- |
    | $1$ | $5$ | $6$ |
    | $2$ | $3$ | $5$ |
    | $3$ | $1$ | $4$ |
    | $4$ | $3$ | $3$ |
    | $5$ | $5$ | $2$ |

    Since $g(1) = 6$, then $f(g(1)) = f(6)$. However, $f$ is not defined when $x = 6$. That is, $x = 6$ is not in the domain of $f$. Thus, $f(g(1))$ is not defined. We can therefore conclude that $x = 1$ is not in the domain of the composite function, $f \circ g$.

    **Recall:** The domain of $\left(f \circ g\right)(x)$ is the set of all values of $x$ in the domain of $g$ that produce an output, $g(x)$, which is in the domain of $f$.

    The domain of $\left(f \circ g\right)(x)$ is $\left\{ 2, 3, 4, 5 \right\}$. Each of these values of $x$ produce a value for $g(x)$ that is in the domain of $f$. Take a moment now to study the table to confirm this fact.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Examples

#### Example 2—Part A

Given $f(x) = 4 - x^2$ and $g(x) = \sqrt{x}$, evaluate $f(g(5))$ and $g(f(-1))$.

??? success "Solution"

    One way to determine the value of a composite function for a specific value of $x$ is to first determine the value of the inner function. For example, to evaluate $f(g(5))$, we first find $g(5)$.

    Since $g(x) = \sqrt{x}$, $g(5) = \sqrt{5}$.

    So,

    $$
    \begin{align*} f(g(5)) & = f(\sqrt{5})\\ & = 4 - \left(\sqrt{5}\right)^2\\ & = 4 - 5\\ & = -1 \end{align*}
    $$

    To evaluate $g(f(-1))$, first find $f(-1)$.

    $$
    \begin{align*} f(-1) & = 4 - (-1)^2\\ & = 3 \end{align*}
    $$

    So,

    $$
    \begin{align*} g(f(-1)) & = g(3)\\ & = \sqrt{3} \end{align*}
    $$

    Another way to evaluate these expressions is to first determine the general expression for the composite function, then substitute in the specific value for $x$. We will demonstrate this after determining $f(g(x))$ and $g(f(x))$ in the next part.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2—Part B

Given $f(x) = 4 - x^2$ and $g(x) = \sqrt{x}$, determine $f(g(x))$ and $g(f(x))$.

??? success "Solution"

    To determine the expressions for these composite functions, we carry out the necessary substitutions based on our understanding of function notation.

    Consider $f(g(x))$. Since $g(x) = \sqrt{x}$, then we simply replace $g(x)$ in the brackets with $\sqrt{x}$, giving us

    $$
    f({\color{BrickRed}g(x)}) = f\left(\sqrt{x}\right)
    $$

    We must now replace the $x$ in $f$ with $\sqrt{x}$, giving us

    $$
    f(g(x)) = 4 - \left(\sqrt{x}\right)^2
    $$

    It is important to note that $\left(\sqrt{x}\right)^2$ is equivalent to $x$ when $x \geq 0$. Thus, to simplify this expression to $4-x$, we must place a restriction on $x$. We can do so since the inner function, $g(x)$, is not defined for $x \ \lt 0$. Thus, the composite, $f(g(x))$ is not defined for $x \lt 0$:

    $$
    f(g(x)) = 4 - x, \ x \geq 0
    $$

    To determine the expression for $g(f(x))$, we must substitute the expression for $f(x)$ into $g$. Since $f(x) = 4 - x^2$, then

    $$
    \begin{align*} g({\color{BrickRed}f(x)}) & = g(4 - x^2)\\ & = \sqrt{4 - x^2} \end{align*}
    $$

    **Note:** In the case of $f(g(x))$, the restrictions on $x$, included with the simplified equation of the function, must be present to accurately define the function in simplified form.

    Any restrictions on $x$ for $g(f(x))$ are evident from the equation, so they do not necessarily need to be stated with the equation.

    Now that we have the equation of $f(g(x))$ and $g(f(x))$, we can confirm the values of $f(g(5))$ and $g(f(-1))$ found in part A.

    Finding the general expression for the composition function first before evaluating is more efficient when you are required to evaluate the function for more than one value of $x$, but it is a method nonetheless, and it does confirm our findings in part A.

    $$
    \begin{align*} f(g(x)) & = 4 - x, \ x \geq 0\\ f(g(5)) & = 4 - 5\\ & = -1 \end{align*}
    $$

    $$
    \begin{align*} g(f(x)) & = \sqrt{4 - x^2}, \ -2 \leq x \leq 2\\ g(f(-1)) & = \sqrt{4 - (-1)^2}\\ & = \sqrt{3} \end{align*}
    $$

#### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2—Part C

Given $f(x) = 4 - x^2$ and $g(x) = \sqrt{x}$, state the domain and range of $f$ and $g$. Use this information to determine the domain of $f \circ g$ and $g \circ f$.

??? success "Solution"

    To identify the domain and range of $f$ and $g$, it may be helpful to visualize the graphs of the functions, as these are familiar to us.

    Consider $f(x) = 4 - x^2$ or $f(x) = -x^2 + 4$. The graph is a quadratic function opening downward with a vertex of $(0, 4)$.

    The domain of $f$ is $\left\{x \mid x \in \mathbb{R} \right\}$.

    The range of $f$ is $\left\{ y \mid y \leq 4, y \in \mathbb{R} \right\}$.

    ![Graph of f.](../../../assets/cemc/advanced-functions-and-pre-calculus/e477fd3e-ex2_1.png)

    Consider $g(x) = \sqrt{x}$.

    The domain of $g$ is $\left\{ x \mid x \geq 0 \in \mathbb{R} \right\}$.

    The range of $g$ is $\left\{y \mid y \geq 0, y \in \mathbb{R} \right\}$.

    ![Graph of f and g.](../../../assets/cemc/advanced-functions-and-pre-calculus/e12c7e55-ex2_2.png)

    Now, the domain of $f \circ g$ is the set of all values, $x$, in the domain of $g$ that produce an output, $g(x)$, which is in the domain of $f$.

    So, the domain of $f \circ g$ is $\left\{x \mid x \geq 0, x \in \mathbb{R} \right\}$ (which is the domain of $g$). There are no additional restrictions, since the domain of $f$ is all real numbers.

    Recall, $f(g(x)) = 4 - \left(\sqrt{x}\right)^2$ which simplifies to $f(g(x)) = 4 - x, x \geq 0$.

    In this situation, the restrictions on $x$, included in the simplified equation of the function, must be present to accurately define the function in simplified form.

    It is important to keep in mind the domain of a composite function when working with its equation.

    The domain of $g \circ f$ is the set of all values, $x$, in the domain of $f$ that produce an output, $f(x)$, which is in the domain of $g$.

    The domain of $f$ is the set of real numbers.

    However, for the output, $f(x)$, to be in the domain of $g$, then $f(x) \geq 0$.

    We can see by the graph of $y=f(x)$ that $f(x) \geq 0$ when $x \geq -2$ and $x \leq 2$. Thus, the domain of $g \circ f$ is $\left\{x \mid -2 \leq x \leq 2, x \in \mathbb{R} \right\}$.

    From the equation of the function, $g(f(x)) = \sqrt{4 - x^2}$, the domain can be determined by solving $4 - x^2 \geq 0$ algebraically or graphically.

#### Example 2—Part D

Given $f(x) = 4 - x^2$ and $g(x) = \sqrt{x}$, sketch the graph of $f \circ g$ and $g \circ f$ and state the range of each function.

??? success "Solution"

    It is easiest to sketch the graph of $\left(f \circ g\right)(x)$ from its simplified equation:

    $$
    \left(f \circ g\right)(x) = 4 - x, \ x \geq 0
    $$

    The graph of $f \circ g$ is a line with a slope of $-1$ that begins at the $y$-intercept $(0,4)$ and continues to the right since $x \geq 0$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/cdcf30e0-fgx_1.png)

    Recall that $(g \circ f)(x) = \sqrt{4 - x^2}$. You may be less familiar with the graph of this function but due to the nature of this function, we can build its graph from the graph of the inner function:

    $$
    f(x) = 4 - x^2
    $$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/c4d3776d-fgx_2.png)

    To obtain points on the graph of $g \circ f$, we can take the square root of the $y$-coordinates of points on $f$ over the interval $-2 \leq x \leq 2$, since $g(f(x)) = \sqrt{f(x)}$.

    Points where the $y$-coordinate is $0$ or $1$ are invariant (or unchanged). This is because $\sqrt{0}=0$ and $\sqrt{1}=1$.

    ![Graph of f and f of g with points where the y value is 1 and 0.](../../../assets/cemc/advanced-functions-and-pre-calculus/c90e2d67-fgx_3.png)

    The vertex of $f$, $(0,4)$, corresponds to $(0,2)$ on $g \circ f$.

    ![Graph of f and f of g with point 0 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/05185e22-fgx_4.png)

    Using these five points (i.e., $(-2,0)$, $(-\sqrt{3},1)$, $(0,4)$, $(\sqrt{3},1)$, and $(2,0)$) we can sketch the graph of this composite function.

    ![Graph of g of f.](../../../assets/cemc/advanced-functions-and-pre-calculus/dc51611a-fgx_5.png)

    The graph of $g \circ f$ is a semi-cricle with a centre at the origin and a radius of $2$.

    $$
    \begin{align*} y = \sqrt{4 - x^2} \implies & y^2 = 4 - x^2 \\ & x^2 + y^2 = 4 \end{align*}
    $$

    where $-2 \leq x \leq 2$, $0 \leq y \leq 2$.

    The squaring of both sides of the equation results in the equation of a full circle. Keep in mind that there are restrictions on $y$ from the original equation (i.e., $0 \leq y \leq 2$). So, $g \circ f$ is the upper half of the circle.

    From the graphs of these composite functions, we can identify the range of $\left(f \circ g\right)(x) = 4 - x, \ x \geq 0$ as

    $$
    \left\{ y \mid y \leq 4, y \in \mathbb{R} \right\}
    $$

    The range of $(g \circ f)(x) = \sqrt{4 - x^2}, \ -2 \leq x \leq 2$ is

    $$
    \left\{ y \mid 0 \leq y \leq 2, \ y \in \mathbb{R} \right\}
    $$

    We can see both algebraically and graphically that

    $$
    \left(f \circ g\right)(x) \neq \left(g \circ f\right)(x)
    $$

    These composite functions are very different. This statement is true for most functions $f$ and $g$. In general, the composition of functions is not commutative.

    One might ask: Are there functions, $f$ and $g$, such that $\left(f \circ g\right)(x) = \left(g \circ f\right)(x)$?

    Here is an example of two simple functions: $f(x) = -x$ and $g(x) = \dfrac{1}{x} , x \neq 0$.

    Taking $(f\circ g)(x)$ and $(g\circ f)(x)$, we have

    $$
    \begin{align*}f(g(x)) & = f\left(\dfrac{1}{x}\right) \\ & = -\dfrac{1}{x} , x \neq 0 \end{align*}
    $$

    Note that $0$ is not in the domain of $g$.

    $$
    \begin{align*} g(f(x)) & = g(-x) \\ & = \dfrac{1}{-x}\\ & = -\dfrac{1}{x} , x \neq 0 \end{align*}
    $$

    Note that $f(0)$ is not in the domain of $g$.

    In this example, $(f\circ g)(x)=(g\circ f)(x)=-\dfrac{1}{x}$ and their domains are the same (i.e., $x\neq 0$). So these composite functions are equal. Can you think of any others?

## Lesson Part 3

### Examples

#### Example 3

For $f(x) = \dfrac{x}{x+2}$, show that $f\left(f^{-1}(x)\right) = f^{-1}\left(f(x)\right)$ for all values of $x$ in the domain of $f$ and $f^{-1}$.

??? success "Solution"

    First, note that the domain of $f(x) = \dfrac{x}{x+2}$ is $\left\{ x \mid x \neq -2, x \in \mathbb{R} \right\}$.

    To find $f^{-1}$, we interchange the $x$ and $y$ in the equation of $f$ and solve for $y$.

    $$
    \begin{align*} x & = \dfrac{y}{y+2}, \ y \neq 2\\ x(y+2)& = y\\ xy + 2x & = y\\ xy - y & = -2x\\ y(x-1) & = -2x\\ y & = \dfrac{-2x}{x - 1}, \ x \neq 1 \end{align*}
    $$

    Thus, $f^{-1}(x) = \dfrac{-2x}{x - 1}, \ x \neq 1$.

    We now have both the equation and domain for $f(x)$ and $f^{-1}(x)$:

    $$
    \begin{align*} f(x) & = \dfrac{x}{x+2}, \ x \neq -2\\ f^{-1}(x) & = \dfrac{-2x}{x-1}, \ x \neq 1 \end{align*}
    $$

    We determine $f(f^{-1}(x))$ by substituting the expression for f^{-1}(x) in for every occurrence of $x$ in the expression for $f(x)$:

    $$
    \begin{align*} f\left(f^{-1}(x)\right) & = f\left({\color{BrickRed}\dfrac{-2x}{x-1}}\right)\\ & = \dfrac{\color{BrickRed}\frac{-2x}{x-1}}{{\color{BrickRed}\frac{-2x}{x-1}} + 2} \end{align*}
    $$

    Before simplifying this expression, consider the domain of $f \circ f^{-1}$.

    First, $x$ must be in the domain of $f^{-1}$, so $x \neq 1$.

    Furthermore, $f^{-1}(x)$ must be in the domain of $f$, so $\dfrac{-2x}{x-1} \neq -2$.

    Notice that if $\dfrac{-2x}{x-1} = -2$, then $-2x = -2x + 2$, so $0x = 2$. No value of $x$ satisfies this equation, so, in fact, $f\left(f^{-1}(x)\right)$ is defined for all real $x$, $x \neq 1$.

    Now, we simplify $f\left(f^{-1}(x)\right)$. One way to do this is to multiply the numerator and denominator of this expression by $x-1$, which we can do since $x \neq 1$:

    $$
    \begin{align*} f\left(f^{-1}(x)\right) & = \left(\dfrac{\frac{-2x}{x-1}}{\frac{-2x}{x-1}+2}\right)\left(\dfrac{\color{BrickRed}x - 1}{\color{BrickRed}x - 1}\right)\\ & = \dfrac{\left(\frac{-2x}{x-1}\right)({\color{BrickRed}x-1})}{\frac{-2x}{x-1}({\color{BrickRed}x-1}) + 2({\color{BrickRed}x-1})}\\ & = \dfrac{-2x}{-2x + 2(x-1)}\\ & = \dfrac{-2x}{-2}\\ & = x \end{align*}
    $$

    Therefore, $f\left(f^{-1}(x)\right) = x$ for all values of $x$ in the domain of $f^{-1}(x)$; that is, $f(f^{-1}(x)) = x, \ x \neq 1$.

    Next, using $f(x) = \dfrac{x}{x+2}, \ x \neq -2$ and $f^{-1}(x) = \dfrac{-2x}{x-1}, \ x \neq 1$, find $f^{-1}\left(f(x)\right)$.

    Using $f(x) = \dfrac{x}{x+2}$, $x \neq -2$, $f^{-1}(x) = \dfrac{-2x}{x-1}$, $x \neq 1$, and a similar approach, we have

    $$
    \begin{align*} f^{-1}\left(f(x)\right) & = f^{-1}\left({\color{BrickRed}\dfrac{x}{x+2}}\right)\\ & = \dfrac{-2\left({\color{BrickRed}\frac{x}{x+2}}\right)}{\left({\color{BrickRed}\frac{x}{x+2}}\right) - 1}\\ \end{align*}
    $$

    Considering the domain of $f^{-1} \circ f$, $x$ must be in the domain of $f$, so $x \neq -2$, and $f(x)$ must be in the domain of $f^{-1}$, so $\dfrac{x}{x+2} \neq 1$.

    If $\dfrac{x}{x+2} = 1$, then $x = x+ 2$, so $0x = 2$. No value of $x$ satisfies this equation, so $f^{-1}\left(f(x)\right)$ is defined for all real $x, \ x \neq -2$.

    $$
    \begin{align*} f^{-1}\left(f(x)\right) & = \left(\dfrac{\frac{-2x}{x+2}}{\frac{x}{x+2} - 1}\right)\left(\dfrac{\color{BrickRed}x+2}{\color{BrickRed}x+2}\right)\\ & = \dfrac{\left(\dfrac{-2x}{x+2}\right)({\color{BrickRed}x + 2})}{\left(\frac{x}{x+2}\right)({\color{BrickRed}x + 2}) - 1({\color{BrickRed}x + 2})}\\ & = \dfrac{-2x}{x - (x + 2)}\\ & = \dfrac{-2x}{-2}\\ & = x \end{align*}
    $$

    Therefore, $f^{-1}\left(f(x)\right) = x, \ x \neq -2$.

    Take a moment now to study the second part of this solution to verify your work.

    We have shown that $f\left(f^{-1}(x)\right) = x, \ x \neq 1$ and $f^{-1}\left(f(x)\right) = x, \ x \neq -2$.

    Since the inverse of a function undoes what a function does, it seems logical that both $\left(f \circ f^{-1}\right)(x)$ and $\left(f^{-1} \circ f\right)(x)$ will produce an output value identical to the input value.

    The composition of inverse functions creates the identity function; the function $g(x)=x$ that maps a number onto itself.

    Thus, $f\left(f^{-1}(x)\right) = f^{-1}\left(f(x)\right)$ when $x \neq - 2, 1$.

    That is, $f\left(f^{-1}(x)\right) = f^{-1}\left(f(x)\right)$ for all values in the domain of $f$ and $f^{-1}$.

    Although the proof is beyond the scope of this course, the following statements hold true for any function $f(x)$ as long as $f^{-1}(x)$ exists. In general, for any function $f$ with inverse function $f^{-1}(x)$,

    <!-- -->

    -   $f\left(f^{-1}(x)\right) = x$ for values of $x$ in the domain of $f^{-1}(x)$,
    -   $f^{-1}\left(f(x)\right) = x$ for values of $x$ in the domain of $f(x)$, and
    -   $f\left(f^{-1}(x)\right) = f^{-1}\left(f(x)\right)$ for values of $x$ in the domain of $f(x)$ and $f^{-1}(x)$.

## Lesson Part 4

### Examples

In some situations, it may be necessary to carry out the reverse process of composition. We may need to decompose a given function. The process of functional decomposition requires us to find two or more component functions, such that the composition of these functions results in the given function. In our next example, we are asked to express each function as a composition of two or more functions and to verify our choice.

#### Example 4—Part A

Express the following function as a composition of two or more functions. Verify your choice of functions.

$$
f(x) = 2^{3x - 1}
$$

??? success "Solution"

    When evaluating $f$ for some value of $x$, we would begin by determining the value of the exponent $3x - 1$. This suggests that $3x - 1$ is a possible inner function.

    If $p(x) = 3x - 1$ and $q(x) = 2^{x}$, then

    $$
    \begin{align*} q({\color{BrickRed}p(x)}) & = q({\color{BrickRed}3x - 1})\\ & = 2^{\color{BrickRed}3x - 1} \end{align*}
    $$

    Thus, $f(x) = (q \circ p)(x)$ when $p(x) = 3x - 1$ and $q(x) = 2^x$. It doesn't matter what letters are used to name these component functions. We must avoid $f$ and $g$, as these are used to define the given functions.

    An alternate solution to this same question has $p(x) = 3x$. Since the value of $3x$ is determined first before subtracting $1$, this requires that $q(x) = 2^{x - 1}$. Again, $q(p(x))$ results in the given function, $f$:

    $$
    \begin{align*} q({\color{NavyBlue}p(x)}) & = q({\color{NavyBlue}3x})\\ & = 2^{{\color{NavyBlue}3x} - 1} \end{align*}
    $$

    Thus, $f(x) = (q \circ p)(x)$ when $p(x) = 3x$ and $q(x) = 2^{x-1}$.

    There is often more than one approach to decomposing a more complicated function, some more obvious than others. Now, decompose the second function, $g(x)$.

#### Example 4—Part B

Express the following function as a composition of two or more functions. Verify your choice of functions.

$$
g(x) = \dfrac{3}{2\sin(x) - 1}
$$

**Part B: Approach 1**

We could identify $p(x) = 2\sin(x) - 1$ as the inner function, which would need to be plugged into $q(x) = \dfrac{3}{x}$:

$$
\begin{align*} q(p(x)) & = q({\color{BrickRed}2\sin(x) - 1})\\ & = \dfrac{3}{\color{BrickRed}2\sin(x) - 1} \end{align*}
$$

Thus, $g(x) = (q \circ p)(x)$ when $p(x) = 2\sin(x) - 1$ and $q(x) = \dfrac{3}{x}$.

**Part B: Approach 2**

The second approach identifies $p(x) = \sin(x)$ as the inner function. In this case, the outer function must be $q(x) = \dfrac{3}{2x-1}$ so the composition of the two results in $g(x)$:

$$
\begin{align*} q({\color{BrickRed}p(x)}) & = q({\color{BrickRed}\sin(x)})\\ & = \dfrac{3}{2{\color{BrickRed}\sin(x)} - 1} \end{align*}
$$

If $p(x) = \sin(x)$ and $q(x) = \dfrac{3}{2x-1}$, then

Thus, $g(x) = (q \circ p)(x)$ when $p(x) = \sin(x)$ and $q(x) = \dfrac{3}{2x-1}$.

**Part B: Approach 3**

We can express $g(x) = \dfrac{3}{2\sin(x) - 1}$ as the composition of three functions.

For example, if $p(x) = \sin(x)$, $q(x) = 2x - 1$, and $r(x) = \dfrac{3}{x}$, then

$$
\begin{align*} r(q({\color{BrickRed}p(x)})) & = r(q({\color{BrickRed}\sin(x)})), & \text{where } q({\color{BrickRed}\sin(x)}) = 2{\color{BrickRed}\sin(x)} - 1\\ & = r({\color{NavyBlue}2\sin(x) - 1})\\ & = \dfrac{3}{{\color{NavyBlue}2\sin(x) - 1}} \end{align*}
$$

Thus, $g(x) = (r \circ q \circ p)(x)$ when $p(x) = \sin(x)$, $q(x) = 2x - 1$, and $r(x) = \dfrac{3}{x}$.

Are there any other possible combinations? You may wish to explore this further. Identifying a composite function and being able to decompose it will come in handy in the future when differentiating certain functions, a process that is the root of calculus.

## Lesson Part 5

### Examples

#### Example 5

A variety of skills are needed to solve this next problem involving composite functions.

Find all possible functions $f$ such that $f(x) = ax + b$ and $f\left(f\left(f(x)\right)\right) = bx - a^2$ with $a \neq 0$, $b \neq 0$, $a$, $b \in \mathbb{R}$.

You may wish to try this question on your own before proceeding.

??? success "Solution"

    First, using the appropriate substitutions, determine the function $f\left(f\left(f(x)\right)\right)$ given that $f(x) = ax + b$:

    $$
    \begin{align*} f\left(f\left({\color{BrickRed}f(x)}\right)\right) & = f\left(f\left({\color{BrickRed}ax+b}\right)\right)\\ & = f\left(a({\color{BrickRed}ax + b})+b\right)\\ & = f\left({\color{NavyBlue}a^{2}x + ab + b}\right)\\ & = a\left({\color{NavyBlue}a^{2}x + ab + b}\right) + b\\ & = a^{3}x + a^{2}b + ab + b \end{align*}
    $$

    We have ${\color{NavyBlue}f\left(f\left(f(x)\right)\right) = a^{3}x + a^{2}b + ab + b}$ and ${\color{Mulberry}f\left(f\left(f(x)\right)\right) = bx - a^{2}}$ (from the conditions of the question), $a$, $b \neq 0$, $a$, $b \in \mathbb{R}$, so

    $$
    {\color{NavyBlue}a^{3}x + a^{2}b + ab + b} = {\color{Mulberry}bx - a^{2}}
    $$

    Since these polynomials are equal for all $x$, then their corresponding coefficients must be equal.

    Equating coefficients, we have

    $$
    a^{3} = b
    $$

    Equating constants, we have

    $$
    a^{2}b + ab + b = -a^{2}
    $$

    Now, we have two equations and two unknowns.

    Substituting $a^{3} = b$ into $a^{2}b + ab + b = -a^{2}$ and simplifying,

    $$
    \begin{align*} a^2(a^3) + a(a^3) + a^3 & = -a^2\\ a^5 + a^4 + a^3 + a^2 & = 0 \end{align*}
    $$

    This polynomial equation can be solved by factoring.

    $$
    \begin{align*} a^{5} + a^{4} + a^{3} + a^{2} & = 0\\ a^{2}({\color{BrickRed}a^{3} + a^{2} + a + 1}) & = 0 \end{align*}
    $$

    We now factor this corresponding cubic polynomial using the factor theorem. Using the factor theorem, if $P(a) = a^{3} + a^{2} + a + 1$ and $P(-1) = 0$, then $(a + 1)$ is a factor of $P(a)$. So,

    $$
    a^{2}({\color{BrickRed}a+1})({\color{BrickRed}a^{2} + \blacksquare a + 1}) = 0
    $$

    Expanding $(a + 1)(a^2 + 1)$ gives $a^{3} + a^{2} + a + 1$, which is exactly what we want. So no $a$ term is needed in the quadratic factor. Thus, the factored form of this equation is

    $$
    a^{2}(a+1)(a^2 + 1) = 0
    $$

    Alternatively, we can factor by grouping, which in this case is a more efficient method. Take some time now to review both these factoring methods to ensure your understanding.

    $$
    \begin{align*} a^5 + a^4 + a^3 + a^2 & = 0\\ a^4(a + 1) + a^2(a+1) & = 0\\ \left(a^4 + a^2\right)(a+1) & = 0\\ a^2\left(a^2 + 1\right)(a+1) & = 0 \end{align*}
    $$

    The solutions to the equation

    $$
    a^2(a+1)\left(a^2 + 1\right) = 0
    $$

    are $a = 0$ or $a = -1$. Note that $a^2 + 1 \neq 0$ for $a \in \mathbb{R}$.

    However, $a \neq 0$ (a condition stipulated in the question), so $a = -1$.

    Substituting $a = -1$ into $a^3 = b$, we get

    $$
    \begin{align*} b & = a^3\\ & = (-1)^3\\ & = -1 \end{align*}
    $$

    Therefore, the only possible function $f$, which satisfies the conditions, is $f(x) = -x - 1$.

### Summary

In this module, we examined the composition of functions numerically, algebraically, and graphically. We've discussed when a composite function is defined and identified some properties of these functions. Take a moment now and review the concepts covered in this lesson and summarised here.

![A chart which shows the domain of the composite function f at g at x.](../../../assets/cemc/advanced-functions-and-pre-calculus/9ddef698-comp_functions_4.png)

<!-- -->

-   The composition of functions applies one function to the result of another function. For two functions $f$ and $g$, applying $f$ to the output of $g$ results in the composite function defined by $\left(f \circ g\right)(x) = f\left(g(x)\right)$.

-   To determine $\left(f \circ g\right)(x)$, substitute the expression for $g(x)$ into $f(x)$, for every occurrence of $x$ in the expression for $f(x)$.

-   To determine $\left(f \circ g\right)(a)$, where $a \in \mathbb{R}$, substitute the value of $g(a)$ into $f(x)$ for $x$, or substitute $x = a$ into the expression for $\left(f \circ g\right)(x)$.

-   The domain of $\left(f \circ g\right)(x)$ is the set of all values, $x$, in the domain of $g$ that produce an output, $g(x)$, that lies in the domain of $f$.

-   Different approaches can be used to graph composite functions depending on the functions involved.

-   The decomposition of a function involves identifying two or more (often simpler) functions such that the composition of these functions results in the given function.

-   The composition of functions is generally not commutative. For most functions $f$ and $g$,

    $$
    \left(f \circ g\right)(x) \neq \left(g \circ f\right)(x)
    $$

-   For any function $f$ that has an inverse function $f^{-1}$,

    $$
    f\left(f^{-1}(x)\right) = f^{-1}\left(f(x)\right) = x
    $$

    for all values of $x$ in the domain of $f$ and $f^{-1}$.

## Exercises

1.  Given the graphs of $f(x), g(x)$ and $h(x)$, determine:

    ![Endpoints (-5,3),(5,3),semicircle opening up,vertext at (0,-2)](../../../assets/cemc/advanced-functions-and-pre-calculus/5af2866b-exercise1-1.png)

    ![Sinusoidal, passes through origin, amplitude of 4, period of 4](../../../assets/cemc/advanced-functions-and-pre-calculus/5056256a-exercise1-2.png)

    ![y=2x+6 for x less than or equal to 0; y=-2x + 6 for x greater than 0](../../../assets/cemc/advanced-functions-and-pre-calculus/063b3f3d-exercise1-3.png)

    <!-- -->

    a.  $f(3)$
    b.  $(h - f )(5)$
    c.  $(f \cdot h )(0)$
    d.  $h \big(g(1)\big)$
    e.  $(f \circ h)(-3)$
    f.  $(g \circ g)(3)$
    g.  $(f \circ h)(0)$
    h.  $h\Big(g \big(f(-5)\big)\Big)$
    i.  all $x$ such that $f\big( h(x) \big) = -2$

2.  Given $f(x) = \left( \dfrac{1}{3} \right)^{1 - x}$, $g(x) = 1 - \log_{3}(x)$, and $h(x) = \sqrt{2 - x}$:

    <!-- -->

    a.  Evaluate $h\big( g(1) \big)$ and $f\big( g(2) \big)$.
    b.  Find $(g \circ f)(x)$, $(h \circ g)(x)$, and $(g \circ h)(x)$ in simplest form and state the domain of each function.
    c.  Find $x$ if $(f \circ h)(x) = 9$.

3.  Complete the chart below.

    | Point on $y = f(x)$ | Point on $y = g(x)$ | Point on $y = (f \circ g)(x)$ |
    | --- | --- | --- |
    | $(-19, 29)$ | $(-3, -19)$ |   |
    |   | $(2, 1)$ | $(2, -1)$ |
    | $(-7, 11)$ | $(0, \phantom{-11})$ |   |
    | $(\phantom{-11}, 17)$ | $(\phantom{-11}, -11)$ | $(-1, \phantom{-11} )$ |
    | $(3, \phantom{-11} )$ |   | $\left( \frac{5}{2}, -4 \right)$ |

4.  Consider the functions $f(x) = 3x + 3$ and $g(x) = \dfrac{5x + 1}{2x - 3}$.

    <!-- -->

    a.  Determine

        <!-- -->

        i.  $(g \circ f)(x)$
        ii. $(f \circ g)(x)$
        iii. $f^{-1}(x)$
        iv. $g^{-1}(x)$
        v.  $\left(g \circ g^{-1}\right)(x)$
        vi. $\left(f \circ g\right)^{-1}(x)$
        vii. $\left(f^{-1} \circ g^{-1}\right)(x)$
        viii. $\left(g^{-1} \circ f^{-1}\right)(x)$

    b.  Compare the answers you found in parts vi), vii), and viii). What do you notice?

5.  Using the definition of even and odd symmetry, determine whether $(f \circ g)(x)$ is even, odd, or neither, when

    <!-- -->

    a.  $f(x)$ and $g(x)$ are both even
    b.  $f(x)$ and $g(x)$ are both odd
    c.  $f(x)$ is even and $g(x)$ is odd
    d.  $f(x)$ is odd and $g(x)$ is even

6.  Given $f(x) = \dfrac{x^2 - 6x - 7}{x}$, $g(x) = x + 1$, and $h(x) = \sqrt{x}$

    <!-- -->

    a.  Determine $(h \circ f \circ g)(x)$ in simplest form.
    b.  State the domain of $(h \circ f \circ g)(x)$.

7.  <!-- -->

    a.  For each of the following functions $k(x)$, find two functions $f(x)$ and $g(x)$ such that $k(x) = (f \circ g)(x)$.

        <!-- -->

        i.  $k(x) = (4x - 1)^3$
        ii. $k(x) = 6x - \log(3x - 1)$
        iii. $k(x) = \sin^{2}(x - \pi)$

    b.  For $k(x) = \dfrac{2}{\sqrt{x^2 - 4}}$, find three functions $f(x)$, $g(x)$, and $h(x)$ such that $k(x) = (f \circ g \circ h)(x)$.

8.  <!-- -->

    a.  Determine a possible function $g(x)$ given $f(x) = x^2 + 3x$ and $(f \circ g)(x) = 4x^2 + 2x - 2$.
    b.  Determine a possible function $f(x)$ given $g(x) = x + 1$ and $(f \circ g)(x) = x^2 - 6x + 5$.

9.  A spherical balloon is being inflated. The radius, $r$, of the balloon is $0$ cm initially, and is increasing at a constant rate of $2$ cm per second.

    <!-- -->

    a.  State the equation for the volume, $V$, of the balloon with respect to the radius, $r$, and the equation for the radius of the balloon with respect to $t$, the time elapsed in seconds. (I.e., find $V(r)$ and $r(t)$.)
    b.  Determine an algebraic representation of $(V \circ r)(t)$. Describe what this formula means in words.
    c.  Determine the volume of the balloon at $5$ seconds.
    d.  Suppose the balloon will burst when its volume is $10~000$ cm<sup>3</sup>. How long will it take for the balloon to burst?

10. Consider the function $f(x) = x^2 + 2x - 3$ and $g(x) = 2 \log_{2}(x)$.

    <!-- -->

    a.  Graph each function on separate axes.
    b.  Using the graphs of $f$ and $g$, sketch the graphs of $h \circ f$ and $h \circ g$ where $h(x) = \sqrt{x}$. State the domain and range of each composite function.
    c.  Using the graphs of $f$ and $g$, sketch the graphs of $h \circ f$ and $h \circ g$ where $h(x) = \left\lvert x \right\rvert$. State the domain and range of each composite function.

??? success "Answers"

    1.  <!-- -->

        a.  $-1$
        b.  $-7$
        c.  $-12$
        d.  $-2$
        e.  $-2$
        f.  $0$
        g.  undefined
        h.  $-2$
        i.  $x = -3, 3$

    2.  <!-- -->

        a.  $h\big( g(1) \big) = 1$, $f\big( g(2) \big) = \frac{1}{2}$

        b.  $(g \circ f)(x) = 2 - x$, Domain: $\{ x \mid x \in \mathbb{R} \}$

            $(h \circ g)(x) = \sqrt{1+\log_{3}(x)}$, Domain: $\{ x \mid x \geq \frac{1}{3}, x \in \mathbb{R} \}$

            $(g \circ h)(x) = 1-\log_{3}\left(\sqrt{2-x}\right)$, Domain: $\{ x \mid x \lt 2, x \in \mathbb{R} \}$

        c.  $x = -7$.

    3.  &nbsp;

        | Point on $y = f(x)$ | Point on $y = g(x)$ | Point on $y = (f \circ g)(x)$ |
        | --- | --- | --- |
        | $(-19, 29)$ | $(-3, -19)$ | $(-3, 29)$ |
        | $(1, -1)$ | $(2, 1)$ | $(2, -1)$ |
        | $(-7, 11)$ | $(0, -7)$ | $(0, 11)$ |
        | $(-11, 17)$ | $(-1, -11)$ | $(-1, 17 )$ |
        | $(3, -4 )$ | $\left( \frac{5}{2}, 3 \right)$ | $\left( \frac{5}{2}, -4 \right)$ |

    4.  <!-- -->

        a.  <!-- -->

            i.  $(g \circ f)(x) = \dfrac{15x + 16}{6x + 3}, x \neq -\frac{1}{2}$
            ii. $(f \circ g)(x) = \dfrac{21x - 6}{2x - 3}, x \neq \frac{3}{2}$
            iii. $f^{-1}(x) = \dfrac{x - 3}{3}$
            iv. $g^{-1}(x) = \dfrac{3x + 1}{2x - 5}, x \neq \frac{5}{2}$
            v.  $\left(g \circ g^{-1}\right)(x) = x, x \neq \frac{5}{2}$
            vi. $\left(f \circ g\right)^{-1}(x) = \dfrac{3x - 6}{2x - 21}, x \neq \frac{21}{2}$
            vii. $\left(f^{-1} \circ g^{-1}\right)(x) = \dfrac{16 - 3x}{6x - 15}, x \neq \frac{5}{2}$
            viii. $\left(g^{-1} \circ f^{-1}\right)(x) = \dfrac{3x - 6}{2x - 21}, x \neq \frac{21}{2}$

        b.  $\left(f \circ g\right)^{-1}(x) \neq \left(f^{-1} \circ g^{-1}\right)(x)$ but $\left(f \circ g\right)^{-1}(x) = \left(g^{-1} \circ f^{-1}\right)(x)$

    5.  <!-- -->

        a.  even
        b.  odd
        c.  even
        d.  even

    6.  <!-- -->

        a.  $(h \circ f \circ g)(x) = \sqrt{\dfrac{x^2 - 4x - 12}{x + 1}}$
        b.  $\{ x \mid -2 \leq x \lt -1 \text{ or } x \geq 6, x \in \mathbb{R} \}$

    7.  Answers may vary.

        <!-- -->

        a.  <!-- -->

            i.  $f(x) = x^3$ and $g(x) = 4x -1$
            ii. $f(x) = 2x - \log(x-1)$ and $g(x) = 3x$
            iii. $f(x) = x^2$ and $g(x) = \sin(x - \pi)$

        b.  $f(x) = \frac{2}{x}$, $g(x) = \sqrt{x - 4}$, and $h(x) = x^2$

    8.  Answers may vary.

        <!-- -->

        a.  $g(x) = 2x - 1$ or $g(x) = -2x - 2$
        b.  $f(x) = x^2 - 8x +12$

    9.  <!-- -->

        a.  $V(r) = \frac{4}{3}\pi r^2$, $r(t) = 2t$
        b.  $V\big(r(t)\big) = \frac{32}{3}\pi t^3$
        c.  $\dfrac{4000\pi}{3}$ cm$^3$
        d.  approximately $6.7$ seconds

    10. <!-- -->

        a.  ![Graph of f(x)=x^2+2x-3](../../../assets/cemc/advanced-functions-and-pre-calculus/328301e5-answer-solution10a-f.png) ![Graph of g(x)=2log3(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/7879d31a-answer-solution10a-g.png)

        b.  ![Graph of f(x)=x^2+2x-3 and h(x^2+2x-3)=sqrt(f(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/080a2ed6-answer-solution10b-f.png) ![Graph of g(x)=2log3(x) and h(g(x))=sqrt(2log3(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/eff1fd76-answer-solution10b-g.png)

            For $h \circ f$: Domain: $\{ x \mid x \leq -3 \text{ or } x \geq 1, x \in \mathbb{R} \}$, Range: $\{ y \mid y \geq 0, y \in \mathbb{R} \}$

            For $h \circ g$: Domain: $\{ x \mid x \geq 1, x \in \mathbb{R} \}$, Range: $\{ y \mid y \geq 0, y \in \mathbb{R} \}$

        c.  ![Graph of f(x)=x^2+2x-3 and h(f(x))=abs(x^2+2x-3)](../../../assets/cemc/advanced-functions-and-pre-calculus/c144c31a-answer-solution10c-f.png) ![Graph of g(x)=2log3(x) and h(g(x))=abs(2log3(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/6a4eef91-answer-solution10c-g.png)

            For $h \circ f$: Domain: $\{ x \mid x \in \mathbb{R} \}$, Range: $\{ y \mid y \geq 0, y \in \mathbb{R} \}$

            For $h \circ g$: Domain: $\{ x \mid x \gt 0, x \in \mathbb{R} \}$, Range: $\{ y \mid y \geq 0, y \in \mathbb{R} \}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} h\big( g(1) \big) &= h\big( 1 - \log_{3}(1) \big) \\ &= h(1) \\ &= \sqrt{2 - 1} \\ &= 1 \end{align*}
            $$

            $$
            \begin{align*} f\big( g(2) \big) &= f\big( 1 - \log_{3}(2) \big) \\ &= \left( \frac{1}{3} \right)^{1 - (1 - \log_{3}(2))} \\ &= \left( \frac{1}{3} \right)^{\log_{3}(2)} \\ &= 3 ^{-\log_{3}(2)} \\ &= \big( 3 ^{\log_{3}(2)}\big)^{-1} \\ &= 2^{-1} \\ &= \frac{1}{2} \end{align*}
            $$

        b.  We have

            $$
            \begin{align*} (g \circ f)(x) &= g\big( \left( \tfrac{1}{3} \right)^{1-x} \big) \\ &= 1 - \log_{3} \left( \left( \tfrac{1}{3} \right)^{1-x} \right) \\ &= 1 - \log_{3} \left( 3^{x-1} \right) \\ &= 1 - (x - 1) \\ &= 2 - x \end{align*}
            $$

            The domain of $f$ is $\{ x \mid x \in \mathbb{R} \}$ and $f(x) \gt 0$. Since $\left( \frac{1}{3} \right)^{1 - x} \gt 0$ for all $x$, the domain of $g \circ f$ is $\{ x \mid x \in \mathbb{R} \}$.

            We have

            $$
            \begin{align*} (h \circ g)(x) &= h\big( 1 - \log_{3}(x) \big) \\ &= \sqrt{2 - \left(1 - \log_{3}(x)\right)} \\ &= \sqrt{1 + \log_{3}(x)} \\ \end{align*}
            $$

            The domain of $g$ is $\{ x \mid x \gt 0, x \in \mathbb{R} \}$ and $2 - g(x) \geq 0$, so

            $$
            \begin{align*} 2 - \left(1 - \log_{3}(x)\right) &\geq 0 \\ 1 + \log_{3}(x) &\geq 0 \\ \log_{3}(x) &\geq -1 \\ x &\geq \frac{1}{3} \end{align*}
            $$

            Therefore, the domain of $(h \circ g)$ is $\{ x \mid x \geq \frac{1}{3}, x \in \mathbb{R} \}$.

            Finally,

            $$
            \begin{align*} (g \circ h)(x) &= g\big( \sqrt{2 - x} \big) \\ &= 1 - \log_{3}\left( \sqrt{2 - x} \right) \end{align*}
            $$

            The domain of $h$ is $\{ x \mid x \leq -2, x \in \mathbb{R} \}$ and $\sqrt{2 - x} \gt 0$, so $x \lt -2$. Therefore, the domain of $(g \circ h)$ is $\{ x \mid x \lt -2, x \in \mathbb{R} \}$.

        c.  &nbsp;

            $$
            \begin{align*} (f \circ h)(x) &= 9 \\ f\left(\sqrt{2 - x}\right)&= 9 \\ \left( \frac{1}{3} \right)^{1 - \sqrt{2 - x}}&= 9 \\ 3^{ \sqrt{2 - x}-1}&= 3^2 \\ \therefore \sqrt{2 - x}-1 &= 2 \\ \sqrt{2 - x} &= 3, x \leq 2 \\ 2 - x &= 9 \\ x &=-7 \\ \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  <!-- -->

            i.  &nbsp;

                $$
                \begin{align*} (g \circ f)(x) &= \dfrac{5(3x + 3) + 1}{2(3x + 3) - 3} \\ &= \dfrac{15x + 16}{6x + 3}, x \neq -\frac{1}{2} \end{align*}
                $$

            ii. &nbsp;

                $$
                \begin{align*} (f \circ g)(x) &= 3 \left( \dfrac{5x + 1}{2x - 3} \right) + 3 \\ &= \dfrac{15x + 3 + 6x - 9}{2x - 3} \\ &= \dfrac{21x - 6}{2x - 3}, x \neq \frac{3}{2} \end{align*}
                $$

            iii. Finding the inverse for $y = 3x + 3$ by interchanging $x$ and $y$ and solving for $y$,

                $$
                \begin{align*} x &= 3y + 3 \\ y &= \dfrac{x - 3}{3} \end{align*}
                $$

                we see that $f^{-1}(x) = \dfrac{x - 3}{3}$.

            iv. Finding the inverse for $y = \dfrac{5x + 1}{2x - 3}$ by interchanging $x$ and $y$ and solving for $y$,

                $$
                \begin{align*} x &= \dfrac{5y + 1}{2y - 3} \\ 2xy - 3x &= 5y + 1 \\ 2xy - 5y &= 3x + 1 \\ y(2x - 5) &= 3x + 1 \\ y &= \dfrac{3x + 1}{2x - 5}, x \neq \frac{5}{2} \end{align*}
                $$

                we see that $g^{-1}(x) = \dfrac{3x + 1}{2x - 5} , x \neq \dfrac{5}{2}$.

            v.  Using the results of part iv),

                $$
                \begin{align*} (g \circ g^{-1})(x) &= \dfrac{5\left( \frac{3x + 1}{2x - 5} \right) + 1}{2\left( \frac{3x + 1}{2x - 5} \right) - 3} \times \dfrac{2x-5}{2x-5}\\ &= \dfrac{15x + 5 + 2x - 5}{6x + 2 - 6x + 15} \\ &= \dfrac{17x}{17} \\ &= x, x \neq \dfrac{5}{2} \end{align*}
                $$

            vi. From part ii), $(f \circ g)^{-1}(x) = \dfrac{21x - 6}{2x - 3}$. Finding the inverse,

                $$
                \begin{align*} x &= \dfrac{21y - 6}{2y - 3} \\ 2xy - 3x &= 21y - 6 \\ 2xy - 21y &= 3x - 6 \\ y(2x - 21) &= 3x - 6 \\ y &= \dfrac{3x - 6}{2x - 21}, x \neq \frac{21}{2} \end{align*}
                $$

                we see that $(f \circ g)^{-1}(x) = \dfrac{3x - 6}{2x - 21}, x \neq \dfrac{21}{2}$.

            vii. From part iii), $f^{-1}(x) = \dfrac{x - 3}{3}$. From part iv), $g^{-1}(x) = \dfrac{3x + 1}{2x - 5}$. Thus,

                $$
                \begin{align*} \left( f^{-1} \circ g^{-1} \right)(x) &= \dfrac{\left( \frac{3x + 1}{2x - 5} \right) - 3}{3} \\ &= \dfrac{\left( \frac{3x + 1}{2x - 5} \right) - 3}{3} \times \dfrac{2x - 5}{2x - 5} \\ &= \dfrac{3x + 1 - 6x + 15}{6x - 15} \\ &= \dfrac{16 - 3x}{6x - 15}, x \neq \frac{5}{2} \end{align*}
                $$

            viii. From part iii), $f^{-1}(x) = \dfrac{x - 3}{3}$. From part iv), $g^{-1}(x) = \dfrac{3x + 1}{2x - 5}$. Thus,

                $$
                \begin{align*} \left( g^{-1} \circ f^{-1} \right)(x) &= \dfrac{3\left( \frac{x - 3}{3} \right) + 1}{2\left( \frac{x - 3}{3} \right) - 5} \\ &= \dfrac{3(x - 3) + 3}{2(x - 3) - 15} \\ &= \dfrac{3x - 9 + 3}{2x - 6 - 15} \\ &= \dfrac{3x - 6}{2x - 21}, x \neq \frac{21}{2} \end{align*}
                $$

        b.  We see that $\left(f \circ g\right)^{-1}(x) \neq \left(f^{-1} \circ g^{-1}\right)(x)$, but $\left(f \circ g\right)^{-1}(x) = \left(g^{-1} \circ f^{-1}\right)(x)$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since

            $$
            \begin{align*} (f \circ g)(x) &= \dfrac{(x + 1)^2 -6(x + 1) - 7}{x + 1} \\ &= \dfrac{x^2 + 2x + 1 - 6x - 6 - 7}{x + 1} \\ &= \dfrac{x^2 - 4x - 12}{x + 1}\\ \end{align*}
            $$

            then $(h \circ f \circ g)(x) = h\big( (f \circ g)(x) \big) = \sqrt{(f \circ g)(x)} = \sqrt{\dfrac{x^2 - 4x - 12}{x + 1}}$.

        b.  We need $\dfrac{x^2 - 4x - 12}{x + 1} \geq 0$. That is, $\dfrac{(x + 2)(x - 6)}{x + 1} \geq 0$.

            The zero values of the factors in the numerator and denominator are $-2, -1$, and $6$. An interval table can be used to help solve this rational inequality.

            |   | $x \lt -2$ | $-2 \lt x \lt -1$ | $-1 \lt x \lt 6$ | $x \gt 6$ |
            | --- | --- | --- | --- | --- |
            | $x + 2$ | $-$ | $+$ | $+$ | $+$ |
            | $x +1$ | $-$ | $-$ | $+$ | $+$ |
            | $x - 6$ | $-$ | $-$ | $-$ | $+$ |
            | $\dfrac{(x + 2)(x - 6)}{x + 1}$ | $-$ | $+$ | $-$ | $+$ |

            From the interval table, $\dfrac{x^2 - 4x - 12}{x + 1} \geq 0$ , when $-2 \leq x \lt -1 \text{ or } x \geq 6$.

            Therefore, the domain of $(h \circ f \circ g)(x)$ is $\{ x \mid -2 \leq x \lt -1 \text{ or } x \geq 6, x \in \mathbb{R} \}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Since $f(x)=x^2+3x$ and $(f\circ g)(x)=f(g(x))=(g(x)))^2+3(g(x))=4x^2+2x-2$, $g(x)$ could be a linear function of the form $ax+b, a\neq0$.

            Letting $g(x)=ax+b$, we have

            $$
            \begin{align*} (f\circ g)(x)&=f(ax+b)\\ &=(ax+b)^2+3(ax+b)\\ &=a^2x^2+2abx+b^2+3ax+3b\\ &=a^2x^2+(2ab+3a)x+(b^2+3b), so\\ 4x^2+2x-2&=a^2x^2+(2ab+3a)x+(b^2+3b). \end{align*}
            $$

            For this statement to be true for all real $x$, we have $a^2=4, 2ab+3a=2$, and $b^2+3b=-2$.\
            Since $a^2=4$, then $a=2$ or $a=-2$.

            Substituting $a=2$ into $2ab+3a=2$, we get $4b+6=2$ and so $b=-1$. We then verify that when $b=-1$, $b^2+3b=(-1)^2+3(-1)=-2$, as required.

            Substituting $a=-2$ into $2ab+3a=2$, we get $-4b-6=2$ and so $b=-2$. We then verify that when $b=-2$, $b^2+3b=(-2)^2+3(-2)=-2$, as required.

            Therefore, $g(x)=2x-1$ or $g(x)=-2x-2$.

        b.  Since $g(x) = x + 1$ and $(f \circ g)(x) = f\big(g(x)\big) = f\big(x + 1\big) = x^2 - 6x + 5$, $f(x)$ could be a quadratic function of the form $ax^2 + bx + c, a \neq 0$.

            Letting $f(x) = ax^2 + bx + c$, we have

            $$
            \begin{align*} (f \circ g)(x) &= f( x + 1) \\ &= a\left( x + 1 \right)^2 + b\left( x + 1 \right) + c \\ &= a\left( x^2 + 2x + 1 \right) + bx + b + c \\ &= ax^2 + 2ax + a + bx + b + c\\ &= ax^2 + (2a + b)x + (a + b + c), \text{ so}\\ x^2 - 6x + 5&= ax^2 + (2a + b)x + (a + b + c) \end{align*}
            $$

            For this statement to be true for all real $x$, we have $a = 1$, $2a + b = -6$ and $a + b + c = 5$. Substituting $a = 1$ into $2a + b = -6$, $2 + b = -6$, so $b = -8$. Finally, $5 = a + b + c = 1 + (-8) + c = -7 + c$, so $c = 12$.

            Therefore, $f(x) = x^2 - 8 + 12$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  ![Graph of y=x^2+2x-3](../../../assets/cemc/advanced-functions-and-pre-calculus/328301e5-answer-solution10a-f.png)![Graph of y=2log(3)(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/7879d31a-answer-solution10a-g.png)

        b.  Since $(h \circ f)(x) = \sqrt{x^2 + 2x - 3}$, we need $f(x) = x^2 + 2x - 3 \geq 0$. From the graph obtained in part a), $f(x) \geq 0$ when $x \leq -3$ or $x \geq 1$. The domain of $(h \circ f)(x)$ is then

            $$
            \{ x \mid x \leq -3 \text{ or } x \geq 1, x \in \mathbb{R} \}
            $$

            Since $(h \circ g)(x) = \sqrt{2\log_{2}(x)}$, we need $g(x) = 2\log_{2}(x) \geq 0$. From the graph obtained in part a), $g(x) \geq 0$ when $x \geq 1$. The domain of $(h \circ g)(x)$ is then

            $$
            \{ x \mid x \geq 1, x \in \mathbb{R} \}
            $$

            To determine the graph of $y = (h \circ f)(x)$, take the square root of the $y$-coordinates of $f(x)$ for values of $x$ in the domain of $h \circ f$:

            | $x$ | $f(x) = x^2 + 2x - 3$ | $h\big( f(x) \big) = \sqrt{x^2 + 2x - 3}$ |
            | --- | --- | --- |
            | $-6$ | $21$ | $\sqrt{21} \approx 4.583$ |
            | $-4$ | $5$ | $\sqrt{5} \approx 2.236$ |
            | $-3$ | $0$ | $0$ |
            | $1$ | $0$ | $0$ |
            | $2$ | $5$ | $\sqrt{5} \approx 2.236$ |
            | $4$ | $21$ | $\sqrt{21} \approx 4.7583$ |

            giving us the graph as shown: ![Graph of f(x)=x^2 + 2x - 3 and h(f(x))=sqrt(x^2 + 2x - 3)](../../../assets/cemc/advanced-functions-and-pre-calculus/080a2ed6-answer-solution10b-f.png)

            To determine the graph of $y = (h \circ g)(x)$, take the square root of the $y$-coordinates of $g(x)$ for values of $x$ in the domain of $h \circ g$:

            | $x$ | $g(x) = 2\log_{2}(x)$ | $h\big( g(x) \big) = \sqrt{2\log_{2}{(x)}}$ |
            | --- | --- | --- |
            | $1$ | $0$ | $0$ |
            | $2$ | $2$ | $\sqrt{2} \approx 1.414$ |
            | $4$ | $4$ | $2$ |
            | $8$ | $6$ | $\sqrt{6} \approx 2.449$ |

            giving us the graph as shown: ![Graph of g(x)=2log2(x) and h(g(x))=sqrt(2log2(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/eff1fd76-answer-solution10b-g.png)

            From the graphs, the range of both functions, $h \circ f$ and $h \circ g$, is

            $$
            \{ y \mid y \geq 0, y \in \mathbb{R} \}
            $$

        c.  Since $(h \circ f)(x) = \left\lvert x^2 +2x - 3 \right\rvert$, the domain of $(h \circ f)(x)$ is

            $$
            \{ x \mid x \in \mathbb{R} \}
            $$

            Since $(h \circ g)(x) = \left\lvert 2\log_{2}(x) \right\rvert$, its only restrictions will come from the restrictions of $g(x)$. The domain of $g(x) = 2\log_{2}(x)$ is $\{ x \mid x \gt 0, x \in \mathbb{R} \}$, so the domain of $(h \circ g)(x)$ is

            $$
            \{ x \mid x \gt 0, x \in \mathbb{R} \}
            $$

            To determine the graph of $y = (h \circ f)(x)$, take the absolute value of the $y$-coordinates of $f(x)$ for values of $x$ in the domain of $h \circ f$:

            | $x$ | $f(x) = x^2 + 2x - 3$ | $h\big( f(x) \big) = \left\lvert x^2 + 2x - 3 \right\rvert$ |
            | --- | --- | --- |
            | $-5$ | $12$ | $12$ |
            | $-4$ | $5$ | $5$ |
            | $-3$ | $0$ | $0$ |
            | $-2$ | $-3$ | $3$ |
            | $-1$ | $-4$ | $4$ |
            | $0$ | $-3$ | $3$ |
            | $1$ | $0$ | $0$ |
            | $2$ | $5$ | $5$ |
            | $3$ | $12$ | $12$ |

            giving us the graph as shown: ![Graph of f(x)=x^2+2x-3 and h(f(x))=abs(x^2+2x-3)](../../../assets/cemc/advanced-functions-and-pre-calculus/c144c31a-answer-solution10c-f.png)

            To determine the graph of $y = (h \circ g)(x)$, take the absolute value of the $y$-coordinates of $g(x)$ for values of $x$ in the domain of $h \circ g$:

            | $x$ | $g(x) = 2\log_{2}(x)$ | $h\big( g(x) \big) = \left\lvert 2\log_{2}(x) \right\rvert$ |
            | --- | --- | --- |
            | $\frac{1}{4}$ | $-4$ | $4$ |
            | $\frac{1}{2}$ | $-2$ | $2$ |
            | $1$ | $0$ | $0$ |
            | $2$ | $2$ | $2$ |
            | $4$ | $4$ | $4$ |
            | $8$ | $6$ | $6$ |

            giving us the graph as shown: ![Graph of g(x)=2log2(x) and h(g(x))=abs(2log2(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/6a4eef91-answer-solution10c-g.png)

            From the graphs, and noting that the absolute value function always returns a non-negative value, the range of both functions, $h \circ f$ and $h \circ g$, is

            $$
            \{ y \mid y \geq 0, y \in \mathbb{R} \}
            $$
