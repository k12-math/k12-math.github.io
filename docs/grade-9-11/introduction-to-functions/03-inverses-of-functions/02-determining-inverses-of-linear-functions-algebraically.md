---
title: "Lesson 2: Determining Inverses of Linear Functions Algebraically"
source: "https://courseware.cemc.uwaterloo.ca/44/153/assignments/1195"
course: "Introduction to Functions"
---

# Lesson 2: Determining Inverses of Linear Functions Algebraically

## Let's Start Thinking

### Order of Operations and Inverse Functions

!!! info ""

    Recall

    The inverse of a function is the relation which undoes the work of the function.

Here's a helpful way of thinking of a function and its inverse.

If the function is tie shoes, then the inverse is untie shoes.

[:material-image-outline: Figure: A tied pair of shoes undergoes function f inverse: untie shoes to become a pair of untied shoes. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-02/IF3-02-P1/ShoesDiagram-2.svg){ .figure-link }

<small>Source: Shoes - VectorUp/iStock/GettyImages</small>

We can think of this function and its inverse within a larger context too.

Let's add socks to the picture.

When I get ready to leave for the day among other things I normally follow this procedure.

**Leaving**

[:material-image-outline: Figure: A cycle. First put on socks. Put on shoes. Apply function f, tie shoes. Tied shoes. Leave the house. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-02/IF3-02-P1/Socks-Shoes-4.svg){ .figure-link }

I put on socks.

I put on shoes.

I apply the tie shoes function.

Then I leave my house.

**Arriving**

[:material-image-outline: Figure: A cycle. Arrive home. Tied shoes. Apply inverse function f, Untie shoes. Untied Shoes. Take off socks. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-02/IF3-02-P1/Socks-Shoes-7.svg){ .figure-link }

Sources: Man Leaving - Serge-Maksimov/iStock/GettyImages Shoes - VectorUp/iStock/GettyImages;\
Socks - Nikiteev\_Konstantin/iStock/GettyImages;

At the end of the day, I arrive home and enter my house.

I apply the untie shoes function.

I take off my shoes and I take off my socks.

Notice that at each stage the opposite thing is happening.

For example, exiting my house or entering my house or putting socks on versus taking socks off.

In addition, the stages are performed in opposite order. So the operations themselves and the order of operations are reversed when an inverse function is applied.

We'll see more of this throughout this lesson.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine the inverse of a linear function algebraically.
    -   Determine the domain and range of the inverse of a function.

### Try This

Typically, a person's height is approximately related to the length of their femur (or thighbone) by

$$
g(x)=\dfrac{5}{13}x-25
$$

where $x$ is the person's height, in centimetres, and $g(x)$ is the femur length, in centimetres.

Lea is an anthropologist. She would like to use this function in the opposite way: given a person's femur length, she would like to predict the height of the person. Determine the function that Lea should use.

## Determining Inverses of Linear Functions

Let's look at determining the inverse of a linear function algebraically.

### Example 1

!!! info ""

    The inverse of $f(x)=5x+2$ is a function. Determine $f^{-1}(x)$.

??? success "Solution"

    !!! info ""

        Recall

        To determine the inverse of $f(x)$, interchange the independent and dependent variables.

    This is true regardless of the way the function is represented.

    In a table, we interchange the $x$ and $y$ columns.

    In a graph, we interchange the $x$ and $y$-coordinates.

    Here we will interchange $x$ and $y$ as well.

    Except right now the function doesn't have a $y$.

    So the first order of business is to write this function with a $y$.

    We replace $f(x)$ with $y$,

    $\begin{aligned} f(x) &=5 x+2 \\ y &=5 x+2 \end{aligned}$

    Here, $y=f(x)$.

    To determine $f^{-1}(x)$, interchange $x$ and $y$.

    $x =5 y+2$

    But this new equation no longer describes the original function.

    From this point forward, $y=f^{-1}(x)$.

    The change in the meaning of $y$ happened when we interchange $x$ and $y$.

    To determine an expression for the inverse, we rearranged the equation to isolate for $y$.

    $x = 5 y+2$

    First, we subtract $2$ from both sides.

    $5 y =x-2$

    Then divide both sides by $5$.

    $y =\dfrac{x-2}{5}$

    In this part of the solution, $y = f^{-1}(x)$.

    Therefore, $f^{-1}(x) = \dfrac{x-2}{5}$.

#### Compare $f(x)$ and $f^{-1}(x)$

So we've completed this question already, but let's take a moment to compare $f(x)$ and $f^{-1}(x)$.

First, let's compare their operations and their order of operations.

**Operations to Evaluate $f(x)$**

$f(x)= 5x+2$

<!-- -->

1.  Multiply by $5$. ​​​​
2.  Add $2$.

**Operations to Evaluate $f^{-1}(x)$**

$f^{-1}(x) = \dfrac{x-2}{5}$

<!-- -->

1.  Subtract $2$.
2.  Divide by $5$.

The operations and the order in which they are applied are opposites.

Where we used to have a multiply by $5$, we now have a divide by $5$. Where we used to have add $2$, we now have subtract $2$ and whereas the multiply by $5$ used to come first, now it's the subtract $2$ that comes first.

#### Compare the Graphs of $y=f(x)$ and $y=f^{-1}(x)$

First, we'll graph $y=f(x)$.

It is a linear function with slope $5$ and $y$-intercept $2$.

![The linear function passes through the point (0, 2) with slope 5.](../../../assets/cemc/introduction-to-functions/bb44e3cd-Example1-1.svg)

We can write $f^{-1}(x)$ in $y = mx + b$ form as well.

$\begin{aligned} f^{-1}(x) &=\frac{x-2}{5} \\ &=\frac{1}{5} x-\frac{2}{5} \end{aligned}$

$f^{-1}(x)$ is a linear function with slope $\dfrac{1}{5}$ and $y$-intercept $-\dfrac{2}{5}$.

Here is its graph.

![Graph of y = 5x plus 2 and it's inverse y= one-fifth x minus 2 over 5.](../../../assets/cemc/introduction-to-functions/b6588fae-Example1-2.svg)

Now if we add the line $y = x$ to this graph, we see something that you might recall from a previous lesson, the graph of $y = f(x)$ and the graph of its inverse are reflections in the line $y = x$.

![The function and its inverse are reflections in the line y = x.](../../../assets/cemc/introduction-to-functions/8726302f-Example1-3.svg)

We also see that the inverse is a function as indicated in the question.

So the use of function notation for the inverse throughout this question was indeed justified.

#### Solution Revisited

Let's make one final comment about this example, this time about the solution itself.

Here is the solution again as presented earlier.

Here, $y=f(x)$.

$\begin{aligned} f(x) &=5 x+2 \\ y &=5 x+2 \end{aligned}$

To determine $f^{-1}(x)$, interchange $x$ and $y$.

$x =5 y+2$

From this point forward, $y=f^{-1}(x)$.

$\begin{aligned} 5 y &=x-2 \\ y &=\frac{x-2}{5} \end{aligned}$

Therefore, $f^{-1}(x) = \dfrac{x-2}{5}$.

Notice the phrase to determine $f^{-1}(x)$ interchange $x$ and $y$ included here in the solution.

This phrase is necessary for the solution.

Interchanging $x$ and $y$ changes the function.

The algebra shown on this page is about two different functions.

The first lines are about $f(x)$ and the remainder is about $f^{-1}(x)$.

### Steps to Determine the Inverse of $f(x)$ Algebraically

When $f(x)$ is described algebraically, determine the inverse by following these steps.

<!-- -->

1.  Rewrite $f(x)$ as $y$.
2.  Write "To determine the inverse, interchange $x$ and $y$."
3.  Interchange $x$ and $y$.
4.  Rearrange the equation to isolate for $y$.
5.  If the inverse is a function, rewrite $y$ as $f^{-1}(x)$.

In some instances, it is not possible to complete step 4. However, in this unit, for the most part, only quadratic and non-horizontal linear functions are considered, so rearrangement will always be possible.

### Check Your Understanding 1

#### Question

The inverse of $f(x)=-6x-5$ is a function. Determine $f^{-1}(x)$.

??? success "Answer"

    $f^{-1}(x) = -\dfrac{x + 5}{6}$

    **Feedback**

    To determine $f^{-1}(x)$, rewrite $f(x)$ as $y$, interchange $x$ and $y$ and then isolate for $y$.

    <!-- -->

    1.  Replace $f(x)$ with $y$.

        $y= -6x-5$

    2.  Interchange $x$ and $y$

        $x= -6y-5$

    3.  Solve for $y$

        $\begin{aligned} -6y &= x + 5 \\ y &= \dfrac{x + 5}{-6} \end{aligned}$

    4.  Replace $y$ with $f^{-1}(x)$.

        $f^{-1}(x) = -\dfrac{x + 5}{6}$

### Try This Revisited

!!! info ""

    Typically, a person's height is approximately related to the length of their femur (or thighbone) by

    $$
    g(x)=\dfrac{5}{13}x-25
    $$

    where $x$ is the person's height, in centimetres, and $g(x)$ is the femur length, in centimetres.

    Lea is an anthropologist. She would like to use this function in the opposite way: given a person's femur length, she would like to predict the height of the person. Determine the function that Lea should use.

??? success "Solution"

    The function $g(x)$ and its inverse operate as shown:

    ![In a cycle, the femur length is input into function g, which outputs the height. The height is input into the inverse of g and outputs the femur length.](../../../assets/cemc/introduction-to-functions/6f651ce2-FemurDiagram-Example3.svg)

    Thus, the function Lea needs to use is $g^{-1}(x)$. We find the inverse as follows.

    $\begin{aligned} g(x)&=\dfrac{5}{13}x-25\\ y&=\dfrac{5}{13}x-25\\ \end{aligned}$

    To determine $g^{-1}(x)$, interchange $x$ and $y$:

    $\begin{aligned} x&=\dfrac{5}{13}y-25\\ \dfrac{5}{13}y&=x+25\\ 5y&=13x+325\\ y &= \dfrac{13}{5}x+65\\ g^{-1}(x) &= \dfrac{13}{5}x+65\\ \end{aligned}$

    Therefore, Lea should use the function $g^{-1}(x)= \dfrac{13}{5}x+65\\$.

    **Compare $g(x)$ and $g^{-1}(x)$**

    It is not immediately obvious that $g(x)=\dfrac{5}{13}x-25$ and $g^{-1}(x)= \dfrac{13}{5}x+65\\$ are inverses of each other: it is not clear that opposite operations are performed in reverse order.

    Recall, though, that the same function can have different representations. In this case, we can rewrite each function with common denominators:

    $\begin{aligned} g(x) &=\dfrac{5}{13}x-25\\ &= \dfrac{5x}{13}-\dfrac{325}{13}\\ &= \dfrac{5x-325}{13} \end{aligned}$

    $\begin{aligned} g^{-1}(x) &=\dfrac{13}{5}x+65\\ &= \dfrac{13x}{5}+\dfrac{325}{5}\\ &= \dfrac{13x+325}{5} \end{aligned}$

    And now if we compare operations and the order in which they are performed:

    **Operations to Evaluate $g(x)$**

    <!-- -->

    1.  Multiply by $5$
    2.  Subtract $325$
    3.  Divide by $13$

    **Operations to Evaluate $g^{-1}(x)$**

    <!-- -->

    1.  Multiply by $13$
    2.  Add $325$
    3.  Divide by $5$

    As anticipated, to evaluate $g(x)$ and $g^{-1}(x)$, opposite operations are performed in reverse order.

### Check Your Understanding 2

#### Question

The inverse of $f(x)= \dfrac{8}{5}x + 7$ is a function. Determine $f^{-1}(x)$.

??? success "Answer"

    $f^{-1}(x) = \dfrac{5}{8}x - \dfrac{35}{8}$

    **Feedback**

    We first replace $f(x)$ with $y$:

    $\begin{aligned} f(x)&=\dfrac{8}{5}x + 7 \\ y&= \dfrac{8}{5}x + 7 \\ \end{aligned}$

    To determine $f^{-1}(x),$ interchange $x$ and $y$:

    $\begin{aligned} \dfrac{8}{5}y + 7 &= x \\ \dfrac{8}{5}y &= x - 7 \\ 8y &= 5x - 35\\ y &= \dfrac{5}{8}x - \dfrac{35}{8} \\ f^{-1}(x) &= \dfrac{5}{8}x - \dfrac{35}{8} \end{aligned}$

    Therefore, $f^{-1}(x) = \dfrac{5}{8}x - \dfrac{35}{8}$.

### Example 2

!!! info ""

    Determine the inverse of each relation.

    <!-- -->

    a.  $f(x)=4$
    b.  $x=-2$

#### Solution — Part A

To determine the inverse of $f(x)$:

$\begin{aligned} f(x) &= 4\\ y &= 4\\ \end{aligned}$

In determining the inverse we interchange $x$ and $y$. In this case, this involves replacing $y$ with $x$ only.

$\begin{aligned} x &= 4\\ \end{aligned}$

What results is an equation of a vertical line. Here is a graph of $f(x)=4$ and its inverse $x=4$. Notice that $x$- and $y$-coordinates have been interchanged and that the graphs are reflections in the line $y=x$.

![](../../../assets/cemc/introduction-to-functions/2c730d31-Example2-2.svg)

In this case, the inverse of $f(x)$ is not a function. When $f(x)$ is linear, this can only happen when the graph of $f(x)$ is a horizontal line.

#### Solution — Part B

To determine the inverse of $x=-2$, we interchange $x$ and $y$. In this case, this involves replacing $x$ with $y$ only. Thus, the inverse is $y=-2$.

Once again, the graphs of the original relation, $x=-2$, and its inverse, $y=-2$, are reflections of each other in the line $y=x$.

![](../../../assets/cemc/introduction-to-functions/3bb7e574-Example2-1.svg)

!!! info ""

    The inverse of the vertical line $x=a$ is the horizontal line $y=a$.

    The inverse of the horizontal line $y=a$ is the vertical line $x=a$. In this case, the inverse is not a function.

### Example 3

!!! info ""

    Mylene works as a wedding planner, assisting couples to make arrangements for their wedding ceremony and reception. One venue that Mylene works with charges $\$300$ to rent the hall and an additional $\$79$ per person who attends the wedding.

    <!-- -->

    a.  Determine a function, $f(x)$, to calculate the total cost of the hall rental for $x$ guests.
    b.  Determine the inverse of $f(x)$.
    c.  When would Mylene use $f(x)$ and when would she use $f^{-1}(x)$?

#### Solution — Part A

The function $f(x)$ is linear and so is of the form $f(x)=mx+b$ with

<!-- -->

-   $m=79$ since the cost per guest is $\$79$, and
-   $b=300$ since the fixed cost is $\$300$.

Therefore, $f(x)=79x+300$. This function calculates the cost to rent the hall for a wedding reception with $x$ guests.

#### Solution — Part B

Since $f(x)$ is linear (and not horizontal), the inverse is a function. Therefore, we can represent the inverse of $f(x)$ as $f^{-1}(x)$.

$\begin{aligned} f(x)&=79x+300\\ y &= 79x+300 \end{aligned}$

To determine $f^{-1}(x)$, interchange $x$ and $y$:

$\begin{aligned} x &= 79y+300\\ 79y &= x-300\\ y &= \dfrac{x-300}{79}\\ f^{-1}(x)&=\dfrac{x-300}{79} \end{aligned}$

Therefore, $f^{-1}(x)=\dfrac{x-300}{79}$. This function calculates the number of guests that can be invited to a wedding reception costing $\$x$.

!!! info ""

    Using the same letter to indicated the independent variable in $f(x)$ and $f^{-1}(x)$ can be confusing since the independent variables represent different quantities in the two functions. If we let $n$ be the number of guests and we let $C$ be the cost of the wedding reception, in dollars, then we can also write:

    <!-- -->

    -   $C=f(n)=79n+300$, and
    -   $n=f^{-1}(C)=\dfrac{C-300}{79}$.

#### Solution — Part C

The functions $f(x)$ and $f^{-1}(x)$ operate as shown:

![In a cycle, the number of guests is input into f of x which outputs the cost. Cost is input into the inverse of f of x and outputs the number of guests.](../../../assets/cemc/introduction-to-functions/53818a08-Ex3.svg)

Some couples may have a fixed guest list when they meet with Mylene. In this situation, Mylene knows the number of guests and needs to calculate the cost; she would use $f(x)$.

Other couples may have a fixed budget when they meet with Mylene. In this situation, Mylene knows the cost and needs to calculate how many guests can be invited; she would use $f^{-1}(x)$.

## Domain and Range of Inverses of Functions

### Explore This 1

#### Description — Version 1

What is the relationship between the domain and range of a function and its inverse?

$f(x) = 2x +1, -6 \le x \le 5$

![The graph of f of x and its inverse.](../../../assets/cemc/introduction-to-functions/a96552d8-ET1-VersionA-Graph1.png)

|   | $f(x)$ | $f^{-1}(x)$ |
| --- | --- | --- |
| Domain | $-6 \le x \le 5$ | $-11 \le x \le 11$ |
| Range | $-11 \le x \le 11$ | $-6 \le x \le 5$ |

$f(x) = 2x +1, -5 \le x \le 2$

![The graph of f of x and its inverse.](../../../assets/cemc/introduction-to-functions/cad98544-ET1-VersionA-Graph2.png)

|   | $f(x)$ | $f^{-1}(x)$ |
| --- | --- | --- |
| Domain | $-5 \le x \le 2$ | $-9 \le x \le 5$ |
| Range | $-9 \le x \le 5$ | $-5 \le x \le 2$ |

#### Description — Version 2

What is the relationship between the domain and range of a function and its inverse?

$f(x) = \sqrt{x + 3.9} - 7.7, -3.9 \le x \le 10$

![The graph of f of x and its inverse.](../../../assets/cemc/introduction-to-functions/8ac82ac4-ET1-VersionB-Graph1.png)

|   | $f(x)$ | $f^{-1}(x)$ |
| --- | --- | --- |
| Domain | $-3.9 \le x \le 10$ | $-7.7 \le x \le -4$ |
| Range | $-7.7 \le x \le -4$ | $-3.9 \le x \le 10$ |

$f(x) = \sqrt{x + 3.9} - 7.7, -3.4 \le x \le 5$

![The graph of f of x and its inverse.](../../../assets/cemc/introduction-to-functions/4d85795c-ET1-VersionB-Graph2.png)

<small>Created with GeoGebra. Author: University of Waterloo. CC BY-NC-SA 4.0.</small>

|   | $f(x)$ | $f^{-1}(x)$ |
| --- | --- | --- |
| Domain | $-3.4 \le x \le 5$ | $-7 \le x \le -4.7$ |
| Range | $-7 \le x \le -4.7$ | $-3.4 \le x \le 5$ |

#### Interactive Version

[Domain and Range of Functions and their Inverses](https://www.geogebra.org/m/ffbnbwja)

### Explore This 1 Summary

Perhaps you noticed the following things in Explore This 1.

<!-- -->

-   The domain of $f(x)$ is the same as the range of the inverse of $f(x)$.
-   The range of $f(x)$ is the same as the domain of the inverse of $f(x)$.

### Example 4

!!! info ""

    For the given functions, determine the following:

    <!-- -->

    a.  The inverse of the function.
    b.  The domain and range of the function.
    c.  The domain and range of the inverse of the function.

    **Function 1**

    ![x values map to unique values from f of x. Specifically, negative 2 maps to negative 8, negative 1 to negative 1, 0 to 0, 1 to 1, and 2 to 8.](../../../assets/cemc/introduction-to-functions/073b5a22-Mapping-Example4-1.svg)

    **Function 2**

    | $x$ | $g(x)$ |
    | --- | --- |
    | $-2$ | $8$ |
    | $-1$ | $2$ |
    | $0$ | $0$ |
    | $1$ | $2$ |
    | $2$ | $8$ |

#### Solution — Function 1

![x values map to unique values from f of x. Specifically, negative 2 maps to negative 8, negative 1 to negative 1, 0 to 0, 1 to 1, and 2 to 8.](../../../assets/cemc/introduction-to-functions/073b5a22-Mapping-Example4-1.svg)

<!-- -->

a.  Interchanging the independent and dependent variables, the inverse of $f(x)$ is:

    ![x values map to unique values from f inverse of x. Specifically, negative 8 maps to negative 2, negative 1 to negative 1, 0 to 0, 1 to 1, and 8 to 2.](../../../assets/cemc/introduction-to-functions/e7aae9e1-Mapping-Example4-2.svg)

    For the inverse of $f(x)$, each input has a unique output; therefore, the inverse is a function. The notation $f^{-1}(x)$ can be used.

b.  The domain is the set of all possible values of the independent variable. Therefore, the domain of $f(x)$ is $D_f=\{-2, -1, 0, 1, 2\}$.

    The range is the set of all possible values of the dependent variable. Therefore, the range of $f(x)$ is $R_f=\{-8, -1, 0, 1, 8\}$.

c.  The domain of $f^{-1}(x)$ is $D_{f^{-1}}=\{-8,-1,0,1,8\}$.

    The range of $f^{-1}(x)$ is $R_{f^{-1}}=\{-2,-1,0,1,2\}$.

    Notice that:

    <!-- -->

    -   the domain of $f$ is the range of $f^{-1}$ , and
    -   the range of $f$ is the domain of $f^{-1}$.

#### Solution — Function 2

| $x$ | $g(x)$ |
| --- | --- |
| $-2$ | $8$ |
| $-1$ | $2$ |
| $0$ | $0$ |
| $1$ | $2$ |
| $2$ | $8$ |

<!-- -->

a.  Interchanging the independent and dependent variables, the inverse of $g(x)$ is:

    | $x$ | Inverse of $g(x)$ |
    | --- | --- |
    | $8$ | $-2$ |
    | $2$ | $-1$ |
    | $0$ | $0$ |
    | $2$ | $1$ |
    | $8$ | $2$ |

    Since the inverse of $g(x)$ is not a function, the notation $g^{-1}(x)$ will not be used in this solution.

b.  The domain is the set of all possible values of the independent variable. Therefore, the domain of $g(x)$ is $D_g=\{-2, -1, 0, 1, 2\}$.

    The range is the set of all possible values of the dependent variable. Therefore, the range of $g(x)$ is $R_g=\{0, 2, 8\}$.

c.  The domain of the inverse of $g(x)$ is $D_{\text{inv of }g}=\{0,2,8\}$.

    The range of the inverse of $g(x)$ is $R_{\text{inv of }g}=\{-2,-1,0,1,2\}$.

    Notice again that:

    <!-- -->

    -   the domain of $g$ is the range of the inverse of $g$ , and
    -   the range of $g$ is the domain of the inverse of $g$.

### Domain and Range of Inverse Functions

!!! info ""

    Recall

    To determine the inverse of a function, interchange the independent and dependent variables of the original function.

Consequentially, we have the following facts about the domain and range of a function and its inverse.

!!! info ""

    The domain of $f(x)$ is the range of the inverse of $f(x)$.

    The range of $f(x)$ is the domain of the inverse of $f(x)$.

### Check Your Understanding 3

#### Question — Version 1

The table shows all values of the function $f(x)$. Determine the domain and range of the inverse of $f(x)$.

| $x$ | $f(x)$ |
| --- | --- |
| $0$ | $3$ |
| $3$ | $10$ |
| $6$ | $13$ |
| $9$ | $21$ |
| $12$ | $25$ |

#### Answer — Version 1

$D_{f^{-1}}=R_f=\{3,~10,~13,~21,~25\}$

$R_{f^{-1}}=D_f=\{0,~3,~6,~9,~12\}$

#### Feedback — Version 1

Since the domain of the inverse of $f$ is the range of $f$:

$D_{f^{-1}}=R_f=\{3,~10,~13,~21,~25\}$

Since the range of the inverse of $f$ is the domain of $f$:

$R_{f^{-1}}=D_f=\{0,~3,~6,~9,~12\}$

#### Question — Version 2

The table shows all values of the function $f(x)$. Determine the domain and range of the inverse of $f(x)$.

| $x$ | $f(x)$ |
| --- | --- |
| $0$ | $4$ |
| $4$ | $13$ |
| $8$ | $14$ |
| $12$ | $15$ |

#### Answer — Version 2

$D_{f^{-1}}=R_f=\{4,~13,~14,~15\}$

$R_{f^{-1}}=D_f=\{0,~4,~8,~12\}$

#### Feedback — Version 2

Since the domain of the inverse of $f$ is the range of $f$:

$D_{f^{-1}}=R_f=\{4,~13,~14,~15\}$

Since the range of the inverse of $f$ is the domain of $f$:

$R_{f^{-1}}=D_f=\{0,~4,~8,~12\}$

Let's continue exploring the domain in range of a function and its inverse.

### Example 5

!!! info ""

    Consider $f(x)=3x-5$ defined on $\{x \in \mathbb{R} \mid -1 \le x \le 4\}$. Determine the domain and range of $f(x)$ and $f^{-1}(x)$.

??? success "Solution"

    Let's begin with a graph.

    $f(x)=3x-5$ is a linear function with

    <!-- -->

    -   slope $=3$, and
    -   $y$-intercept $=-5$.

    We first plot the $y$-intercept.

    ![The y-intercept is at the point (0, negative 5).](../../../assets/cemc/introduction-to-functions/cad7dc09-Example5-1.svg)

    Then we can use the slope to find a second point of the line by going up $3$ and over $1$.

    ![The second point we find on the graph is (1, negative 2)](../../../assets/cemc/introduction-to-functions/61dd0ad6-Example5-2.svg)

    Next, we connect the dots with a straight line, $(-1, -8)$ to $(0, -5)$ to $(1, -2)$ to $(4, 7)$.

    ![The graph of f of x = 3x minus 5, in the domain between negative 1 and 4.](../../../assets/cemc/introduction-to-functions/89a4dc87-Example5-3.svg)

    We need to be mindful of the domain in the problem. The line extends only from $x = -1$ to $x = 4$.

    Closed dots are used since the endpoints are included.

    Let's also graph the inverse function.

    To graph $y=f^{-1}(x)$:

    <!-- -->

    -   Interchange $x$- and $y$-coordinates.
    -   When we do that, we will see $y=f^{-1}(x)$ is a reflection of $y=f(x)$ in the line $y=x$.

    So here's the line $y = x$.

    ![](../../../assets/cemc/introduction-to-functions/56ce9818-Example5-4.svg)

    We'll take the point $(-1, -8)$, which is on $f(x)$. We will interchange $x$ and $y$.

    So that gives us the new point, $(-8, -1)$.

    ![](../../../assets/cemc/introduction-to-functions/33f3d349-Example5-5.svg)

    Let's do the same for the other endpoint.

    We'll interchange $x$ and $y$ for the point $(4, 7)$ to get $(7, 4)$.

    ![](../../../assets/cemc/introduction-to-functions/23da1af3-Example5-6.svg)

    Since the image of a line under a reflection will still be a line, we can connect these two points to get the graph of $y = f^{-1}(x)$.

    ![Connecting the points (negative 8, negative 1) and (7, 4) we find plot the inverse function of f of x.](../../../assets/cemc/introduction-to-functions/7e6c9779-Example5-7.svg)

    We are now ready to state the domain and range of $f(x)$ and $f^{-1}(x)$.

    <!-- -->

    -   $D_f=\{x \in \mathbb{R}\mid-1 \le x \le 4\}$

        ![](../../../assets/cemc/introduction-to-functions/0b131dcf-Example5-8.svg)

    -   $R_f=\{y \in \mathbb{R}\mid-8 \le y \le 7\}$

        ![](../../../assets/cemc/introduction-to-functions/ff108900-Example5-9.svg)

    -   $D_{f^{-1}}= \{x \in \mathbb{R}\mid-8 \le x \le 7\}$

        ![](../../../assets/cemc/introduction-to-functions/e8f02a3e-Example5-10.svg)

    -   $R_{f^{-1}}=\{y \in \mathbb{R}\mid -1 \le y \le 4\}$

        ![](../../../assets/cemc/introduction-to-functions/5413ab0b-Example5-11.svg)

    Notice that we see here something said earlier

    !!! info ""

        Recall

        The domain of $f(x)$ is the range of $f^{-1}(x)$.

        The ​​​​range of $f(x)$ is the domain of $f^{-1}(x)$.

### Check Your Understanding 4

#### Question

Determine the domain and range of $f^{-1}(x)$ given $f(x)= -2x+3$ defined on $\{x\in\mathbb{R}\mid -2 \le x \le 3\}$.

??? success "Answer"

    $D_{f^{-1}}=\{x\in \mathbb{R} | {-3} \le x \le 7\}$

    $R_{f^{-1}}=\{y\in\mathbb{R}\mid {-2} \le y \le 3\}$

    **Feedback**

    The graph of $y=f(x)$ is a line

    <!-- -->

    -   with slope $-2$,
    -   with $y$-intercept $3$, and
    -   defined on the domain $\{x\in\mathbb{R}\mid -2 \le x \le 3\}$.

    Further, the endpoints have $y$-coordinates $f(-2)=-2(-2)+3=7$ and $f(3)=-2(3)+3=-3$.

    Thus, the graphs of $y=f(x)$ and $y=f^{-1}(x)$ are as shown.

    ![](../../../assets/cemc/introduction-to-functions/c6c6a661-CYU4.png)

    Notice that the graph of $g(x)=f^{-1}(x)$ was obtained by interchanging the $x$- and $y$-coordinates of $y=f(x)$.

    Therefore, for the function $y=f^{-1}(x)$:

    <!-- -->

    -   $D_{f^{-1}}=\{x\in \mathbb{R} | {-3} \le x \le 7\}$, and
    -   $R_{f^{-1}}=\{y\in\mathbb{R}\mid {-2} \le y \le 3\}$.

## Wrap-Up

!!! abstract "Lesson summary"

    We saw that when $f(x)$ is defined algebraically, the steps to determine its inverse are:

    <!-- -->

    1.  Rewrite $f(x)$ as $y$.
    2.  Write "To determine the inverse, interchange $x$ and $y$."
    3.  Interchange $x$ and $y$.
    4.  Rearrange the equation to isolate for $y$.
    5.  If the inverse is a function, rewrite $y$ as $f^{-1}(x)$.

    In some instances, it is not possible to complete step 4. However, in this unit, for the most part only quadratic and non-horizontal linear functions were considered, so rearrangement was always possible.

    We saw that the domain and range of a function and its inverse are related:

    <!-- -->

    -   The domain of $f(x)$ is the range of the inverse of $f(x)$.
    -   The range of $f(x)$ is the domain of the inverse of $f(x)$.

### Take It With You

In this lesson, we studied inverses of linear functions. In a future lesson, we will look at inverses of quadratic functions. Is the inverse of $f(x)=x^2$ a function? How do you know?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Determining Inverses of Linear Functions.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Determining Inverses of Linear Functions.

## Explore This 1

### Explore This 1

#### This review item is taken from* Domain and Range of Inverses of Functions.

<div class="applet" style="aspect-ratio: 790 / 482"><iframe src="https://www.geogebra.org/material/iframe/id/ffbnbwja/width/790/height/482/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/ffbnbwja)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/ffbnbwja](https://ggbm.at/ffbnbwja)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Domain and Range of Inverses of Functions.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Domain and Range of Inverses of Functions.

## Exercises

1.  Determine an equation for the inverse of each function.

    <!-- -->

    a.  $f(x)=4x+7$
    b.  $g(x)=\dfrac{2x-5}{3}$

2.  The relationship between the sum of the interior angles, $S(n)$ in degrees, for a polygon of $n$ sides is $S(n)=180(n-2)$.

    <!-- -->

    a.  Determine the inverse of $S(n)$.
    b.  State the domain and range of $S(n)$.
    c.  State the domain and range of the inverse of $S(n)$.

3.  Anushka works at a cell phone store. She earns $\$450$ per week plus a commission of $12\%$ of her sales.

    <!-- -->

    a.  Write a function, $E(s)$, that represents Anushka's total weekly earnings when Anushka's weekly sales are $s$ dollars.
    b.  Determine the inverse of $E(s)$.
    c.  What does the inverse represent in this context?
    d.  In one week, Anushka earned $\$828$. Calculate her sales for that week.

4.  A linear function, $y=g(x)$, passes through the point $(12,~8)$. Its inverse, $y=g^{-1}(x)$, passes through $(2,~-6)$.

    <!-- -->

    a.  Determine $g(x)$.
    b.  Determine $g^{-1}(x)$.

5.  A linear function, $y=h(x)$, passes through the point $(-3,~1)$. Its inverse has slope $-\dfrac25$.

    <!-- -->

    a.  Determine $h(x)$.
    b.  Determine $h^{-1}(x)$.

6.  With $A,B \ne 0$, the equation $Ax+By+C=0$ determines a function $y=f(x)$. Determine $f^{-1}(x)$.

7.  The conversion of temperature in degrees Celsius, $C$, to degrees Fahrenheit, $F$, is given by $F=1.8C+32$.

    <!-- -->

    a.  Which operations (in the correct order) will convert Fahrenheit to Celsius?
    b.  Determine the temperature which is numerically the same in both Celsius and Fahrenheit.

8.  Consider the function $f(x)=\dfrac{3}{2x+9}$.

    <!-- -->

    a.  Determine the inverse of $f(x)$.
    b.  Is the inverse of $f(x)$ a function? Explain how you know.
    c.  State the domain and range of $f(x)$.
    d.  State the domain and range of the inverse of $f(x)$.

??? success "Answers"

    1.  <!-- -->

        a.  $y=\dfrac{x-7}{4}$
        b.  $y=\dfrac{3x+5}{2}$

    2.  <!-- -->

        a.  $S^{-1}(n) = \dfrac{n+360}{180}$
        b.  $D=\{n \in \mathbb{Z} \mid n \ge 3 \}$; $R=\{y=180k,~k \in \mathbb{N} \}$
        c.  $D=\{x=180k,~k \in \mathbb{N} \}$; $R=\{y \in \mathbb{Z} \mid y \ge 3 \}$

    3.  <!-- -->

        a.  $E(s)=450+0.12s$
        b.  Answers may vary; one correct expression is $E^{-1}(s)=\dfrac{s-450}{0.12}$.
        c.  The inverse calculates the amount of sales required (dependent variable) to achieve a certain weekly earning (independent variable).
        d.  $\$3150$

    4.  <!-- -->

        a.  $g(x)=\dfrac13x+4$
        b.  $g^{-1}(x)=3x-12$

    5.  <!-- -->

        a.  $h(x)=-\dfrac52x-\dfrac{13}{2}$
        b.  $h^{-1}(x)=-\dfrac25x-\dfrac{13}{5}$

    6.  $f^{-1}(x)=-\dfrac{B}{A}x-\dfrac{C}{A}$

    7.  <!-- -->

        a.  Answers may vary; one possible set of operations, in this given order, is: subtract $32$ and divide by $1.8$.
        b.  $-40$

    8.  <!-- -->

        a.  $y=\dfrac{3-9x}{2x}$
        b.  The inverse of $f(x)$ is a function; every valid input into the inverse has exactly one output.
        c.  $D=\left\{x \in \mathbb{R} \mid x \ne -\dfrac92 \right\}$; $R=\{y \in \mathbb{R} \mid y \ne 0 \}$
        d.  $D=\{x \in \mathbb{R} \mid x \ne 0 \}$; $R=\left\{y \in \mathbb{R} \mid y \ne -\dfrac92 \right\}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The function $S(n)=180(n-2)$ can be written as $y=180(n-2)$ or $y=180n-360$.

            To determine the inverse, interchange $n$ and $y$:

            $\begin{aligned} n &= 180y-360\\ n + 360 &= 180 y\\ y &= \dfrac{n+360}{180} \end{aligned}$

            Notice that the inverse is a function; therefore, the inverse is $S^{-1}(n) = \dfrac{n+360}{180}$.

        b.  The domain of $S(n)$ is the set of all possible values of $n$, the number of sides of a polygon. A polygon has at least $3$ sides.

            Therefore, the domain of $S(n)$ is $D=\{n \in \mathbb{N} \mid n \ge 3 \}$.

            The range of $S(n)$ is the set of all possible output values of the function. We can see from the equation that the values of $S(n)$ are $180,~360,~540,\ldots$.

            Therefore, the range of $S(n)$ is $R=\{y \mid y=180k,~k \in \mathbb{N} \}$.

        c.  The domain and range of the original function are the range and domain, respectively, of the inverse.

            Therefore, the domain of the inverse of $S(n)$ is $D=\{x \mid x=180k,~k \in \mathbb{N} \}$ and the range of the inverse of $S(n)$ is $R=\{y \in \mathbb{N} \mid y \ge 3 \}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $y=g^{-1}(x)$ passes through $(2,-6)$, the graph of $y=g(x)$ passes through $(-6,~2)$ so that $y=g(x)$ passes through $(12,~8)$ and $(-6,~2)$.

            Thus, the slope is $m=\dfrac{8-2}{12+6}=\dfrac{6}{18}=\dfrac13$.

            As a result, $g(x)$ is of the form $g(x)=\dfrac13x+b$.

            Since $y=g(x)$ contains $(12,~8)$, we have that $g(12)=8$ so that:

            $\begin{aligned} g(x) &= \dfrac13x+b\\ 8 &= \dfrac13 (12) +b\\ 8 &= 4 + b\\ b &= 4 \end{aligned}$

            Therefore, $g(x)=\dfrac13x+4$.

        b.  In the same way as in part a), $g^{-1}(x)$ contains $(8,~12)$ and $(2,-6)$.

            If we calculate the slope in the same way as in part a), the rise and the run will interchange so that the slope of $y=g^{-1}(x)$ is the reciprocal of the slope of $y=g(x)$. Thus, the slope of the inverse is $3$.

            Thus, $g^{-1}(x)$ is of the form $g^{-1}(x)=3x+b$.

            Since $g^{-1}(8)=12$:

            $\begin{aligned} g^{-1}(x) &= 3x+b\\ 12 &= 3 (8) +b\\ 12 &= 24 + b\\ b &= -12 \end{aligned}$

            Therefore, $g^{-1}(x)=3x-12$.

    5.  There is no solution provided for this question.

    6.  To determine the inverse of $f(x)$, interchange $x$ and $y$:

        $\begin{aligned} Ay+Bx+C&=0\\ Ay&= -Bx-C\\ y &= -\dfrac{B}{A}x-\dfrac{C}{A} \end{aligned}$

        Notice that the inverse is a function; therefore, $f^{-1}(x)=-\dfrac{B}{A}x-\dfrac{C}{A}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The function $f(x)$ is given by $y=\dfrac{3}{2x+9}$.

            To determine the inverse of $f(x)$, interchange $x$ and $y$:

            $\begin{aligned} x &= \dfrac{3}{2y+9}\\ x(2y+9)&=3\\ 2y+9 &= \dfrac{3}{x}\\ 2y &= \dfrac{3}{x}-9\\ 2y &= \dfrac{3}{x}-\dfrac{9x}{x}\\ 2y &= \dfrac{3-9x}{x}\\ y &= \dfrac{3-9x}{2x} \end{aligned}$

            Therefore, the inverse of $f(x)$ is given by $y=\dfrac{3-9x}{2x}$.

        b.  The inverse of $f(x)$ is a function. Each operation involved in evaluating the inverse has at most one output so that every valid input into the inverse has exactly one output.

        c.  The domain of $f(x)=\dfrac{3}{2x+9}$ is the set of all $x$-values that ensure that the denominator is never $0$. All other values of $x$ are valid inputs into $f(x)$.

            The denominator, $2x+9$, is zero when $x=-\dfrac92$.

            Therefore, the domain is $D=\left\{x \in \mathbb{R} \mid x \ne -\dfrac92 \right\}$.

            To determine the range of $f(x)$, recall that the output of a division cannot be zero if the numerator is non-zero. Therefore, the range is $R=\{y \in \mathbb{R} \mid y \ne 0 \}$.

        d.  The domain and range of the original function are the range and domain, respectively, of the inverse.

            Therefore, the domain of $f^{-1}(x)$ is $D=\{x \in \mathbb{R} \mid x \ne 0 \}$ and the range of $f^{-1}(x)$ is $R=\left\{y \in \mathbb{R} \mid y \ne -\dfrac92 \right\}$.
