---
title: "The Quotient Rule"
source: "https://courseware.cemc.uwaterloo.ca/11/20/assignments/58"
course: "Calculus and Vectors"
---

# The Quotient Rule

## Lesson Part 1

### Recall

We have written quotients of functions as products by applying a negative exponent to the denominator. This allows us to differentiate quotients of functions using the product rule and the chain rule. This method works well for simple functions in the numerator and denominator.

However, is there a rule that will allow us to differentiate $f(x) = \dfrac{g(x)}{h(x)}$ directly?

### In This Module

<!-- -->

-   We will determine a rule that allows us to differentiate $f(x) = \dfrac{g(x)}{h(x)}$ directly, without applying negative exponents and the chain rule.
-   We will use the technique of converting to products to differentiate a general quotient expression, leading us to the formula for the quotient rule.

Suppose $f(x) = \dfrac{g(x)}{h(x)}$, where $g(x)$ and $h(x)$ are differentiable functions and $h(x) \neq 0$.

This equation can be written as $f(x) = g(x)[h(x)]^{-1}$.

Now we will apply the product rule and chain rule to $f(x)$ to differentiate this expression.

$$
f'(x) = g'(x)[h(x)]^{-1} + g(x)(-1)[h(x)]^{-2}h'(x)
$$

Now, let's convert these back to rational expressions by changing the negative exponent back into a positive exponent.

$$
f'(x) = \dfrac{g'(x)}{h(x)} - \dfrac{g(x)h'(x)}{[h(x)]^{2}}
$$

Simplifying we reach the following expression.

$$
f'(x) = \dfrac{g'(x)h(x)-g(x)h'(x)}{[h(x)]^{2}}
$$

This is the formula for quotient rule. So if we ever have a function that has a quotient involved, we can use this rule instead of applying the product and chain rule combined.

The Quotient Rule

If $g(x)$ and $h(x)$ are differentiable functions with $h(x) \neq 0$, with $f(x) = \dfrac{g(x)}{h(x)}$, then

$$
f'(x) = \dfrac{g'(x)h(x) - g(x)h'(x)}{\left[ h(x) \right]^2}
$$

In Leibniz notation, suppose $y=\dfrac{u}{v}$ where $u$ and $v$ are differentiable functions and $v \neq 0$, then

$$
\dfrac{dy}{dx}=\dfrac{v~\dfrac{du}{dx}-u~\dfrac{dv}{dx}}{v^2}
$$

**Note:**\
When using the quotient rule, the order of the terms in the numerator is very important. We must make sure that we follow this formula accurately.

### Check Your Understanding A

#### Question

Let $f(x)=\dfrac{g(x)}{h(x)}$ and consider the following table of values:

|   |   |   |   |
| --- | --- | --- | --- |
| $g(5)$ | $h(5)$ | $g^{\prime}(5)$ | $h^{\prime}(5)$ |
| $-3$ | $5$ | $4$ | $-2$ |

What is the value of $f^{\prime}(5)$?

??? success "Answer"

    The value of $f^{\prime}(5)$ is $\frac{14}{25}$.

    **Feedback**

    Since $f(x)=\dfrac{g(x)}{h(x)}$, we have

    $f^{\prime}(x)=\dfrac{g^{\prime}(x) \cdot h(x)-g(x) \cdot h^{\prime}(x)}{[h(x)]^{2}}$

    by the quotient rule, provided that $h(x) \neq 0$.

    It follows that

    $f^{\prime}(5)=\dfrac{g^{\prime}(5) \cdot h(5)-g(5) \cdot h^{\prime}(5)}{[h(5)]^{2}}$

    Since $h(5) \neq 0$ from the table.

    Substituting the values from the given table, we find that

    $f^{\prime}(5)=\dfrac{(4) \cdot (5) - (-3) \cdot (-2)}{[5]^{2}} = \dfrac{14}{25}$.

## Lesson Part 2

Let's now try to apply the quotient rule to differentiate the following function.

### Examples

#### Example 1

Differentiate $f(x) = \dfrac{3x - 4}{x^2 + 5}$. For this function, $g(x) = 3x - 4$ and $h(x) = x^2 + 5$.

??? success "Solution"

    To apply the quotient rule, we must differentiate these equations, doing so gives $g'(x) = 3$ and $h'(x) = 2x$. Now we can substitute them into the formula.

    The formula for the quotient rule states

    $$
    f'(x) = \dfrac{g'(x)h(x) - g(x)h'(x)}{[h(x)]^2}
    $$

    We substitute in the functions we found earlier.

    $$
    f'(x)= \dfrac{(3)(x^2 + 5) - (3x - 4)(2x)}{(x^2 + 5)^2}
    $$

    Then we expand the numerator while keeping the denomiantor factored.

    $$
    f'(x) = \dfrac{3x^2 + 15 - 6x^2 + 8x}{(x^2 + 5)^2}
    $$

    Lastly, we simplify the numerator to find the equation of the derivative.

    $$
    f'(x) = \dfrac{-3x^2 + 8x + 15}{(x^2 + 5)^2}
    $$

    It is best to keep the denominator factored in this case. In upcoming modules where we're going to be applying the quotient rule to help us do things like curve sketching or optimization, it is usually more useful to have the denominator in factored form rather than in fully expanded form. So let's just keep it as it is.

#### Check Your Understanding B

##### Question

Use the quotient rule to differentiate the function $f(x)=\dfrac{2x-3}{5x-4}$.

??? success "Answer"

    $f^{\prime}(x)=\dfrac{7}{(5x-4)^{2}}$

    **Feedback**

    If $f(x)=\dfrac{g(x)}{h(x)}$ and $h(x) \neq 0$ then

    $f^{\prime}(x)=\dfrac{g^{\prime}(x) \cdot h(x)-g(x) \cdot h^{\prime}(x)}{[h(x)]^{2}}$

    by the quotient rule.

    Since $g(x)=2x-3$, $g^{\prime}(x)=2$; since $h(x)=5x-4$, $h^{\prime}(x)=5$. Therefore

    $f^{\prime}(x)=\dfrac{(2)(5x-4) - (2x-3)(5)}{(5x-4)^{2}} = \dfrac{7}{(5x-4)^{2}}$, $x \neq \dfrac{4}{5}$

#### Check Your Understanding C

##### Question

Find the value of$f^{\prime}(-2)$ if $f(x)=\dfrac{x^{2}}{x-3}$.

??? success "Answer"

    $f^{\prime}(-2)=0.64$

    **Feedback**

    Since $f(x)=\dfrac{g(x)}{h(x)}$, where $g(x)=x^{2}$ and $h(x)=x-3$, we have

    $f^{\prime}(x)=\dfrac{g^{\prime}(x) \cdot h(x)-g(x) \cdot h^{\prime}(x)}{[h(x)]^{2}}$, by the quotient rule.

    Since $g^{\prime}(x)=2x$ and $h^{\prime}(x)=1$, we have

    $f^{\prime}(x)=\frac{[2x][x-3]-x^{2}}{(x-3)^{2}} = \frac{x^{2}-6x}{(x-3)^{2}}$.

    Finally, we substitute $x=-2$ into the above expression to get $f^{\prime}(x)=\dfrac{16}{25}\approx0.64$.

#### Example 2

Let's now try the next example by applying the quotient rule to differentiate $y$ with respect to $x$.

Find the point(s) on the graph of $y=\dfrac{3x}{x+4}$ where the slope of the tangent to the curve is $\dfrac{12}{25}.$

Give it a try now.

??? success "Solution"

    Since $y$ has a quotient where the numerator is the function $3x$ and the denominator is the function $x + 4$, let's apply the quotient rule to differentiate this expression.

    $$
    \begin{align*} \dfrac{dy}{dx} &= \dfrac{g'(x)h(x) - g(x)h'(x)}{[h(x)]^2} \\ &= \dfrac{(3)(x+4) - (3x)(1)}{(x+4)^2} \end{align*}
    $$

    Let's multiply the two terms in the numerator separately, and then subtract.

    $$
    \dfrac{dy}{dx} = \dfrac{3x+12 - 3x}{(x+4)^2}
    $$

    Simplifying, we get the following equation.

    $$
    \dfrac{dy}{dx} = \dfrac{12}{(x+4)^2}
    $$

    Since the desired slope of the tangent to the curve is $\dfrac{12}{25}$, we know that $\dfrac{dy}{dx}=\dfrac{12}{25}$. Let's substitute that into our equation for the derivative.

    $$
    \dfrac{12}{25} = \dfrac{12}{\left(x+4\right)^2}
    $$

    Once we have substituted, we can either use cross-multiplication or the idea of the inverse to solve for $x$.

    $$
    \begin{align*} 12(x+4)^2 &= 12(25) \\ (x+4)^2 &= 25 \\ x &= \pm\sqrt{25}-4 \\ x &= \pm5-4 \end{align*}
    $$

    So, $x=1$ or $x=-9$ at the points on $y=\dfrac{3x}{x+4}$ where $\dfrac{dy}{dx}=\dfrac{12}{25}$.

    Let's now solve for their corresponding $y$ values to get the $x$ and $y$-coordinate for both points.

    $$
    \begin{align*} y &= \dfrac{3(1)}{(1) + 4} \\ &= \dfrac{3}{5} \end{align*}
    $$

    $$
    \begin{align*} y &= \dfrac{3(-9)}{(-9) + 4} \\ &= \dfrac{27}{5} \end{align*}
    $$

    Solving for the corresponding $y$-values, we have the two points $\left(1,\frac{3}{5}\right)$ and $\left(-9,\frac{27}{5}\right)$.

#### Check Your Understanding D

##### Question

Find the values of $x$ such that $\dfrac{dy}{dx}=0$ if $y=\dfrac{4x}{x^{2}+9}$.

??? success "Answer"

    $x=\pm3$

    **Feedback**

    Using the quotient rule,

    $\begin{aligned} \dfrac{dy}{dx}&=\dfrac{\dfrac{d}{dx}(4x)(x^{2}+9)-(4x)\dfrac{d}{dx}(x^{2}+9)}{(x^{2}+9)^{2}} \\ &=\dfrac{4(x^{2}+9)-(4x)(2x)}{(x^{2}+9)^{2}} \\ &=\dfrac{4(9-x^{2})}{(x^{2}+9)^{2}} \end{aligned}$

    Therefore $\dfrac{dy}{dx}=0$ if and only if $9-x^{2}=0$, or $x=\pm3$.

#### Example 3

Let's try one more example.

Determine $\dfrac{dy}{dx}$ if $y = \dfrac{8\sqrt{x}-1}{x^3 + 1}$ using the quotient rule.

??? success "Solution"

    Before differentiating this expression, rather than having $\sqrt{x}$, let's apply $\dfrac{1}{2}$ as an exponent to $x$, and then differentiate using our power rule.

    $$
    y = \dfrac{8x^{\frac{1}{2}}-1}{x^3 + 1}
    $$

    $$
    \dfrac{dy}{dx} = \dfrac{(4x^{-\frac{1}{2}})(x^3 + 1) - (8\sqrt{x}-1)(3x^2)}{(x^3 + 1)^2}
    $$

    Again, let's multiply the first and second terms in the numerator separately, and then perform the subtraction. In this case we're going to have multiple rational exponents.

    $$
    \dfrac{dy}{dx} = \dfrac {4x^{\frac{5}{2}} + 4x^{-\frac{1}{2}} - 24x^2\sqrt{x}+3x^2}{(x^3 + 1)^2}
    $$

    Let's now simplify some of these rational exponents by the method of rationalizing. Let's multiply this expression by $\dfrac{\sqrt{x}}{\sqrt{x}}$.

    $$
    \dfrac{dy}{dx} =\dfrac{\sqrt{x}}{\sqrt{x}}\left[ \dfrac {4x^{\frac{5}{2}} + 4x^{-\frac{1}{2}} - 24x^2\sqrt{x}+3x^2}{(x^3 + 1)^2}\right]
    $$

    Simplifying these terms, we have the answer

    $$
    \dfrac{dy}{dx} =\dfrac {-20x^{3} +3x^2\sqrt{x} + 4}{\sqrt{x}(x^3 + 1)^2}
    $$

#### Challenge Question

*Try this on your own and then see the solution.*\
Show that there are no tangents to the curve $f(x)=\dfrac{5x+2}{x+2}$ that have a negative slope.

??? success "Solution"

    We will show that $f'(x) \gt 0$ for all $x$ in the domain of $f(x)$.

    Note that the domain of $f(x)$ is $\{x\in\mathbb{R} \mid x \neq -2\}$.

    $$
    \begin{align*} f'(x) &= \dfrac{5(x+2)-(5x+2)(1)}{(x+2)^2} \\ &= \dfrac{5x+10-5x-2}{(x+2)^2} \\ &= \dfrac{8}{(x+2)^2} \end{align*}
    $$

    So, $f'(x)=\dfrac{8}{(x+2)^2}$.

    Since $8 \gt 0$ and $(x+2)^2 \gt 0$ for all values of $x \neq -2$, then $f'(x)\gt 0$ for all $x$ in the domain of $f(x)$.

    Therefore, every tangent to the curve $f(x)=\dfrac{5x+2}{x+2}$ has positive slope.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 02 |
| Lesson Part 2: Check Your Understanding C | Question 03 |
| Lesson Part 2: Check Your Understanding D | Question 04—Version 2 |

## Review

### Question 1

Let $f(x)=\dfrac{g(x)}{h(x)}$ and consider the following table of values:

|   |   |   |   |
| --- | --- | --- | --- |
| $g(5)$ | $h(5)$ | $g^{\prime}(5)$ | $h^{\prime}(5)$ |
| $-3$ | $5$ | $4$ | $-2$ |

What is the value of $f^{\prime}(5)$?

??? success "Answer"

    The value of $f^{\prime}(5)$ is $\dfrac{14}{25}$.

    **Feedback**

    Since $f(x)=\dfrac{g(x)}{h(x)}$, we have

    $f^{\prime}(x)=\dfrac{g^{\prime}(x) \cdot h(x)-g(x) \cdot h^{\prime}(x)}{[h(x)]^{2}}$

    by the quotient rule, provided that $h(x) \neq 0$.

    It follows that

    $f^{\prime}(5)=\dfrac{g^{\prime}(5) \cdot h(5)-g(5) \cdot h^{\prime}(5)}{[h(5)]^{2}}$

    Since $h(5) \neq 0$ from the table.

    Substituting the values from the given table, we find that

    $f^{\prime}(5)=\dfrac{(4) \cdot (5) - (-3) \cdot (-2)}{[5]^{2}} = \dfrac{14}{25}$.

### Question 2

Use the quotient rule to differentiate the function $f(x)=\dfrac{2x-3}{5x-4}$.

??? success "Answer"

    $f^{\prime}(x)=\dfrac{7}{(5x-4)^{2}}$

    **Feedback**

    If $f(x)=\dfrac{g(x)}{h(x)}$ and $h(x) \neq 0$ then

    $f^{\prime}(x)=\dfrac{g^{\prime}(x) \cdot h(x)-g(x) \cdot h^{\prime}(x)}{[h(x)]^{2}}$

    by the quotient rule.

    Since $g(x)=2x-3$, $g^{\prime}(x)=2$; since $h(x)=5x-4$, $h^{\prime}(x)=5$. Therefore

    $f^{\prime}(x)=\dfrac{(2)(5x-4) - (2x-3)(5)}{(5x-4)^{2}} = \dfrac{7}{(5x-4)^{2}}$, $x \neq \dfrac{4}{5}$

### Question 3

Find the value of$f^{\prime}(-2)$ if $f(x)=\dfrac{x^{2}}{x-3}$.

??? success "Answer"

    $f^{\prime}(-2)=0.64$

    **Feedback**

    Since $f(x)=\dfrac{g(x)}{h(x)}$, where $g(x)=x^{2}$ and $h(x)=x-3$, we have

    $f^{\prime}(x)=\dfrac{g^{\prime}(x) \cdot h(x)-g(x) \cdot h^{\prime}(x)}{[h(x)]^{2}}$, by the quotient rule.

    Since $g^{\prime}(x)=2x$ and $h^{\prime}(x)=1$, we have

    $f^{\prime}(x)=\dfrac{[2x][x-3]-x^{2}}{(x-3)^{2}} = \dfrac{x^{2}-6x}{(x-3)^{2}}$.

    Finally, we substitute $x=-2$ into the above expression to get $f^{\prime}(x)=\dfrac{16}{25}\approx0.64$.

### Question 4—Version 1

Find the values of $x$ such that $\dfrac{dy}{dx}=0$ if $y=\dfrac{x^{2}}{x-3}$.

??? success "Answer"

    $x=0, 6$

    **Feedback**

    Using the quotient rule,

    $\begin{aligned} \dfrac{dy}{dx}&=\dfrac{\dfrac{d}{dx}(x^{2})(x-3)-(x^{2})\dfrac{d}{dx}(x-3)}{(x-3)^{2}} \\ &=\dfrac{2x(x-3)-(x^{2})(1)}{(x-3)^{2}} \\ &=\dfrac{x^{2}-6x}{(x-3)^{2}} \end{aligned}$

    Therefore $\dfrac{dy}{dx}=0$ if and only if $x^{2}-6x=x(x-6)=0$. Thus $x=0$ or $x=6$.

### Question 4—Version 2

Find the values of $x$ such that $\dfrac{dy}{dx}=0$ if $y=\dfrac{4x}{x^{2}+9}$.

??? success "Answer"

    $x=\pm3$

    **Feedback**

    Using the quotient rule,

    $\begin{aligned} \dfrac{dy}{dx}&=\dfrac{\dfrac{d}{dx}(4x)(x^{2}+9)-(4x)\dfrac{d}{dx}(x^{2}+9)}{(x^{2}+9)^{2}} \\ &=\dfrac{4(x^{2}+9)-(4x)(2x)}{(x^{2}+9)^{2}} \\ &=\dfrac{4(9-x^{2})}{(x^{2}+9)^{2}} \end{aligned}$

    Therefore $\dfrac{dy}{dx}=0$ if and only if $9-x^{2}=0$, or $x=\pm3$.

### Question 5

Let $f(x)=\dfrac{g(x)}{h(x)}$ and consider the following table of values:

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| $g(15)$ | $h(15)$ | $g^{\prime}(15)$ | $h^{\prime}(15)$ | $f^{\prime}(15)$ |
| $-3$ | 1 | $4$ | ? | 0 |

What is the value of $f^{\prime}(15)$?

??? success "Answer"

    The value of $f^{\prime}(5)$ is $-\dfrac{4}{3}$.

    **Feedback**

    Since $f(x)=\dfrac{g(x)}{h(x)}$, we have

    $f^{\prime}(x)=\dfrac{g^{\prime}(x) \cdot h(x)-g(x) \cdot h^{\prime}(x)}{[h(x)]^{2}}$,

    by the quotient rule, provided that $h(x) \neq 0$.

    It follows that

    $f^{\prime}(15)=\dfrac{g^{\prime}(15) \cdot h(15)-g(15) \cdot h^{\prime}(15)}{[h(15)]^{2}}$

    Since $h(15) \neq 0$ from the table.

    Substituting the values from the given table, we find that

    $f^{\prime}(5)=\dfrac{(4) \cdot (1) - (-3) \cdot f^{\prime}(15)}{[1]^{2}}$.

    Solving for $h^{\prime}(15)$ in the above equation we get.

    $f^{\prime}(5)=\dfrac{(4) \cdot (1) - (-3) \cdot [1]^{2}}{-3}= \dfrac{4}{3}$ .

    Alternatively, we could observe that

    $f(x)=\dfrac{g(x)}{h(x)} \Rightarrow h(x)=\dfrac{g(x)}{f(x)}$

    and us the quotient rule to differentiate $h(x)$ directly.

## Exercises

1.  Use the quotient rule to differentiate the following functions.

    <!-- -->

    a.  $f(x) = \dfrac{x + 1}{2 - x}$
    b.  $g(x) = \dfrac{x}{x^2 - 1}$
    c.  $f(t) = \dfrac{t^2 + 1}{3t - 2}$
    d.  $h(s) = \dfrac{s}{\sqrt{s} + 1}$

2.  Find $f'(x)$ and $f'(c)$ for each of the following.

    <!-- -->

    a.  $f(x) = \dfrac{x - 1}{x + 1},\ c = 3$
    b.  $f(x) = \dfrac{x^2 - 2}{x - 1},\ c = 2$

3.  Find $\dfrac{d}{dt} \left( \dfrac{\sqrt{t} - 1}{t + 1} \right)$ at $t = 1$.

4.  Given $g(2) = 4, g'(2) = -1, h(2) = -2$, and $h'(2) = 3,$ find $f'(2)$ if $f(x) = \dfrac{g(x)}{h(x)}$.

5.  Find an equation of the tangent line to the graph of $f$ at the indicated point.

    <!-- -->

    a.  $f(x) = \dfrac{x}{x - 1}$ at the point $(2, 2)$.
    b.  $f(x) = \dfrac{3x}{x - 2}$ at the point $(1, -3)$.

6.  Find the equations of all horizontal lines that are tangent to the curve $y = \dfrac{x^2 - 3}{x - 2}$.

7.  Find the $x$ and $y$ coordinates of the point(s) on the curve $y = \dfrac{2x - 1}{3x + 1}$ where the tangent line is parallel to the line $y = 5x - 2$.

8.  Find the equation of the tangent line to the curve $f(x) = \dfrac{x^2 - 10}{x^2 - 8}$ at the point on the curve whose $x$-coordinate is $3$.

9.  Given $s = \dfrac{t^2 - 2t + 1}{t^3 + 1}$ and $s'(2) = \dfrac{2}{a}$, find $a$.

10. Given $f'(1) = 4, g'(1) = -2, f(1) = 1,$ and $g(1) = 1$, find $h'(1)$ if $h(x) = \dfrac{xg(x) + 7}{f(x)}$.

11. Let $y = \dfrac{\sqrt[3]{x}}{x^2 + 1}$. Find all values of $x$ for which the tangent line to the given curve is horizontal.

??? success "Answers"

    1.  <!-- -->

        a.  $h'(x) = \dfrac{3}{(2 - x)^2}$
        b.  $g'(x) = \dfrac{-x^2 - 1}{(x^2 - 1)^2}$
        c.  $f'(t) = \dfrac{3t^2 - 4t - 3}{(3t - 2)^2}$
        d.  $h'(s) = \dfrac{\sqrt{s} + 2}{2(\sqrt{s} + 1)^2}$

    2.  <!-- -->

        a.  $\dfrac{1}{8}$
        b.  $2$

    3.  $\dfrac{1}{4}$

    4.  $-\dfrac{5}{2}$

    5.  <!-- -->

        a.  $y = -x + 4$
        b.  $y = -6x + 3$

    6.  $y = 2, y = 6$

    7.  $(0, -1)$ and $\left( -\frac{2}{3}, \frac{7}{3} \right)$

    8.  $y = 12x - 37$

    9.  $a = 27$

    10. $-33$

    11. $x = \pm \dfrac{\sqrt{5}}{5}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} f'(x) &= \dfrac{(x + 1)(1) - (x - 1)(1)}{(x + 1)^2} \\ &= \dfrac{2}{(x + 1)^2} \\ f'(3) &= \dfrac{2}{((3) + 1)^2} \\ &= \frac{1}{8} \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} f'(x) &= \dfrac{(x - 1)(2x) - (x^2 - 2)(1)}{(x - 1)^2} \\ &= \dfrac{x^2 - 2x + 2}{(x - 1)^2} \\ f'(2) &= \dfrac{(2)^2 - 2(2) + 2}{((2) - 1)^2} \\ &= 2 \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  Using the quotient rule,

        $$
        \begin{align*} f'(x) &= \dfrac{h(x)g'(x) - g(x)h'(x)}{(h(x))^2} \\ f'(2) &= \dfrac{h(2)g'(2) - g(2)h'(2)}{(h(2))^2} \\ &= \dfrac{(-2)(-1) - (4)(3)}{(-2)^2} \\ &= -\frac{5}{2} \end{align*}
        $$

    5.  There is no solution provided for this question.

    6.  First, find the slope of the curve at an arbitrary point, which is given by the value of $y'$ at that point.

        $$
        \begin{align*} y' &= \dfrac{(x - 2)(2x) - (x^2 - 3)(1)}{(x - 2)^2} \\ &= \dfrac{x^2 - 4x + 3}{(x - 2)^2} \end{align*}
        $$

        The tangent is horizontal when $y' = 0$, thus $\dfrac{x^2 - 4x + 3}{(x - 2)^2} = 0$ when $x^2 - 4x + 3 = 0$ but $x - 2 \neq 0$.

        $$
        \begin{align*} x^2 - 4x + 3 &= 0 \\ (x - 3)(x - 1) &= 0 \\ x &= 1, 3 \end{align*}
        $$

        Therefore, the horizontal tangents occur at $x = 1, 3$. The corresponding $y$ values are obtained by substituting these values for $x$ in the equation for $y$. Doing so gives the equations of the horizontal tangents as $y = 2$ when $x = 1$, and $y = 6$ for $x = 3$.

    7.  There is no solution provided for this question.

    8.  Note that $f(3) = \dfrac{(3)^2 - 10}{(3)^2 - 8} = -1$. To find $f'(3)$, first find $f'(x)$ using the quotient rule.

        $$
        f'(x) = \dfrac{(x^2 - 8)(2x) - (x^2 - 10)(2x)}{(x^2 - 8)^2}
        $$

        Substituting the value of $x = 3$, gives

        $$
        f'(3) = \dfrac{((3)^2 - 8)(2(3)) - ((3)^2 - 10)(2(3))}{((3)^2 - 8)^2} = 12
        $$

        Therefore, the equation of the tangent line is $y + 1 = 12(x - 3)$, or $y = 12x - 37$.

    9.  First, find $s'(t)$ using the quotient rule.

        $$
        s'(t)= \dfrac{(2t-2)(t^3+1)-(t^2-2t+1)(3t^2)}{(t^3+1)^2}
        $$

        Substituting the value of $t=2$, gives

        $$
        \begin{align*}s'(2) &= \dfrac{(2)(9)-(1)(12)}{81} \\ &=\dfrac{6}{81}=\dfrac{2}{27}\end{align*}
        $$

        Since we are given that $s'(2)=\dfrac{2}{a}$, we have that

        $$
        \begin{align*} \dfrac{2}{27} &= \dfrac{2}{a} \\ a &=27 \end{align*}
        $$

    10. Let $G(x) = xg(x) + 7$. Then, $G'(x) = xg'(x) + g(x)$ by the product rule. Applying the quotient rule,

        $$
        \begin{align*} h'(x) &= \dfrac{f(x)G'(x) - G(x)f'(x)}{(f(x))^2} \\ &= \dfrac{f(x)[xg'(x) + g(x)] - [xg(x) + 7]f'(x)}{(f(x))^2} \end{align*}
        $$

        Since $f(1) = 1, g(1) = 1, f'(1) = 4$, and $g'(1) = -2$, we have

        $$
        \begin{align*} h'(1) &= \dfrac{f(1)[(1)'(1) + g(1)] - [(1)(1) + 7]f'(1)}{(f(1))^2} \\ &= \dfrac{(1)[(-2) + 1] - [1 + 7](4)}{(1)^2} \\ &= -1 - 8(4) \\ &= -33 \end{align*}
        $$

    11. First, find $y'$ using the quotient rule.

        $$
        y'=\dfrac{\frac{1}{3}x^{-\frac{2}{3}}(x^2+1)-x^{\frac{1}{3}}(2x)}{(x^2+1)^2}
        $$

        Setting $y'=0$,

        $$
        \begin{align*} 0 &=\dfrac{\frac{1}{3}x^{-\frac{2}{3}}(x^2+1)-x^{\frac{1}{3}}(2x)}{(x^2+1)^2} \\ 0&=\dfrac{1}{3}\left (\dfrac{x^2+1}{x^{\frac{2}{3}}}\right ) -2x^{\frac{4}{3}} \\ 2x^{\frac{4}{3}} &= \dfrac{1}{3}\left (\dfrac{x^2+1}{x^{\frac{2}{3}}}\right ) \\ 6\left(x^{\frac{4}{3}}\right)\left(x^{\frac{2}{3}}\right) &=x^2+1 \\ 6x^2&=x^2+1\\ 5x^2-1 &=0 \\ x^2 &=\dfrac{1}{5} \\x&= \pm \sqrt{\dfrac{1}{5}} = \pm \dfrac{1}{\sqrt{5}}=\pm \dfrac{\sqrt{5}}{5}\end{align*}
        $$

        Therefore, at $x=+\dfrac{\sqrt{5}}{5}$ and $x=-\dfrac{\sqrt{5}}{5}$ the tangent line is horizontal to the curve.
