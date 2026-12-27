---
title: "Optimization Problems in Economics"
source: "https://courseware.cemc.uwaterloo.ca/11/23/assignments/163"
course: "Calculus and Vectors"
---

# Optimization Problems in Economics

## Lesson Part 1

### Introduction

In the real world, companies (especially in finance) are very often tasked with finding an optimal solution to a problem.

Economists carefully analyse the rates of change of cost, revenue, and profit of a company to determine if they exceeded, met, or fell below projected results.

Companies then make evidence based decisions to ensure that they will be able to sustain operations.

Before we look at how calculus can be used in economics, we need to become familiar with some important definitions.

#### Definitions in Economics

| Term | Symbol | Definition |
| --- | --- | --- |
| Cost | $C(x)$ | The amount of money spent to produce $x$ units of some product. |
| Revenue | $R(x)$ | The amount of money collected from selling $x$ units. |
| Profit | $P(x)$ | The difference between cost and revenue to produce and sell $x$ units. |

Economists use the term marginal to indicate the rate of change in cost, revenue, or profit with respect to the number of units produced, $x$.

For instance, marginal cost refers to the rate of change with respect to $x$ in cost to produce $x$ units.

Ultimately, a company is most interested in its marginal profit which tells them the per unit net income of the company after producing and selling $x$ units.

Since profit is the difference between cost and revenue, it relies heavily on the number of units sold which is directly related to the price charged per unit.

A consumer's decision to purchase an item and the quantity that they are willing to buy is largely influenced by the sale price.

A low price per unit will result in many people purchasing units. However, if the price increases, fewer units will be sold.

The demand function, $p(x)$, is the price per unit that a company should charge in order to sell $x$ units.

Thus, the revenue function is the product of the demand function, $p(x)$, and the number of units sold, $x$. So, our formula for revenue is

$$
R(x)=p(x)\cdot x
$$

## Lesson Part 2

Let's now work through an example.

### Example 1

A fast food restaurant chain wishes to market and produce an ice cream dessert for the launch of the next blockbuster movie release. The owner of the fast food chain hires a mathematician to produce the demand and cost functions for this ice cream dessert. Based on market trials and the projected monthly sales of $x$ ice cream desserts, the demand function is found to be

$$
p(x)=\dfrac{30\, 000-x}{15\,000}
$$

The total cost (in dollars) of producing $x$ ice cream desserts is

$$
C(x)=3500+0.76x
$$

Remember, when you see the word marginal, we're being asked for the rate of change.

#### Example 1—Part A

Determine the marginal revenue for monthly sales of $5000$ ice cream desserts.

??? success "Solution"

    Recall that revenue is calculated by $R(x)=p(x) \cdot x$, where $p(x)$ is the demand function and $x$ is the number of ice cream desserts produced.

    Therefore, the revenue function, measured in dollars, is

    $$
    \begin{align*}R(x) & =\left(\dfrac{30\, 000-x}{15\, 000}\right) (x) \\ & =2x-\dfrac{1}{15\, 000}x^2\end{align*}
    $$

    To find the marginal revenue, we differentiate the revenue function $R(x)$ which gives

    $$
    R'(x)=2-\dfrac{1}{7500}x
    $$

    To find the marginal revenue for monthly sales of $5000$ ice cream desserts, we substitute $x=5000$ into $R'(x)$.

    $R'(5000)=2-\dfrac{1}{7500}(5000)\approx \$1.33$ per ice cream dessert

    So what is the meaning of this value?

    Therefore, if the company's monthly sales of ice cream desserts is $5000$, the company's revenue increases by approximately $\$1.33$ per dessert sold.

#### Example 1—Part B

Determine the profit function.

??? success "Solution"

    The profit, $P(x)$, is the difference between the revenue, $R(x)$, and the cost, $C(x)$.

    The profit function, measured in dollars, is given by

    $$
    P(x) = R(x)-C(x)
    $$

    Now, let's substitute the revenue function and the cost function into the equation for profit.

    $$
    \begin{align*}P(x) & =R(x)-C(x) \\ & =\left(2x-\dfrac{1}{15\, 000}x^2\right)-\left( 3500+0.76x\right) \\ & =-\dfrac{1}{15\, 000}x^2+1.24x-3500\end{align*}
    $$

#### Example 1—Part C

Determine the marginal profit for monthly sales of $5000$ ice cream desserts.

??? success "Solution"

    To find the marginal profit, we differentiate the profit function.

    $$
    \begin{align*} P(x) & =-\dfrac{1}{15000}x^2+1.24x-3500 \\ P'(x) & =-\dfrac{1}{7500}x+1.24\end{align*}
    $$

    To find the marginal profit for monthly sales of $5000$ ice cream desserts, we substitute $x=5000$ into $P'(x)$.

    $P'(5000)=-\dfrac{1}{7500}(5000)+1.24\approx \$0.57$ per ice cream dessert

    This value tells us that if the company's monthly sales of ice cream desserts is $5000$, the company's profit increases by approximately $\$ 0.57$ per dessert sold.

    Now that we've seen an example that involved calculating marginal revenue and profit, it is a good idea to pause and interpret these numerical values.

    How do we interpret a marginal profit of $P'(5000)=\$0.57$?

    In economics, the term “marginal profit” means “the additional profit derived from producing one more unit of the commodity.”

    For example, the marginal profit, for a production level of $5000$ desserts, is the profit to be gained by producing the $5001^{st}$ dessert.

    This is equal to

    $$
    P(5001)-P(5000)
    $$

    the extra profit derived from producing $5001$ desserts instead of $5000$.

    As is often the case in calculus, we use a continuous (and differentiable) approximation, $P(x)$, of the profit function to study the finances of the company.

    If $x$ is large, then the value of $P'(5000)$ provides a good approximation for the value of $P(5001)-P(5000)$.

    A good question to ask is can you use the definition of the derivative to see why this is a good approximation?

    In calculus, we define “marginal profit” to be the rate of change of the profit function, $P'(x)$, which approximates the profit derived from producing “one more unit.”

    So how do we interpret the numerical value?

    Therefore, $P'(5000)=\$ 0.57$ means that the additional profit derived from producing the $5001^{st}$ dessert is *approximately* $\$0.57$.

    Note that there's no guarantee that this value is positive. It is possible that producing one more unit of a commodity could result in the company actually losing money. This topic will be examined further in the student exercises.

### Check Your Understanding A

#### Question

Suppose that it costs $C(x)=0.01 x^2+0.72 x+3.90$ dollars to produce $x$ water bottles, and that a price per unit $p(x)=-0.02 x+1.30$ is needed to sell all $x$ units.

<!-- -->

a.  Find the revenue function, $R(x)$.
b.  Find the profit function, $P(x)$.
c.  Find the marginal profit if $x=7$.

??? success "Answer"

    <!-- -->

    a.  Revenue function $R(x)=-0.02 x^2+1.30 x$.
    b.  Profit function $P(x)=-0.03 x^2+0.58 x-3.90$.
    c.  Marginal profit if $x=7$ is approximately $\$ 0.16$.

    **Feedback**

    <!-- -->

    a.  The demand function, $p(x)$, is the price per unit that a company should charge in order to sell $x$ units. Thus, the revenue function, $R(x)$, is the product of the demand function, $p(x)$, and the number of units sold, $x$.

        $$
        \begin{aligned} R(x) &=p(x) \cdot x \\ &=(-0.02 x+1.30) x \\ &=-0.02 x^2+1.30 x \end{aligned}
        $$

    b.  The profit, $P(x)$, is the difference between the revenue, $R(x)$, and the cost, $C(x)$.

        $$
        \begin{aligned} P(x) &=R(x)-C(x) \\ &=\left(-0.02 x^2+1.30 x\right)-\left(0.01 x^2+0.72 x+3.90\right) \\ &=-0.03 x^2+0.58 x-3.90 \end{aligned}
        $$

    c.  To find the marginal profit, we differentiate the profit function, $P(x)$, which gives

        $$
        P^{\prime}(x)=-0.06 x+0.58
        $$

        To find the marginal profit for the monthly sales of 7 water bottles, we substitue $x=7$ into $P^{\prime}(x)$.

        $$
        \begin{aligned} P^{\prime}(7) &=-0.06(7)+0.58 \\ &=0.16 \end{aligned}
        $$

        Therefore, the profit derived from producing and selling the $8^{\text {th }}$ water bottle is approximately $\$ 0.16$.

## Lesson Part 3

We're now going to work through a more challenging example. In this example, we are not given the demand function. Here, we're going to be given some market research. We will have to make the demand function, which ultimately then helps us make the revenue function, and, therefore, we can make the profit function. Here we go.

### Challenge Question

A sporting goods company sells $2000$ Frisbees a month at a price of $\$10$ each. After conducting market research, the company believes that sales will increase by $250$ Frisbees for each $\$0.25$ decrease in price.

#### Challenge Question—Part A

Determine the demand function.

??? success "Solution"

    For every $\$0.25$ decrease in price from the original sale price of $\$10$, we know that the number of Frisbees sold increases by $250$.

    So, we begin to make the demand function by determining how many $\$0.25$ decreases in price the company may have made.

    The difference between the original price, $\$10$, and the current sale price, $p$, is given by the function $10-p$.

    To determine the number of $\$0.25$ decreases in price, we divide this difference by $0.25$; i.e., $\dfrac{10-p}{0.25}$.

    Thus, the increase in the number of Frisbees sold is given by the expression

    $$
    250\left( \dfrac{10-p}{0.25}\right)
    $$

    In other words, $250$ times the number of $\$0.25$ decreases in price.

    Therefore, the total quantity, $x$, of Frisbees sold per month is found by the function

    $$
    x=2000+250\left(\dfrac{10-p}{0.25}\right)
    $$

    Remember, the demand function was represented by $p$. So to determine the demand function, we first simplify and then rearrange this equation to solve for $p$.

    $$
    \begin{align*} x & =2000+250\left(\dfrac{10-p}{0.25}\right) \\ x & =12\, 000-1000p \\ p & =12-0.001x \end{align*}
    $$

    Therefore, the demand function is $p(x)=12-0.001x$.

#### Challenge Question—Part B

If the cost function of producing $x$ Frisbees is $C(x)=0.003x^2-9.215x+5500$, determine the profit function.

??? success "Solution"

    Recall that revenue is calculated by $R(x)=p(x)\cdot x$, where $p(x)$ is the demand function.

    Therefore, the revenue function is

    $$
    \begin{align*} R(x) & =(12-0.001x) (x) \\ & =12x-0.001x^2 \end{align*}
    $$

    Now that we have a function for revenue, we can use this revenue function to determine a function for profit.

    The profit, $P(x)$, is the difference between the revenue, $R(x) = 12x-0.001x^2$, and the cost, $C(x)=0.003x^2-9.215x+5500$.

    The profit function is given by

    $$
    \begin{align*} P(x) & =R(x)-C(x) \\ & =(12x-0.001x^2)-(0.003x^2-9.215x+5500) \\ & =-0.004x^2+21.215x-5500\end{align*}
    $$

#### Challenge Question—Part C

How many Frisbees should the company set as a sales target each month in order to maximize profit? At what sale price could the company expect to sell this number of Frisbees?

??? success "Solution"

    We will start by finding any critical points of $P(x)$.

    The company's profit will be maximized when the marginal profit $P'(x)$ is $0$, since

    $$
    P(x)=-0.004x^2+21.215x-5500
    $$

    is a quadratic polynomial.

    Differentiating $P(x)$, we have

    $$
    P'(x)=-0.008x+21.215
    $$

    Since the derivative is defined for all $x$, critical points will occur when $P'(x)$ is equal to 0. Substituting $P'(x)=0$ and solving for $x$, gives

    $$
    \begin{align*} 0 & =-0.008x+21.215 \\ x & =\dfrac{21.215}{0.008} \\ & =2651.875\text{ Frisbees} \end{align*}
    $$

    Therefore, $P(x)$ has a local extreme at $x=2651.875$.

    Since $P(x)$ is a quadratic polynomial opening downwards, this local extreme must be a maximum. Let's prove this using calculus.

    Since the number of Frisbees sold must be a whole number, we consider producing either $2651$ or $2652$ Frisbees.

    First, let's verify that $P(x)$ indeed has a local maximum at $x=2651.875$.

    Recall the following formulas

    $$
    \begin{align*} P(x)& = -0.004x^2+21.215x-5500\\ P'(x) &= -0.008x+21.215\end{align*}
    $$

    Setting up our table, we test values of $P'(x)$, where $x$ is less than and greater than this critical point.

    |   | $x \lt 2651.875$ | $x \gt 2651.875$ |
    | --- | --- | --- |
    | $P'(x)$ | $P'(x) \gt 0$ | $P'(x) \lt 0$ |
    | $P(x)$ | Increasing | Decreasing |

    We find that $P'(x) \gt 0$ when $x$ is less than this critical point, and that $P'(x) \lt 0$ when $x$ is greater than this critical point. So we conclude that $P(x)$ is increasing to the left of the critical point and decreasing to the right of the critical point.

    We conclude that $P(x)$ has a local maximum (and an absolute maximum) at $x=2651.875$.

    The maximum value of the function $P(x)$ is $P(2651.875)\approx \$22~629.76$.

    This maximum cannot be attained exactly since we cannot sell fractions of Frisbees, so we test the function values of the whole numbers just to the right and left of $x=2651.875$.

    So we will consider producing either $2651$ or $2652$ Frisbees. Now which of these production levels do you expect to maximize profit? It's tempting to automatically conclude that the way to maximize the profit is to round up to $2652$ units, but this is not necessarily the case. So let's test the function values of these whole numbers just to be sure.

    $$
    \begin{align*}P(2651)& =-0.004(2651)^2+21.215(2651)-5500=\$ 22~629.761\\ P(2652) &=-0.004(2652)^2+21.215(2652)-5500=\$ 22~629.764\end{align*}
    $$

    Here we see that the profit at each of these points is very similar, but is slightly larger at $2652$.

    We conclude that the profit is maximized with a sales target of $2652$ Frisbees.

    Since the two profits are equal to the nearest cent, the profit can also be maximized by producing $2651$ Frisbees.

    Now why does this make sense?

    Since the profit function is a downward opening parabola, with a maximum at the vertex, $x=2651.875$, it makes sense to pick the production value that is “closest” to this vertex.

    So the value $2652$ doesn't maximize the profit because it's larger than $2651$, but because it's closer to the critical point than $2651$ is. So since the parabola is symmetric about its vertex, being closer to the vertex translates to a higher profit. This is because its corresponding function value is closer to the maximum value at the vertex.

    Finally, we need to find what sale price should the company use if they expect to sell this number of Frisbees. To answer this part, we need the demand function, $p=12-0.001x$.

    To sell $2652$ Frisbees, the company should set the sale price to be

    $$
    p=12-0.001(2652)\approx \$9.35 \text{ per Frisbee}
    $$

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |

## Review

### Question 01

Suppose that it costs $C(x)=0.01 x^2+0.72 x+3.90$ dollars to produce $x$ water bottles, and that a price per unit $p(x)=-0.02 x+1.30$ is needed to sell all $x$ units.

<!-- -->

a.  Find the revenue function, $R(x)$.
b.  Find the profit function, $P(x)$.
c.  Find the marginal profit if $x=7$.

??? success "Answer"

    <!-- -->

    a.  Revenue function $R(x)=-0.02 x^2+1.30 x$.
    b.  Profit function $P(x)=-0.03 x^2+0.58 x-3.90$.
    c.  Marginal profit if $x=7$ is approximately $\$ 0.16$.

    **Feedback**

    <!-- -->

    a.  The demand function, $p(x)$, is the price per unit that a company should charge in order to sell $x$ units. Thus, the revenue function, $R(x)$, is the product of the demand function, $p(x)$, and the number of units sold, $x$.

        $$
        \begin{aligned} R(x) &=p(x) \cdot x \\ &=(-0.02 x+1.30) x \\ &=-0.02 x^2+1.30 x \end{aligned}
        $$

    b.  The profit, $P(x)$, is the difference between the revenue, $R(x)$, and the cost, $C(x)$.

        $$
        \begin{aligned} P(x) &=R(x)-C(x) \\ &=\left(-0.02 x^2+1.30 x\right)-\left(0.01 x^2+0.72 x+3.90\right) \\ &=-0.03 x^2+0.58 x-3.90 \end{aligned}
        $$

    c.  To find the marginal profit, we differentiate the profit function, $P(x)$, which gives

        $$
        P^{\prime}(x)=-0.06 x+0.58
        $$

        To find the marginal profit for the monthly sales of 7 water bottles, we substitue $x=7$ into $P^{\prime}(x)$.

        $$
        \begin{aligned} P^{\prime}(7) &=-0.06(7)+0.58 \\ &=0.16 \end{aligned}
        $$

        Therefore, the profit derived from producing and selling the $8^{\text {th }}$ water bottle is approximately $\$ 0.16$.

## Exercises

1.  Suppose that the cost of producing $x$ units of an item is given by

    $$
    C(x) = 1400 + 150x - 1.2x^2 + 0.001x^3
    $$

    and that the demand function is $p(x) = 990 - 3x$.

    <!-- -->

    a.  Find the profit function, $P(x)$.
    b.  Find the production level that will maximize profit.

2.  The total cost of producing $x$ units of a certain item is $C(x)$ (in thousands of dollars), where $C(x) = x^3 - 20x^2 + 179x + 242$. If $A(x) = \dfrac{C(x)}{x}$ is the average cost function, determine the level of production that will minimize the average cost if the company has agreed to produce between three and fifteen units of the item.\
    **Read the following before attempting exercise 3.**

**Definition:** If $C(x)$ is the total cost of producing $x$ units of a commodity, then the marginal cost of producing $x_0$ units is the derivative,

$$
C'(x_0) = \lim_{h \to 0} ~ \dfrac{C(x_0 + h) - C(x_0)}{h}
$$

If $x_0$ is large and $h$ is small, then $C'(x_0) \approx \dfrac{C(x_0 + h) - C(x_0)}{h}$. In particular, if $h = 1$, we have $C'(x_0) \approx C(x_0 + 1) - C(x_0)$. This represents the cost of producing the $\left( x_0 + 1 \right)^{st}$ unit.

So, if $x_0$ is relatively large, $C'(x_0)$ approximates the cost of producing the $\left( x_0 + 1 \right)^{st}$ unit of a commodity.

Similarly, if $R(x)$ is the revenue generated by producing $x$ units and $P(x)$ is the corresponding profit, $R'(x)$ is the marginal revenue approximating the additional revenue generated by producing one more unit and $P'(x)$ is the marginal profit approximating the additional profit obtained by producing one more unit.

<!-- -->

3.  A company estimates that when $x$ units of a particular item are produced, the total cost will be $C(x) = \frac{1}{8}x^2 + 3x + 98$ dollars. They also project that in order to sell all $x$ units, the price needs to be $p(x) = \frac{1}{3} (75 - x)$ dollars per unit.

    <!-- -->

    a.  Determine the marginal cost function and the marginal revenue function.
    b.  Use the marginal cost function to estimate the cost of producing the ninth unit.
    c.  Determine the actual cost of producing the ninth unit.
    d.  Use the marginal revenue function to estimate the revenue derived from the sale of the ninth unit.
    e.  Determine the actual revenue derived from the sale of the ninth unit.

4.  A manufacturer of cell phones estimates that when $x$ hundred phones are produced, the total profit will be $P(x) = -0.0035x^3 + 0.07x^2 + 25x - 200$ thousand dollars.

    <!-- -->

    a.  Determine the marginal profit function.

    b.  Use the marginal profit function to approximate the additional profit obtained from increasing production from

        <!-- -->

        i.  $10$ to $11$ hundred units
        ii. $50$ to $51$ hundred units
        iii. $80$ to $81$ hundred units

    c.  Use the results from part b) to suggest a production level for this company.

5.  A small company makes t-shirts. They can be produced for $\$2$/shirt. The shirts have been selling for $\$5$ each and at this price tourists have been buying $4000$ shirts/month. The owner plans to raise the price of shirts and expects that for each $\$1$ increase in price $400$ fewer shirts will be sold each month. What price should be charged per shirt to maximize profits?

6.  A bus company will charter a bus that holds $50$ people to groups of $35$ or more. If a group contains exactly $35$ people, then each person will pay $\$60$. In large groups, everyone's fare is reduced by $\$1$ for each person in excess of $35$. Determine the size of the group for which the bus company's revenue will be the greatest.

7.  A retailer has a bargain bin containing items to be sold at $\$10$ each. At this price they sell $25$ items per day. The average retail cost of the items in the bin is $\$5$. To stimulate sales they plan to lower the price for items in the bin and estimate that for each $25$ cent reduction in the price, $5$ more items will be sold each day. How should the items in the items in the bin be priced to maximize total daily profit if the price must remain between $\$7.00$ and $\$10.00$ per item?

8.  Ima Farmer has $60$ orange trees in her grove and harvests an average of $400$ oranges per tree in one season. She considers planting more trees but knows that the average yield per tree will be reduced by $4$ oranges for each additional tree planted on the same acreage. How many trees should Ima have in her grove to maximize yield?

??? success "Answers"

    1.  <!-- -->

        a.  $P(x) = 840x - 1.8x^2 - 1400 - 0.001x^3$
        b.  The profit is maximized when the company produces $x = 200$ units.

    2.  $11$ units.

    3.  <!-- -->

        a.  $C'(x) = \frac{1}{4}x + 3$ is the marginal cost function; $R'(x) = 25 - \frac{2}{3}x$ is the marginal revenue function.
        b.  $\$5$
        c.  $\$5.13$
        d.  $\$19.67$
        e.  $\$19.33$

    4.  <!-- -->

        a.  $P'(x) = -0.0105x^2 + 0.14x + 25$

        b.  <!-- -->

            i.  $\$25.35$
            ii. $\$5.75$
            iii. $-\$31.00$

        c.  See solutions.

    5.  $\$8.50$

    6.  $47$ or $48$

    7.  $\$8.12$ or $\$8.13$ per item

    8.  $80$ trees

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Simplifying, $A(x) = \dfrac{C(x)}{x} = \dfrac{x^3 - 20x^2 + 179x + 242}{x} = x^2 - 20x + 179 + \dfrac{242}{x}$, for $3 \leq x \leq 15$. Then $A'(x) = 2x - 20 - \dfrac{242}{x^2}$.

        For critical points, set $A'(x) = 0$, noting that $A'(x)$ is defined on the interval $3 \leq x \leq 15$. Factoring,

        $$
        \begin{align*} 0 &= 2x - 20 - \frac{242}{x^2} \\ 0 &= 2x^3 - 20x^2 - 242 \\ 0 &= 2(x^3 - 10x^2 - 121) \\ 0 &= 2(x - 11)(x^2 + x + 11) \end{align*}
        $$

        Thus, $x = 11$ or $x^2 + x + 11 = 0$; the latter has no real solutions.

        The minimum average cost will occur at a critical point or an endpoint. Checking,

        $$
        \begin{align*} A(3) &\approx 208.67 \\ A(11) &\approx 102 \\ A(15) &\approx 120.33 \end{align*}
        $$

        Therefore, to minimize average cost, the company should produce $11$ units.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Taking the derivative, the marginal profit function is $P'(x) = -0.0105x^2 + 0.14x + 25$.

        b.  Using the marginal profit function obtained in part a),

            <!-- -->

            i.  $\begin{aligned} P'(10) &= -0.0105(10)^2 + 0.14(10) + 25 \\ &= 25.35 \end{aligned}$
            ii. $P'(50) = 5.75$
            iii. $P'(80) = -31$

        c.  From part b), we see that the company's marginal profit seems to decrease as they produce more phones. When increasing the profit from $50$ to $51$ hundred units, the marginal profit is still positive $(\$5.75)$, but close to $0$.

            Therefore, the company should maintain a production level of around $50$ to $55$ hundred units. Indeed, solving $P'(x) = 0$ gives $x \approx 0, 55$, which is the point where producing more units fails to produce profit.

    5.  There is no solution provided for this question.

    6.  Let $x$ be the number of people riding the bus. We want a formula for $R(x), 35 \leq x \leq 50$. Since $x - 35$ is the number of people in excess of $35$,

        $$
        \begin{align*} R(x) &= x \left[ 60 - (x - 35) \right] \\ &= x \left[ 95 - x \right] \\ &= 95x - x^2 \end{align*}
        $$

        Then $R'(x) = 95 - 2x$, and $R'(x) = 0$ when $x = \frac{95}{2} = 47.5$.

        The maximum revenue will occur at the critical point or at an endpoint. Since $x$ needs to be an integer, we test $x = 47$ and $x = 48$ instead of $x = 47.5$. Doing so,

        $$
        \begin{align*} R(35) &= 2100 \\ R(47) &= 2256 \\ R(48) &= 2256 \\ R(50) &= 2250 \\ \end{align*}
        $$

        Therefore, the bus company will have the greatest revenue for a group size of $47$ at $\$48$ a ticket, or a group size of $48$ at $\$47$ a ticket.

        Alternatively, we could let $x$ be the number of passengers above $35$. This results in a revenue function of $R(x)=(35+x)(60-x)$, which is maximized when $x=12.5$ (and so when $x=12$ or $x=13$).

    7.  There is no solution provided for this question.

    8.  Let $n$ represent the number of trees in excess of $60$ that Ima has in her grove. Then the total yield, as a function of $n$, is modelled by

        $$
        \begin{align*} Y(n) &= (60 + n)(400 - 4n), \qquad 0 \leq n \leq 100 \\ &= 24000 + 160n - 4n^2 \\ Y'(n) &= 160 - 8n \end{align*}
        $$

        For critical numbers, set $Y'(n) = 0$; solving $0 = 160 - 8n$ gives $n = 20$.

        The maximum value of $Y(n)$ will occur at a critical point or an endpoint. Checking,

        $$
        \begin{align*} Y(0) &= 24000 \\ Y(20) &= 25600 \\ Y(100) &= 0 \\ \end{align*}
        $$

        Therefore, Ima should plant $20$ more trees to have a total of $80$ trees in her grove.
