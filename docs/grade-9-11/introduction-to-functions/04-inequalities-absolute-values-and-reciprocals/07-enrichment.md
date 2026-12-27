---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/44/154/assignments/1201"
course: "Introduction to Functions"
---

# Enrichment

## Exercises

1.  *This is Problem 5a from the 2001 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Determine all integer values of $x$ such that $(x^2-3)(x^2+5) \lt 0$.

2.  &nbsp;

    !!! info ""

        Recall

        The **triangle inequality** states that any side of a triangle cannot be longer than the sum of the lengths of the other two sides.

        So, in a non-degenerate triangle (i.e., a triangle with area greater than $0$) with side lengths of $a$, $b$, and $c$:

        <!-- -->

        -   $a \lt b+c$
        -   $b \lt a+c$, and
        -   $c \lt a+ b$

    For this question, consider only triangles that are **non-degenerate**.

    <!-- -->

    a.  Two side lengths of a triangle are $5$ cm and $9$ cm. What is the range of possible lengths for the third side?
    b.  One of the side lengths of a triangle is $8$ units. The third side is $1$ unit less than twice the second side. What are the ranges of possible side lengths for the two side lengths not given?
    c.  A triangle has side lengths of $x^2$, $5x+17$, and $67$. What is the range of possible $x$-values?

3.  How many ways can you make change totaling one dollar if you have an endless supply of nickels, dimes, and quarters?

4.  This question uses **linear programming**.

    Linear programming is a method used to find the minimum or maximum value of a linear function in two or more variables given a set of constraints (or restrictions).

    Patients at a health clinic are required to take two new drugs, Drug A and Drug B, that are not available in pure form. The two drugs are combined and sold in tablet and capsule forms. A tablet contains $10$ mg of Drug A and $50$ mg of Drug B, whereas a capsule contains $30$ mg of Drug A and $20$ mg of Drug B. Each patient must consume between $80$ mg and $210$ mg of Drug A and between $140$ mg and $270$ mg of Drug B daily. In the parts that follow, we will work towards answering the question: If a tablet costs $\$0.75$ and a capsule costs $\$1.25$, how many of each should the health clinic purchase, per patient, to minimize its daily costs? (Dunkley, et al., 1988)

    <!-- -->

    a.  In linear programming, the quantity $ax+by$ which is to be maximized or minimized is called the **objective function**. Determine the objective function for this context, if $x$ represents the number of tablets purchased per patient and $y$ represents the number of capsules purchased per patient.
    b.  In linear programming, there are also multiple linear inequalities that represent the constraints (or restrictions) on $x$ and $y$. Write down the inequalities representing all of the contraints in this situation.
    c.  The set of points satisfying all of the constraints is called the **feasible set**. Sketch the graph of the region containing the feasible set (i.e., the region satisfying all of the inequalities in part b)).
    d.  The points where the boundary lines of the feasible set intersect are called the **extreme points**. (If the feasible set is sketched as a polygon, these are the vertices of the polygon.) What are the extreme points in this situation?
    e.  A feature of linear programming is that the objective function $ax+by$ attains its maximum and minimum values at one (or more) of the extreme points of the feasible set. (This can be proven, although we will not do so here.) Evaluate the objective function from part a) at each of the points you found in part d). Which of the points achieves the minimum value of the objective function? That is, how many tablets and capsules should the clinic purchase in order to minimize costs?

5.  *Here is another linear programming question. Use the same process as for the previous question.*

    A doll-maker regularly provides $50$ dolls to a toy store. He makes apple dolls, peg dolls and rag dolls. The cost of materials and the time he takes to make the dolls are listed in the table.

    |   | Apple Doll | Peg Doll | Rag Doll |
    | --- | --- | --- | --- |
    | **Cost of Materials ($\$$)** | $3$ | $1.50$ | $2$ |
    | **Time ($h$)** | $6$ | $4$ | $2$ |

    He has allocated $\$110$ to be spent on materials and has a working time limit of $180$ h to complete the manufacture of the dolls. If he sells an apple doll for $\$20$, a peg doll for $\$15$, and a rag doll for $\$12$, how many of each kind should he make in order to maximize his revenue? (Dunkley, et al., 1988)

    (Hint: although the objective function and many of the constraints involve three variables, see if you can write them using only two.)

### Resources

R.G. Dunkley, R.J. MacKay, K.S. Brown, R.F. de Peiza, D.A. DiFelice, I.P. Goulden, and D.E. Matthews. (1988). *Finite Mathematics*. Toronto: Holt, Rinehart and Winston.

??? success "Answers"

    1.  $x=-1$, $x=0$, or $x=1$

    2.  <!-- -->

        a.  Between (but not including) $4$ cm and $14$ cm
        b.  Between (but not including) $3$ and $9$ units long (and the third side can be between $5$ and $17$ units long)
        c.  $5 \lt x \lt 12$

    3.  There are $29$ ways to make change totalling one dollar with nickels, dimes, and quarters.

    4.  <!-- -->

        a.  $0.75x+1.25y$

        b.  Here are all of the constraints:

            <!-- -->

            -   $x \ge 0$
            -   $y \ge 0$
            -   $10x+30y \ge 80$
            -   $10x+30y \le 210$
            -   $50x+20y \ge 140$
            -   $50x+20y \le 270$

        c.  ![A quadrilateral is created between the four lines with vertices (0, 7), (2, 2), (5, 1), and (3, 6).](../../../assets/cemc/introduction-to-functions/ccae7554-Q4-2.svg)

        d.  $(0, 7)$, $(2, 2)$, $(5, 1)$, and $(3, 6)$

        e.  The minimum value of the objective function is $4$ and it occurs at the point $(2, 2)$.

            To minimize costs, the clinic should purchase $2$ tablets and $2$ capsules per patient.

    5.  The doll-maker should make and sell $15$ apple dolls, $10$ peg dolls, and $25$ rag dolls to maximize his revenue.

??? success "Solutions"

    1.  Since $x^2 \ge 0$ for all $x$, $x^2 +5 \gt 0$. Since $(x^2-3)(x^2+5) \lt 0$, we must have $x^2-3 \lt 0$. So $x^2 \lt 3$, or $-\sqrt 3 \lt x \lt \sqrt 3$. The only integer values in this interval are $x=-1$, $x=0$ or $x=1$.

    2.  <!-- -->

        a.  Let $x$ represent the length of the third side.

            Then, by the triangle inequality,

            <!-- -->

            -   $x \lt 5+9$, or $x \lt 14$
            -   $5 \lt x+9$, so $-4 \lt x$ or $x \gt -4$
            -   $9 \lt x+5$, so $4 \lt x$ or $x \gt 4$

            In order to satisfy all three of these inequalities, we need $4 \lt x \lt 14$.

            Thus, if two of the sides lengths are $5$ cm and $9$ cm, the third side must be between (but not including) $4$ cm and $14$ cm.

        b.  Let $x$ be the length of the second side. Then the third side has a length of $2x-1$.

            By the triangle inequality, we need

            <!-- -->

            -   $8 \lt x + 2x-1$ or $9 \lt 3x$, which means that $x \gt 3$
            -   $x \lt 8 + 2x-1$ or $-x \lt 7$, which means that $x \gt -7$
            -   $2x-1 \lt x + 8$ or $x \lt 9$

            In order to satisfy all three of the inequalities, we need $3 \lt x \lt 9$.

            Thus, the second side of the triangle can be between (but not including) $3$ and $9$ units long (and so the third side can be between $5$ and $17$ units long).

        c.  By the triangle inequality, there are three inequalities to consider:

            **Inequality 1:**

            **$x^2 \lt 5x+17 +67$** or $x^2-5x-84 \lt 0$.

            This can be factored as $(x-12)(x+7) \lt 0$.

            After graphing or performing a sign analysis, we find that $-7 \lt x \lt 12$.

            **Inequality 2:**

            $5x+17 \lt x^2 + 67$ or $x^2-5x+50 \gt 0$.

            Consider $f(x)=x^2-5x+50$. This function can be re-written as $f(x)=\left(x-\dfrac52\right)^2+\dfrac{175}4$. We can see that $f(x)$ has a vertex above the $x$-axis and opens up, so $f(x)\gt0$ for all $x$.

            Thus, all values of $x$ satisfy this inequality.

            **Inequality 3:**

            $67 \lt x^2 + 5x + 17$ or $x^2+5x-50 \gt 0$.

            This can be factored as $(x+10)(x-5) \gt 0$.

            After graphing or performing a sign analysis, we find that $x \lt -10$ or $x \gt 5$.

            Our solution must satisfy all three inequalities, i.e.,

            <!-- -->

            -   Inequality 1: $-7 \lt x \lt 12$
            -   Inequality 2: $x$ is any real number
            -   Inequality 3: $x \lt -10$ or $x \gt 5$

            ![When the three inequalities are plotted on a number line, all three have values between, but not including, 5 through 12.](../../../assets/cemc/introduction-to-functions/3d6543f6-Q2b.svg)

            The range of possible values is thus $5 \lt x \lt 12$.

    3.  Let $n$ be the number of nickels, $d$ be the number of dimes, and $q$ be the number of quarters.

        Since the change totals one dollar, we have $5n+10d+25q=100$.

        Another way to think of this is that the total of the dimes and quarters will be one dollar or less, and then the nickels will make up the difference. So we can turn this into an inequality in two variables: $10d+25q \le 100$.

        We also know that $d \ge 0$ and $q \ge 0$ (since there cannot be a negative number of dimes or quarters).

        If we graph the region that satisfies all of these inequalities, we can determine how many combinations of coins are possible by counting the number of lattice points (i.e., points with integer coordinates) in the region.

        Here is the graph of $10d+25q \le 100$, or $q \le -\dfrac25d+4$. Note that the boundary line $q=-\dfrac25d+4$ is included in the solution, so it is drawn as a solid line.

        ![](../../../assets/cemc/introduction-to-functions/f1f36573-Q3-1.svg)

        We also need to include the restrictions $d \ge 0$ and $q \ge 0$. This reduces the shaded area in the graph.

        ![](../../../assets/cemc/introduction-to-functions/6558e2ad-Q3-2.svg)

        To determine the number of possible combinations of coins, we need to count the lattice points within the shaded region. Remember to count points on the boundary as well.

        ![](../../../assets/cemc/introduction-to-functions/17824231-Q3-3.svg)

        There are $29$ lattice points in the solution region.

        (For example, the point $(3, 1)$ is in the solution region. $3$ dimes and $1$ quarter is $55$ cents in total, so we would need $9$ nickels as well. So one way to make change totalling one dollar is to use $3$ dimes, $1$ quarter and $9$ nickels. Alternatively, the point $(0, 0)$ is in the solution region, representing $0$ dimes and $0$ quarters, meaning that we would need $20$ nickels to make up one dollar.)

        Therefore, there are $29$ ways to make change totalling one dollar with nickels, dimes and quarters.

        **Alternate Approach**

        You may have found it tedious to count all of the lattice points in the solution region. An alternative is to use Pick's theorem, which allows us to identify the number of lattice points without having to count all of them.

        !!! info ""

            Pick's Theorem

            Pick's theorem gives a formula for calculating the area of a polygon, $A$, on a grid, if all of the vertices of the polygon are lattice points (i.e., points with integer coordinates).

            It states that $A=i+\dfrac b2-1$, where $i$ is the number of lattice points located in the interior of the polygon and $b$ is the number of lattice points located on the boundary of the polygon.

        This also means that if we know the area of the polygon and the number of lattice points on the boundary, we can calculate the number of lattice points on the interior.

        For our inequality, the region is a triangle with $b=10$ and $h=4$, so its area is $A=\dfrac{(10)(4)}{2}=20$.

        ![](../../../assets/cemc/introduction-to-functions/10d54bdc-Q3-4.svg)

        There are $16$ lattice points on the boundary, so $b=16$.

        Then we can solve $20=i+\dfrac{16}2-1$, or $20=i+7$, to get $i=13$.

        Therefore, there are $13$ lattice points in the interior of the solution region, and a total of $29$ including the boundary.

    4.  <!-- -->

        a.  The quantity that we are trying to minimize is the daily cost. Since each tablet costs $\$0.75$ and each capsule costs $\$1.25$, the daily cost is $0.75x+1.25y$. This is the objective function.

        b.  The number of tablets and capsules cannot be negative, so two constraints are $x \ge 0$ and $y \ge 0$.

            The total mg of Drug A per patient depends on the number of tablets and capsules per patient: $10x+30y$.

            The total mg of Drug B per patient also depends on the number of tablets and capsules: $50x+20y$.

            Since each patient needs to consume between $80$ mg and $210$ mg of Drug A daily, we need $80 \le 10x+30y \le 210$ (or we could list these separately as $10x+30y \ge 80$ and $10x+30y \le 210$).

            Since each patient needs to consume between $140$ mg and $270$ mg of Drug B daily, we need $140 \le 50x+20y \le 270$ (or again, we could list these separately: $50x+20y \ge 140$ and $50x+20y \le 270$).

            Thus, here are all of the constraints:

            <!-- -->

            -   $x \ge 0$
            -   $y \ge 0$
            -   $10x+30y \ge 80$
            -   $10x+30y \le 210$
            -   $50x+20y \ge 140$
            -   $50x+20y \le 270$

        c.  We have six constraints to satisfy. We will start by graphing one or two of them, and then gradually add the rest.

            Let's begin by graphing the region satisfying $10x+30y \ge 80$ and $10x+30y \le 210$.

            The boundary lines $10x+30y=80$ and $10x+30y=210$ are part of the solution and will be solid. We need to shade the region between these two lines.

            ![](../../../assets/cemc/introduction-to-functions/11b6b23c-Q4-1.svg)

            Next, we need to consider the constraints $50x+20y \ge 140$ and $50x+20y \le 270$. Our shaded region will consist of the portion of the existing shaded area that also satisfies these two inequalities.

            ![The four lines create a parallelogram with vertices (0, 7), (2, 2), (5, 1), and (3, 6).](../../../assets/cemc/introduction-to-functions/ccae7554-Q4-2.svg)

            It turns out that this shaded region already satisfies the constraints $x \ge 0$ and $y \ge 0$. So this is the graph of the feasible set.

        d.  The extreme points are the vertices of the shaded parallelogram from part c): $(0, 7)$, $(2, 2)$, $(5, 1)$, and $(3, 6)$.

        e.  We need to evaluate $0.75x+1.25y$ at each of the extreme points:

            | Extreme Point | Value of Objective Function |
            | --- | --- |
            | $(0, 7)$ | $0.75(0)+1.25(7)=8.75$ |
            | $(2, 2)$ | $0.75(2)+1.25(2)=4$ |
            | $(5, 1)$ | $0.75(5)+1.25(1)=5$ |
            | $(3, 6)$ | $0.75(3)+1.25(6)=9.75$ |

            The minimum value of the objective function is $4$ and it occurs at the point $(2, 2)$.

            This presents a minimum cost per patient of $\$4$.

            Therefore, to minimize costs, the clinic should purchase $2$ tablets and $2$ capsules per patient.

    5.  First, we identify the objective function. We would like to maximize revenue, so the objective function will represent the doll-maker's revenue.

        Let $x$ represent the number of apple dolls, $y$ represent the number of peg dolls and $z$ represent the number of rag dolls he makes (and sells to the toy store).

        Then his revenue will be $20x+15y+12z$.

        We can write this in two variables, using the fact that the doll-maker provides $50$ dolls to the store in total.

        So $x+y+z=50$ or $z=50-x-y$.

        We can substitute this into the revenue function to obtain

        $20x+15y+12(50-x-y)= 8x+3y+600$

        Thus, we can use the objective function $8x+3y+600$.

        Next we need to identify the constraints.

        First, we recognize that the doll-maker cannot produce a negative number of dolls.

        So $x \ge 0$, $y \ge 0$, and $z \ge 0$.

        There are also constraints based on his allocations for cost of materials and working time.

        The cost of materials is $3x+1.5y+2z$, for which the doll-maker has allocated up to $\$110$.

        Thus, $3x+1.5y+2z \le 110$.

        The working time required is $6x+4y+2z$, and the doll-maker has allocated up to $180$ h.

        So $6x+4y + 2z \le 180$.

        Here is the list of five constraints:

        <!-- -->

        -   $x \ge 0$
        -   $y \ge 0$
        -   $z \ge 0$
        -   $3x+1.5y+2z \le 110$
        -   $6x+4y + 2z \le 180$

        The last three inequalities can be re-written in two variables, by using the result $z=50-x-y$ that we found earlier.

        Thus,

        <!-- -->

        -   $z \ge 0$ becomes $50-x-y \ge 0$, which simplifies to $x+y \le 50$.
        -   $3x+1.5y+2z \le 110$ becomes $3x+1.5y+2(50-x-y) \le 110$, which simplifies to $x-0.5y \le 10$.
        -   $6x+4y + 2z \le 180$ becomes $6x+4y + 2(50-x-y) \le 180$, which simplifies to $4x+2y \le 80$.

        So the list of constraints we must consider to find the feasible set is:

        <!-- -->

        -   $x \ge 0$
        -   $y \ge 0$
        -   $x+y \le 50$
        -   $x-0.5y \le 10$
        -   $4x+2y \le 80$

        Here is the graph of that region:

        ![The shaded region between all of the lines creates a quadrilateral with vertices ‌(0,0), ‌(10,0), ‌(15,10), and ‌(0,40).](../../../assets/cemc/introduction-to-functions/75e28a24-Q5.svg)

        The vertices of the shaded region are the extreme points: $(0, 0)$, $(10, 0)$, $(15, 10)$, and $(0, 40)$.

        Evaluate the objective function, $8x+3y+600$, at each of these points to find the maximum.

        | Extreme Point | Value of Objective Function |
        | --- | --- |
        | $(0, 0)$ | $8(0)+3(0)+600=600$ |
        | $(10, 0)$ | $8(10)+3(0)+600=680$ |
        | $(15, 10)$ | $8(15)+3(10)+600=750$ |
        | $(0, 40)$ | $8(0)+3(40)+600=720$ |

        The maximum value of the objective function occurs at the point $(15, 10)$ (representing a revenue of $\$750$).

        If $x=15$ and $y=10$, then $z=25$ (since $x+y+z=50$ or $z=50-x-y$).

        Therefore, the doll-maker should make and sell $15$ apple dolls, $10$ peg dolls, and $25$ rag dolls to maximize his revenue.
