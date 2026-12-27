---
title: "Lesson 1: Recognizing Quadratic Relations From Tables of Values"
source: "https://courseware.cemc.uwaterloo.ca/43/145/assignments/1151"
course: "Quadratic Relations"
---

# Lesson 1: Recognizing Quadratic Relations From Tables of Values

## Let's Start Thinking

Many of the relations and patterns you have seen in your past math studies are linear relations. For example, if a student is walking home at a constant speed, the relationship between their distance from home and the amount of time spent walking is linear.

| Time Spent<br> Walking (minutes), $x$ | Distance to Home (km), $y$ |
| --- | --- |
| $0$ | $4$ |
| $6$ | $3.5$ |
| $12$ | $3$ |
| $18$ | $2.5$ |
| $24$ | $2$ |
| $30$ | $1.5$ |
| $36$ | $1$ |
| $42$ | $0.5$ |
| $48$ | $0$ |

![A line segment connects the points provided in the table.](../../../assets/cemc/quadratic-relations/0b58d8d3-QR1-01-P1a.svg)

However, not all mathematical situations can be described by a line. It is important to be able to work with non-linear relations as well.

In this lesson, you will

<!-- -->

-   be introduced to a particular type of non-linear relation called a quadratic relation,
-   learn to identify quadratic relations, and
-   compare both linear and non-linear relations using graphs and tables of values.

!!! abstract "Lesson goals"

    <!-- -->

    -   Create a table of values for a real-life situation represented by a quadratic relation.
    -   Explore how quadratic relations differ from linear relations and other non-linear relations by examining a graph and by examining a table of values (first and second differences).
    -   Classify a relation as linear, quadratic, or neither when given its table of values.

### Try This

In a group of $10$ people, everyone is going to shake everyone else's hand exactly once.

How many handshakes will take place?

Hint: One strategy that may help in solving this question is to consider the number of handshakes that would occur in smaller groups, and see if you can find a pattern.

## Creating a Table of Values

### Handshake Problem

!!! info ""

    Consider a group of people where everybody is to shake everyone else's hand exactly once.

    Can we predict the number of handshakes if we know the size of the group?

Answering this question will give us a strategy that will allow us to come back and answer the question that you may have seen in the Let's Start Thinking section. How many handshakes will occur in a group of $10$ people?

**Hint:** Examine smaller groups first, such as a group of $2$, group of $3$, and so on.

How does the total number of handshakes relate to the size of the group?

Is there a pattern?

Does the number of handshakes increase in a predictable way when we increase the number of people in the group?

### Table: Number of Handshakes vs. Group Size

Let's start by creating a table relating the size of the group to the number of handshakes that occur.

There will be no handshakes in a group of $0$ people. Similarly, if there is only $1$ person in the group, they will not have anybody's hand to shake. Things become more complicated once there are $2$ or more people.

| Group Size | Number of Handshakes |
| --- | --- |
| $0$ | $0$ |
| $1$ | $0$ |
| $2$ |   |
| $3$ |   |
| $4$ |   |

See if you can determine the number of handshakes for groups of $2$, $3$, and $4$ on your own.

### Number of Handshakes vs. Group Size

Complete the table. How many handshakes would take place in a group of $2$, $3$, or $4$?

| Group Size | Number of Handshakes |
| --- | --- |
| $0$ | $0$ |
| $1$ | $0$ |
| $2$ |   |
| $3$ |   |
| $4$ |   |

??? success "Solution"

    **Group Size: $2$**

    **[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9002/QR1/QR1-01/QR1-01-P2/QR1-01-P2b_2PeopleHandshake.svg){ .figure-link }**

    This group would have $1$ handshake.

    **Group Size: $3$**

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9002/QR1/QR1-01/QR1-01-P2/QR1-01-P2b_3PeopleHandshake.svg){ .figure-link }

    This group would have $3$ handshakes.

    **Group Size: $4$**

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9002/QR1/QR1-01/QR1-01-P2/QR1-01-P2b_4PeopleHandshake.svg){ .figure-link }

    This group would have $6$ handshakes.

    <small>Source: Cartoon People - istrejman/iStock/Getty Images</small>

    Here is the completed table for the number of handshakes that would occur in a group of a given size.

    | Group Size | Number of Handshakes |
    | --- | --- |
    | $0$ | $0$ |
    | $1$ | $0$ |
    | $2$ | $1$ |
    | $3$ | $3$ |
    | $4$ | $6$ |

### Check Your Understanding 1

#### Question

Complete the table. How many handshakes would take place in a group of ‌$5$ and a group of ‌$6$.

| Group Size | Number of Handshakes |
| --- | --- |
| $0$ | $0$ |
| $1$ | $0$ |
| $2$ | $1$ |
| $3$ | $3$ |
| $4$ | $6$ |
| $5$ |   |
| $6$ |   |

??? success "Answer"

    A group of $5$ people would have $10$ handshakes.

    A group of $6$ people would have $15$ handshakes.

    **Feedback**

    **Method 1:** You may have noticed a pattern in how the number of handshakes increases as the group size increases. This pattern can be extended to determine the number of handshakes for a group of $5$ and a group of $6$.

    **Method 2:** It is also possible to calculate the values directly.

    **Group Size: $5$**

    Let's call the members of this group A, B, C, D, and E.

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9002/QR1/QR1-01/QR1-01-P2/QR1-01-P2b_5PeopleHandshake.svg){ .figure-link }

    The different pairs that can shake hands are:

    <!-- -->

    -   AB, AC, AD, AE
    -   BC, BD, BE
    -   CD, CE
    -   DE

    This group would have $10$ handshakes.

    **Group Size: $6$**

    Let's call the members of this group A, B, C, D, E, and F.

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9002/QR1/QR1-01/QR1-01-P2/QR1-01-P2b_6PeopleHandshake.svg){ .figure-link }

    <small>Source: Cartoon People - istrejman/iStock/Getty Images</small>

    The different pairs that can shake hands are:

    <!-- -->

    -   AB, AC, AD, AE, AF
    -   BC, BD, BE, BF
    -   CD, CE, CF
    -   DE, DF
    -   EF

    This group would have $15$ handshakes.

## What Is a Quadratic Relation?

### Review of Linear Relations

!!! info ""

    Recall

    Linear relations can be graphed as a single straight line. In a table of values, a linear relation has constant first differences.

!!! info ""

    Recall

    First differences are the differences between consecutive $y$-values in a table of values. This is often denoted as $y_2-y_1$ or $\Delta y$. First differences can only be used to identify a linear relation if the $x$-values in the table are increasing or decreasing by constant values.

Observe the following graph and table. Both of these represent the **same** linear relation.

![A straight line passes through the points (negative 4, 3), (negative 2, 2), (0, 1), (2, 0), and (4, negative 1).](../../../assets/cemc/quadratic-relations/fe1b772a-QR1-01-P3a.svg)

<table>      <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(2-3 = -1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1-2 =-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0-1=-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1-0=-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Notice that the $x$-values are increasing by a constant value of $2$.

### Table: Number of Handshakes vs. Group Size

Here is a table of values relating the size of a group and the number of handshakes that will occur within that group if everybody shakes everyone else's hand exactly once.

| Group Size, $x$ | Number of Handshakes, $y$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $0$ |
| $2$ | $1$ |
| $3$ | $3$ |
| $4$ | $6$ |
| $5$ | $10$ |
| $6$ | $15$ |

You may have already observed that the relationship between group size and the number of handshakes is not linear. Notice that the $y$-values in the table do not increase consistently as we increase the group size.

However, we may be able to find a different type of pattern.

### Graph: Number of Handshakes vs. Group Size

First, let's look at the graph produced by our handshake table.

If we plot the Group Size, $x$, and the Number of Handshakes, $y$.

Since the group size is the independent variable, those values will be graphed along the $x$-axis. The number of handshakes is the dependent variable, and we will graph those values along the $y$-axis.

| Group Size, $x$ | Number of Handshakes, $y$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $0$ |
| $2$ | $1$ |
| $3$ | $3$ |
| $4$ | $6$ |
| $5$ | $10$ |
| $6$ | $15$ |

![The points in the table of values are plotted on a graph.](../../../assets/cemc/quadratic-relations/fd2de312-QR1-01-P3b-quadratic-1.svg)

We can see that it's not possible to draw a straight line through all of these points, confirming that this is not a linear relationship.

![A straight line cannot pass through all of the points.](../../../assets/cemc/quadratic-relations/43b9b2de-QR1-01-P3b-quadratic-2.svg)

Although the relationship is non-linear, it is possible to join all of the points using a type of curve called a parabola.

![A bowl shaped curve, known as a parabola, that opens upwards passes through all of the points.](../../../assets/cemc/quadratic-relations/1dedc02d-QR1-01-P3b-quadratic-5.svg)

You can see that the parabola continues beyond the data found in our table, just as a line would. These extra values can be obtained by extending the table or pattern forward for higher $x$-values, and backwards into the negative $x$-values, even though negative $x$-values do not make sense in the context of this handshake problem.

### Handshake Table: First Differences

Now let's return to the table.

| Group Size, $x$ | Number of Handshakes, $y$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $0$ |
| $2$ | $1$ |
| $3$ | $3$ |
| $4$ | $6$ |
| $5$ | $10$ |
| $6$ | $15$ |

Since the $x$-values in our handshake table consistently increased by $1$, that is, the increase in the $x$-values is constant, we can calculate the first differences in the $y$-values and use them as another way to confirm that the relationship is non-linear.

<table>      <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The first two $y$-values are $0$ and $0$, so we subtract the two $0$s to obtain a first difference of $0$.

<table>      <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;({0-0={0~}}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The next pair is $0$ and $1$ subtracting to a first difference of $1$.

<table>      <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;({0-0={0~}}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;({1-0={1~}}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The rest of the differences are calculated in the same way.

<table>      <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(0-0=0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1-0=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3-1=2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6-3=3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10-6=4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(15-10=5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Since the first differences are not constant, that is, they are not all the same number, it indicates that this relation is non-linear. This is consistent with what we saw in the graph.

### Handshake Table: Second Differences

However, you may have noticed that there is a pattern in the first differences that we just calculated.

<table>      <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

We can examine this pattern further by calculating the second differences, which are obtained by subtracting consecutive first differences.

<table>       <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Let's do this now.

The first pair of first differences is $0$ and $1$. So we subtract $0$ from $1$ to obtain a second difference of $1$.

<table>       <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1-0=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The next pair is $1$ and $2$, which subtract to a second difference of $1$.

<table>       <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1-0=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2-1=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The other second differences can be calculated in the same way, and we see that all of the second differences are $1$.

<table>       <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1-0=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2-1=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3-2=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(4-3=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(5-4=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The fact that all of the second differences are the **same** means that the relation between the number of handshakes and the group size is what is known as a **quadratic relation**.

### What Is a Quadratic Relation?

!!! info ""

    A quadratic relation is a non-linear relation, with constant second differences. Its graph forms a curve called a parabola.

#### Example:

<table>       <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

![A curve, known as a parabola, passes through all of the points.](../../../assets/cemc/quadratic-relations/c7155b29-QR1-01-P3c1-HandshakeGraph.svg)

This graph shows a quadratic relation; the curve is known as a parabola.

### Check Your Understanding 2

#### Question

The following table represents a quadratic relation. Calculate the second difference for this relation.

| $x$ | $y$ |
| --- | --- |
| $-1$ | $-4$ |
| $0$ | $-2$ |
| $1$ | $3$ |
| $2$ | $11$ |

??? success "Answer"

    The second difference is $3$.

    **Feedback**

    Calculate the first differences first, then use those to determine the second differences.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-2 - (-4) = 2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5 - 2 = 3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3 - (-2) = 5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(8 - 5 = 3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(11 - 3 = 8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    The second difference is $3$.

### Try This Revisited

!!! info ""

    In a group of $10$ people, everyone is going to shake everyone else's hand exactly once. How many handshakes will take place?

??? success "Solution"

    One way to solve this problem is to extend the table relating group size and number of handshakes (seen earlier) until it reaches a group size of $10$. Since the second differences are always $1$, the first differences will increase by $1$ each time. This will allow us to determine the next $y$-values in the table.

    <table>       <thead> <tr> <th>Group Size, &#92;(x&#92;)</th> <th>Number of Handshakes, &#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2">&#92;(21&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(28&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2">&#92;(36&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(45&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    From the table, we can see that a group of $10$ individuals would need $45$ handshakes.

    Note that this is only one of many effective methods of solving this problem!

## Explore This

### Explore This 1

#### Description

Notice what happens to the table and the graph of a quadratic relation for various second differences.

**Case 1 — The Second Difference is less than $0$**

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-8&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

![The parabola opens down passing through the points (negative 1, 1) and (0, 0).](../../../assets/cemc/quadratic-relations/18563f17-QR1-01-P3c-XT1-1.png)

**Case 2 — The Second Difference is equal to $0$**

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

![The function is a linear relation passing through the points (negative 1, 1) and (0, 0).](../../../assets/cemc/quadratic-relations/d3e31d4d-QR1-01-P3c-XT1-2.png)

**Case 3 — The Second Difference is greater than $0$**

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

![The parabola opens up passing through the points (negative 1, 1) and (0, 0).](../../../assets/cemc/quadratic-relations/ea1122f4-QR1-01-P3c-XT1-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org/). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Affect of Second Differences](http://ggbm.at/wj9a5qrb#)

### Explore This Summary

One thing you may have noticed is that there are many different parabolas that can be drawn through the two constant points. Changing the second differences affected the first differences and the other $(x, y)$ points in the table.

Because of this, changing the second differences changed the shape of the parabola as well as possibly the direction in which it opened.

<!-- -->

-   When the second differences are positive, the parabola opens up.
-   When the second differences are negative, the parabola opens down.

![A parabola opening up.](../../../assets/cemc/quadratic-relations/1d640d4d-UpDownParabola-1.svg)

Opens Up

![A parabola opening down.](../../../assets/cemc/quadratic-relations/3f4f647b-UpDownParabola-2.svg)

Opens Down

You may also have noticed that sometimes the graph was a line.

This happens when second differences are **$0$**, since in order for this to happen the first differences must all be **equal**.

## Using Tables to Classify Relations

### Example 1

!!! info ""

    Is the relation in the table below linear, quadratic, or neither?

??? success "Solution"

    We will be able to use first and second differences to answer this question since the $x$-values are increasing by a constant, in this case $1$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-7&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-22&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-43&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    We will start by calculating the first differences. Recall that these are obtained by subtracting consecutive $y$-values.

    For example, the first two $y$-values are $5$ and $2$. So we subtract $2$ minus $5$ to get a first difference of $-3$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2-5=-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-7&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-22&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-43&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Continuing the same type of calculation, we find the rest of the first differences.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> <p>&#92;(2-5=-3&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> <p>&#92;(-7-2=-9&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-7&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> <p>&#92;(-22-(-7)=-15&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-22&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> <p>&#92;(-43-(-22)=-21&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-43&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the first differences are not equal we know that this relation is non-linear.

    To determine whether or not the relation is quadratic we will calculate the second differences.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-9-(-3)=-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-7&#92;)</td> <td rowspan="2">&#92;({-15-(-9)=-6}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-15&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-22&#92;)</td> <td rowspan="2">&#92;(-21-(-15)=-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-21&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-43&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the first differences are not equal, this relation is **non-linear**.

    Since the second differences are the same, this relation is **quadratic**.

    If we look at the graph produced by the table in Example 1, it confirms that the relation is non-linear.

    ![The points from the table of values are plotted on a graph, the points do not lie on a straight line.](../../../assets/cemc/quadratic-relations/43230670-Example-1-Quadratic-1.svg)

    Although the five points don't seem to form a parabola on their own, the quadratic pattern can be extended further into the negative $x$-values to obtain the rest of the curve seen here.

    ![A parabola passes through all of the points on the graph.](../../../assets/cemc/quadratic-relations/1a93fa3f-Example-1-Quadratic-2.svg)

### Example 2

!!! info ""

    Is the relation in the table below linear, quadratic, or neither?

| $x$ | $y$ |
| --- | --- |
| $0$ | $1$ |
| $1$ | $2$ |
| $3$ | $3$ |
| $6$ | $4$ |

??? success "Solution"

    Normally, we would complete this in the same way as Example 1. However, if we look at the $x$-values in the table, they are not increasing or decreasing at a consistent rate.

    | $x$ | $y$ |
    | --- | --- |
    | $0$ | $1$ |
    | $1$ | $2$ |
    | $3$ | $3$ |
    | $6$ | $4$ |

    We can't use first and second differences to classify this relation.

    We would need to find some other way such as by graphing or by determining an equation.

### Example 3

!!! info ""

    Is the relation graphed below linear, quadratic, or neither?

**![A curve passes through the five points, (1, 10), (2, 3), (3, 2), (4, 3), and (5, 10).](../../../assets/cemc/quadratic-relations/f2cdd4ba-Example-3-Curve.svg)**

??? success "Solution"

    Since the graph is not a line, this is not a linear relation. The graph looks like it could be a parabola, and if so, this would be a quadratic relation.

    Let's use second differences to check.

    We can create a table of values from the points that we can see on the graph.

    For example, there is a point with an $x$-value of $1$ and a $y$-value of $10$. This can be the first row in our table. We can use the other four visible points to fill in the rest of the table.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Subtracting consecutive $y$-values gives the first differences.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    The first differences are not equal, confirming the relation is **non-linear**.

    Subtracting consecutive first differences gives the second differences.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the second differences are not equal, this relation is **not quadratic**.

### Example 4

!!! info ""

    Is the following relation linear, quadratic, or neither?

| $x$ | $y$ |
| --- | --- |
| $0$ | $-4$ |
| $1$ | $1$ |
| $2$ | $6$ |
| $3$ | $11$ |

??? success "Solution"

    Start by calculating the first differences.

    <table>      <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(1-(-4)=5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6-1=5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(11-6=5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the first differences are all **equal,** the relation is **linear**. Therefore, there is no need to check the second differences.

    We can also use the graph to see that the relation is linear.

    **![A straight line with a positive slope passes through all of the points on the graph.](../../../assets/cemc/quadratic-relations/9d3a1857-Example-4-Linear.svg)**

### Example 5

!!! info ""

    Is the following relation linear, quadratic, or neither?

| $x$ | $y$ |
| --- | --- |
| $-1$ | $5$ |
| $0$ | $-2$ |
| $1$ | $-1$ |
| $2$ | $8$ |
| $3$ | $25$ |

??? success "Solution"

    We start with the first differences again.

    <table>      <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(-2-5=-7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1-(-2)=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8-(-1)=9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(25-8=17&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(25&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the relation is **non-linear**, we need to calculate the second differences to check if it is quadratic.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(1-(-7)=8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(9-1=8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(17-9=8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(17&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(25&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    This relation is **quadratic**, since it is non-linear with equal second differences.

    Here is the parabola that joins these five points.

    **![The parabola opens upwards.](../../../assets/cemc/quadratic-relations/35a60148-Example-5-Quadratic.svg)**

### Check Your Understanding 3

#### Question

Which of the following relations is quadratic?

**Table A**

| $x$ | $y$ |
| --- | --- |
| $-2$ | $-15$ |
| $-1$ | $-2$ |
| $0$ | $3$ |
| $1$ | $0$ |
| $2$ | $-11$ |

**Table B**

<table>     <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> </tr> </tbody> </table>

**Table C**

<table>     <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-13&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(19&#92;)</td> </tr> <tr> </tr> </tbody> </table>

**Table D**

<table>     <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(22&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(82&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(322&#92;)</td> </tr> <tr> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1282&#92;)</td> </tr> <tr> </tr> </tbody> </table>

??? success "Answer"

    Table A represents a quadratic relation.

??? success "Solution"

    **Table A**

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-15&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(13&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-11&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-11&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the first differences are not constant while the second differences are, this relation is **quadratic**.

    **Table B**

    <table>      <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the first differences are constant, this relation is **linear**.

    **Table C**

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-13&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-5&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(14&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(19&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the first differences are not constant, this relation is **non-linear**. However, the second differences are not constant either, so this relation is **not quadratic**.

    **Table D**

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(7&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(22&#92;)</td> <td rowspan="2">&#92;(45&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(60&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(82&#92;)</td> <td rowspan="2">&#92;(180&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(240&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(322&#92;)</td> <td rowspan="2">&#92;(720&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(960&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1282&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the first differences are not constant, this relation is **non-linear**. However, the second differences are not constant either, so this relation is **not quadratic**.

### Check Your Understanding 4

#### Question

Is the following relation quadratic?

![A curved line connects the points (0, negative 1), (1, negative 2), (2, negative 4), and (3, negative 8).](../../../assets/cemc/quadratic-relations/8c55b88c-piecewiseGraphForCYU4RQ2.png)

??? success "Answer"

    No, the relation shown in the graph is not quadratic.

??? success "Solution"

    The graph looks like it could be a parabola. We can create a table of values from the points on the graph and use the second differences to verify this for certain. The points $(0, -1)$, $(1, -2)$, $(2, -4)$, and $(3, -8)$ are the easiest points to use since they are the most clearly visible, and their $x$ values increase consistently.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    The two second differences are not the same value. Therefore, this relation is **not quadratic**.

    Note that this is not the only table that you could use. However, there must be at least four points listed to obtain at least two second differences, and the $x$ values must increase by a constant amount.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   How to calculate the first and second differences for a table of values.

    -   Quadratic relations are represented

        <!-- -->

        -   graphically by a parabola, or
        -   by a table of values with constant second differences (provided the $x$-values are changing at a constant rate).

    -   How to classify relations as linear, quadratic, or neither from their tables of values.

    **Summary Table: Linear vs. Quadratic Relations**

    |   | Linear | Quadratic |
    | --- | --- | --- |
    | Table of Values | Constant first differences | Constant second differences<br>(and non-constant first differences) |
    | Graph | ![](../../../assets/cemc/quadratic-relations/872deb7e-Line.svg) | ![](../../../assets/cemc/quadratic-relations/72db3261-Parabola.svg) |

### Take It With You

The number of squares in the figures shown below follows a quadratic pattern.

**Figure 1**

![Each row has 4 squares, each column has 2 squares.](../../../assets/cemc/quadratic-relations/185fc209-SquarePattern24.svg)

**Figure 2**

![Each row has 5 squares, each column has 3 squares.](../../../assets/cemc/quadratic-relations/e8d52626-SquarePattern35.svg)

**Figure 3**

![Each row has 6 squares, each column has 4 squares.](../../../assets/cemc/quadratic-relations/cc27d4f3-SquarePattern46.svg)

How many squares would Figure 6 have?

How many squares would Figure 20 have?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Creating a Table of Values.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* What Is a Quadratic Relation?

## Explore This 1

### Explore This 1

#### This review item is taken from* Explore This.

<div class="applet" style="aspect-ratio: 800 / 470"><iframe src="https://www.geogebra.org/material/iframe/id/wj9a5qrb/width/800/height/470/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/wj9a5qrb)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [http://ggbm.at/wj9a5qrb](http://ggbm.at/wj9a5qrb)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Using Tables to Classify Relations.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Using Tables to Classify Relations.

## Exercises

1.  Find the second differences for each of the relations below. Determine which of these are quadratic relations.

    <!-- -->

    a.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $-2$ | $-\dfrac32$ |
        | $-1$ | $\dfrac12$ |
        | $0$ | $\dfrac92$ |
        | $1$ | $\dfrac{21}2$ |
        | $2$ | $\dfrac{37}2$ |

    b.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $5$ | $36.3$ |
        | $6.5$ | $23.8$ |
        | $8$ | $13.8$ |
        | $9.5$ | $6.3$ |
        | $11$ | $1.3$ |
        | $12.5$ | $-1.2$ |
        | $14$ | $-1.2$ |

    c.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $4$ | $-9$ |
        | $8$ | $-6$ |
        | $12$ | $-2$ |
        | $16$ | $3$ |
        | $20$ | $7$ |
        | $24$ | $10$ |

2.  The first differences for the $y$-values of a relation have been calculated. Identify if the relations are linear, quadratic, or neither.

    <!-- -->

    a.  &nbsp;

        | First Difference |
        | --- |
        | $4$ |
        | $7$ |
        | $10$ |
        | $13$ |
        | $16$ |
        | $19$ |

    b.  &nbsp;

        | First Difference |
        | --- |
        | $-2$ |
        | $-2$ |
        | $-2$ |
        | ‌$-2$ |
        | $-2$ |
        | $-2$ |

    c.  &nbsp;

        | First Difference |
        | --- |
        | $1$ |
        | $4$ |
        | $9$ |
        | $16$ |
        | $25$ |

3.  Triangular numbers represent the number of dots that form an equilateral triangle, as shown in these figures.

    **Figure 1**

    ![One circle.](../../../assets/cemc/quadratic-relations/6b5aba94-Q3-1.svg)

    **Figure 2**

    ![One circle in row 1 and two circles in row 2 forming a triangular like figure.](../../../assets/cemc/quadratic-relations/af1e006d-Q3-2.svg)

    **Figure 3**

    ![One circle in row 1, two circles in row 2, and three circles in row 3 forming a triangular like figure.](../../../assets/cemc/quadratic-relations/a3bc2a0d-Q3-3.svg)

    **Figure 4**

    ![One circle in row 1, two circles in row 2, three circles in row 3, and four circles in row 4 forming a triangular like figure.](../../../assets/cemc/quadratic-relations/4e3850f6-Q3-4.svg)

    Complete the table and show that the relationship between the number of dots and the figure number is quadratic.

    | Figure Number | Number of Dots |
    | --- | --- |
    | $1$ | $1$ |
    | $2$ | $3$ |
    | $3$ |   |
    | $4$ |   |
    | $5$ |   |
    | $6$ |   |

4.  The first differences have been calculated for two quadratic relations, and are shown in the tables below. Determine the missing values in the tables.

    <!-- -->

    a.  &nbsp;

        | First Difference |
        | --- |
        | $11$ |
        | ? |
        | ? |
        | $5$ |
        | ? |
        | ? |

    b.  &nbsp;

        | First Difference |
        | --- |
        | ? |
        | $9$ |
        | ? |
        | $12$ |
        | ? |
        | ? |

5.  The circumference of a circle with radius $r$ is given by $C=2 \pi r$.

    The area of a circle with radius $r$ is given by $A= \pi r^2$.

    <!-- -->

    a.  Complete the tables below for the given radii. (Use exact values.)

        | Radius | Circumference |
        | --- | --- |
        | $1$ | $2\pi(1)= 2\pi$ |
        | $2$ | $2\pi(2)=4\pi$ |
        | $3$ |   |
        | $4$ |   |
        | $5$ |   |
        | $6$ |   |

        | Radius | Area |
        | --- | --- |
        | $1$ | $\pi(1)^2 = \pi$ |
        | $2$ | $\pi(2)^2=4\pi$ |
        | $3$ |   |
        | $4$ |   |
        | $5$ |   |
        | $6$ |   |

    b.  Consider the relationship between the circumference and radius, as well as the relationship between the area and the radius. Which of these relationships is linear? Which is quadratic?

6.  You have $30$ m of fencing with which to enclose a rectangular area. Show that the relationship between the width of the enclosure and its area is a quadratic relation.

7.  One of the hardest-hit baseballs of all-time had an exit velocity of $123.9$ mph and was hit at an angle of $25^{\circ}$. The table contains information about other balls that were hit at this angle. The relationship between distance and speed is quadratic. Given this information, can you predict approximately how far the ball that was hit at $123.9$ mph went?

    | Speed (mph) | Distance (ft) |
    | --- | --- |
    | $70$ | $81$ |
    | $75$ | $106$ |
    | $80$ | $133$ |
    | $85$ | $162$ |
    | $90$ | $193$ |

8.  The table below describes a quadratic relation. If the second difference is $2$, determine the missing $y$-values in the table.

    | $x$ | $y$ |
    | --- | --- |
    | $12$ | $4$ |
    | $7$ | $5$ |
    | $2$ |   |
    | $-3$ |   |
    | $-8$ |   |
    | $-13$ |   |

9.  Create a sequence of five terms where the second differences of the terms are $-8$ and the fourth term is $13$. Is there more than one way to do this?

??? success "Answers"

    1.  <!-- -->

        a.  Second differences are all $2$; the relation is quadratic.
        b.  Second differences are all $2.5$; the relation is quadratic.
        c.  Second differences are $1$, $1$, $-1$, $-1$; the relation is not quadratic.

    2.  <!-- -->

        a.  Quadratic
        b.  Linear
        c.  Neither

    3.  &nbsp;

        <table>       <thead> <tr> <th>Figure Number</th> <th>Number of Dots</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(21&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        The relation is quadratic since the second differences are constant.

    4.  <!-- -->

        a.  The first differences are:

            | First Difference |
            | --- |
            | $11$ |
            | $9$ |
            | $7$ |
            | $5$ |
            | $3$ |
            | $1$ |

        b.  The first differences are:

            | First Difference |
            | --- |
            | $7.5$ |
            | $9$ |
            | $10.5$ |
            | $12$ |
            | $13.5$ |
            | $15$ |

    5.  <!-- -->

        a.  Here are the completed tables.

            | Radius | Circumference |
            | --- | --- |
            | $1$ | $2\pi(1)= 2\pi$ |
            | $2$ | $2\pi(2)=4\pi$ |
            | $3$ | $6\pi$ |
            | $4$ | $8\pi$ |
            | $5$ | $10\pi$ |
            | $6$ | $12\pi$ |

            | Radius | Area |
            | --- | --- |
            | $1$ | $\pi(1)^2 = \pi$ |
            | $2$ | $\pi(2)^2=4\pi$ |
            | $3$ | $9\pi$ |
            | $4$ | $16\pi$ |
            | $5$ | $25\pi$ |
            | $6$ | $36\pi$ |

        b.  The relationship between circumference and radius is linear. The relationship between area and radius is quadratic.

    6.  Answers may vary. See solutions.

    7.  The ball travelled between $421$ ft and $466$ ft.

    8.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $12$ | $4$ |
        | $7$ | $5$ |
        | $2$ | $8$ |
        | $-3$ | $13$ |
        | $-8$ | $20$ |
        | $-13$ | $29$ |

    9.  There are multiple possible sequences.

        Possible answer: $-5$, $9$, $15$, $13$, $3$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            <table>     <thead> <tr> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(13&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(16&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(19&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            Since the second differences are equal, the relation is quadratic.

        b.  The first differences are equal, so the relation is linear.

        c.  &nbsp;

            <table>     <thead> <tr> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(16&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(25&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            The second differences are not equal; the relation is neither linear nor quadratic.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $5-11=-6$. This represents three of the second differences.

            Thus, each second difference is $\dfrac{-6}3=-2$.

            <table>     <thead> <tr> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(11&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        b.  $12-9=3$, representing two second differences.

            Thus, each second difference is $\dfrac32=1.5$.

            <table>     <thead> <tr> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(7.5&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(13.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    5.  There is no solution provided for this question.

    6.  The perimeter of the rectangle must be $30$ m. Here are some possible dimensions and areas for that perimeter.

        | Width | Length | Area ($A=l \times w$) |
        | --- | --- | --- |
        | $1$ | $14$ | $14$ |
        | $2$ | $13$ | $26$ |
        | $3$ | $12$ | $36$ |
        | $4$ | $11$ | $44$ |
        | $5$ | $10$ | $50$ |
        | $6$ | $9$ | $54$ |
        | $7$ | $8$ | $56$ |

        Consider just the widths and areas. Since the widths are increasing by $1$ each time, it is possible to use first and second differences to show that the relation is quadratic.

        <table>       <thead> <tr> <th>Width</th> <th>Area</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(14&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(26&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(36&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(44&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(50&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(54&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2">&#92;(56&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        The first differences are not equal, so the relation is not linear.

        The second differences are equal, so the relation is quadratic.

    7.  There is no solution provided for this question.

    8.  The two given $y$-values produce a first difference of $1$. Determine the rest of the first differences using the second difference of $2$.

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(12&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-8&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-13&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        Then, determine the rest of the $y$-values. The $y$-values must produce the correct first differences.

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(12&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(13&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-8&#92;)</td> <td rowspan="2">&#92;(20&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-13&#92;)</td> <td rowspan="2">&#92;(29&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    9.  There is no solution provided for this question.
