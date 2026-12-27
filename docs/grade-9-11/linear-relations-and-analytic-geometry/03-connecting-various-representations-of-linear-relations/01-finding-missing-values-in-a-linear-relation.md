---
title: "Lesson 1: Finding Missing Values in a Linear Relation"
source: "https://courseware.cemc.uwaterloo.ca/42/139/assignments/1115"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Lesson 1: Finding Missing Values in a Linear Relation

## Let's Start Thinking

### Solving a Mystery

Mysteries can be found all around us and can be fun to try and solve. We often use patterns and known relationships in math as clues to help us come up with explanations for things we see in nature, physics, and the universe around us.

[:material-image-outline: Figure: Spreadsheet of bank accounts. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR3/LR3-01/LR3-01-P1/BankAccounts.jpg){ .figure-link }

<small>Source: Bank Accounts - echoevg/iStock/Getty Images</small>

[:material-image-outline: Figure: Deep information search. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR3/LR3-01/LR3-01-P1/DeepData.jpg){ .figure-link }

<small>Source: Information Search - wildpixel/iStock/Getty Images</small>

[:material-image-outline: Figure: DNA code numbers. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR3/LR3-01/LR3-01-P1/Research.jpg){ .figure-link }

<small>Source: DNA Code Numbers - Bill Oxford/iStock/Getty Images</small>

However, some patterns and phenomena remain a mystery. In fact, the Clay Mathematics Institute offered a $\$1$ million prize to anyone that could solve one of the Millennium Prize problems. On May 24, 2000, [*The Millennium Prize Problems*](http://www.claymath.org/millennium-problems) were announced by the Clay Mathematics Institute. There are seven of them:

<!-- -->

1.  Poincaré conjecture (solved)
2.  P versus NP
3.  Hodge conjecture
4.  Riemann hypothesis
5.  Yang-Mills existence and mass gap
6.  Navier-Stokes existence and smoothness
7.  Birch and Swinnerton-Dyer conjecture

As of 2019, only one of the million dollar prizes has been claimed. Mathematicians around the world continue to look for solutions to the remaining unsolved problems.

Although the unknowns we will look at solving for in this lesson are not mysteries,

<!-- -->

-   we will use patterns and information about a linear relation as clues to help us solve for values not originally provided, and
-   we will look at solving for unknown values given various representations of a linear relation.

!!! abstract "Lesson goals"

    In this lesson, we will use the properties of linear relations to help us:

    <!-- -->

    -   Solve for unknown values in a table of values representing a linear relation.
    -   Determine information from a linear graph.
    -   Solve for unknown quantities given a description of a linear relation.

### Try This!

Tyler's pen was leaking ink as he copied a table of values into his notebook.

Knowing that the relationship between the variables $x$ and $y$ is linear, determine the three missing values.

| $x$ | $y$ |
| --- | --- |
| ![Ink spill.](../../../assets/cemc/linear-relations-and-analytic-geometry/424bd299-InkSpill.svg) | $2$ |
| $-10$ | ![Ink spill.](../../../assets/cemc/linear-relations-and-analytic-geometry/424bd299-InkSpill.svg) |
| $50$ | $23$ |
| ![Ink spill.](../../../assets/cemc/linear-relations-and-analytic-geometry/424bd299-InkSpill.svg) | $-7$ |
| $-25$ | $-22$ |

## Solving for Unknown Values in a Table of Values

### Example 1

!!! info ""

    Kyle is starting a long distance running training program. The table of values shows the linear relationship between the distance he is able to run and the number of weeks he has been training for. Using characteristics of a linear relation, solve for the week when he is able to run $6$ km.

    | Number of Weeks | Distance (km) |
    | --- | --- |
    | $3$ | $3$ |
    |   | $6$ |
    | $19$ | $11$ |

??? success "Solution"

    **Strategy to Solve**

    Let's first consider the strategy we will use to answer this question. Often, when we are solving for an unknown value in a table of values, we will first calculate the slope, or the rate of change. Once we know the slope, we can calculate the y-intercept and determine if the relation is a direct variation or a partial variation.

    <!-- -->

    1.  Calculate the slope.
    2.  Calculate the $y$-intercept.
    3.  Determine an equation to represent the linear relation.
    4.  Use the equation as a tool to solve for the unknown value(s).

    **Step 1: Calculate the slope**

    To calculate this slope, we need to use two points from the table. Because we are only given two complete points in this example, we will have no choice but to use the points $(3,3)$ and $(19, 11)$. Remember, slope is equal to the rise divided by the run, or in this case, the change in the distance Kyle can run divided by the change in the number of weeks since he started training.

    !!! info ""

        To calculate the slope, we will use $(3,3)$ as the starting point and $(19,11)$ as the ending point. Subtract the starting point from the **ending point**, remembering to be consistent with the order.

    $\begin{aligned} m &=\dfrac{\text { rise (change in distance } )}{\text { run (change in weeks) }}\\ &=\dfrac{11-3}{19-3} \\ &=\dfrac{8}{16} \\ &=\dfrac{1}{2} \end{aligned}$

    Kyle can run an additional half km per additional week of training. Moving forward, we will write the slope as a decimal instead of a fraction because that is a more common way to talk about distances.

    **Step 2: Calculate the $y$-intercept (or initial value)**

    Next, we will calculate the $y$-intercept. Knowing a linear relation can be represented by $y = mx + b$, where $m$, is the slope, and $b$ is the $y$-intercept, we can use a given point and our calculated slope to solve for $b$.

    !!! info ""

        In this scenario, $y$ represents the distance Kyle can run. $x$ represents the number of **weeks** Kyle has been training.

    We will use the point $(19,11)$ and the slope, $m=0.5$. Substituting values into the equation, we get

    $\begin{aligned} y &=m x+b \\ y &=0.5 x+b \\ 11 &=0.5(19)+b \\ 11-9.5 &=b \\ 1.5 &=b \end{aligned}$

    The initial value is equal to ‌ $1.5$. Therefore, before Kyle began training he could run $1.5$ km.

    **Step 3: Determine an equation to represent the linear relation**

    Using the slope and $y$-intercept, we can write the equation to represent the linear relationship between the distance Kyle can run and the number of weeks Kyle has trained as

    $y=0.5x+1.5$

    Rewrite using variables representative of the example:

    $D=0.5w+1.5$

    where,

    <!-- -->

    -   $D$ represents the distance in kilometres, and
    -   $w$ represents the number of weeks of training.

    **Step 4: Use the equation as a tool to solve for the unknown value.**

    Use the equation $D=0.5w+1.5$ to solve for $w$ when $D$ is equal to $6$.

    $\begin{aligned} 6 &=0.5 w+1.5 \\ 6-1.5 &=0.5 w \\ 4.5 &=0.5 w \\ 9 &=w \end{aligned}$

    Therefore, it will take Kyle $9$ weeks of training to run a distance of $6$ km.

    | Number of Weeks | Distance (km) |
    | --- | --- |
    | $3$ | $3$ |
    | $9$ | $6$ |
    | $19$ | $11$ |

### Example 2

!!! info ""

    A Linear relationship is shown in the given table of values. Determine all missing values.​

    | $x$ | $y$ |
    | --- | --- |
    |   | $\dfrac{97}{4}$ |
    | $-5$ | $\dfrac{41}{4}$ |
    | $14$ |   |
    |   | $-\dfrac{167}{4}$ |
    | $25$ | $-\dfrac{199}{4}$ |

??? success "Solution"

    **Step 1: Calculate the slope**

    Although this example has multiple missing values and we are working with fractions, we can still use the strategy from our previous example to help us answer this question.

    !!! info ""

        We will use $\left(-5,\dfrac{41}{4}\right)$ as the starting point and $\left(25,-\dfrac{199}{4}\right)$ as the ending point.

        Subtract the starting point from the **ending point**.

    $\begin{aligned} m &=\frac{\text { rise }}{\text { run }} \\ &=\frac{\text { change in } y}{\text { change } \operatorname{in} x} \\ &=\frac{-\frac{199}{4}-\frac{41}{4}}{25-(-5)} \\ &=\frac{-\frac{240}{4}}{30} \\ &=\frac{-60}{30} \\ &=-2 \end{aligned}$

    **Step 2: Calculate the** $y$**-intercept**

    Next, we will calculate the $y$-intercept. Substitute the slope and the point $\left(-5,\dfrac{41}{4}\right)$ into $y=mx+b$, solve for $b$. Remember, it doesn't matter which point you choose to work with, but for our solution, we will use negative $\left(-5,\dfrac{41}{4}\right)$.

    $\begin{aligned} y &=-2 x+b \\ \frac{41}{4} &=-2(-5)+b \\ \frac{41}{4} &=10+b \\ \frac{41}{4}-10 &=b \\ \end{aligned}$

    Using inverse operations and remembering to use a common denominator when subtracting fractions, we can solve for $b$. We get,

    $\begin{aligned} \frac{41}{4}-\frac{40}{4} &=b \\ \frac{1}{4} &=b \end{aligned}$

    **Step 3: Determine an equation to represent the linear relation**

    Write the linear relation as $y=-2x+\dfrac{1}{4}$.

    **Step 4: Use the equation as a tool to solve for the unknown values**

    To solve for the unknown values in the table, we will use the equation and substitute in the value that we know, either $x$ or $y$, and solve for the one that we do not know.

    **Sub in** $y=\dfrac{97}{4}$

    $$
    \begin{align*} \frac{97}{4}&=-2x+\frac{1}{4}\\ \frac{97}{4}-\frac{1}{4}&=-2x\\ \frac{96}{4}&=-2x\\ 24&=-2x\\ -12&=x \end{align*}
    $$

    **Sub in** $x=14\phantom{\dfrac{1}{1}}$

    $$
    \begin{align*} y&=-2(14)+\frac{1}{4}\\ y&=-28+\frac{1}{4}\\ y&=-\frac{112}{4}+\frac{1}{4}\\ y&=-\frac{111}{4} \end{align*}
    $$

    **Sub in** $y=-\dfrac{167}{4}$

    $$
    \begin{align*} -\frac{167}{4}&=-2x+\frac{1}{4}\\ -\frac{167}{4}-\frac{1}{4}&=-2x\\ -\frac{168}{4}&=-2x\\ -42&=-2x\\ 21&=x \end{align*}
    $$

    In the calculations shown, we can see that when $y$ is equal to $\dfrac{97}{4}$ , the corresponding $x$-value is $-12$. When $x$ is equal to $14$, the corresponding $y$-value is equal to $\dfrac{-111}{4}$ divided by $4$. And lastly, when the $y$-value is $\dfrac{-167}{4}$ divided by $4$, the $x$-value is $21$.

### Check Your Understanding 1

#### Question

The given table of values represents a linear relationship. Determine $p$ and $q$ in the table.

| $x$ | $y$ |
| --- | --- |
| $-15$ | $q$ |
| $-11$ | $-60$ |
| $p$ | $-30$ |
| $-5$ | $-24$ |

??? success "Answer"

    <!-- -->

    a.  $p = -6$
    b.  $q = -84$

    **Feedback**

    **Step 1: Calculate the slope**

    Using the points $(-11,-60)$ and $(-5,-24)$, we get:

    $m=\dfrac{-24+60}{-5+11}=\dfrac{36}{6}=6$

    **Step 2: Calculate the $y$-intercept**

    Using the point $(-5,-24)$ and the slope $m=6,$ we get:

    $\begin{aligned} y &=m x+b \\-24 &=6(-5)+b \\-24+30 &=b \\ 6 &=b \end{aligned}$

    **Step 3: Determine an equation to represent the linear relation**

    Using $m=6$ and $b=6,$ we get:

    $y=6 x+6$

    **Step 4: Use the equation as a tool to solve for the unknown values**

    **Sub in** $x = -15$

    $\begin{aligned} y &=6 x+6 \\ y &=6(-15)+6 \\ y &=-84 \end{aligned}$

    **Sub in** $y=-30$

    $\begin{aligned} y &=6 x+6 \\ -30 &=6 x+6 \\ -6 &=x \end{aligned}$

    Here is the completed table of values:

    | $x$ | $y$ |
    | --- | --- |
    | $-15$ | $-84$ |
    | $-11$ | $-60$ |
    | $-6$ | $-30$ |
    | $-5$ | $-24$ |

### Try This Revisited

!!! info ""

    Tyler's pen was leaking ink as he copied a table of values into his notebook.

    Knowing that the relationship between the variables $x$ and $y$ is linear, determine the three missing values.

    | $x$ | $y$ |
    | --- | --- |
    | ![An ink blot.](../../../assets/cemc/linear-relations-and-analytic-geometry/424bd299-InkSpill.svg) | $2$ |
    | $-10$ | ![An ink blot.](../../../assets/cemc/linear-relations-and-analytic-geometry/424bd299-InkSpill.svg) |
    | $50$ | $23$ |
    | ![An ink blot.](../../../assets/cemc/linear-relations-and-analytic-geometry/424bd299-InkSpill.svg) | $-7$ |
    | $-25$ | $-22$ |

??? success "Solution"

    You may notice that the values of $x$ are not ordered from least to greatest. Note that this will not impact how we go about solving for the unknowns.

    We will again follow the same strategy used in our previous examples to answer this question.

    **Step 1: Calculate the slope**

    We will use the point $(50,23)$ as our starting point and $(-25,-22)$ as our ending point. We will subtract the starting point from the **ending point**, remembering to be consistent in the order we subtract the $y$-values and the $x$-values.

    $\begin{aligned} m&=\frac{\text{rise}}{\text{run}}\\ m&=\frac{-22-23}{-25-50}\\ m&=\frac{-45}{-75} &\text{reduce to lowest terms}\\ m&=\frac{3}{5} \end{aligned}$

    **Step 2: Calculate the $y$-intercept**

    Using the slope of $\dfrac{3}{5}$and the point $(50,23)$ from the table, we can substitute values into $y=mx+b$ and solve for the $y$-intercept.

    $$
    \begin{align*} y&=\frac{3}{5}x+b\\ 23&=\frac{3}{5}(50)+b\\ 23&=30+b\\ 23-30&=b\\ -7&=b \end{align*}
    $$

    Therefore, the $y$-intercept is equal to $-7$.

    **Step 3: Determine an equation to represent the linear relation**

    Using the slope and $y$-intercept we can now represent this linear relation with the equation **$y=\dfrac{3}{5}x-7$**.

    **Step 4: Use the equation as a tool to solve for the unknown values**

    Now we substitute in the known value of the point, either $x$ or $y$, and solve for the one that is unknown.

    | $x$ | $y$ |
    | --- | --- |
    |   | $2$ |
    | $-10$ |   |
    | $50$ | $23$ |
    |   | $-7$ |
    | $-25$ | $-22$ |

    **Sub in $y=2$**

    $\begin{aligned} 2&=\frac{3}{5}x-7\\ 2+7&=\frac{3}{5}x\\ 9&=\frac{3}{5}x\\ (9)(5)&=3x\\ \frac{45}{3}&=x\\ 15&=x \end{aligned}$

    **Sub in** $x=-10$

    $$
    \begin{align*} y&=\frac{3}{5}(-10)-7\\ y&=\frac{-30}{5}-7\\ y&=-6-7\\ y&=-13 \end{align*}
    $$

    **Sub in** $y=-7$

    $$
    \begin{align*} -7&=\frac{3}{5}x-7\\ -7+7&=\frac{3}{5}x\\ 0&=\frac{3}{5}x\\ (0)(5)&=3x\\ \frac{0}{3}&=x\\ 0&=x \end{align*}
    $$

    Now the completed table can be shown as:

    | $x$ | $y$ |
    | --- | --- |
    | $15$ | $2$ |
    | $-10$ | $-13$ |
    | $50$ | $23$ |
    | $0$ | $-7$ |
    | $-25$ | $-22$ |

## Solving for Unknown Values Using a Graph of a Linear Relation

Sometimes, when we are given a graph and asked questions, we can simply read the answers from the graph. Other times, we are asked to find values that are either very difficult to read accurately or are simply not even shown on the graphical representation. When we can't see an answer directly on a graph of a linear relation, we can approach solving for the unknown values in much the same way we did for finding missing values in a table.

**Strategy To Solve**

<!-- -->

1.  Calculate the slope of the line.
2.  Calculate or read from the graph the value of the $y$-intercept.
3.  Use the slope and $y$-intercept to write an equation in the form $y=mx+b$, where $m$ represents the slope and $b$ represents the $y$-intercept.
4.  Use the equation as a tool to solve for the unknown value(s).

### Example 3

!!! info ""

    Xavier is saving to buy a car. He was recently hired for a new job and knows he can save a set amount each week. The graph represents his savings in the bank with respect to the number of weeks passed.

    ![A graph is constructed with the x-axis ranging from 0 to 16, and the y-axis ranging from 0 to 4000. The y-axis represents money saved, and the x-axis represents the number of weeks. A straight line is drawn starting at the point (0,250) and passing through the point (10,2250).](../../../assets/cemc/linear-relations-and-analytic-geometry/1405ca1c-SavingsGraph-1.svg)

    Xavier would like to purchase a used vehicle for $\$6500$.

    <!-- -->

    a.  How much money will Xavier have saved after $14$ weeks?
    b.  When will Xavier have enough money to purchase the car?

??? success "Solution"

    Let's take a moment to notice that:

    <!-- -->

    -   Although $14$ weeks is a value along the horizontal axis, it is difficult for us to accurately read the corresponding amount of money he has saved at that point.
    -   The dependent axis (money saved) does not extend to $\$6500$.

    Therefore, we will use the properties of the linear relation to help us accurately answer the questions asked.

    Note, in this example:

    <!-- -->

    -   Since the horizontal axis represents the number of weeks passed, we will use $w$ to represent the independent variable (typically $x$).
    -   Since the vertical axis represents the amount of money Xavier has saved, we will use $M$ to represent the dependent variable (typically $y$).

    **Step 1: Calculate the slope**

    Calculate the slope using two friendly points:

    <!-- -->

    -   On the graph the points $(0,250)$ and $(10,2250)$ are points we can accurately read, so we will use these to calculate the slope.
    -   $(0,250)$ is our starting point.
    -   $(10,2250)$ is our **ending point**.

    To find the change in money saved and the change in number of weeks we will **subtract the starting point from the ending point**, remembering to be consistent with the order we subtract.

    $$
    \begin{align*} m&=\frac{\text{rise}}{\text{run}}\\ m&=\frac{2250-250}{10-0}\\ m&=\frac{2000}{10}\\ m&=200 \end{align*}
    $$

    This means Xavier is saving $\$200$ each week.

    **Step 2: Determine the $M$-intercept (typically the $y$-intercept)**

    <!-- -->

    -   In this instance on the graph, we can identify the point where the line crosses the vertical axis as $(0,250)$.
    -   Therefore, the $M$-intercept, or the amount of money Xavier has before saving $\$200$ every week is $\$250$.

    ![A graph is constructed with the x-axis ranging from 0 to 16, and the y-axis ranging from 0 to 4000. The y-axis represents money saved, and the x-axis represents the number of weeks. A straight line is drawn starting at the point (0,250) and passing through the point (10,2250).](../../../assets/cemc/linear-relations-and-analytic-geometry/1405ca1c-SavingsGraph-1.svg)

    If we were unsure of the accuracy of our point or the vertical intercept is difficult to read from the graph, we can use a point, the slope, and equation to calculate this intercept as you will see in the following example.

    **Step 3: Write the equation**

    <!-- -->

    -   Now we can use the slope ($200$) and $y$-intercept ($250$) to write an equation to represent this linear relation in the form $y=mx+b$, or in our example $M=mw+b$.

    $M=200w+250$

    **Step 4: Use the equation as a tool to solve for the unknown values**

    <!-- -->

    -   We will now be able to use the equation to help answer the questions asked.

#### Solution — Part A

Recall we are asked how much money Xavier will have saved after $14$ weeks.

Notice that if we look at $14$ weeks along the horizontal axis and try to determine the amount of money in the bank, we see that this point is not friendly, and difficult for us to provide an accurate amount that he has saved.

![At 14 weeks, the money in the bank is an indeterminate value between 3000 and 3500.](../../../assets/cemc/linear-relations-and-analytic-geometry/8353fba7-SavingsGraph-2.svg)

Therefore, to answer this question we will substitute $w=14$ into our equation and solve for $M$.

$$
\begin{align*} M&=200w+250\\ M&=200(14)+250\\ M&=3050 \end{align*}
$$

Therefore, after $14$ weeks, Xavier will have saved $\$3050$.

#### Solution — Part B

Recall we are asked to find when Xavier will have enough money to purchase the used car for $\$6500$.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/1405ca1c-SavingsGraph-1.svg)

Notice the amount of money saved exceeds the scale on the vertical axis. To answer this question we will substitute $M=6500$ into the equation and solve for $w$.

$\begin{aligned} M&=200w+250\\ 6500&=200w+250\\ 6500-250&=200w\\ 6250&=200w\\ \frac{6250}{200}&=w\\ 31.25&=w \end{aligned}$

We will round our answer up to the next full week.

Therefore, Xavier will have enough money saved to purchase the used car after $32$ weeks.

### Check Your Understanding 2

#### Question

Xavier decides he wants a new car for $\$ 17~000$ and continues to save at the same rate of $\$200$ each week. Rounded up to the next full week, when will he be able to afford the new car?

![A straight line, M = 200 times w + 250, is constructed on a graph with the number of weeks (w) on the x-axis and the amount of money saved (M) on the y-axis.](../../../assets/cemc/linear-relations-and-analytic-geometry/1405ca1c-SavingsGraph-1.svg)

??? success "Answer"

    Xavier will be able to afford the new car after $84$ weeks.

    **Feedback**

    We previously found that the linear relation can be represented by the equation $M=200 w+250 .$

    To answer this question we substitute $M=17~000$ into the equation and solve for $w$.

    $\begin{aligned} M &=200 w+250 \\ 17~000 &=200 w+250 \\ 16~750 &=200 w \\ 83.75 &=w \end{aligned}$

    Therefore, Xavier will be able to afford the new car after $84$ weeks.

### Example 4

!!! info ""

    ![A straight line is drawn passing through the points (negative 2, 2), (1, 0), and (4, negative 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/d6350b64-LinearRelation-1.svg)

    Given the graph of a linear relation:

    <!-- -->

    a.  Determine the value of $y$ when $x$ is equal to $34$.
    b.  Determine the value of $x$ when $y$ is equal to $-51$.

??? success "Solution"

    **Step 1: Calculate the slope**

    <!-- -->

    -   Calculate the slope using two friendly points.
    -   On the graph, $(-2,2)$ and $(4,-2)$ are points that we can accurately read, so we will use these to calculate the slope.
    -   $(-2,2)$ is our starting point and
    -   $(4,-2)$ is our **ending point**.

    To find the change in $y$ and the change in $x$ we will **subtract the starting point from the ending point**, remembering to be consistent with the order we subtract.

    $$
    \begin{align*} m&=\dfrac{\text{rise}}{\text{run}}\\ m&=\dfrac{-2-2}{4-(-2)}\\ m&=\dfrac{-4}{6}\\ m&=-\dfrac{2}{3} \end{align*}
    $$

    Therefore, the slope of the line is $-\dfrac{2}{3}$. The fact that the $y$-values are decreasing as the $x$-values increase, confirms that our slope should be negative.

    **Step 2: Determine the $y$-intercept**

    ![The same previous straight line with an arrow pointing to the y-intercept.](../../../assets/cemc/linear-relations-and-analytic-geometry/c01305ee-LinearRelation-2.svg)

    On the graph, we can see where the line crossed the $y$-axis, however, it is difficult to read the value of $y$ accurately.

    Therefore, instead of reading the value from the graph, we will use a point, the slope, and $y=mx+b$ to calculate the $y$-intercept.

    Using the point $(1,0)$ and the slope of $-\dfrac{2}{3}$, we can substitute values in for $m$, $x$, and $y$, leaving us with the one unknown $b$, which we know represents the $y$-intercept.

    $$
    \begin{align*} y&=mx+b\\ y&=-\dfrac{2}{3}x+b\\ 0&=-\dfrac{2}{3}(1)+b\\ \dfrac{2}{3}&=b \end{align*}
    $$

    Therefore, the $y$-intercept is equal to $\dfrac{2}{3}$.

    **Step 3: Write the equation**

    We can now write the equation to represent the linear relation as $y=-\dfrac{2}{3}x+\dfrac{2}{3}$.

    **Step 4: Use the equation as a tool to solve for the unknown value(s).**

#### Solution — Part A

Recall that we were asked to determine the value of $y$ when $x$ is equal to $34$.

To answer this, we will substitute the value of $34$ in for $x$ and solve for $y$.

$$
\begin{align*} y&=-\dfrac{2}{3}x+\frac{2}{3}\\ y&=-\dfrac{2}{3}(34)+\frac{2}{3}\\ y&=-\dfrac{68}{3}+\frac{2}{3}\\ y&=-\dfrac{66}{3}\\ y&=-22 \end{align*}
$$

Therefore, when $x$ is equal to $34$, $y$ is equal to $-22$. The point $(34,-22)$ is on the line.

#### Solution — Part B

Recall we were asked to determine the value of $x$ when $y$ is equal to $-51$.

To answer this, we will substitute the value of $-51$ in for $y$ and solve for $x$.

$$
\begin{align*} y&=-\dfrac{2}{3}x+\dfrac{2}{3}\\ -51&=-\dfrac{2}{3}x+\dfrac{2}{3}\\ -51-\dfrac{2}{3}&=-\dfrac{2}{3}x\\ -\dfrac{153}{3}-\dfrac{2}{3}&=-\dfrac{2}{3}x\\ -\dfrac{155}{3}&=-\dfrac{2}{3}x \\ -155&=-2x\\ \dfrac{155}{2}&=x \end{align*}
$$

Therefore, when $y$ is equal to $-51$, $x$ is equal to $\dfrac{155}{2}$. The point $\left(\dfrac{155}{2},-51\right)$ is on the line.

### Check Your Understanding 3

#### Question

Use the graph of the linear relation below to determine the value of $x$ when $y$ is equal to $-42 .$

![A straight line passes through the points (negative 1, negative 2) and (negative 2, 3).](../../../assets/cemc/linear-relations-and-analytic-geometry/742844f8-LR3-01-P3a4-CYU3.png)

??? success "Answer"

    When $y$ is equal to $-42, x$ is equal to $7$.

    **Feedback**

    **Step 1: Calculate the slope**

    Using the points $(-2,3)$ and $(-1,-2),$ we get:

    $m=\dfrac{-2-3}{-1+2}=-5$

    **Step 2: Calculate the $y$-intercept**

    Using the point $(-2,3)$ and the slope $m=-5,$ we get:

    $\begin{aligned} y &=m x+b \\ 3 &=-5(-2)+b \\ -7 &=b \end{aligned}$

    **Step 3: Determine an equation to represent the linear relation**

    Using $m=-5$ and $b=-7,$ we get:

    $y=-5 x-7$

    **Step 4: Use the equation as a tool to solve for the unknown values**

    Recall that we were asked to determine the value of $x$ when $y$ is equal to $-42 .$ To answer this, we\
    substitute the value of $-42$ in for $y$ and solve for $x .$

    $\begin{aligned} y &=-5 x-7 \\ -42 &=-5 x-7 \\ -35 &=-5 x \\ 7 &=x \end{aligned}$

    Therefore, when $y$ is equal to $-42$, $x$ is equal to $7$.

## Solving for an Unknown Value Given a Description of a Linear Relation

In the examples that follow, we will be given descriptions or scenarios of a linear relation and we will need to solve for an unknown value or values.

Remember to read the question carefully and consider what information we are provided with and what value or values we are looking for, as this will help in deciding where to begin with our calculations.

### Example 5

!!! info ""

    In a linear pattern that starts at $6$ and grows by $7$, determine the independent value that pairs with the dependent value of $111$.

??? success "Solution"

    Let's consider the information given to us in the question. If the pattern starts at $6$, this will represent the initial value of the relation. We also know that the pattern grows by $7$, so this represents the rate of change or slope.

    <!-- -->

    -   We are given the initial value of $6$.
    -   We are given the **rate of change** of $7$.

    Using the equation $y = mx + b$, we can substitute in $6$ for the initial value $b$ and substitute $7$ in for the slope $m$. Therefore, we know that, $y=7x+6$.

    !!! info ""

        Recall

        $x$ represents the independent variable and $y$ represents the dependent variable.

    Therefore, we are being asked to find the value of $x$ when $y$ is equal to $111$.

    Substitute $y=111$ into the equation $y=7x+6$ and solve for $x$:

    $\begin{aligned}y &=7 x+6 \\ 111 &=7 x+6 \\ 105 &=7 x \\ 15 &=x\end{aligned}$

    This means the independent value that pairs with the dependent value of $111$ is $15$. Therefore, the point $(15,111)$ is on the line.

### Example 6

!!! info ""

    Quarters are being collected in a glass jar. When $20$ quarters are in the jar the total weight is $214$ grams, and when $80$ quarters are in the jar the total weight is $556$ grams.

    Assuming all quarters placed in the jar weigh the exact same amount, how much does the glass jar weigh when it is empty?

??? success "Solution"

    <!-- -->

    -   Every quarter weighs the same amount, therefore this is a linear relation.
    -   The total weight of the jar will depend on how many quarters are collected.

    Let's take a moment to define the independent and dependent variables. In this scenario, the total weight of the jar depends on how many quarters have been collected.

    !!! info ""

        The dependent variable $y$, will represent the total weight of the jar.

        The independent variable $x$, will represent the number of quarters collected.

    The question asks us to find the weight of the jar when it is empty.

    <!-- -->

    -   We are looking for the $y$-intercept.

    <!-- -->

    -   Two points are given: $(20,214)$ and $(80,556)$.
    -   Use the two points to determine the weight of one quarter. This represents the rate of change, or slope.
    -   Using the slope and one of the points given, we can solve for the $y$-intercept using the equation $y=mx+b$.
    -   Starting point: $(20,214)$
    -   Ending point: $(80,556)$

    $m=\dfrac{\text { rise }}{\text { run }}$

    In this scenario, the rise is the change in weight of the jar, and the run is the change in the number of quarters collected. Subtract the starting point from the **ending point** to calculate the slope, remembering to be consistent with the order we subtract.

    $\begin{aligned} m&=\frac{556-214}{80-20} \\ &=\frac{342}{60} \\ &=5.7 \end{aligned}$

    Therefore, the rate of change is equal to $5.7$ grams per quarter. Or in other words, each quarter weighs $5.7$ grams.

    Remember, in this scenario, $y$ represents the total weight, $x$ represents the number of quarters, and $b$ is the $y$-intercept, or the weight of the jar with no quarters in it, which we recall is the value we are looking for.

    We will use the point $(20,214)$ and the slope of $5.7$.

    Substitute into $y=mx+b$, where $m=5.7$, $x=20$ and $y=214$ and solve for $b$.

    $\begin{aligned} y &=5.7 x+b \\ 214 &=5.7(20)+b \\ 214 &=114+b \end{aligned}$

    Now, the only unknown is $b$. We can isolate and solve for $b$ using inverse operations. Calculating, we can see that

    $\begin{aligned} 214-114 &=b \\ 100 &=b \end{aligned}$

    Therefore, the weight of the empty jar is equal to $100$ grams.

### Example 7

!!! info ""

    Melanie's hot tub holds $1175$ litres of water. She needs to clean the tub and therefore has to drain the water. She knows that after $15$ minutes she has $470$ litres of water left in her tub.

    Assuming the hot tub is draining at a constant rate, how long will it take for it to empty?

??? success "Solution"

    <!-- -->

    -   This is a linear relation since the hot tub is draining at a constant rate.
    -   The amount of water left in the hot tub will depend on how many minutes it has been draining.

    !!! info ""

        The dependent variable $y$, will represent the amount of water in the hot tub.

        The independent variable $x$, will represent the time the hot tub has been draining.

    Let's consider the information we are given in the question. We know the hot tub starts with $1175$ liters of water in it. This represents the initial value in the linear relation. The question also provides us with one point. We know there are $470$ litres of water left after $15$ minutes.

    <!-- -->

    -   Initial value of $1175$ and a point $(15,470)$.
    -   The question is asking us to find the $x$-intercept.

    If we weren't given a graph of this situation, the tub would be empty when the line crosses the $x$-axis. Therefore, this question is asking us to find the $x$-intercept.

    !!! info ""

        Recall

        The $x$-intercept is the value of $x$ when $y$ is equal to $0$.

    <!-- -->

    -   Use the initial value and a point to find an equation.
    -   Substitute $y=0$ and solve for $x$.

    Substitute into $y=mx+b$, where $b=1175$, $x=15$, and $y=470$ and solve for the slope. The slope will represent how fast the tub is draining in litres per minute.

    $\begin{aligned} y &=m x+b \\ 470 &=m(15)+1175 \\ 470-1175 &=m(15) \\-705 &=m(15) \\-47 &=m \end{aligned}$

    Therefore, the slope of the linear relation is equal to $-47$ litres per minute. The negative tells us that the hot tub is losing $47$ liters of water every minute. Now we can write our equation as,

    $y=-47x+1175$

    Next, we will substitute $y=0$ and solve for $x$, or the time when the hot tub is empty.

    $\begin{aligned} 0 &=-47 x+1175 \\-1175 &=-47 x \\ 25 &=x \end{aligned}$

    Therefore, it will take the hot tub $25$ minutes to empty or be drained completely.

### Check Your Understanding 4

#### Question

Answer the following four questions.

<!-- -->

a.  For the linear relation $y=-6 x+42,$ I am the value where the relation's graph crosses the $x$-axis.
b.  For the linear relation that starts at $7$ and grows by $3,$ I am the dependent value that pairs with the independent value of $-2$ .
c.  For the linear relation with a graph that passes through $(7,-5)$ and $(1,7),$ I am the value where the graph crosses the $y$-axis.
d.  For the linear relation that starts at $3$ and grows by $2,$ I am the independent value that pairs with the dependent value of $5$.

??? success "Answer"

    <!-- -->

    a.  $7$
    b.  $1$
    c.  $9$
    d.  $1$

    **Feedback**

    <!-- -->

    a.  The graph crosses the $x$-axis at the $x$-intercept. To find the $x$-intercept, set $y=0$ and solve for $x .$
    b.  Find the value of $y$ when $x=-2,$ given the linear relation $y=3 x+7$.
    c.  Use the two points to find the slope of the line. Then use one point and the slope to solve for the $y$-intercept.
    d.  Find the value of $x$ when $y=5,$ given the linear relation $y=2 x+3$.

#### Interactive Version

[Unknown Linear Values](https://ggbm.at/nzvvj3dh)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we were given various representations of a linear relation and asked to solve for an unknown value or values.

    <!-- -->

    -   When solving for unknown values in a linear relation we will often need to use the slope and $y$-intercept to model the relation as an equation in the form $y=mx+b$.
    -   When we know three of the four variables in the equation $y=mx+b$, we will often use inverse operations to solve for the single remaining unknown value.
    -   When a description of a linear relation is given, make sure to read the details carefully to decide what properties of the relation are provided and which value(s) the question is asking for.

### Take It With You

A linear relation has a graph that crosses the $y$-axis at $10$ and crosses the $x$-axis at $15$.

Determine the equation of this line.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Solving for Unknown Values in a Table of Values.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Solving for Unknown Values Using a Graph of a Linear Relation.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Solving for Unknown Values Using a Graph of a Linear Relation.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Solving for an Unknown Value Given a Description of a Linear Relation.

<div class="applet" style="aspect-ratio: 850 / 800"><iframe src="https://www.geogebra.org/material/iframe/id/nzvvj3dh/width/850/height/800/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/nzvvj3dh)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/nzvvj3dh#](https://ggbm.at/nzvvj3dh)</small>

## Exercises

1.  A linear relation has a rate of change of $\$8.50$ per hr and an initial value of $\$3.25$.

    <!-- -->

    a.  What is the value of the independent variable when the dependent variable is $\$45.75$?
    b.  Describe a situation that this relation could represent.

2.  A linear relation is represented in the table shown. Determine the missing values.

    | $x$ | $y$ |
    | --- | --- |
    | $10.1$ |   |
    | $13.5$ | $-24.5$ |
    |   | $-47$ |
    | $100.2$ | $-1108.25$ |

3.  All taxis in a particular city cost $\$3.30$ to pick you up, plus an additional $\$1.93$ per km driven.

    <!-- -->

    a.  How much would it cost to take a taxi the $9.1$ km from the city's University to the the city's General Hospital?
    b.  Would it be less expensive to use a car share that charges $\$0.41$ per minute if it takes $17$ minutes to reach the hospital?

4.  Ahmet decides to start saving money to buy a pair of skis. He saves the same amount each day to add to what he already has in his bank account. Three days after he starts, he has a total of $\$126$ saved. Fifteen days after he starts, he has a total of $\$222$ saved. Thirty-eight days after he starts, he has just enough money saved to buy the skis.

    How much do the skis cost?

5.  Using the graph shown, determine the value of $x$ when $y=11$.

    ![A line that passes through pints (0,9) and (3,5).](../../../assets/cemc/linear-relations-and-analytic-geometry/c8fbd297-Q5.svg)

6.  The graph shows the relationship between temperature measurements in dgrees Fahrenheit and temperature measurements in degrees Celsius. Water freezes at $0^\circ$C or $32^\circ$F.

    ![A line passing through the points (60, 140) and (negative 40, negative 40).](../../../assets/cemc/linear-relations-and-analytic-geometry/8906fffc-Q6.svg)

    <!-- -->

    a.  Water boils at $100^\circ$C. What is the corresponding temperature in $^\circ$F?
    b.  Normal human body temperature is $98.6^\circ$F. What is the corresponding temperature in $^\circ$C?

7.  A linear relation is represented in the table shown. Determine the missing values in terms of $a$ or $c$.

    | $n$ | $f$ |
    | --- | --- |
    | $-5$ | $21$ |
    | $-1$ | $11$ |
    | $a$ |   |
    |   | $c$ |

8.  A hose fills a $10~000$ L pool at a constant rate of $20$ L per min. If the pool is $\dfrac{1}{4}$ full at noon, at what time is it

    <!-- -->

    a.  completely full?
    b.  completely empty?

9.  A candle burns at a constant rate. The candle is $14$ cm when it is lit at 7:00 PM and is $70\%$ of that height at 9:30 PM.

    <!-- -->

    a.  What is the height of the candle at 10:15 PM?
    b.  When would the height of the candle be $3.5$ cm?

??? success "Answers"

    1.  <!-- -->

        a.  The value of the independent variable is $5$ hrs when the dependent variable is $\$45.75$.
        b.  Answers may vary. One possible answer is: A family pays their babysitter $\$3.25$ to come to their house, plus $\$8.50$ per hour they are out.

    2.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $10.1$ | $18$ |
        | $13.5$ | $-24.5$ |
        | $15.3$ | $-47$ |
        | $100.2$ | $-1108.25$ |

    3.  <!-- -->

        a.  The cost of taking a taxi to go $9.1$ km would be $\$20.86$.
        b.  Yes, it would be cheaper to take a car share to the hospital. The cost of the car share, for a $17$ minute drive is $\$6.97$.

    4.  Ahmet's skis cost him $\$406$.

    5.  $x=-\dfrac{3}{2}$ when $y=11$

    6.  <!-- -->

        a.  Water boils at $212^\circ$F.
        b.  Normal human body temperature is $37^\circ$C.

    7.  &nbsp;

        | $n$ | $f$ |
        | --- | --- |
        | $-5$ | $21$ |
        | $-1$ | $11$ |
        | $a$ | $-2.5a+8.5$ |
        | $\dfrac{c-8.5}{-2.5}$ or $\dfrac{8.5-c}{2.5}$ | $c$ |

    8.  <!-- -->

        a.  It takes $375$ minutes ($6$ hours and $15$ minutes) to fill the pool. The pool is full at 6:15 PM.
        b.  The pool was empty $125$ minutes ($2$ hours and $5$ minutes) before noon. The pool was empty at 9:55 AM.

    9.  <!-- -->

        a.  The candle is $8.54$ cm tall at 10:15 PM.
        b.  The candle will be $3.5$ cm tall at 1:15 AM.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  To calculate the slope of the line, we can use the two complete points: $(13.5,-24.5)$ and $(100.2,-1108.25)$

        $\begin{aligned} m&=\dfrac{\text{rise}}{\text{run}}\\ &=\dfrac{-1108.25-(-24.5))}{100.2-13.5}\\ &=\dfrac{-1083.75}{86.7}\\ &=-12.5 \end{aligned}$

        Substituting $m=-12.5$, $x=13.5$, and $y=-24.5$ into $y=mx+b$, we can solve for $b$.

        $\begin{aligned} y&=mx+b\\ -24.5&=-12.5(13.5)+b\\ -24.5&=-168.75+b\\ 144.25&=b \end{aligned}$

        Therefore, this linear relation can be represented by the equation $y=-12.5x+144.25$. Using the equation, we can solve for the unknown values:

        **Solve for $y$ when $x=10.1$**

        $\begin{aligned} y&=-12.5x+144.25\\ y&=-12.5(10.1)+144.25\\ y&=18 \end{aligned}$

        **Solve for $x$ when $y=-47$**

        $\begin{aligned} y&=-12.5x+144.25\\ -47&=-12.5x+144.25\\ -47-144.25&=-12.5x\\ -191.25&=-12.5x\\ 15.3&=x \end{aligned}$

    3.  There is no solution provided for this question.

    4.  To calculate the rate of change we can use the two given points: $(3,126)$ and $(15,222)$

        $\begin{aligned} m&=\dfrac{\text{rise}}{\text{run}}\\ &=\dfrac{222-126}{15-3}\\ &=\dfrac{96}{12}\\ &=8 \end{aligned}$

        Ahmet is saving $\$8$ per day.

        Substituting $m=8$, $x=3$, and $y=126$ into $y=mx+b$, we can solve for $b$.

        $\begin{aligned} y&=mx+b\\ 126&=8(3)+b\\ 126&=24+b\\ 102&=b \end{aligned}$

        Ahmet starts with $\$102$ in his bank account.

        This linear relation can be represented by the equation $y=8x+102$, where $x$ represents the number of days he has been saving, and $y$ represents the total amount of money he has saved. Using the equation, we can solve for the cost of the skis by substituting $x=38$ weeks.

        $\begin{aligned} y&=8x+102\\ y&=8(38)+102\\ y&=406 \end{aligned}$

        Ahmet's skis cost $\$406$.

    5.  There is no solution provided for this question.

    6.  To calculate the slope of the line, we can use the given point $(0,32)$ and a point on the graph that we can read accurately. We will use the point $(60,140)$.

        $\begin{aligned} m&=\dfrac{\text{rise}}{\text{run}}\\ &=\dfrac{140-32}{60-0}\\ &=\dfrac{108}{60}\\ &=\dfrac{9}{5} \end{aligned}$

        We are given the point $(0,32)$ and therefore know the $y$-intercept is $32$.

        Therefore, this linear relation can be represented by the equation $y=\dfrac{9}{5}x+32$. Using the equation, we can solve for the unknown values.

        <!-- -->

        a.  Substitute $x=100$ and solve for $y$.

            $\begin{aligned} y&=\dfrac{9}{5}x+32\\ y&=\dfrac{9}{5}(100)+32\\ y&=180+32\\ y&=212 \end{aligned}$

            Water boils at $212^\circ$F.

        b.  Substitute $y=98.6$ and solve for $x$.

            $\begin{aligned} y&=\dfrac{9}{5}x+32\\ 98.6&=\dfrac{9}{5}x+32\\ 98.6-32&=\dfrac{9}{5}x\\ 66.6&=\dfrac{9}{5}x\\ 37&=x \end{aligned}$

            Normal human body temperature is $37^\circ$C.

    7.  There is no solution provided for this question.

    8.  We are given the rate of change in the question as $20$ L per min.

        We know the total volume of the pool is $10~000$ L. Therefore, at noon, the pool has a volume of:

        $\left(\dfrac{1}{4}\right)10~000=2500$

        We are given the volume of the pool at one specific time. Therefore, we will set noon as our $t=0$ point. This means we can use $2500$ as the vertical intercept. We can then write the equation of the relationship between time and volume of water in the pool as $V=20t+2500$

        <!-- -->

        a.  Substitute $V=10~000$ and solve for $t$

            $\begin{aligned} V&=20t+2500\\ 10~000&=20t+2500\\ 7500&=20t\\ 375&=t \end{aligned}$

            Therefore, the pool is full $375$ minutes after noon. This is equal to $6$ hours and $15$ minutes after noon, so the pool will be full at 6:15 PM.

        b.  Substitute $V=0$ and solve for $t$

            $\begin{aligned} V&=20t+2500\\ 0&=20t+2500\\ -2500&=20t\\ -125&=t \end{aligned}$

            Therefore, the pool is empty $125$ minutes before noon. This is equal to $2$ hours and $5$ minutes before noon, so the pool is empty at 9:55 AM.

    9.  There is no solution provided for this question.
