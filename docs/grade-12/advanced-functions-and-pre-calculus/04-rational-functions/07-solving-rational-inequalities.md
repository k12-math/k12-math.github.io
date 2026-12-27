---
title: "Solving Rational Inequalities"
source: "https://courseware.cemc.uwaterloo.ca/8/34/assignments/188"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Rational Inequalities

## Lesson Part 1

### In This Module

We will employ a variety of methods, both graphical and algebraic, to solve rational inequalities.

### Examples

#### Example 1

Solve the simple rational inequality

$$
\dfrac{6}{x-2} \leq 3,\ x \neq 2
$$

The algebraic method of multiplying both sides of an equation by the lowest common denominator to eliminate the denominator, used when solving rational equations, is a more complicated process when dealing with inequalities.

##### Algebraic Solution

Recall that multiplying both sides of an inequality by a negative value reverses the inequality condition. If we were to multiply both sides of the inequality by $x-2$, we would need to consider the case when $x-2 \lt 0$ and the case when $x-2\geq 0$ in order to have the correct condition on the inequality to move forward:

$$
{\color{BrickRed}(x-2)} \dfrac{6}{x-2} {\color{BrickRed} \ ?? } \ 3{\color{BrickRed}(x-2)}
$$

Case $1$: $x-2 \lt 0 \Rightarrow x \lt 2$

Now, when multiplying both sides by $x-2$, we must change the condition of the inequality:

$$
{\color{BrickRed}(x-2)} \dfrac{6}{x-2}{\color{BrickRed}\geq} \; 3 {\color{BrickRed}(x-2)}
$$

Moving forward in solving this inequality,

$$
\begin{align*} 6 &\geq 3x-6 \\ -3x &\geq -12 \\ x &\leq 4 \\ \end{align*}
$$

Since $x \lt 2$ and $x \leq 4$, therefore $x \lt 2$.

Case $2$: $x-2 \gt 0 \Rightarrow x \gt 2$

Now, when multiplying both sides of the inequality by $x-2$, the inequality condition remains the same:

$$
\begin{align*} {\color{BrickRed}(x-2)} \dfrac{6}{x-2} &\leq 3 {\color{BrickRed}(x-2)} \\ 6 &\leq 3x-6 \\ -3x &\leq -12 \\ x &\geq 4 \end{align*}
$$

Since $x \gt 2$ and $x \geq 4$, therefore $x \geq 4$.

We now combine the solution to each of these cases to obtain the overall solution to this inequality.

Therefore, the solution is $\left\{ x \mid x \lt 2 \right.$ or $\left. x \geq 4,\ x \in \mathbb{R} \right\}$.

This solution can also be expressed using interval notation, $x \in (-\infty,2) \cup [4,\infty ),\ x \in \mathbb{R},$ and illustrated using a number line as shown below.

![Number line showing the set x such that (x2 and x=4), where x is a real number](../../../assets/cemc/advanced-functions-and-pre-calculus/0317827c-intervalline.png)

Let's consider a graphic approach to solving this same inequality.

##### Graphical Solution

We begin by defining two functions. Let $f(x)=\dfrac{6}{x-2}$, the expression on the left side of the inequality, and $g(x)=3$, the constant on the right of the inequality, and graph each function.

![Graphs of f(x)=6/(x-2) and g(x)=3](../../../assets/cemc/advanced-functions-and-pre-calculus/c6597d57-ex1.png)

To determine the point of intersection of the two functions, set $f(x)=g(x)$ and solve:

$$
\begin{align*} \dfrac{6}{x-2}&=3 \\ 6 &=3(x-2) \\ 3x &=12 \\ x & =4 \\ \end{align*}
$$

$g(4)=3$ and $f(4)=\dfrac{6}{4-2}=3$.

Therefore, the point of intersection is $(4,3)$.

![Graphs of f(x)=6/(x-2) and g(x)=3 and their point of intersection at (4,3)](../../../assets/cemc/advanced-functions-and-pre-calculus/3f6ed3d1-ex1_2.png)

Using the graphs and keeping in mind the asymptote, $x=2$, and the point of intersection, $(4,3)$, we can determine the intervals in which $f(x) \leq g(x)$.

That is when the graph of the rational function $f(x)$, shown in red, is on or below the graph of the line $g(x)$, shown in blue. This occurs when $x\lt 2$ or $x\geq 4$, as shown by the shaded regions.

This gives the solution

$$
\left\{x \mid x \lt 2 \right. \text{ or } \left. x\geq 4,\ x \in \mathbb{R} \right\}
$$

![Graphs of f(x)=6/(x-2) and g(x)=3 and region when f(x)=g(x), which occur when x2 or x=4](../../../assets/cemc/advanced-functions-and-pre-calculus/bf47290e-ex1_3.png)

## Lesson Part 2

### Examples

#### Example 2

Solve $\dfrac{3}{x+1} \gt -\dfrac{2}{x-2}.$

##### Algebraic Solution

First, note the restrictions on $x$: $x \neq -1,2$.

Considering the algebraic approach used in the first example, if we were to multiply both sides of the inequality by the lowest common denominator, $(x+1)(x-2)$, we would need to determine intervals when $(x+1)(x-2) \gt 0$ and when $(x+1)(x-2) \lt 0$ to determine the conditions on $x$ for each case in the solution:

$$
{\color{BrickRed}(x+1)(x-2)}\left( \dfrac{3}{x+1} \right) \ {\color{BrickRed} ??} \ \left( - \dfrac{2}{x-2}\right){\color{BrickRed}(x+1)(x-2)}
$$

This complicates the procedure, so we will take a different approach:

<!-- -->

-   Collect all terms to the left side of the inequality and $0$ to the right side:

    $$
    \dfrac{3}{x+1} + \dfrac{2}{x-2} \gt 0
    $$

-   Simplify the expression on the left side by finding a common denominator and adding the terms:

    $$
    \begin{align*} \dfrac{3(x-2)+2(x+1)}{(x+1)(x-2)} & \gt 0 \\ \dfrac{3x-6+2x+2}{(x+1)(x-2)} & \gt 0 \\ \dfrac{5x-4}{(x+1)(x-2)} & \gt 0 \end{align*}
    $$

-   Once simplified, factor the numerator, if possible, always leaving the denominator in factored form. In this case, $5x-4$ cannot be factored.

-   Create an interval table and identify the sign of each factor in the rational expression within each interval, like we did with the polynomial inequalities in an earlier unit.

-   The zero value of each factor in the numerator and denominator indicates when a sign change may occur for that factor.

We will need to work with the three zero values, which are $x=-1, \frac{4}{5}, 2$, and set up a chart as shown. Consider the zeros in numerical order and identify the intervals around these zero values, placing these intervals across the top row. List the factors in the first column. We can then begin identifying the sign of each factor ($5x-4$, $x+1$, $x-2$) within each interval.

|   | $x \lt -1$ | $-1 \lt x \lt \frac{4}{5}$ | $\frac{4}{5} \lt x \lt 2$ | $x \gt 2$ |
| --- | --- | --- | --- | --- |
| $5x-4$ | $-$ | $-$ | $+$ | $+$ |
| $x+1$ | $-$ | $+$ | $+$ | $+$ |
| $x-2$ | $-$ | $-$ | $-$ | $+$ |
| $\dfrac{5x-4}{(x+1)(x+2)}$ | $-$ | $+$ | $-$ | $+$ |

Note: For the full rational function, $\dfrac{5x-4}{(x+1)(x+2)}$, we consider its three linear factors within each interval. An odd number of negative factors will result in an overall negative value and an even number of negative factors will result in an overall positive value.

Thus, $\dfrac{5x-4}{(x+1)(x-1)} \gt 0$ when $-1 \lt x\lt \dfrac{4}{5}$ or $x \gt 2$.

The solution to the inequality is then $\left\{x \mid -1 \lt x \lt \dfrac{4}{5} \text{ or } x \gt 2,\ x \in \mathbb{R} \right\}$.

Using interval notation the solution is given by $x \in (-1, \frac{4}{5}) \cup ( 2, \infty ) , x \in \mathbb{R}$.

Let's solve the same inequality using a graphical approach. This time, we will use technology.

##### Graphical Solution

To solve the inequality graphically, we will define $f(x)$ to be equal to the rational expression on the left side of the inequality and $g(x)$ to the expression on the right side of the inequality. So,

$$
f(x)=\dfrac{3}{x+1} \text{ and } g(x)= -\dfrac{2}{x-2}
$$

Using the worksheet provided in this module, we will graph each function. By selecting the point of intersection on the graph of the two functions, the coordinate of that point, $(0.8, 1.667)$ appears in the legend.

![intersection of two functions f and g, with asymptotes showin for f](../../../assets/cemc/advanced-functions-and-pre-calculus/d6d1bd2f-example2graphingapproach1.png)

To solve this inequality, we must determine when $f(x) \gt g(x)$.

Note the point of intersection at $x=0.8$ and the position of the vertical asymptotes at $x=-1$ and $x=2$.

The graph of $f(x)$, shown in red, is above the graph of $g(x)$, shown in blue, when $-1 \lt x \lt 0.8$ or $x \gt 2$.

Selecting the point of intersection on the graph displays its coordinates in the legend.

We could also work with the rearranged, simplified version of the inequality $\dfrac{5x-4}{(x+1)(x-2)} \gt 0$. Let $f(x)=\dfrac{5x-4}{(x+1)(x-2)}$, then graph the function using technology and determine when $f(x) \gt 0$.

![function f with two vertical asymptotes and one horizontal asymptote](../../../assets/cemc/advanced-functions-and-pre-calculus/ff90aa62-example2graphingapproach2.png)

The second function is set at $g(x)=0$, the equation of the $x$-axis. The point solution here will be the $0$ of the function.

Again, keeping in mind the asymptotes, we see from the graph that the solution is

$$
\{ x \mid -1 \lt x \lt 0.8 \text{ or } x \gt 2,\ x \in \mathbb{R} \}
$$

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

#### Example 3

Solve $\dfrac{2x}{x+1} \geq \dfrac{x+6}{x+3}$ using an interval sign table.

##### Algebraic Solution

First, note any restrictions on $x$: $x\neq -1, -3$.

Here is a quick review of the steps you should have used.

Take all terms to one side of the inequality:

$$
\dfrac{2x}{x + 1}- \dfrac{x + 6}{x +3}\geq 0
$$

Simplify that rational expression by finding a common denominator:

$$
\begin{align*} \dfrac{2x(x+3)-(x+6)(x+1)}{(x+1)(x+3)} & \geq 0 \\ \dfrac{2x^2+6x-(x^2+7x+6)}{(x+1)(x+3)} & \geq 0 \\ \dfrac{x^2-x-6}{(x+1)(x+3)} &\geq 0 \end{align*}
$$

In the simplified form, make sure the numerator and denominator are fully factored so you can identify the zero values for those factors to use in the table:

$$
\dfrac{(x-3)(x+2)}{(x+1)(x+3)}\geq 0
$$

We solve this inequality by using an interval sign table, as before.

|   | $x \lt -3$ | $-3 \lt x \lt -2$ | $-2 \lt x \lt -1$ | $-1 \lt x \lt 3$ | $x \gt 3$ |
| --- | --- | --- | --- | --- | --- |
| $x-3$ | $-$ | $-$ | $-$ | $-$ | $+$ |
| $x+2$ | $-$ | $-$ | $+$ | $+$ | $+$ |
| $x+1$ | $-$ | $-$ | $-$ | $+$ | $+$ |
| $x+3$ | $-$ | $+$ | $+$ | $+$ | $+$ |
| $\frac{(x-3)(x+2)}{(x+1)(x+3)}$ | $+$ | $-$ | $+$ | $-$ | $+$ |

Therefore, $\dfrac{(x-3)(x+2)}{(x+1)(x+3)} \geq 0$ for $\left\{ x \mid x \lt -3 \text{ or } -2 \leq x \lt -1 \text{ or } x \geq 3,\ x \in \mathbb{R} \right\}$.

Since equality is included in the condition, the zeros of the numerator, $x=-2$ and $x=3$, are included in the solution. The zeros of the denominator, $x=-3$ and $x=-1$, cannot be included.

##### Graphical Solution

To solve this inequality graphically without technology would be quite onerous. I would like to take a different graphical approach.

The inequality $\dfrac{2x}{x+1} \geq \dfrac{x+6}{x+3}$ must first be rearranged and simplified to the form $\dfrac{(x+3)(x+2)}{(x+1)(x+3)} \geq 0$, as before.

We may now multiply both sides of the inequality by $(x+1)^2(x+3)^2$, which is positive for all real values of $x,x \neq -1, -3$, since the factors are squared. So there will be no change in the inequality condition when we do this multiplication:

$$
\begin{align*} \dfrac{(x-3)(x+2)}{(x+1)(x+3)} & \geq 0 \\ {\color{BrickRed}(x+1)^2(x+3)^2}\dfrac{(x-3)(x+2)}{(x+1)(x+3)} & \geq 0{\color{BrickRed}(x+1)^2(x+3)^2},\ x \neq -1, -3 \\ (x+1)(x+3)(x-3)(x+2) & \geq 0,\ x \neq -1,-3 \end{align*}
$$

Be careful when doing this, as the simplified version will be a polynomial with no apparent restrictions on $x$. As mentioned in the module on solving rational equations, we may create extraneous roots or solutions when multiplying both sides of an equation or, in this case, an inequality by an expression of $x$.

It is important to note the restrictions on $x$, identified from the original form of the inequality, and keep these in mind when determining the solution. Here the simplified form is a factored quartic polynomial inequality:

$$
(x+1)(x+3)(x-3)(x+2) \geq 0,\ x \neq -1,-3
$$

We can now solve this polynomial inequality using an interval\
table, similar to the one created in the first approach to solving the inequality.

However, sketching polynomials from factored form is fairly straightforward, so we will complete this solution with graphing.

Let $f(x)=(x+1)(x+3)(x-3)(x+2),\ x \neq -3,-1$.

The function is a quartic polynomial with a positive leading coefficient, i.e., $1x^4$, if we were to expand out the factored form; therefore, the quartic polynomial will have same end behaviours and so $y \to \infty$ as $x \to \pm \infty$.

The zeros are at $x=-3,-2,-1$, and $3$ (all of multiplicity/order $1$). So the graph of the function will pass directly through the $x$-axis at each of these zeros.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/9d33ce72-ex3_2.png)

So we will begin the sketch of the graph in the second quadrant heading down towards the first zero at $x=-3$. We will then make all the necessary turns to pass through each of the other zeros at $x=-2,-1,3$.

![Between negative 3 and negative 2, the graph is in the third quadrant. Between negative 2 and negative 1, the graph is in the second quadrant. Between negative 1 and 3, the graph goes down from the third quadrant into the fourth and back up towards the x-axis.](../../../assets/cemc/advanced-functions-and-pre-calculus/df7bc1fa-ex3_6.png)

We finish the graph in the first quadrant with $y$ approaching positive infinity.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/e95c30b1-ex3_7.png)

Since $x\neq -3,-1$, we place open points on the graph at these two locations to indicate discontinuity.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/213699ab-ex3_8.png)

Thus, $f(x) \geq 0$ when $x \lt -3$ or $-2 \leq x \lt -1 \text{ or } x \geq 3$.

Again, the solution to this inequality is the set

$$
\left\{ x \mid x \lt -3 \text{ or } -2 \leq x \lt -1 \text{ or } x \geq 3,\ x \in \mathbb{R} \right\}
$$

The inadmissible values are not included in the solution.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Examples

Our fourth example is an application to rational inequalities.

#### Example 4: Application

An open top box is to be made with the following conditions:

<!-- -->

-   The length of the base is $10\text{ cm}$ longer then the width of the base.
-   The height of the box must be greater than the width.
-   The volume of the box must be $375\text{ cm}^3$.

Determine specific restrictions, if any, on the width, length, and height of the box.

??? success "Solution"

    Let $x$ represent the width of the box in centimetres.

    The length of the box will be $x+10\text{ cm}$. Let $h$ represent the height of the box in centimetres.

    **Note:** $x \gt 0,\ h \gt 0$.

    If the volume is $375\text{ cm}^3$, then

    $$
    x(x+10)(h)=375
    $$

    using the formula

    $$
    \text{Volume}= \text{ Length }\times\text{ Width }\times\text{ Height }
    $$

    Rearranging the equation $x(x+10)(h)=375$, we obtain

    $$
    h=\dfrac{375}{x(x+10)}
    $$

    Now, the height of the box must be greater than the width, so $h \gt x$.

    Substituting the expression for $h$, we determine the conditions on the width $x$ such that

    $$
    \dfrac{375}{x(x+10)} \gt x
    $$

    We must solve this inequality. Since $x \gt 0$, then $x(x+10) \gt 0$. We can then multiply both sides of the inequality by $x(x+10)$ without changing the inequality condition:

    $$
    \begin{align*} {\color{BrickRed}\cancel{x(x+10)}}\left(\dfrac{375}{\cancel{x(x+10)}}\right) &\gt x{\color{BrickRed}(x)(x+10)} \\ 375 & \gt x^3 + 10x^2 \\ x^3+10x^2 - 375 & \lt 0 \end{align*}
    $$

    To solve this, we must factor this cubic expression. Use the factor theorem to factor this cubic.

    We may use the rational roots theorem to determine test values. These are any integer factors of $375$.

    Observe that if we let $P(x) = x^3 + 10x^2 - 375$, then $P(5)=0$ and so $x-5$ is a factor.

    We can find the corresponding quadratic factor by either using long division, synthetic division, or the have and need method:

    $$
    \begin{align*}x^3 + 10x^2 - 375 & \lt 0 \\ (x-5)(\blacksquare x^2 + \blacksquare x + \blacksquare) & \lt 0\end{align*}
    $$

    The first term of the quadratic must be $x^2$ since $x(x^2)=x^3$.

    The last term must be $75$ since $-5(75)=-375$.

    $$
    (x-5)(x^2+\blacksquare x + 75) \lt 0
    $$

    Expanding, we have $x^3-5x^2+75x-375$.

    We need $15x^2-75x=15x(x-5)$.

    Thus, the middle term must be $15x$.

    $$
    (x-5)(x^2+15x + 75) \lt 0
    $$

    The quadratic factor, $x^2+15x + 75$, has no real roots since $b^2-4ac=-75 \lt 0$.

    Hence, $(x^2+15x+75) \gt 0$ for all $x \gt 0$.

    Therefore, $x-5 \lt 0$ since $\overbrace{(x - 5)}^{\color{BrickRed}-}\overbrace{(x^2 + 15x + 75)}^{\color{BrickRed}+} \lt 0$.

    Thus, $0 \lt x \lt 5$ and $10 \lt x + 10 \lt 15$.

    Therefore, the width of the box must be between $0\text{ cm}$ and $5\text{ cm}$, and the length, which is $10$ centimeters more than the width, must be between $10\text{ cm}$ and $15\text{ cm}$.

    Now let's find the restrictions on $h$.

    Since $h=\dfrac{375}{x(x+10)}$ and $0 \lt x \lt 5$, then $h \gt \dfrac{375}{5(5+10)}=5$.

    The maximum value of the width, $5$, will generate the minimum value of the height.

    This means the height is greater than $5$, but is ultimately dependent on width.

    We can visualize this situation by graphing the width function $w(x)=x,\ x \gt 0$ and the height function $h(x)= \dfrac{375}{x(x+10)},\ x \gt 0$.

    ![Graph of the two functions h and w and their intersection at (5,5)](../../../assets/cemc/advanced-functions-and-pre-calculus/58331f7e-ex4app.png)

    The two functions intersect at $(5,5)$ and $h(x) \gt w(x)$ when $x \lt 5$.

    ![Graph of the two functions h and w and the region in which hw, which is x5](../../../assets/cemc/advanced-functions-and-pre-calculus/9238d05b-ex4app_shd.png)

### Summary

<!-- -->

-   Care must be taken when multiplying both sides of a rational inequality by an expression of $x$ (usually done to eliminate the denominators). When this expression of $x$ is negative, the inequality condition must be reversed. More than one case may need to be considered when taking this approach.
-   It is often helpful to arrange the terms of the inequality to one side of the condition, with $0$ on the other side. Once the terms are simplified to a single rational expression in factored form, an interval sign table can be constructed to determine the solution algebraically.
-   There are a variety of ways to graphically solve a rational inequality; graphing one or two rational functions or a polynomial function, with or without graphing technology, as demonstrated in this module. Some algebraic steps may be required regardless of the graphical approach employed.

## Exercises

1.  <!-- -->

    a.  Given the graphs of $f(x) = \dfrac{x^2-5}{x^2+1}$ and $g(x) = \dfrac{-3x-7}{5}$, determine the solution of $\dfrac{x^2-5}{x^2+1} \lt \dfrac{-3x-7}{5}$.\
        ![Intersection points at (-3, 2/5), (-2, -1/5), (1, -2)](../../../assets/cemc/advanced-functions-and-pre-calculus/a5178cb3-exercise1a.png)

    b.  Given the graphs of $f(x) = 2x-3$, $g(x) = \dfrac{x}{x-2}$ and $h(x) = 3$, determine the solution of

        <!-- -->

        i.  $\dfrac{x}{x-2}\geq2x-3$
        ii. $\dfrac{x}{x-2}\leq3$
        iii. $2x-3 \leq \dfrac{x}{x-2}\leq3$

        ![f,g,h intersect at (3,3), f,g intersect at (1,-1)](../../../assets/cemc/advanced-functions-and-pre-calculus/0ba40708-exercise1b.png)

2.  Solve each inequality graphically, where $x\in\mathbb{R}$.

    <!-- -->

    a.  $\dfrac{3}{x+2}\geq x$
    b.  $\dfrac{x}{x+7} \lt \dfrac{-x}{x-2}$

3.  Solve each of the following rational inequalities using graphing technology, where $x\in\mathbb{R}$.

    <!-- -->

    a.  $\dfrac{10x+6}{4x+3} \lt \dfrac{7x-4}{3x-2}$
    b.  $\dfrac{x}{2x-8} \geq \dfrac{x^2+x-6}{x+2}$

4.  Solve each inequality algebraically. State the solution using interval notation, where $x\in\mathbb{R}$.

    <!-- -->

    a.  $\dfrac{3x+4}{2x-1} \gt 0$
    b.  $\dfrac{12x^2+11x+2}{2x^2-7x+3} \leq 0$
    c.  $\dfrac{3-x}{2x+2} \gt \dfrac{x}{2}$
    d.  $\dfrac{1}{-x^2-1} \lt -\dfrac{1}{4}$
    e.  $\dfrac{2x}{x-1} \leq \dfrac{x}{x+2}$
    f.  $\dfrac{3}{x-2}-\dfrac{x-3}{x+1} \gt \dfrac{x}{x-2}$
    g.  $\dfrac{x}{x^2-4} \geq \dfrac{-1}{x+1}$

5.  Cocoa Cascade has determined that the cost of producing their hot chocolate powder can be modelled by $C(x) = \dfrac{60x}{x^2+3x+2}$, where $C(x)$ is the total cost, in hundreds of thousands of dollars, and $x$ is the number of kilograms of hot chocolate powder, in thousands. The revenue generated from selling the hot chocolate can be modelled by $R(x) = \dfrac{90x}{x^2+6x+8}$, where $R(x)$ is the total revenue in hundreds of thousands of dollars. How many kilograms of hot chocolate powder must Cocoa Cascade sell in order to make a profit?

6.  A closed-topped cylindrical tin can is to be made with a volume of $25~\text{cm}^3$.

    <!-- -->

    a.  Determine a function to model the height, $h$, of the can in terms of the radius, $r$.
    b.  Determine a function to model the surface area, $A$, of the tin can in terms of the radius $r$.
    c.  What is an appropriate domain for the surface area function, $A(r)$?
    d.  Using graphing technology, determine the values of the radius that will produce a surface area no more than the area of a letter sized piece of paper measuring $21.6~\text{cm} \times 27.9~\text{cm}$.

7.  The concentration, in milligrams per millilitre, of a vaccination in a patient's bloodstream can be represented by $C(t) = \dfrac{0.36t}{t^2+3}$, where $C(t)$ is the concentration and $t$ is the time, in hours, since the vaccination was injected. For how many hours will the concentration of the vaccination be greater than or equal to $0.05~\text{mg/mL}$?

8.  Given $f(x) = \dfrac{2x}{1-x}$, determine the values of $x$ for which $f(f(x)) \leq -\frac{3}{2}$, $x\in\mathbb{R}$.

9.  For which positive integer values of $n$ is $\dfrac{1}{n+2} \leq 0.02014 \leq \dfrac{1}{n}$ true?

10. Solve $\left \lvert \dfrac{x+4}{x-3} \right \rvert \leq 3$, where $x \in \mathbb{R}$.

??? success "Answers"

    1.  <!-- -->

        a.  $x \in (-\infty,-3) \cup (-2,1), x \in \mathbb{R}$

        b.  <!-- -->

            i.  $x \in (-\infty,1]\cup(2, 3], x \in \mathbb{R}$
            ii. $x \in (-\infty,2)\cup[3,\infty), x \in \mathbb{R}$
            iii. $x \in (-\infty,1] \text{ or } x=3,x \in \mathbb{R}$

    2.  <!-- -->

        a.  $x \leq -3$ or $-2 \lt x \leq 1, x \in \mathbb{R}$
        b.  $-7 \lt x \lt -2.5 \ \textrm{or} \ 0 \lt x \lt 2, x \in \mathbb{R}$

    3.  <!-- -->

        a.  $-\frac{3}{4} \lt x \lt 0$ or $\frac{2}{3} \lt x \lt \frac{7}{2}, x \in \mathbb{R}$
        b.  To two decimal places of accuracy: $x \leq -2.96$ or $-2 \lt x \leq 1.71$ or $4 \lt x \leq 4.75, x \in \mathbb{R}$

    4.  <!-- -->

        a.  $x \in \left(-\infty, -\frac{4}{3} \right) \cup \left( \frac{1}{2},\infty \right), x \in\mathbb{R}$
        b.  $x \in \left[-\frac{2}{3},-\frac{1}{4} \right] \cup \left( \frac{1}{2},3 \right), x \in\mathbb{R}$
        c.  $x \in \left(-\infty,-3 \right) \cup \left( -1,1 \right), x \in\mathbb{R}$
        d.  $x \in \left(-\sqrt{3},\sqrt{3} \right), x \in\mathbb{R}$
        e.  $x \in \left[-5,-2 \right) \cup \left[ 0,1 \right), x \in\mathbb{R}$
        f.  $x \in \left(-1,\frac{1}{2} \right) \cup \left( 2,3 \right), x \in\mathbb{R}$
        g.  $x \in \left(-2,\frac{-1-\sqrt{33}}{4} \right] \cup \left( -1,\frac{-1+\sqrt{33}}{4} \right] \cup \left( 2,\infty \right), x\in\mathbb{R}$

    5.  $\{x \in \mathbb{R} \mid x \gt 5\}$ (More than $5000~\text{kg}$)

    6.  <!-- -->

        a.  $h(r)=\dfrac{25}{\pi r^2}$
        b.  $A(r)=2\pi r^2+\frac{50}{r}$
        c.  $\{r\in\mathbb{R} \mid r \gt 0\}$
        d.  $r\in(0.08,9.75), r\in\mathbb{R}$

    7.  The concentration is above $0.05~\text{mg/mL}$ between $t= 0.444$ hours and $t=6.756$ hours. Therefore, the number of hours is approximately $6.3$ (to one decimal place of accuracy).

    8.  $\frac{1}{3} \lt x \lt 1$ or $1 \lt x \leq 3$, $x\in\mathbb{R}$

    9.  $n=48,49$

    10. $x\leq\frac{5}{4}$ or $x\geq\frac{13}{2}, x\in\mathbb{R}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Let $f(x)=\dfrac{3}{x+2}$ and $g(x)=x$. Graph $f(x)$ and $g(x)$, and determine the point(s) of intersection of the two functions.

            To obtain the graph of $f(x)=\dfrac{3}{x+2}$ apply a vertical stretch, from the $x$-axis, by a factor of $3$ and a horizontal translation $2$ units left to the graph of $y=\dfrac{1}{x}$. Note that $f(x)=\dfrac{3}{x+2}$ has a vertical asymptote of $x=-2$ and a horizontal asymptote of $y=0$.

            The point(s) of intersection occur when $f(x)=g(x)$.

            $$
            \begin{align*} \dfrac{3}{x+2} &= x, x\neq-2\\ 3 &= x(x+2)\\ 0&= x^2+2x-3\\ 0&= (x+3)(x-1)\\ x &= -3, 1\\ g(-3) &=-3 \\ g(1)&=1 \end{align*}
            $$

            Therefore, the points of intersection are $(-3,-3)$ and $(1,1)$, giving\
            ![Graphs of f(x), g(x) as described in solution, intersections at (-3,-3), (1,1)](../../../assets/cemc/advanced-functions-and-pre-calculus/6d79d688-answer-solution2a.png)

            Using the graph above, we can solve $\dfrac{3}{x+2}\geq x$. That is, we can determine the intervals on which $f(x)\geq g(x)$. The solution is $x\leq -3$ or $-2 \lt x \leq 1, x \in\mathbb{R}$.

            **Alternate Approach**\
            Manipulating the inequality first,

            $$
            \begin{align*} \dfrac{3}{x+2}&\geq x, x\neq-2\\ \dfrac{3}{x+2}- x&\geq 0\\ \dfrac{3-x(x+2)}{x+2} &\geq 0\\ \dfrac{-x^2-2x+3}{x+2} &\geq 0\\ \dfrac{(x-1)(x+3)}{x+2} &\leq 0\\ \left[\dfrac{(x-1)(x+3)}{x+2}\right](x+2)^2 &\leq 0(x+2)^2 \\ (x-1)(x+3)(x+2) &\leq 0, x\neq-2 \end{align*}
            $$

            To solve this inequality, sketch the graph of $f(x)=(x-1)(x+3)(x+2), x\neq-2$ and determine when $f(x)\leq0$.

            The zeros of this cubic polynomial function are $x=-3,-2$ and $1$ (all of multiplicity one), however, $x\neq-2$ so a hole occurs at $(-2, 0)$. The leading coefficient is positive (highest degree term is $x^3$). This odd degree polynomial function will have opposite end behaviours with $y\rightarrow -\infty$ as $x\rightarrow -\infty$ and $y\rightarrow \infty$ as $x\rightarrow \infty$. Sketching the graph of the function using this information, we obtain\
            ![Graph of (x-1)(x+3)(x+2) as described in solution, with hole at (-2,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/b1a814a1-answer-solution2a2.png)

            Now, $\dfrac{3}{x+2}\geq x$ when $f(x)\leq0$. Therefore the solution is $x \leq -3$ or $-2 \lt x \leq 1, x \in\mathbb{R}$.

        b.  Let $f(x)=\dfrac{x}{x+7}$ and $g(x)=\dfrac{-x}{x-2}$. Graph $f(x)$ and $g(x)$, and determine the point(s) of intersection.

            Graphing $f(x)=\dfrac{x}{x+7}, x\neq-7$: Since $f(-7)=\dfrac{-7}{0}$, an undefined value, a vertical asymptote occurs at $x=-7$. As $x\rightarrow\pm\infty, f(x)\rightarrow \dfrac{x}{x}$ so $f(x)\rightarrow 1$ and the horizontal asymptote is $y=1$. Since $f(x)=0$ when $x=0$ the function crosses the $x$- and $y$-axis at $(0,0)$.

            Graphing $g(x)=\dfrac{-x}{x-2}, x\neq2$: Since $g(2)=\dfrac{-2}{0}$, an undefined value, a vertical asymptote occurs at $x=2$. As $x\rightarrow\pm\infty, g(x)\rightarrow \dfrac{-x}{x}$ so $g(x)\rightarrow -1$ and the horizontal asymptote is $y=-1$. Since $g(x)=0$ when $x=0$ the function crosses the $x$- and $y$-axis at $(0,0)$.

            The points of intersection occur when $f(x)=g(x)$.

            $$
            \begin{align*} \dfrac{x}{x+7}&= \dfrac{-x}{x-2}, x\neq-7,2\\ (x+7)(x-2)\left(\dfrac{x}{x+7}\right) &= (x+7)(x-2)\left(\dfrac{-x}{x-2}\right)\\ x(x-2) &= -x(x+7)\\ x^2-2x &= -x^2-7x\\ 2x^2+5x &= 0\\ x(2x+5) &= 0\\ x &= 0,-\dfrac{5}{2}\\ f(0) &= 0 \\ f\left(-\dfrac{5}{2}\right) &= -\dfrac{5}{9} \end{align*}
            $$

            Therefore, the points of intersection are $(0,0)$ and $\left(-\frac{5}{2},-\frac{5}{9}\right)$. Sketching the graph of the function using this information, we obtain\
            ![Graphs of f(x), g(x) as described in solution, intersections at (0,0), (-5/2,-5/9)](../../../assets/cemc/advanced-functions-and-pre-calculus/92139b0d-answer-solution2b.png)

            Using the graph, we can solve $\dfrac{x}{x+7} \lt \dfrac{-x}{x-2}$. That is, we can determine the intervals on which $f(x) \lt g(x)$. The solution is $-7 \lt x \lt -\frac{5}{2}$ or $0 \lt x \lt 2, x \in\mathbb{R}$.

            **Alternate Approach**\
            Manipulating the inequality first,

            $$
            \begin{align*} \dfrac{x}{x+7}&\lt \dfrac{-x}{x-2}, x\neq-7,2\\ \dfrac{x}{x+7}+ \dfrac{x}{x-2} &\lt 0\\ \dfrac{x(x-2)+x(x+7)}{(x+7)(x-2)} &\lt 0\\ \dfrac{2x^2+5x}{(x+7)(x-2)} &\lt 0\\ \dfrac{2x^2+5x}{(x+7)(x-2)}(x+7)^2(x-2)^2 &\lt 0(x+7)^2(x-2)^2 \\ x(2x+5)(x+7)(x-2) &\lt 0, x\neq-7,2 \end{align*}
            $$

            To solve this inequality, sketch the graph of $f(x)=x(2x+5)(x+7)(x-2), x\neq-7,2$ and determine when $f(x) \lt 0$.

            The zeros of this quartic polynomial function are $-7, -\dfrac{5}{2}, 0$ and $2$ (all of multiplicity one), however, $x\neq-7,2$ so holes occur at $(-7, 0)$ and $(2, 0)$. The leading coefficient is positive (highest degree term is $2x^4$). This even degree polynomial function will have same end behaviours with $y\rightarrow \infty$ as $x\rightarrow \pm\infty$. Sketch the graph of the function using this information. ![Graph of (x-1)(x+3)(x+2) as described in solution, with hole at (-2,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/cf5d7eea-answer-solution2b2.png)

            Now, $\dfrac{x}{x+7} \lt \dfrac{-x}{x-2}$ when $f(x) \lt 0$. Therefore, the solution is $-7 \lt x \lt -2.5$ or $0 \lt x \lt 2, x \in\mathbb{R}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The inequality, $\dfrac{3x+4}{2x-1} \gt 0, x\neq\frac{1}{2}$, is already arranged in simplified form with all of the terms on one side of the inequality. The zero values of the factors in the numerator and denominator are $-\frac{4}{3}$ and $\frac{1}{2}$. This gives the following interval sign table:

            |   |   |   |   |
            | --- | --- | --- | --- |
            |   | $x \lt -\frac{4}{3}$ | $-\frac{4}{3} \lt x \lt \frac{1}{2}$ | $x \gt \frac{1}{2}$ |
            | $3x + 4$ | $-$ | $+$ | $+$ |
            | $2x - 1$ | $-$ | $-$ | $+$ |
            | $\dfrac{3x + 4}{2x - 1}$ | $+$ | $-$ | $+$ |

            We see that $\dfrac{3x+4}{2x-1} \gt 0$ for $x\in(-\infty, -\frac{4}{3})\cup(\frac{1}{2},\infty),x \in\mathbb{R}$.

        b.  The inequality, $\dfrac{12x^2+11x+2}{2x^2-7x+3}\leq0$, is already arranged with all of the terms on one side of the inequality. Factoring both numerator and denominator, $f(x)=\dfrac{12x^2+11x+2}{2x^2-7x+3}=\dfrac{(3x+2)(4x+1)}{(2x-1)(x-3)}, x\neq \frac{1}{2}, 3$.

            The zero values of the factors in the numerator and denominator are $-\frac{2}{3}$, $-\frac{1}{4}$, $\frac{1}{2}$ and $3$. This gives the following interval table:

            |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- |
            |   | $x \lt -\frac{2}{3}$ | $-\frac{2}{3} \lt x \lt -\frac{1}{4}$ | $-\frac{1}{4} \lt x \lt \frac{1}{2}$ | $\frac{1}{2} \lt x \lt 3$ | $x \gt 3$ |
            | $3x + 2$ | $-$ | $+$ | $+$ | $+$ | $+$ |
            | $4x + 1$ | $-$ | $-$ | $+$ | $+$ | $+$ |
            | $2x - 1$ | $-$ | $-$ | $-$ | $+$ | $+$ |
            | $x - 3$ | $-$ | $-$ | $-$ | $-$ | $+$ |
            | $\dfrac{(3x + 2)(4x + 1)}{(2x - 1)(x - 3)}$ | $+$ | $-$ | $+$ | $-$ | $+$ |

            We see that $\dfrac{12x^2+11x+2}{2x^2-7x+3}\leq0$ for $x\in \left[-\frac{2}{3},-\frac{1}{4}\right] \cup \left( \frac{1}{2},3 \right), x \in\mathbb{R}$.

        c.  Collect all terms to one side of the inequality. Simplify to a single expression in factored form, as shown below.

            $$
            \begin{align*} \dfrac{3-x}{2x+2}& \gt \dfrac{x}{2}\\ \dfrac{3-x}{2x+2}-\dfrac{x}{2} & \gt 0\\ \dfrac{(3-x)-x(x+1)}{2(x+1)} & \gt 0\\ \dfrac{3-x-x^2-x}{2(x+1)} & \gt 0\\ \dfrac{-x^2-2x+3}{2(x+1)} & \gt 0\\ \dfrac{(x+3)(x-1)}{2(x+1)} & \lt 0, x\neq -1\\ \end{align*}
            $$

            The zero values of the factors in the numerator and denominator are $-3, -1$, and $1$. This gives the following interval table:

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            |   | $x \lt -3$ | $-3 \lt x \lt -1$ | $-1 \lt x \lt 1$ | $x \gt 1$ |
            | $x + 3$ | $-$ | $+$ | $+$ | $+$ |
            | $x - 1$ | $-$ | $-$ | $-$ | $+$ |
            | $2(x + 1)$ | $-$ | $-$ | $+$ | $+$ |
            | $\dfrac{(x + 3)(x - 1)}{2(x + 1)}$ | $-$ | $+$ | $-$ | $+$ |

            From the interval table above, $\dfrac{3-x}{2x+2} \gt \dfrac{x}{2}$, or $\dfrac{(x+3)(x-1)}{2(x+1)} \lt 0$, for $x\in(-\infty,-3)\cup(-1,1), x \in\mathbb{R}$.

        d.  Collect all terms to one side of the inequality. Simplify to a single expression in factored form, as shown below.

            $$
            \begin{align*} \dfrac{1}{-x^2-1}&\lt -\dfrac{1}{4}\\ \dfrac{1}{-x^2-1}+\dfrac{1}{4} &\lt 0\\ \dfrac{4+(-x^2-1)}{-4(x^2+1)} &\lt 0\\ \dfrac{-(x^2-3)}{-4(x^2+1)} &\lt 0\\ \dfrac{x^2-3}{4(x^2+1)} &\lt 0 \end{align*}
            $$

            The zero values of the factors in the numerator and denominator are $\sqrt{3}$ and $-\sqrt{3}$ ($x^2-3=0$ when $x=\pm\sqrt{3}$ and $x^2+1\neq0$). This gives the following interval table:

            |   |   |   |   |
            | --- | --- | --- | --- |
            |   | $x \lt -\sqrt{3}$ | $-\sqrt{3} \lt x \lt \sqrt{3}$ | $x \gt \sqrt{3}$ |
            | $x^2 - 3$ | $+$ | $-$ | $+$ |
            | $4(x^2 + 1)$ | $+$ | $+$ | $+$ |
            | $\dfrac{x^2 - 3}{4(x^2 + 1)}$ | $+$ | $-$ | $+$ |

            From the interval table above we see $\dfrac{1}{-x^2-1} \lt -\dfrac{1}{4}$, that is $\dfrac{x^2-3}{4(x^2+1)} \lt 0$, for $x\in(-\sqrt{3},\sqrt{3}), x \in\mathbb{R}$.

        e.  Collect all terms to one side of the inequality. Simplify to a single expression in factored form, as shown below.

            $$
            \begin{align*} \dfrac{2x}{x-1}&\leq \dfrac{x}{x+2}\\ \dfrac{2x}{x-1}-\dfrac{x}{x+2} &\leq 0\\ \dfrac{2x(x+2)-x(x-1)}{(x+2)(x-1)} &\leq 0\\ \dfrac{x^2+5x}{(x+2)(x-1)} &\leq 0\\ \dfrac{x(x+5)}{(x+2)(x-1)} &\leq 0, x \neq -2, 1 \end{align*}
            $$

            The zero values of the factors in the numerator and denominator are $-5$, $-2$, $0$ and $1$. This gives the following interval table:

            |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- |
            |   | $x \lt -5$ | $-5 \lt x \lt -2$ | $-2 \lt x \lt 0$ | $0 \lt x \lt 1$ | $x \gt 1$ |
            | $x$ | $-$ | $-$ | $-$ | $+$ | $+$ |
            | $x + 5$ | $-$ | $+$ | $+$ | $+$ | $+$ |
            | $x + 2$ | $-$ | $-$ | $+$ | $+$ | $+$ |
            | $x - 1$ | $-$ | $-$ | $-$ | $-$ | $+$ |
            | $\dfrac{x(x + 5)}{(x + 2)(x - 1)}$ | $+$ | $-$ | $+$ | $-$ | $+$ |

            We see that $\dfrac{2x}{x-1}\leq\dfrac{x}{x+2}$, that is $\dfrac{x(x+5)}{(x+2)(x-1)}\leq0$, for $x\in[-5,-2)\cup[0,1), x \in\mathbb{R}$.

        f.  Collect all terms to one side of the inequality. Simplify to a single expression in factored form, as shown below.

            $$
            \begin{align*} \dfrac{3}{x-2}-\dfrac{x-3}{x+1}&\gt \dfrac{x}{x-2}\\ \dfrac{3}{x-2}-\dfrac{x-3}{x+1}-\dfrac{x}{x-2} &\gt 0\\ \dfrac{3-x}{x-2}-\dfrac{x-3}{x+1} &\gt 0\\ \dfrac{(3-x)(x+1)-(x-3)(x-2)}{(x-2)(x+1)} &\gt 0\\ \dfrac{-(2x^2-7x+3)}{(x-2)(x+1)} &\gt 0\\ \dfrac{(2x-1)(x-3)}{(x-2)(x+1)} &\lt 0, x\neq -1, 2\\ \end{align*}
            $$

            The zero values of the factors in the numerator and denominator are $-1$, $\frac{1}{2}$, $2$ and $3$. This gives the following interval table:

            |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- |
            |   | $x \lt -1$ | $-1 \lt x \lt \frac{1}{2}$ | $\frac{1}{2} \lt x \lt 2$ | $2 \lt x \lt 3$ | $x \gt 3$ |
            | $2x - 1$ | $-$ | $-$ | $+$ | $+$ | $+$ |
            | $x - 3$ | $-$ | $-$ | $-$ | $-$ | $+$ |
            | $x - 2$ | $-$ | $-$ | $-$ | $+$ | $+$ |
            | $x + 1$ | $-$ | $+$ | $+$ | $+$ | $+$ |
            | $\dfrac{(2x - 1)(x - 3)}{(x - 2)(x + 1)}$ | $+$ | $-$ | $+$ | $-$ | $+$ |

            We see that $\dfrac{3}{x-2}-\dfrac{x-3}{x+1} \gt \dfrac{x}{x-2}$, that is $\dfrac{(2x-1)(x-3)}{(x-2)(x+1)} \lt 0$, for $x\in \left( -1,\frac{1}{2}\right) \cup (2,3), x \in\mathbb{R}$.

        g.  Collect all terms to one side of the inequality. Simplify to a single expression in factored form, as shown below.

            $$
            \begin{align*} \dfrac{x}{x^2-4}&\geq \dfrac{-1}{x+1}\\ \dfrac{x}{x^2-4}+ \dfrac{1}{x+1}&\geq 0\\ \dfrac{x(x+1)+(x^2-4)}{(x+1)(x+2)(x-2)} &\geq 0\\ \dfrac{2x^2+x-4}{(x+1)(x+2)(x-2)} &\geq 0, x\neq -2,-1,2 \end{align*}
            $$

            Use the quadratic formula to determine when $2x^2+x-4 =0$. The zero values for the numerator and denominator are $-2$, $\frac{-1-\sqrt{33}}{4}$, $-1$, $\frac{-1+\sqrt{33}}{4}$ and $2$. This gives the following interval table:

            |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- |
            |   | $x \lt -2$ | $-2 \lt x \lt \tfrac{-1 - \sqrt{33}}{4}$ | $\tfrac{-1 - \sqrt{33}}{4} \lt x \lt -1$ | $-1 \lt x \lt \tfrac{-1 + \sqrt{33}}{4}$ | $\tfrac{-1 + \sqrt{33}}{4} \lt x \lt 2$ | $x \gt 2$ |
            | $2x^2 + x - 4$ | $+$ | $+$ | $-$ | $-$ | $+$ | $+$ |
            | $x + 1$ | $-$ | $-$ | $-$ | $+$ | $+$ | $+$ |
            | $x + 2$ | $-$ | $+$ | $+$ | $+$ | $+$ | $+$ |
            | $x - 2$ | $-$ | $-$ | $-$ | $-$ | $-$ | $+$ |
            | $\dfrac{2x^2 + x - 4}{(x + 1)(x + 2)(x - 2)}$ | $-$ | $+$ | $-$ | $+$ | $-$ | $+$ |

            We see that $\dfrac{x}{x^2-4}\geq \dfrac{-1}{x+1}$, that is $\dfrac{2x^2+x-4}{(x+1)(x+2)(x-2)}\geq0$, for $x \in \left( -2,\frac{-1-\sqrt{33}}{4} \right] \cup \left(-1, \frac{-1 + \sqrt{33}}{4} \right] \cup \left( 2, \infty \right), x\in\mathbb{R}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The volume of a cylinder is given by the formula: $V=\pi r^2 h$. So, $h(r) = \dfrac{V}{\pi r^2}=\dfrac{25}{\pi r^2}$.
        b.  The surface area of a cylinder is given by the formula $A(r)=2 \pi r h + 2 \pi r^2 = 2 \pi r \left(\dfrac{25}{\pi r^2}\right)+2\pi r^2$. Therefore $A(r)= \dfrac{50}{r} + 2\pi r^2$.
        c.  Since the radius cannot be a negative value and $r \neq 0$ for the equation $A(r)$, an appropriate domain for the function $A(r)$ is: $\{r\in\mathbb{R} \mid r \gt 0\}$.
        d.  A letter-sized piece of paper measuring $21.6~\text{cm}$ by $27.9~\text{cm}$ has a surface area of $602.64~\text{cm}^2$. So, we want to determine $r$ such that $\dfrac{50}{r} + 2\pi r^2 \lt 602.64$. The functions $A(r)=\dfrac{50}{r} + 2\pi r^2$ and $A=602.64$ are graphed below. ![Graph of A(r) and A=602.64, A(r) A for r between 0.08 and 9.75](../../../assets/cemc/advanced-functions-and-pre-calculus/f326953f-answer-solution6d.png)\
            From this we can see that the surface area of a tin can will be no more than the area of a letter-sized piece of paper when the radius is between approximately $0.08~\text{cm}$ and $9.75~\text{cm}$ $\left( r \in (0.08, 9.75), r\in\mathbb{R} \right)$.

    7.  There is no solution provided for this question.

    8.  First, determine $f(f(x))$ and identify any restrictions on $x$.

        $$
        \begin{align*} f(f(x)) &= f\left(\dfrac{2x}{1-x}\right)\\ &= \dfrac{2\left(\dfrac{2x}{1-x}\right)}{1-\left(\dfrac{2x}{1-x}\right)} \hspace{2cm} x \neq 1 \text{ and } 1-\left(\dfrac{2x}{1-x}\right)\neq0\\ &= \dfrac{\dfrac{4x}{1-x}}{\dfrac{(1-x)-2x}{1-x}}\\ &= \dfrac{\dfrac{4x}{1-x}}{\dfrac{1-3x}{1-x}}\\ &= \dfrac{4x}{1-x} \cdot \dfrac{1-x}{1-3x} \hspace{2cm} x \neq \dfrac{1}{3}, 1\\ &= \dfrac{4x}{1-3x}, x\neq\dfrac{1}{3}, 1 \end{align*}
        $$

        To solve $\dfrac{4x}{1-3x}\leq -\dfrac{3}{2}$, collect all terms to one side of the inequality and simplify to a single expression in factored form.

        $$
        \begin{align*} \dfrac{4x}{1-3x} &\leq -\dfrac{3}{2}\\ \dfrac{4x}{1-3x}+\dfrac{3}{2} &\leq 0\\ \dfrac{2(4x)+3(1-3x)}{2(1-3x)}&\leq 0\\ \dfrac{3-x}{2(1-3x)} &\leq 0 \end{align*}
        $$

        The zero values of the factors in the numerator and denominator are $\frac{1}{3}$ and $3$. This gives the following interval table:

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $x \lt \frac{1}{3}$ | $\frac{1}{3} \lt x \lt 3$ | $x \gt 3$ |
        | $3 - x$ | $+$ | $+$ | $-$ |
        | $2(1 - 3x)$ | $+$ | $-$ | $-$ |
        | $\dfrac{3 - x}{2(1 - 3x)}$ | $+$ | $-$ | $+$ |

        We must also take into consideration the restriction, $x\neq 1$, from the original function, $f(x) = \dfrac{2x}{1-x}$. So, $f(f(x))\leq-\frac{3}{2}$, $x\in\mathbb{R}$ when $\frac{1}{3} \lt x \lt 1$ or $1 \lt x \leq 3, x\in\mathbb{R}$.

    9.  There is no solution provided for this question.

    10. &nbsp;

        $$
        \begin{align*} \left\lvert \dfrac{x+4}{x-3} \right\rvert &\leq 3\\ -3 \leq \dfrac{x+4}{x-3} &\leq 3, x \neq 3 \end{align*}
        $$

        We need to determine when $\dfrac{x+4}{x-3}\geq -3$ and when $\dfrac{x+4}{x-3}\leq 3$. For $\dfrac{x+4}{x-3}\geq -3$, we have

        $$
        \begin{align*} \dfrac{x+4}{x-3}&\geq -3\\ \dfrac{x+4}{x-3}+3 &\geq 0\\ \dfrac{4x-5}{x-3} &\geq 0, x \neq 3 \end{align*}
        $$

        The zero values of the factors in the numerator and denominator are $\frac{5}{4}$ and 3. This gives the following interval table:

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $x \lt \frac{5}{4}$ | $\frac{5}{4} \lt x \lt 3$ | $x \gt 3$ |
        | $4x - 5$ | $-$ | $+$ | $+$ |
        | $x - 3$ | $-$ | $-$ | $+$ |
        | $\dfrac{4x - 5}{x - 3}$ | $+$ | $-$ | $+$ |

        So, $\dfrac{x+4}{x-3}\geq -3$, that is $\dfrac{4x-5}{x-3}\geq0$, for $x\leq\dfrac{5}{4}$ or $x\gt 3, x\in\mathbb{R}$.

        For $\dfrac{x+4}{x-3}\leq 3$, we have

        $$
        \begin{align*} \dfrac{x+4}{x-3}&\leq 3\\ \dfrac{x+4}{x-3}-3 &\leq 0\\ \dfrac{13-2x}{x-3} & \leq 0, x \neq 3 \end{align*}
        $$

        The zero values of the factors in the numerator and denominator are $3$ and $\frac{13}{2}$. This gives the following interval table:

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $x \lt 3$ | $3 \lt x \lt \frac{13}{2}$ | $x \gt \frac{13}{2}$ |
        | $13 - 2x$ | $+$ | $+$ | $-$ |
        | $x - 3$ | $-$ | $+$ | $+$ |
        | $\dfrac{13 - 2x}{x - 3}$ | $-$ | $+$ | $-$ |

        So, $\dfrac{x+4}{x-3}\leq 3$, that is $\dfrac{13-2x}{x-3}\leq0$, for $x\lt 3$ or $x\geq \frac{13}{2}, x\in\mathbb{R}$.

        The solution to the inequality $\left\lvert \dfrac{x+4}{x-3} \right\rvert \leq 3$ must satisfy both solutions, ($x \leq \frac{5}{4}$ or $x\gt 3$) AND ($x\lt 3$ or $x\geq \dfrac{13}{2}$).

        Therefore, $\left\lvert \dfrac{x+4}{x-3} \right\rvert \leq 3$ for $x\leq\frac{5}{4}$ or $x\geq\frac{13}{2}, x\in\mathbb{R}$.
