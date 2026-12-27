---
title: "Solving Linear Inequalities"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/76"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Linear Inequalities

## Lesson Part 1

### In This Module

<!-- -->

-   We will explore how to solve linear inequalities

In past experiences, we have solved a variety of different equations using a variety of techniques. In particular, we have solved linear and quadratic equations.

We have discovered that we can perform the same operation on both sides of the equation without affecting the equality.

Is the same true for inequalities?

### Operations on Linear Inequalities

Let's look at some specific inequalities and perform operations to both sides to determine if the inequality still holds.

<table> <tbody> <tr> <th>Inequality</th> <th>Operation</th> <th>Left Side</th> <th>Right Side</th> <th colspan="2">Inequality still true?</th> </tr> <tr> <td>&#92;(-2&#92;lt5&#92;)</td> <td>add &#92;(3&#92;) to both sides</td> <td>&#92;(1&#92;)</td> <td>&#92;(8&#92;)</td> <td>&#92;(1&#92;lt8&#92;)</td> <td>True</td> </tr> <tr> <td>&#92;(-2&#92;lt5&#92;)</td> <td>subtract &#92;(3&#92;) from both sides</td> <td>&#92;(-5&#92;)</td> <td>&#92;(2&#92;)</td> <td>&#92;(-5&#92;lt2&#92;)</td> <td>True</td> </tr> <tr> <td>&#92;(-8&#92;gt-12&#92;)</td> <td>multiply both sides by &#92;(2&#92;)</td> <td>&#92;(-16&#92;)</td> <td>&#92;(-24&#92;)</td> <td>&#92;(-16&#92;gt-24&#92;)</td> <td>True</td> </tr> <tr> <td>&#92;(-8&#92;gt-12&#92;)</td> <td>divide both sides by &#92;(2&#92;)</td> <td>&#92;(-4&#92;)</td> <td>&#92;(-6&#92;)</td> <td>&#92;(-4&#92;gt-6&#92;)</td> <td>True</td> </tr> <tr> <td>&#92;(-8&#92;lt-6&#92;)</td> <td>multiply both sides by &#92;(-2&#92;)</td> <td>&#92;(16&#92;)</td> <td>&#92;(12&#92;)</td> <td>&#92;(16&#92;lt12&#92;)</td> <td>False</td> </tr> <tr> <td>&#92;(8&#92;gt-12&#92;)</td> <td>divide both sides by &#92;(-2&#92;)</td> <td>&#92;(-4&#92;)</td> <td>&#92;(6&#92;)</td> <td>&#92;(-4&#92;gt6&#92;)</td> <td>False</td> </tr> </tbody> </table>

When solving inequalities, you can add or subtract the same number from each side of the inequality and the inequality will remain true.

You can multiply or divide both sides of the inequality by the same positive number and the inequality will remain true.

However, when you multiply or divide both sides of an inequality by the same negative number, the resulting inequality becomes false.

To make the inequality true again, reverse the direction of the inequality symbol.

## Lesson Part 2

### Examples

#### Example 1

Solve $-3x+1\gt-8$, where $x\in \mathbb{R}$. Write the solution using interval notation and illustrate the solution on a number line.

??? success "Solution"

    In this solution we will write a descriptor to the left to remind you what has been done.

    $$
    -3x+1 \gt-8
    $$

    Subtract $1$ from both sides:

    $$
    -3x \gt -9
    $$

    We didn't do anything to violate the inequality rules. Therefore, the inequality sign remains the same.

    Divide both sides by $\color{BrickRed}-3$:

    $$
    x \color{BrickRed}\lt\color{black}3
    $$

    We needed to switch greater than to less than because we divided by a negative value.

    This leaves us with a solution of $x \lt 3$.

    So we'll draw the number line for this solution. $3$ is not included in the interval. But all points to the left are. So we put an open dot at $3$ and an arrow going to the left.

    ![A number line with a hole at 3, with an arrow extending in the direction of negative infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/05ba0d0f-numberline-1.png)

    Using interval notation, $x\in (-\infty,3),\ x\in \mathbb{R}$.

    If we choose any value of $x$ less than $3$, the inequality will be true.

    We should be able to check values of $x$ into the original inequality, $-3x + 1 \gt -8$, to see whether or not they are actually true.

    If we choose any value of $x$ greater than or equal to $3$, the inequality will be false.

    $$
    \begin{align*} \text{When} \quad x=1,\quad -3(1)+1 &\gt -8 \\ -2 &\gt -8 \quad \color{BrickRed}\text{TRUE} \end{align*}
    $$

    $$
    \begin{align*} \text{When} \quad x = 5, \quad -3(5)+1 &\not\gt-8 \\ -14 &\not\gt -8 \quad \color{BrickRed} \text{FALSE} \end{align*}
    $$

    You might wish to take some more time to test other values for yourself before proceeding.

#### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2

Solve $-4x-1\le 2x+5$, where $x\in \mathbb{R}$. Write the solution using interval notation and illustrate the solution on a number line.

??? success "Solution"

    Looking at the solution, you will see some editorial comments to the left of each line. And you'll see the solution presented before you.

    $$
    -4x-1 \le 2x+5
    $$

    Subtract $2x$ from both sides:

    $$
    -6x-1 \le 5
    $$

    Add $1$ to both sides:

    $$
    -6x \le 6
    $$

    Divide both sides by $\color{BrickRed}-6$:

    $$
    x \color{BrickRed}\ge\color{black}-1
    $$

    ![A number line has a closed circle at negative 1, with an arrow extending in the direction of positive infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/7c59d782-numberline-2.png)

    Using interval notation, $x\in [-1,+\infty),\ x\in \mathbb{R}$.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

In this next example we will look at two different ways to solve an inequality.

#### Example 3

Solve $-1\lt\dfrac{4-x}{2}\lt 3,\ x\in \mathbb{R}$.

Write the solution using interval notation and illustrate the solution on a number line.

##### Solution 1

In solution 1, all we're going to do is break the inequality into two separate inequalities.

We want $-1\lt\dfrac{4-x}{2}$ **and** $\dfrac{4-x}{2}\lt 3$.

Whatever solution we find must satisfy both inequalities.

$$
\begin{align*} -1 &\lt \dfrac{4-x}{2} \\ -2 &\lt 4-x \\ x &\lt 6 \end{align*}
$$

and

$$
\begin{align*} \dfrac{4-x}{2} &\lt 3 \\ 4-x &\lt 6 \\ -2 &\lt x \end{align*}
$$

For $x\lt 6$, we have an open dot at $6$ and an arrow to the left.

![A number line has a open dot at 6, with an arrow extending in the direction of negative infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/4970871d-numberline-3.png)

For $x\gt -2$, we have an open dot at $-2$ and an arrow going to the right.

![A number line has an open dot at negative 2, with an arrow extending in the direction of infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/82bc84dd-numberline-4.png)

We want the intersection of these two solutions. That is, we want all numbers that satisfy both inequalities at the same time.

So in this case, if you look at the two number lines, you will see that numbers from $-2$ to the left are not on both number lines. You will see that numbers on the first number line from $6$ to the right are not on both number lines.

But between $-2$ and $6$, the numbers are on both. Therefore, any number between $-2$ and $6$ is in the solution.

Note that $-2$ is not in both solutions. And note that $6$ is not in both solutions.

So when we compress the two number lines into one, we see an open dot at $-2$, an open dot at $6$, and a line connecting the two.

![A number line has an open circle at negative 2 with a line extending to an open circle at 6.](../../../assets/cemc/advanced-functions-and-pre-calculus/a10a3d82-numberline-5.png)

Using interval notation, $x\in (-2,6),\ x\in \mathbb{R}$.

#### Example 3

Solve $-1\lt\dfrac{4-x}{2}\lt 3,\ x\in \mathbb{R}$.

Let's revisit this example.

##### Solution 2

In this solution, we will work directly with the three parts of the inequality. When we perform an operation, we will do it to each part of the inequality.

$$
-1 \lt \dfrac{4-x}{2} \lt 3
$$

Multiply each part by $2$.

$$
-2 \lt 4-x \lt 6
$$

Subtract $4$ from each part.

$$
-6\lt -x \lt 2
$$

Multiply each part by $-1$.

$$
6\textcolor{BrickRed}{\gt} x \textcolor{BrickRed}{\gt} -2
$$

![A number line has a dot at negative 2 with a line extending to 6.](../../../assets/cemc/advanced-functions-and-pre-calculus/a10a3d82-numberline-5.png)

Using interval notation, $x\in (-2,6),\ x\in \mathbb{R}$.

This results in the same solution. Sometimes we're able to solve inequalities this way.

#### Example 4

Solve $9+4x\lt3x+2\le -1,\ x\in \mathbb{R}$. Write the solution using interval notation and illustrate the solution on a number line.

??? success "Solution"

    This example, in some ways, look similar to the previous example. However, there's a variable term in more than one part of the inequality. So we have to use the procedure seen in solution $1$.

    We will separate the inequality into two separate parts.

    We want $9+4x \lt 3x+2$ **and** $3x+2\le -1$. Whatever solution we find must satisfy both inequalities.

    $$
    \begin{align*} 9+4x &\lt 3x+2 \\ 9+x &\lt 2 \\ x &\lt -7 \end{align*}
    $$

    and

    $$
    \begin{align*} 3x+2 & \le -1 \\ 3x &\le -3 \\ x &\le -1 \end{align*}
    $$

    For $x\lt -7$, we have an open dot at $-7$, a line drawn to the left.

    ![A number line has a open circle at negative 7, with an arrow extending in the direction of negative infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/a03de338-numberline-6.png)

    For $x\le -1$, we have a solid dot at $-1$ and a line drawn to the left.

    ![A number line has a dot at negative 1, with an arrow extending in the direction of negative infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/e88e3b74-numberline-7.png)

    We want the intersection of these two solutions. That is, we want all numbers that satisfy both inequalities at the same time.

    Any number less than $-7$ satisfies both inequalities.

    ![A number line has a hole at negative 7, with an arrow extending in the direction of negative infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/a03de338-numberline-6.png)

    Using interval notation, $x\in (-\infty,-7),\ x\in \mathbb{R}$.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Extension

Let's look at an inequality that's not linear.

#### Example 5

Solve $(2x+5)(x-1)\gt 0,\ x\in \mathbb{R}$.

Write the solution using interval notation and illustrate the solution on a number line.

??? success "Solution"

    This problem doesn't look very familiar to anything we've been doing. But if we examine the inequality, we see that we have a binomial times a binomial such that the product is greater than $0$.

    To obtain a product greater than zero, we multiply two positive quantities **or** two negative quantities.

    We want

    $$
    2x+5 \gt 0
    $$

    and

    $$
    x-1 \gt 0
    $$

    OR

    $$
    2x+5 \lt 0
    $$

    and

    $$
    x-1 \lt 0
    $$

    **Note**\
    Notice that if $2x+5\gt 0$ and $x-1\lt 0$, then $(2x+5)(x-1)\lt 0$.\
    Similarly, if $2x+5\lt 0$ and $x-1\gt 0$, then $(2x+5)(x-1)\lt 0$.

    $$
    \begin{align*} 2x+5 &\gt 0 \\ 2x &\gt -5 \\ x &\gt -\frac{5}{2} \end{align*}
    $$

    and

    $$
    \begin{align*} x-1 &\gt 0 \\ x &\gt 1 \\ x &\gt 1 \end{align*}
    $$

    OR

    $$
    \begin{align*} 2x+5 &\lt 0 \\ 2x &\lt -5 \\ x &\lt -\frac{5}{2} \end{align*}
    $$

    and

    $$
    \begin{align*} x-1 &\lt 0 \\ x &\lt 1 \\ x &\lt 1 \end{align*}
    $$

    From the first pair of inequalities, we want $x\gt -\dfrac{5}{2}$ and $x\gt 1$ at the same time. Therefore, $x\gt 1$.

    From the second pair of inequalities, we want $x\lt -\dfrac{5}{2}$ and $x\lt 1$ at the same time. Therefore, $x \lt -\frac{5}{2}$.

    If you're stuck, draw $3$ number lines and you'll see what the intersection is.

    Since $x\gt 1$ or $x\lt -\dfrac{5}{2}$, then in interval notation, $x\in (-\infty,-\dfrac{5}{2}) \cup (1,\infty),\ x\in \mathbb{R}$.

    ![A number line showing the interval x less than negative 5 over 2 or x greater than 1.](../../../assets/cemc/advanced-functions-and-pre-calculus/6ee8b657-numberline-8.png)

## Lesson Part 5

### Further Extension

One final little extension to our inequalities.

#### Example 6

Solve $\dfrac{3}{x} \lt 5,\ x\in \mathbb{R}$.

Write the solution using interval notation and illustrate the solution on a number line.

??? success "Solution"

    Ideally, we would like to multiply both sides of the inequality by $x$ to clear the fraction.

    When $x\gt 0$, there is no problem.

    However, when $x\lt 0$, we are multiplying both sides of the inequality by a negative number and the direction of the inequality symbol must switch.

    We also know that $x\not =0$ since division by zero is undefined.

    Let's break the solution into cases.

    **Case 1:** $x\gt 0$ and $\dfrac{3}{x}\lt 5$

    Multiply both sides by a positive number, namely $x$

    $$
    3\lt 5x
    $$

    Divide both sides by $5$

    $$
    \dfrac{3}{5}\lt x
    $$

    Since $x\gt 0$ and $x\gt \dfrac{3}{5}$, then $x\gt \dfrac{3}{5}$.

    **Case 2:** $x\lt 0$ and $\dfrac{3}{x}\lt 5$

    Multiply both sides by a negative number, namely $x$

    $$
    3\color{BrickRed}\gt\color{black}5x
    $$

    Divide both sides by $5$

    $$
    \dfrac{3}{5}\gt x
    $$

    Since $x\lt 0$ and $x\lt \dfrac{3}{5}$, then $x\lt 0$.

    From Case 1, we have $x\gt\dfrac{3}{5}$.\
    From Case 2, we have $x\lt 0$.

    It is **either** the solution from Case 1 or the solution from Case 2, so we want the union of the two solutions.

    On a number line the solution is:

    ![A number line showing the interval x less than 0 and x greater than 3 over 5.](../../../assets/cemc/advanced-functions-and-pre-calculus/cfc49d95-numberline-9.png)

    Using interval notation, $x\in (-\infty,0)\cup \left(\dfrac{3}{5},\infty\right),\ x\in \mathbb{R}$.

    To verify the solution, substitute values of $x$ less than $0$ or greater than $\dfrac{3}{5}$ into the inequality. The resulting inequality will be true.

    If you substitute values for $x$ greater than $0$ and less than or equal to $\dfrac{3}{5}$, then the resulting inequality will be false.

## Exercises

1.  Solve the inequality $5x - 2 \lt 17$ algebraically and illustrate your answer on a number line.

2.  Solve the inequality $3(x - 1) + 2 \leq 5x + 6$ algebraically and illustrate your solution on a number line.

3.  Solve the following inequalities. State your answers in interval notation.

    <!-- -->

    a.  $(x - 7)(x - 4) \geq 0$
    b.  $6x^2 - 7x - 20 \lt 0$

4.  Solve the following algebraically.

    <!-- -->

    a.  $-3 \lt \dfrac{2x + 5}{3} \leq 5$
    b.  $-1 \leq \dfrac{3 - 5x}{4} \leq 3$

5.  Solve $5x + 2 \leq 7x - 3 \leq 9x + 1$ algebraically.

6.  Solve the following inequalities:

    <!-- -->

    a.  $\dfrac{3}{x - 2} \gt 1$
    b.  $0 \lt \dfrac{2}{x + 5} \lt 6$

7.  Solve $\dfrac{2x - 1}{x + 1} \leq 1$ algebraically.

8.  Solve $x(x + 3)(x - 4) \gt 0$

9.  How many integer values of $x$ satisfy the inequality $11 \lt \left \lvert 3x + 4 \right \rvert \lt 35$?

10. Solve\. Write your answers using interval notation.

    <!-- -->

    a.  $\dfrac{3x - 6}{4x - 8} \leq 1$
    b.  $-1 \lt \dfrac{x - 3}{x + 5} \lt 2$

??? success "Answers"

    1.  $x \lt \frac{19}{5}$\
        ![Number line, segment from -infinity to 3.8 highlighted](../../../assets/cemc/advanced-functions-and-pre-calculus/0c0d74b4-answer1.png)

    2.  $x \geq -\frac{7}{2}$\
        ![Number line, segment from -3.5 to infinity highlighted](../../../assets/cemc/advanced-functions-and-pre-calculus/6aa9f402-answer-solution2.png)

    3.  <!-- -->

        a.  $x \in \left( -\infty, 4 \right] \cup \left[ 7, \infty \right),\ x\in\mathbb{R}$
        b.  $x \in \left( -\frac{4}{3}, \frac{5}{2} \right),\ x\in\mathbb{R}$

    4.  <!-- -->

        a.  $x \in \left( -7, 5 \right],\ x\in\mathbb{R}$
        b.  $x \in \left[ -\frac{9}{5}, \frac{7}{5} \right],\ x\in\mathbb{R}$

    5.  $x \in \left[ \frac{5}{2}, \infty \right),\ x\in\mathbb{R}$

    6.  <!-- -->

        a.  $x \in (2, 5),\ x\in\mathbb{R}$
        b.  $x \in \left( -\frac{14}{3}, \infty \right),\ x\in\mathbb{R}$

    7.  $x \in \left( -1, 2 \right],\ x\in\mathbb{R}$

    8.  $x \in \left( -3, 0 \right) \cup \left( 4, \infty \right),\ x\in\mathbb{R}$

    9.  There are $15$ integer values: $x \in \left[ -12, -6 \right] \cup \left[ 3, 10 \right],\ x \in \mathbb{Z}$.

    10. <!-- -->

        a.  $x \in \left( -\infty, 2 \right) \cup \left( 2, \infty \right),\ x\in\mathbb{R}$
        b.  $x \in \left( -\infty, -13 \right) \cup \left( -1, \infty \right),\ x\in\mathbb{R}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  &nbsp;

        $$
        \begin{align*} 3(x - 1) + 2 \leq 5x + 6 \\ 3x - 3 + 2 \leq 5x + 6 \\ -2x \leq 7 \\ x \geq -\frac{7}{2} \end{align*}
        $$

        The corresponding segment is highlighted on the number line below.\
        ![Number line, segment from -3.5 to infinity highlighted](../../../assets/cemc/advanced-functions-and-pre-calculus/6aa9f402-answer-solution2.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} -3 \lt \frac{2x + 5}{3} \leq 5 \\ -9 \lt 2x + 5 \leq 15 \\ -14 \lt 2x \leq 10 \\ -7 \lt x \leq 5 \end{align*}
            $$

            Therefore, $x \in \left( -7, 5 \right],\ x\in\mathbb{R}$

        b.  &nbsp;

            $$
            \begin{align*} -1 \leq \frac{3 - 5x}{4} \leq 3 \\ -4 \leq 3 - 5x \leq 12 \\ -7 \leq -5x \leq 9 \\ \frac{7}{5} \geq x \geq -\frac{9}{5} \end{align*}
            $$

            Therefore, $x \in \left[ -\frac{9}{5}, \frac{7}{5} \right],\ x\in\mathbb{R}$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  If $\frac{3}{x - 2} \gt 1$, then $x - 2$ must be positive (otherwise, $\frac{3}{x - 2}$ would be negative and could never be greater than $1$). Thus $x - 2 \gt 0$ and $x \gt 2$ follows. We may then multiply both sides of the inequality by $x - 2$ without reversing the symbol, to obtain $3 \gt x - 2$ and $x \lt 5$. Combining $x \gt 2$ and $x \lt 5$, we obtain the solution $x \in (2, 5),\ x\in\mathbb{R}$.

        b.  Since the inequality is $0 \lt \frac{2}{x + 5} \lt 6$, $\frac{2}{x + 5}$ must be positive. It follows that $x + 5 \gt 0$ and $x \gt -5$. We can then multiply each term in the inequality by $x + 5$ without reversing the symbol, giving $0 \lt 2 \lt 6x + 30$.

            Since $0 \lt 2$ is always true, we need only consider

            $$
            \begin{align*} 2 &\lt 6x + 30 \\ -28 &\lt 6x \\ -\frac{14}{3} &\lt x \end{align*}
            $$

            Combining $x \gt -5$ and $x \gt -\frac{14}{3}$, the solution is $x \gt -\frac{14}{3}$. In interval notation, $x \in \left( -\frac{14}{3}, \infty \right),\ x\in\mathbb{R}$.

    7.  There is no solution provided for this question.

    8.  Note that $x - 4 \lt x \lt x + 3$.\
        If $x \lt 0$, then $x - 4 \lt 0$. In order to have $x(x + 3)(x - 4) \gt 0$, we need $x + 3 \gt 0$. So $x \gt -3$ and $x \lt 0$.\
        If $x \gt 0$, then $x + 3 \gt 0$. In order to have $x(x + 3)(x - 4) \gt 0$, we need $x - 4 \gt 0$. So $x \gt 4$ and $x \gt 0$.\
        Combining these conditions, we see that $x(x + 3)(x - 4) \gt 0$ when $x \in \left( -3, 0 \right) \cup \left(4, \infty \right),\ x\in\mathbb{R}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \dfrac{3x - 6}{4x - 8} &\leq 1 \\ \dfrac{3(x - 2)}{4(x - 2)} &\leq 1 \\ \dfrac{3}{4} &\leq 1 ~~ (x \neq 2) \end{align*}
            $$

            This holds for all values of $x$ except $2$. Therefore, $x \in \left( -\infty, 2 \right) \cup \left(2, \infty \right),\ x\in\mathbb{R}$.

        b.  From $-1 \lt \dfrac{x - 3}{x + 5} \lt 2$, we have

            $-1 \lt \dfrac{x - 3}{x + 5}$ and $\dfrac{x - 3}{x + 5} \lt 2$

            **Case 1:** If $x + 5 \gt 0$, then $x \gt -5$ and

            $$
            \begin{align*} -1(x + 5) &\lt x - 3 \\ -x - 5 &\lt x - 3 \\ -2x &\lt 2 \\ x & \gt -1 \end{align*}
            $$

            and

            $$
            \begin{align*} x - 3 \lt 2(x + 5) \\ x - 3 \lt 2x + 10 \\ -x \lt 13 \\ x \gt -13 \end{align*}
            $$

            Combining $x \gt -5$, $x \gt -1$, and $x \gt -13$, we obtain $x \gt -1 ~~ (1)$.

            **Case 2:** If $x + 5 \lt 0$ then $x \lt -5$ and

            $$
            \begin{align*} -1(x + 5) &\gt x - 3 \\ -x - 5 &\gt x - 3 \\ -2x &\gt 2 \\ x &\lt -1 \end{align*}
            $$

            and

            $$
            \begin{align*} x - 3 \gt 2(x + 5) \\ x - 3 \gt 2x + 10 \\ -x \gt 13 \\ x \lt -13 \end{align*}
            $$

            Combining $x \lt -5$, $x \lt -1$, and $x \lt -13$, we obtain $x \lt -13 ~~ (2)$.

            Combining $(1)$ and $(2)$, $x \gt -1$ or $x \lt -13$. In interval notation, $x \in ( -\infty, -13) \cup (-1, \infty),\ x\in\mathbb{R}$.
