---
title: "Lesson 3: Applications of Linear Relations"
source: "https://courseware.cemc.uwaterloo.ca/42/141/assignments/1130"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Lesson 3: Applications of Linear Relations

## Let's Start Thinking

### Problem Solving

Throughout previous lessons on Linear Relations, we have:

<!-- -->

-   introduced various ideas and concepts about the properties of linear relations,
-   made connections between representations,
-   developed formulas and equations, and
-   solved specific problems related to each lesson.

!!! info ""

    Now that you are equipped with a variety of tools, different strategies, and a solid foundational knowledge of linear relations, we will look at multiple problems that encompass the ideas presented throughout the Linear Relations units.

[:material-image-outline: Figure: Children with light-bulb helmets on their heads. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR5/LR5-03/LR5-03-P1/ChildrenLightBulb.jpg){ .figure-link }

[:material-image-outline: Figure: A chess board with pieces. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR5/LR5-03/LR5-03-P1/ChessBoard.jpg){ .figure-link }

Sources: Children Wearing LightBulbs - RichVintage/iStock/Getty Images; \
Chess Board and Pieces - traviswolfe/iStock/Getty Images

As you work through this lesson, remember that more often than not, there are multiple ways to approach a problem. If you would like to solve a problem in a different way than is outlined in the solutions throughout this lesson, please take the time to do so.

!!! abstract "Lesson goals"

    <!-- -->

    -   Solve problems involving linear relations represented in different forms.
    -   Determine a point of intersection graphically, and explain the meaning within a given context.
    -   Identify and explain restrictions on variables within a given context.

### Try This

A company rents hoverboards and electric scooters. The relationship between cost and time traveled for each rental is linear. For a hoverboard, this relationship is represented in the table. For an electric scooter, the relationship is represented in the graph. If Henry has $\$5$ to spend, which mode of transportation will get him the rental for the most amount of time?

**Hoverboard Rental**

| Time (min) | Cost $(\$)$ |
| --- | --- |
| $2$ | $\$1.30$ |
| $4$ | $\$1.60$ |

**Electric Scooter Rental**

![A straight line passes through points (0, 0.5) and (4, 1.5). The x-axis represents time starting at 0. The y-axis represents cost.](../../../assets/cemc/linear-relations-and-analytic-geometry/858bf6ff-ScooterRental-1.svg)

## Application Problems

Let's begin working through some problems involving linear relations. Remember, if you think of an alternate way to answer the question than the one presented in the solution, take the time to solve the problem in your own way.

### Example 1

!!! info ""

    Ryne is planning a birthday party for his ten year old son. He is planning to rent out a gymnasium and set up stations for the children to play various games. The relationship between the total cost to rent a facility and the number of children that attend is linear.

    Ryne has written down some information about two different rental options:

    **Community Centre Gym Rental**

    <!-- -->

    -   $\$150$ cost if $10$ children attend.
    -   $\$270$ cost if $18$ children attend.

    **School Gym Rental**

    | Number of Children | Total Cost $(\$)$ |
    | --- | --- |
    | $5$ | $100$ |
    | $12$ | $135$ |

    What is the difference in cost between the two rental options if $16$ children are invited to the party?

??? success "Solution"

    To answer the question of the difference in cost, we must first determine the cost of each rental option for $16$ children. We will determine an equation to represent the relationship between total cost and number of children that attend for each scenario.

    **Community Centre Gym Rental**

    <!-- -->

    -   $\$150$ cost if $10$ children attend.
    -   $\$270$ cost if $18$ children attend.

    The information provided gives us two points in the linear relation. We can use these points to calculate the slope, or rate of change of the relation. In this scenario, cost represents the dependent $(y)$ value, and the number of children represents the independent $(x)$ value.

    **Slope Calculation:**

    <!-- -->

    -   $(10,150) \rightarrow (x_1,y_1)$
    -   $(18,270)\rightarrow(x_2,y_2)$

    $\begin{aligned} m&=\dfrac{\Delta y}{\Delta x}\\ m&=\dfrac{y_2-y_1}{x_2-x_1}\\ m&=\dfrac{270-150}{18-10}\\ m&=\dfrac{120}{8}\\ m&=15 \end{aligned}$

    Therefore, the community centre charges $\$15$ per child.

    Using the equation $y=mx+b$, we can substitute the value of $m$, and the values of $x$ and $y$ using the given point $(10,150)$. This substitution will leave us with one unknown value, $b$, or the $y$-intercept, that we can then solve for.

    $\begin{aligned} y&=mx+b\\ 150&=15(10)+b\\ 150&=150+b\\ 0&=b \end{aligned}$

    The initial value is equal to $0$, and so this is an example of direct variation.

    We can write the equation for this scenario as:

    $y=15x$

    where $y$ represents the total cost (in dollars), and $x$ represents the number of children attending the party.

    **Substituting $x=16$**, we can calculate the total cost:

    $\begin{aligned} y&=15x\\ y&=15(16)\\ y&=240 \end{aligned}$

    Therefore, it will cost Ryne $\$240$ to rent the community centre gym for $16$ children to attend the party.

    **School Gym Rental**

    | Number of Children | Total Cost $(\$)$ |
    | --- | --- |
    | $5$ | $100$ |
    | $12$ | $135$ |

    The information provided again gives us two points in the linear relation where cost represents the dependent $(y)$ value, and the number of children represents the independent $(x)$ value.

    **Slope Calculation:**

    <!-- -->

    -   $(5,100) \rightarrow (x_1,y_1)$
    -   $(12,135)\rightarrow(x_2,y_2)$

    $\begin{aligned} m&=\dfrac{\Delta y}{\Delta x}\\ m&=\dfrac{y_2-y_1}{x_2-x_1}\\ m&=\dfrac{135-100}{12-5}\\ m&=\dfrac{35}{7}\\ m&=5 \end{aligned}$

    Therefore, the school charges $\$5$ per child.

    Using the equation $y=mx+b$, we can substitute the value of $m$ and the values of $x$ and $y$ using the given point $(5,100)$. This substitution will leave us with one unknown value, $b$, or the $y$-intercept, that we can then solve for.

    $\begin{aligned} y&=mx+b\\ 100&=5(5)+b\\ 100&=25+b\\ 75&=b \end{aligned}$

    The initial value is not equal to $0$, and so this is an example of partial variation.

    We can write the equation for this scenario as:

    $y=5x+75$

    where $y$ represents the total cost (in dollars), and $x$ represents the number of children attending the party.

    **Substituting $x=16$,** we can calculate the total cost:

    $\begin{aligned} y&=5x+75\\ y&=5(16)+75\\ y&=155 \end{aligned}$

    Therefore, it will cost Ryne $\$155$ to rent the school gym for $16$ children to attend the party.

    Calculating the difference between the two rental options:

    $240-155=85$

    Therefore, Ryne will save $\$85$ if he uses the school gym for the party.

### Try This Revisited

!!! info ""

    A company rents hoverboards and electric scooters. The relationship between cost and time traveled for each rental is linear. For a hoverboard, this relationship is represented in the table. For an electric scooter, the relationship is represented in the graph. If Henry has $\$5$ to spend, which mode of transportation will get him the rental for the most amount of time?

    **Hoverboard Rental**

    | Time (min) | Cost $(\$)$ |
    | --- | --- |
    | $2$ | $\$1.30$ |
    | $4$ | $\$1.60$ |

    **Electric Scooter Rental**

    ![A straight line passes through points (0, 0.5) and (4, 1.5). The x-axis represents time starting at 0. The y-axis represents cost.](../../../assets/cemc/linear-relations-and-analytic-geometry/858bf6ff-ScooterRental-1.svg)

??? success "Solution"

    To determine how much time Henry can get with each rental option, we need to determine an equation to represent the relationship between cost and time for both the hoverboard and the electric scooter.

    **Hoverboard Rental**

    **Slope Calculation:**

    Using the two points given in the table of values we can calculate the slope.

    <!-- -->

    -   $(2,1.30) \rightarrow (x_1,y_1)$
    -   $(4,1.60) \rightarrow (x_2,y_2)$

    $\begin{aligned} m&=\dfrac{\Delta y}{\Delta x}\\ m&=\dfrac{y_2-y_1}{x_2-x_1}\\ m&=\dfrac{1.60-1.30}{4-2}\\ m&=\dfrac{0.30}{2}\\ m&=0.15 \end{aligned}$

    The hoverboard rental costs $\$0.15$ per minute.

    **$y$-intercept Calculation:**

    $\begin{aligned} y&=mx+b\\ 1.30&=0.15(2)+b\\ 1.30&=0.30+b\\ 1.00&=b \end{aligned}$

    There is an initial $\$1.00$ unlocking fee to rent the hoverboard.

    The equation to represent the relationship between cost and time is $y=0.15x+1$, where $y$ represents the total cost (in dollars) and $x$ represents time in minutes.

    **Time Calculation Given $\$5$ to Spend:**

    Substitute $5$ in for $y$, and solve for the value of $x$.

    $\begin{aligned} y&=0.15x+1\\ 5&=0.15x+1\\ 5-1&=0.15x\\ 4&=0.15x\\ 26.7&\approx x \end{aligned}$

    With $\$5$ Henry can rent a hoverboard for approximately $26.7$ minutes.

    **Electric Scooter Rental**

    **Slope Calculation:**

    Using two friendly points on the graph, we can calculate the slope.

    $$
    \begin{align*} m&=\dfrac{\Delta y}{\Delta x}\\ m&=\dfrac{y_2-y_1}{x_2-x_1}\\ m&=\dfrac{1.50-1.00}{4-2}\\ m&=\dfrac{0.50}{2}\\ m&=0.25 \end{align*}
    $$

    ![A straight line passes through points (0, 0.5) and (4, 1.5). The x-axis represents time starting at 0. The y-axis represents cost.](../../../assets/cemc/linear-relations-and-analytic-geometry/74734774-ScooterRental-2.svg)

    The electric scooter rental costs $\$0.25$ per minute.

    **$y$-intercept Calculation:**

    We know the $y$-intercept is located where the line crosses the $y$-axis. On the graph we can see that the $y$-intercept is at $0.50$. There is an initial $\$0.50$ unlocking fee to rent the electric scooter.

    The equation to represent the relationship between cost and time is $y=0.25x+0.50$, where $y$ represents the total cost (in dollars) and $x$ represents time in minutes.

    **Time Calculation Given $\$5$ to Spend:**

    Substitute $5$ in for $y$ and solve for the value of $x$.

    $\begin{aligned} y&=0.25x+0.50\\ 5&=0.25x+0.50\\ 5-0.50&=0.25x\\ 4.50&=0.25x\\ 18&= x \end{aligned}$

    With $\$5$ Henry can rent an electric scooter for $18$ minutes.

    Therefore, the hoverboard rental will give him the most amount of rental time at $26.7$ minutes for his $\$5$.

### Check Your Understanding 1

#### Question

Information is provided regarding the fee structures for two different painting companies. Each company's fee structure is linear. What is the difference in cost between the two companies if $14$ hours of work is needed?

**Company 1**

| Number of Hours | Total Cost (\$) |
| --- | --- |
| $4$ | $312$ |
| $7$ | $432$ |

**Company 2**

![A graph of the number of hours and the total cost. A line goes through the origin and the points (4, 220) and (5, 275).](../../../assets/cemc/linear-relations-and-analytic-geometry/b2388c78-LR5-03-CYU1-1.gif)

??? success "Answer"

    The difference in cost is $\$58$.

    **Feedback**

    **Company 1**

    Determine an equation:

    <!-- -->

    -   $m=\dfrac{432-312}{7-4}=40$
    -   $b=y-mx=312-40(4)=152$

    Thus, an equation for Company 1 is $y=40 x + 152$.

    Therefore, $14$ hours of work will cost

    $y=40(14) + 152=712$

    **Company 2**

    Determine an equation:

    $m=\dfrac{275-220}{5-4}=55$

    From the graph, we can see that $b=0$.

    Thus, an equation for Company 2 is $y=55 x$.

    Therefore, $14$ hours of work will cost

    $y=55(14)=770$

    Since Company 1 will cost $\$712$ and Company 2 will cost $\$770$, the difference in cost is $\$770 - \$712 = \$58$.

    In this next example, we will look at the intersection of two lines.

### Example 2

!!! info ""

    Two linear relations are represented by the equations $y=2x$ and $y=-2x+4$.

    Will the two lines intersect? Justify your answer graphically.

??? success "Solution"

    <!-- -->

    -   We know that two lines will not intersect if they are parallel and distinct. Remember, for two lines to be parallel they must have the same slope.

        <!-- -->

        -   If we look at the two equations given, we can see that the slope of $y=2x$ is equal to $2$, and the slope of $y=-2x+4$ is equal to $-2$.
        -   $y=2x$ has a positive slope and is rising to the right. $y=-2x+4$ has a negative slope and is falling to the right.

    -   The two lines given in the question do not have the same slope. Therefore, these lines are not parallel and they will intersect or cross each other.

    !!! info ""

        The point of intersection between two lines is the location where the two lines meet or cross each other. The point of intersection lies on both lines.

    We could graph these relations by hand, remembering to use a ruler to ensure accuracy. However, we will use technology for this solution. Graphing the lines $y=2x$ and $y=-2x+4$, we can see that the lines cross each other at the point $(1, 2)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/58f429b4-EquationIntersection.svg)

    This means the two lines share the point $(1, 2)$. It means that $x=1$ and $y=2$ is a solution to both equations.

    We can show this is true by substituting $x= 1$​​​ into $y=2x$ and $y=-2x+4$ and solving for $y$:

    $\begin{aligned}y&=2 x \\ y&=2(1) \\ y&=2 \end{aligned}$

    $\begin{aligned}y&=-2 x+4 \\ y & =-2(1)+4 \\ y & =-2+4 \\ y & =2\end{aligned}$

    In both cases, when $x=1$, we calculate that $y=2$. Therefore, we can use the graph to see that these two lines do intersect and their point of intersection is at the point $(1,2)$.

### Application Problems

In the following two examples, we will consider two types of problems.

<!-- -->

-   First, we will consider the meaning of an intersection point when we see one in a context within an application problem.
-   Second, we will look at identifying and explaining restrictions on variables used in an application problem.

### Example 3

!!! info ""

    Jessica is looking into purchasing a subscription service for her gaming system. The purchase will allow her to have access to more online games. Her first option is to pay an $\$84$ annual fee. Her second option is to pay a $\$12$ monthly fee. If Jessica plans to use the service for at most one year, when would it make sense for Jessica to pay the annual fee instead of the monthly fee?

??? success "Solution"

    First, we will write an equation to represent each of Jessica's options.

    Let $C$ be the cost (in dollars) during a one year period, and $n$ be the number of months that Jessica uses the service.

    **Option 1: Annual Fee Option**

    <!-- -->

    -   If Jessica pays an annual fee, it represents a flat fee rate. No matter how many months of the year she plans to use the service, it will cost her $\$84$.
    -   If we were to represent the relationship between the cost and the number of months on a graph, this option would be a horizontal line.
    -   As an equation, we can write $C=84$.

    **Option 2: Monthly Fee Option**

    <!-- -->

    -   If Jessica pays the monthly fee, her cost will depend on how many months Jessica plans to use the service feature.
    -   There is no initial fee, so the $y$-intercept is $0$, and we are given the rate of change or slope of $\$12$ per month.
    -   As an equation, we can write $C=12n$.

    Let's now graph each relation.

    Because the number of months Jessica uses the service must be greater than or equal to $0$, the graph we create will only show the first quadrant. In addition, the annual fee of $\$84$ is for $12$ months. So we will stop the lines at $n=12$.

    ![A graph depicts the relation between the number of months and the cost, in dollars. A vertical line is drawn at x = 12.](../../../assets/cemc/linear-relations-and-analytic-geometry/f709777c-GamingSubscription-2.svg)

    Looking at their relations $C=84$ and $C=12n$ on our graph, we can see that the lines share the point $(7,84)$. This is their point of intersection.

    ![The point of intersection of the two lines is (7, 84)](../../../assets/cemc/linear-relations-and-analytic-geometry/afea7fd1-GamingSubscription-5.svg)

    Given the context of the question, we can interpret the meaning of this point.

    <!-- -->

    -   The monthly fee option (dashed line) is less expensive if Jessica uses the service for less than $7$ months. We can see that the line representing $C=12n$ is below the line representing $C=84$ when the number of months is less than $7$.
    -   The **annual fee** option (solid line) is less expensive if Jessica uses the service for **more than $7$ months**. We can see that after $7$ months the horizontal line representing $C=84$ is below the line $C=12n$.
    -   Both options cost the **same** amount for **$7$ months**. That is, at the point of intersection both options cost the same amount. If Jessica was going to use this service for exactly $7$ months, either option would cost her the same amount.

    Therefore, to answer the question asked, it would make more sense for Jessica to pay the annual fee if she plans to use the service for more than $7$ months.

### Check Your Understanding 2

#### Question — Version 1

Rosy is touring a new city. She has found a company that rents bicycles and roller blades. The company charges an initial fee for the equipment rental and then an additional cost per hour of rental. The linear relationship between cost and rental time for both the bicycle and roller blades is shown on the provided graph.

Determine when it is more cost efficient for Rosy to rent the roller blades.

![A graph of the number of hours and the total cost in dollars. The line for bicycle goes through points (0, 10), and (4, 15). The line for roller blades goes through (0, 8) and (4, 15).](../../../assets/cemc/linear-relations-and-analytic-geometry/1cc501ab-LR5-03-CYU2-1.gif)

#### Answer — Version 1

It is more cost efficient for Rosy to rent the roller blades when the rental time is less than $4$ hours.

#### Feedback — Version 1

The two lines intersect (cost the same) when the rental time is $4$ hours. The roller blades line is lower (cheaper) for rental times that are less than $4$ hours.

#### Question — Version 2

Longwei is touring a new city. He has found a company that rents bicycles and roller blades. The company charges an initial fee for the equipment rental and then an additional cost per hour of rental. The linear relationship between cost and rental time for both the bicycle and roller blades is shown on the provided graph.

Determine when it is more cost efficient for Longwei to rent the bicycle.

![The number of hours and the total cost where the line representing the bicycle goes through points (0, 18) and (8, 22). The line representing roller blades goes through the points (0, 20) and (8, 22).](../../../assets/cemc/linear-relations-and-analytic-geometry/dce38110-LR5-03-CYU2-2.gif)

#### Answer — Version 2

It is more cost efficient for Longwei to rent the bicycle when the rental time is more than $8$ hours.

#### Feedback — Version 2

The two lines intersect (cost the same) when the rental time is $8$ hours. The bicycle line is lower (cheaper) for rental times that are more than $8$ hours.

In this next example, we will look at identifying and explaining restrictions on the variables used in the application problem.

### Example 4

!!! info ""

    A competitive basketball team is organizing a charity game. They have received an initial anonymous donation of $\$500$. In addition, they are selling tickets to the charity game for $\$15$ each.

    The venue they use for games has a maximum capacity of $3400$ people.

    <!-- -->

    a.  Determine the range of values for the total amount of money that the team can raise for its chosen charitable organization.
    b.  If the team wishes to raise a minimum of $\$30\,000$, determine possible values for the number of people they need to attend.

#### Solution — Part A

First, let's write the equation to represent the money the team can raise. We know we have an initial value of $\$500$ from the anonymous donation, and we are given the rate of change of $\$15$ per ticket sold. Therefore, we can write

$M=15n+500$

where $M$ represents the money raised (in dollars) and $n$ is a whole number representing the number of tickets sold. Because we cannot sell a part of a ticket, we will state that $n$ is a whole number.

Now, let's look at determining the range of values for the total amount of money that the team can raise for its chosen charitable organization. The minimum number of tickets that can be sold is $0$.

Substitute $n=0$ into $M=15n+500$:

$\begin{aligned} M&=15n+500\\ M&=15(0)+500\\ M&=500 \end{aligned}$

We can see that the minimum amount of money that the team will raise is $\$500$. This makes sense because of the initial donation made.

Next, we also know the number of tickets available for sale is limited by the capacity of the venue. This means that the maximum number of tickets that the team can sell is $3400$.

Substitute $n=3400$ into $M=15n+500$:

$\begin{aligned} M&=15n+500\\ M&=15(3400)+500\\ M&=51\,500 \end{aligned}$

We calculate that the maximum amount of money the team can raise is $\$51~500$.

Therefore, knowing $0\le n\le 3400$, the team can raise from $\$500$ to $\$51\,500$ for its charity.

#### Solution — Part B

Recall part b): If the team wishes to raise a minimum of $\$30\,000$, determine possible values for the number of people they need to attend.

To answer this question, we will substitute $M=30\,000$ into the equation $M=15n+500$ and solve for $n$. Using inverse operations and solving, we get

$\begin{aligned} 30~000 &=15 n+500 \\ 30~000-500 &=15 n \\ 29~500 &=15 n \\ \frac{29~500}{15} &=n \\ 1966.7 & \approx n \end{aligned}$

We know that $n$ must be a whole number, so we need to round up to the nearest whole number to ensure the team will meet their goal of $\$30\,000$. This means a minimum of $1967$ tickets need to be sold.

Therefore, to raise at least $\$30\,000$, we can state $1967\le n\le3400$.

### Check Your Understanding 3

#### Question

The Brown family owns a cabin. They close the cabin for a portion of each year to save on maintenance. A friend always rents the cabin during April and gives the Browns $\$460$. During the rest of the year, they rent the cabin out for $\$70$ per night. This year they have determined that the cabin will be available for $201$ days (excluding April). They plan on using the cabin themselves for $87$ days out of the $201$ days.

<!-- -->

a.  Determine the minimum total rental income values for the Browns this year.
b.  Determine the maximum total rental income values for the Browns this year.

??? success "Answer"

    <!-- -->

    a.  The minimum total rental income is $\$460$.
    b.  the maximum total rental income is $\$8440$.

    **Feedback**

    The money the Browns receive in April represents the initial value. The rental rate per night represents the rate of change. Therefore, we can write an equation for the total rental income $R$, where $d$ represents the number of days rented out, as:

    $R=70 d + 460$

    <!-- -->

    a.  The minimum number of days they could rent the cabin is $d=0$.

        $\begin{aligned} R &= 70(0)+460 \\ &= 460 \end{aligned}$

        The minimum total rental income is thus $\$460$.

    b.  The maximum number of days they could rent the cabin is $d=201-87=114$.

        $\begin{aligned}R &= 70(114)+460 \\ &= 8440\end{aligned}$

        The maximum total rental income is thus $\$8440$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson we:

    <!-- -->

    -   selected various strategies to solve problems involving linear relations,
    -   determined a point of intersection graphically and interpreted the meaning within a given context, and
    -   determined possible values of variables within a given context.

### Take It With You

Hank purchases two hamburgers and three orders of fries for a total of $\$15.25$. Sarah purchases two hamburgers and four orders of fries for $\$17.80$. Determine the cost of one hamburger and the cost of one order of fries.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Application Problems.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Application Problems.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Application Problems.

## Exercises

1.  Euclid High School has two clubs: the Chess Club and the Math Olympics Club.

    The Chess Club gets $5$ new members each week. After six weeks the club had $42$ members.

    The Math Olympics Club has been tracking the linear relationship between membership and number of weeks in the table shown here:

    | Time (weeks) | Number of Members |
    | --- | --- |
    | $3$ | $28$ |
    | $10$ | $70$ |
    | $17$ | $112$ |

    <!-- -->

    a.  Which club accepts the greater number of members each week?
    b.  Which club has the greater number of founding members?

2.  Jada is considering two different payment plans for a gym membership. The first plan charges a flat rate of $\$21$ plus $\$2.50$ per hour she uses the gym. The second plan has no flat rate but charges $\$4$ per hour.

    <!-- -->

    a.  Graph both membership plans on the same grid.
    b.  At a certain point, the cost and number of hours for the two plans are identical. After how many hours would the cost of both memberships be the same?

3.  Jenna borrowed money from her parents to spend on a trip to Whistler. She repays the loan by making weekly payments. The graph shows how the money, $M$, is paid over time, $w$.

    ![Points at (0, 200), (1, 180), (2, 160), (3, 140) and (4, 120).](../../../assets/cemc/linear-relations-and-analytic-geometry/fa5637bd-Q3-1.svg)

    <!-- -->

    a.  How much money did Jenna originally borrow?
    b.  When will Jenna have fully repaid her parents?
    c.  What would the graph of Jenna's repayments look like if she only borrowed $\$160$ and pays back $\$12$ each week?
    d.  Considering the two different repayment plans, when would Jenna owe the same amount on both plans?

4.  The line $y=ax+5$ intersects the line $y=4x+b$ at the point $(7,26)$. Find the values of $a$ and $b$.

5.  Leyda's family lives near the beach. They have decided to renovate the basement suite in their home so they can rent it out. The cost of the renovations is $\$2700$ and they expect that it will cost them $\$45$ each night the suite is rented to cover the costs of cleaning, utilities and upkeep. The family plans to rent the suite out for $\$135$ per night. Use a graph to determine how many nights will be needed to rent the basement before the cost of the renovations and nightly costs equal their rental proceeds.

6.  Betty is building a fence. She went to two carpenters that each charge an initial fee plus an additional fee for each metre of fencing.

    The relationship between the total price, $P$ (in dollars), with respect to the length of fence, $d$ (in metres) is linear.

    The first carpenter uses the equation $P=20d+5$ to determine his pricing for his clients.

    The second carpenter uses the following graph to determine the pricing for his clients:

    ![A line passing through (0, 20) and (5, 100). The line is only in the positive quadrant.](../../../assets/cemc/linear-relations-and-analytic-geometry/09e314d3-Q6.svg)

    Which of the two carpenters would charge Betty the least amount of money for $30$ metres of fencing?

7.  Three hockey teams are ordering practice jerseys from Hockey Designs. The total cost includes an initial design fee of $\$225$ and a cost of $\$21$ per jersey. Hockey Designs requires a minimum order of $20$ jerseys. The teams have allocated a combined total of $\$1180$ to spend on the jerseys.

    <!-- -->

    a.  Determine the possible values for the number of jerseys ordered and the possible values for the total cost.
    b.  If each of the three teams have $17$ players, do the teams have enough money allocated for everyone to get a jersey?

??? success "Answers"

    1.  <!-- -->

        a.  The Math Olympics Club accepts the greater number of members each week.
        b.  The Chess Club has the greater number of founding members.

    2.  <!-- -->

        a.  ![The lines y = 2.5x + 21 and y = 4x meet at point (14, 56).](../../../assets/cemc/linear-relations-and-analytic-geometry/7c2e191e-Q2.svg)
        b.  The two plans will cost the same amount, $\$56$, after $14$ hours.

    3.  <!-- -->

        a.  Jenna borrows $\$200$ from her parents.
        b.  Jenna will have paid back her parents after $10$ weeks.
        c.  ![One series with points (0, 200), (1, 180), (2, 160), up to (10, 0). Another series is plotted with points (0, 160), (1, 142), (2, 136), up to (13, 4). The series share a point at (5, 100).](../../../assets/cemc/linear-relations-and-analytic-geometry/48ccff6c-Q3-2.svg)
        d.  The two different repayment plans have the same amount owing, $\$100$, after $5$ weeks.

    4.  $a=3$, $b=-2$

    5.  After $30$ nights the cost of the rental and proceeds from the rental will be equal.

    6.  Carpenter 2 would charge Betty the least amount of money for $30$ meters of fencing.

    7.  <!-- -->

        a.  The number of jerseys is between $20$ and $45$.\
            The total cost is between $\$645$ and $\$1170$.
        b.  No, they will not have enough money allocated for the players on all three teams.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Consider the two options:

            **Gym Membership — Option 1**

            We can represent the relationship between the total cost, $y$, in dollars, and the number of hours, $x$, for this membership as $y=2.5x+21$.

            **Gym Membership — Option 2**

            We can represent the relationship between the total cost, $y$, in dollars, and the number of hours, $x$, for this membership as $y=4x$.

            Graphing both relationships on the same grid we get:

            ![The lines y = 2.5x + 21 and y = 4x meet at point (14, 56).](../../../assets/cemc/linear-relations-and-analytic-geometry/7c2e191e-Q2.svg)

        b.  Using the graph we can see both lines share the point $(14,56)$. Therefore, after $14$ hours, both gym memberships will cost the same amount of $\$56$.

    3.  There is no solution provided for this question.

    4.  The point $(7,26)$ lies on both lines, and therefore, we can use this point to solve for both the unknowns, $a$ and $b$.

        Solving for $a$:

        $$
        \begin{align*} y&=ax+5\\ 26&=a(7)+5\\ 21&=7a\\ a&=3 \end{align*}
        $$

        Solving for $b$:

        $$
        \begin{align*} y&=4x+b\\ 26&=4(7)+b\\ 26&=28+b\\ -2&=b \end{align*}
        $$

    5.  There is no solution provided for this question.

    6.  **Carpenter 1**

        We are given the equation $P=20d+5$. Substituting $d=30$, we can solve for $P$.

        $$
        \begin{align*} P&=20d+5\\ P&=20(30)+5\\ P&=605 \end{align*}
        $$

        Carpenter 1 charges $\$605$ for installing $30$ m of fence.

        **Carpenter 2**

        From the graph, we know that Carpenter 2 charges an initial fee of $\$20$.

        Using $y=mx+b$, or in this scenario, $P=md+b$, the point $(5,100)$ and $b=20$, we can solve for $m$, the cost per metre of fencing.

        $$
        \begin{align*} P&=md+b\\ 100&=m(5)+20\\ 80&=5m\\ 16&=m \end{align*}
        $$

        Therefore, the equation that represents Carpenter 2's pricing is $P=16d+20$.

        Substituting $d=30$:

        $$
        \begin{align*} P&=16d+20\\ P&=16(30)+20\\ P&=500 \end{align*}
        $$

        Carpenter 2 charges $\$500$ for installing $30$ m of fence.

        Therefore, Carpenter 2 would charge Betty the least amount of money for $30$ metres of fencing.

    7.  There is no solution provided for this question.
