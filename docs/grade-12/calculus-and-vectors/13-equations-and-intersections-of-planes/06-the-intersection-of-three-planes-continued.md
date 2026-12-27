---
title: "The Intersection of Three Planes Continued"
source: "https://courseware.cemc.uwaterloo.ca/11/31/assignments/182"
course: "Calculus and Vectors"
---

# The Intersection of Three Planes Continued

## Lesson Part 1

### Introduction

In our introduction to finding the intersection of three planes in $3$-space, we saw a situation where the planes intersected in a point (an algebraic solution existed); we call such a system inconsistent. We also saw an example where the planes had no common point of intersection) no algebraic solution existed); we call such a system inconsistent. We also looked at analyzing our algebraic conclusions to help visualize the planes geometrically and matrices were introduced as a convenient method for finding solutions.

The investigation demonstrated the geometry of the eight possible ways that three planes can intersect in $\mathbb{R}^3$. In this lesson, we will continue to explore the algebra and the geometry that give the possible ways in which three planes may intersect.

### Examples

#### Example 1

Find the solution(s) to the following system of equations using Gaussian elimination.

$$
\begin{align*}y + z &= 0 \\2x - y - z &= 2 \\x + y + z &= 1\end{align*}
$$

??? success "Solution"

    Converting the system into an augmented matrix, we obtain

    $$
    \begin{equation*}\left[ \begin{array}{rrr | r}0 & 1 & 1 & 0 \\2 & -1 & -1 & 2 \\1 & 1 & 1 & 1\end{array} \right]\end{equation*}
    $$

    Performing row operations (again, attempting to get zeros below the main diagonal), we get

    $$
    \begin{array}{r} R_1 \leftrightarrow R_3 \\ \\ \\ \end{array}\left[ \begin{array}{rrr | r}1 & 1 & 1 & 1 \\2 & -1 & -1 & 2 \\0 & 1 & 1 & 0\end{array} \right]
    $$

    So the first row operation that I've done here is to switch (interchange) the location of two rows, $R_1$ and $R_3$. Now in the second row, first column, where the $2$ is, I need that to be a $0$, and I can get that to be a $0$ by multiplying $R_1 \left[\begin{array}{rrr | r} 1 & 1 & 1 & 1 \end{array}\right]$ by $2$ and then subtracting $R_2 \left[\begin{array}{rrr|r}2 & -1 & -1 & 2 \end{array}\right]$.

    $$
    \begin{array}{rr} 2R_1-R_2 \rightarrow \\ \end{array}\left[ \begin{array}{rrr | r}1 & 1 & 1 & 1 \\0 & 3 & 3 & 0 \\0 & 1 & 1 & 0\end{array} \right]
    $$

    And finally, looking at my third row, second column, there is a $1$. I would like that to be a $0$. And so if I take $R_2 \left[\begin{array}{rrr|r} 0 & 3 & 3 & 0 \end{array}\right]$ and subtract $3$ times $R_3 \left[\begin{array}{rrr|r} 0 & 1 & 1 & 0 \end{array}\right]$ and place that into $R_3$, look what happens:

    $$
    \begin{array}{r} \\ \\ R_2-3R_3 \rightarrow \end{array}\left[ \begin{array}{rrr | r}1 & 1 & 1 & 1 \\0 & 3 & 3 & 0 \\0 & 0 & 0 & 0\end{array} \right]
    $$

    I get an entire row of zeros.

    With the matrix in row echelon form, we get the corresponding equations:

    $$
    \begin{align*}x + y + z &= 1 \tag{1}\\3y + 3z &= 0 \tag{2}\\0z &= 0&\tag{3}\end{align*}
    $$

    From $(3)$, we see that $z$ can be any real number, so we set it as our parameter, $z = t, \ t\in \mathbb{R}$.

    Substituting $z=t$ into $(2)$, we get

    $$
    \begin{align*} 3y+3t&=0 \\ y&=-t \end{align*}
    $$

    Finally, we substitute $y$ and $z$ into $(1)$ to get

    $$
    \begin{align*} x-t+t&=1 \\ x&=1 \end{align*}
    $$

    We have here an algebraic solution, so this is a consistent system of equations. This is an algebraic solution in one parameter, $t$. Thus, the solution to the system of equations forms a line in $\mathbb{R}^3$. Geometrically, this means that the three planes intersect in a line, $l$, in a manner similar to the diagram shown.

    ![](../../../assets/cemc/calculus-and-vectors/7f0081a6-line2.png)

    Well, that was kind of a neat example. That's the first time we've seen three planes intersect in a line. We ended up with $0z=0$, and we introduced the parameter $t$. You might want to have a look at that solution again; once you've done that, let's move on.

## Lesson Part 2

### Gauss-Jordan Elimination

In the previous module, we looked at Gaussian elimination, as we just did in Example 1. We're going to extend this idea of Gaussian elimination to what's called Gauss-Jordan elimination.

When we did Gaussian elimination, we ended our process (algorithm) when the matrix was reduced down to row echelon form. Then, we proceeded to use back substitution on corresponding equations to solve for the variables. Very similarly,in Gauss-Jordan elimination, we continue to perform row operations on the augmented matrix until it reaches reduced row echelon form. Notice a slight difference there in the language: I inserted the word “reduced” which must mean that we take this row echelon form a little bit further; and indeed, that's exactly what we do.

A matrix is in reduced row echelon form if

<!-- -->

-   it is in row echelon form, and
-   every leading coefficient is $1$ and it is the only non-zero element in its *column*.

What does this mean in practice? What is it we are going to try to do, using Gauss-Jordan elimination to get a matrix into reduced row echelon form? In practice, a $3\times 4$ augmented matrix (as is given by a system of three equations in three unknowns) can be placed in reduced row echelon form by using row operations to produce zeros, one at a time, in the order and location shown.

$$
\begin{equation*}\left[ \begin{array}{ccc | c}\Box & 6^{th} & 5^{th} & \Box \\1^{st} & \Box & 4^{th} & \Box \\2^{nd} & 3^{rd} & \Box & \Box \end{array} \right]\end{equation*}
$$

So with the first three locations, we're trying to get zeros below the main diagonal (that is what we did in Gaussian elimination). Now we're going to continue on when we use Gauss-Jordan elimination to try and get zeros in locations $4$, $5$, and $6$, in that order.

## Lesson Part 3

### Examples

#### Example 2

Solve the following system of equations:

$$
\begin{align*}-2x - 3y + z &= -9 \tag{1}\\x - 5y + 2z &= 3 \tag{2} \\2x + 6y - 3z &= 8 \tag{3} \end{align*}
$$

??? success "Solution"

    Setting up the augmented matrix and using Gaussian elimination to place the matrix into row echelon form (steps omitted), we obtain

    $$
    \left[ \begin{array}{rrr | r}1 & -5 & 2 & 3 \\0 & -13 & 5 & -3 \\0 & 0 & -11 & -22\end{array} \right]
    $$

    You can check this for yourself. Recall this is not unique, so you could possibly do this and get a slightly different form than what I have here.

    While we can solve this system as is (we take that last row and we solve for $z$, then we use back substitution), we will continue to perform operations until it is in reduced row echelon form.

    So what do we do next? Well, one of the things that we need to be in reduced row echelon form is for each row to have a leading coefficient of $1$. So if we look at $R_3 \left[\begin{array}{rrr |r } 0&0&-11&-22 \end{array}\right]$, right now the leading coefficient (the first non-zero number from the left) is $-11$. So if I multiply this row by $-\frac{1}{11}$ and replace it, then I get a row with a leading coefficient of $1$.

    $$
    \begin{array}{r}\\ \\ -\frac{1}{11}R_3 \rightarrow \end{array}\left[ \begin{array}{rrr | r}1 & -5 & 2 & 3 \\0 & -13 & 5 & -3 \\0 & 0 & 1 & 2\end{array} \right]
    $$

    What's next? Well, looking at this new matrix, the next thing I'd like to do is I guess I could get a leading $1$ in the second row $\left[\begin{array}{rrr|r}0&-13&5&-3\end{array}\right]$. So if I look at the leading coefficient right now in $R_2$, it's $-13$. So if I want the leading coefficient in $R_2$ to be $1$, I would have to scale $R_2$ by $-\frac{1}{13}$. That could be ugly; look what happens in this case if I multiply $R_2$ through by $-\frac{1}{13}$

    $$
    \begin{array}{r} -\frac{1}{13}R_2 \rightarrow \end{array}\left[ \begin{array}{rrr | r}1 & -5 & 2 & 3 \\0 & 1 & -\frac{5}{13} & \frac{3}{13} \\0 & 0 & 1 & 2\end{array} \right]
    $$

    I would get the $1$ that I needed, but then I would get $-\frac{5}{13}$ and $\frac{3}{13}$ and I would have to work with those fractions. Maybe I'll wait and multiply this row through by a scalar in order to get a leading coefficient. I multiplied by a fraction in the previous row, $R_3$, because I could see that when I multiplied through by $-\frac{1}{11}$, no fractions were produced.

    What's next, then? If I'm not going to scale $R_2$ so that I get a leading coefficient of $1$, I guess I have to get my next $0$. That is, location $4$, in row 2, column 3, right where that $5$ is. Well, I can do that by taking $-5$ times $R_3 \left[\begin{array}{rrr|r}0&0&1&2\end{array}\right]$ (so now, notice I'm working from the bottom up) and adding it to $R_2 \left[\begin{array}{rrr|r}0&-13&5&-3\end{array}\right]$. The reason I'm now using $R_3$ to help me change $R_2$ is because $R_3$ has the two zeros in it, which means it's going to leave the $0$ that's already in $R_2$ as it was.

    $$
    \begin{array}{r} -5R_3+R_2 \rightarrow \end{array}\left[ \begin{array}{rrr | r}1 & -5 & 2 & 3 \\0 & -13 & 0 & -13 \\0 & 0 & 1 & 2\end{array} \right]
    $$

    Now what? Well, I'm on a zero roll, so perhaps I want to get my next zero. I guess at this point, I could also scale $R_2 \left[\begin{array}{rrr|r} 0&-13&0&-13 \end{array}\right]$ by $-\frac{1}{13}$ and I wouldn't produce any fractions. I could do that (or even before when I talked about the fractions: if you love working with fractions, then don't be afraid to scale a row that the result produces fractions).

    The next zero (if I want to focus on my zeros) is location $5$, which is the first row, third column, right where that $2$ is. Again, I'm going to use $R_3$ because it has the zeros in it. So if I take $-2$ times $R_3 \left[\begin{array}{rrr|r}0&0&1&2 \end{array}\right]$ and I add it to $R_1 \left[\begin{array}{rrr|r}1&-5&2&3\end{array}\right]$, and I put that result into $R_1$ I get

    $$
    \begin{array}{r} -2R_3+R_1 \rightarrow \\ \\ \\ \end{array}\left[ \begin{array}{rrr | r}1 & -5 & 0 & -1 \\0 & -13 & 0 & -13 \\0 & 0 & 1 & 2\end{array} \right]
    $$

    Now we're getting really close. I might as well take care of that leading coefficient problem that we have in $R_2 \left[\begin{array}{rrr|r}0&-13&0&-13\end{array}\right]$ right now. So I'll take $R_2$ and I'll multiply it through by $-\frac{1}{13}$

    $$
    \begin{array}{r} -\frac{1}{13}R_2 \rightarrow \end{array}\left[ \begin{array}{rrr | r}1 & -5 & 0 & -1 \\0 & 1 & 0 & 1 \\0 & 0 & 1 & 2\end{array} \right]
    $$

    And I'm almost there. I have one more zero to get in row 1, column 2, right where the $-5$ is. So just as I did when we worked with Gaussian elimination (trying to get those zeros below the main diagonal), I'm now attempting to get the zeros above that main diagonal in this Gauss-Jordan elimination. And I have one left to get. To get that $-5$ to be a zero, I have to use $R_2$. $R_3$ is not going to help me anymore because in row 3, second column, there is a zero there - it's not going to help me get a zero in $R_1$ where I need it. So I look to $R_2$: if I take $R_2 \left[\begin{array}{rrr|r}0&1&0&1\end{array}\right]$ and I multiply it by $5$ and I add it to $R_1 \left[\begin{array}{rrr|r}1&-5&0&-1\end{array}\right]$, then I get

    $$
    \begin{array}{r} 5R_2+R_1 \rightarrow \\ \\ \\ \end{array}\left[ \begin{array}{rrr | r}1 & 0 & 0 & 4 \\0 & 1 & 0 & 1 \\0 & 0 & 1 & 2\end{array} \right]
    $$

    And finally, we have a matrix which is in reduced row echelon form. Unlike row echelon form, reduced row echelon form is unique. That is, it doesn't matter which order of row operations you did. If you chose to produce the fractions earlier that we spoke of, as long as you simplify your matrix down into reduced row echelon form (as we have here), your matrix will be identical to the one we just produced.

    Why would we do all that extra work? We had to do a number of additional row operations (well beyond what we did when we just used Gaussian elimination and left our matrix in row echelon form). Well, the benefits are going to jump out at us here. Have a look at the equations that correspond to the rows of this matrix. Looking at the final row of the matrix, I get the equation $z=2$. And looking at the second row of the matrix, I get the equation $y=1$. And the first row gives me $x=4$. That is, I just pulled the solution right from the matrix. The solution to the system of equations is $(x,y,z)=(4, 1, 2)$. And again, geometrically, we would say that these three planes intersect at a single point.

## Lesson Part 4

### Examples

#### Example 3

Determine the intersection of the three planes:

$$
\begin{align}4x + y - z &= 5 \tag{1}\\x + 3y + z &= -2 \tag{2} \\9x + 5y - z &= 1 \tag{3} \end{align}
$$

??? success "Solution"

    The augmented matrix is

    $$
    \left[ \begin{array}{rrr | r}4 & 1 & -1 & 5 \\1 & 3 & 1 & -2 \\9 & 5 & -1 & 1 \end{array} \right]
    $$

    Performing Gaussian elimination, we obtain the following matrix in row echelon form:

    $$
    \left[ \begin{array}{rrr | r}1 & 3 & 1 & -2 \\0 & -11 & -5 & 13 \\0 & 0 & {\color{NavyBlue}0} & 7 \end{array} \right]
    $$

    When we attempted to get our zeros in row 3, column 2, we ended up with an additional zero on the main diagonal in row 3, column 3. So that row gives us the equation ${\color{NavyBlue}0}z = 7$. We've seen this before: this means that this system of equations has no solution. There is no value for $z$ such that ${\color{NavyBlue}0}z = 7$. Recognizing that, it would definitely not be worth our while to have continued on to try and place this matrix into reduced row echelon form.

    It still doesn't answer the geometry question: what is happening with these three planes? To gain an accurate geometric interpretation, we consider the normal vectors of the planes. By inspection, no pair of normal vectors is parallel, so no two planes can be parallel. Thus, any pair of planes must intersect in a line, but not all three at once (since there is no solution). Geometrically, we have planes whose orientation is similar to the diagram shown. Note that there is no point that lies on all three planes.

    ![](../../../assets/cemc/calculus-and-vectors/39d850c4-triangle.png)

## Lesson Part 5

### Examples

#### Example 4

Geometrically, describe the solution to the set of equations:

$$
\begin{align*}2x + y + z &= 2 \tag{1} \\4x - 2y + 6z &= 6 \tag{2} \\2x - y + 3z &= 3 \tag{3} \end{align*}
$$

??? success "Solution"

    I've written down the augmented matrix:

    $$
    \left[ \begin{array}{rrr | r}2 & 1 & 1 & 2 \\4 & -2 & 6 & -6 \\2 & -1 & 3 & 3 \end{array} \right]
    $$

    Before you look at the steps to the Gauss-Jordan elimination, this would be a great one to try on your own from this point on, to see if you end up with the same matrix that I get. Remember, regardless of whether or not we do the same row operations or in the same order, we're going to end up with a matrix in reduced row echelon form that is unique. That is, if we've both done it correctly, we will end up with the same answer. So take a moment try this on your own right now.

    I've performed Gauss-Jordan elimination:

    $$
    \begin{array}{r} \\ -2R_1+R_2\rightarrow \\ -R_1+R_3\rightarrow\end{array}\left[ \begin{array}{rrr | r}2 & 1 & 1 & 2 \\0 & -4 & 4 & 2 \\0 & -2 & 2 & 1 \end{array} \right]
    $$

    $$
    \begin{array}{r} \\ \\ -R_2+2R_3\rightarrow \end{array}\left[ \begin{array}{rrr | r}2 & 1 & 1 & 2 \\0 & -4 & 4 & 2 \\0 & 0 & 0 & 0 \end{array} \right]
    $$

    $$
    \begin{array}{r} -\frac{1}{4}R_2\rightarrow \end{array}\left[ \begin{array}{rrr | r}2 & 1 & 1 & 2 \\0 & 1 & -1 & -\frac{1}{2} \\0 & 0 & 0 & 0 \end{array} \right]
    $$

    $$
    \begin{array}{r} -R_2+R_1 \rightarrow \\ \\ \\ \end{array}\left[ \begin{array}{rrr | r}2 & 0 & 2 & \frac{5}{2} \\0 & 1 & -1 & -\frac{1}{2} \\0 & 0 & 0 & 0 \end{array} \right]
    $$

    $$
    \begin{array}{r} \frac{1}{2}R_1 \rightarrow \\ \\ \\ \end{array}\left[ \begin{array}{rrr | r}1 & 0 & 1 & \frac{5}{4} \\0 & 1 & -1 & -\frac{1}{2} \\0 & 0 & 0 & 0 \end{array} \right]
    $$

    From the third row, $0z = 0$ is true for all $z\in \mathbb{R}$, so we let $z = t , \ t\in \mathbb{R}$.

    We substitute $z=t$ into the second row and solve for $y$. We get

    $$
    y = -\frac{1}{2} + t
    $$

    And from row one,

    $$
    x = \frac{5}{4} - t
    $$

    Therefore, the three planes intersect in a line described by

    $$
    l:x = \tfrac{5}{4} - t \quad y = -\tfrac{1}{2} + t \quad z = t ,\ t\in \mathbb{R}
    $$

    We notice this time what's different from the last time we saw three planes intersect in a line: the second plane, $4x - 2y + 6z= 6$, and the third plane, $2x - y + 3z = 3$, have equations which are scalar multiples of each other. That is, if I take the third plane, and multiply it through by $2$ I get the equation for the second plane. So they're the exact same plane. I should point out, obviously, that the first plane is different, so the first plane is not parallel to the second and third planes. Geometrically, we have one plane intersecting two coincident (identical) planes in a line.

    ![](../../../assets/cemc/calculus-and-vectors/0b4f139a-line1.png)

## Lesson Part 6

### Examples

#### Example 5

Determine all points of intersection of the planes:

$$
\begin{align*}2x + 6y - 8z &= 2 \tag{1}\\x + 3y - 4z &= 1 \tag{2} \\4x + 12y - 16z &= 4 \tag{3}\end{align*}
$$

??? success "Solution"

    Setting up the augmented matrix and performing Gauss-Jordan elimination gives

    $$
    \left[ \begin{array}{rrr | r}1 & 3 & -4 & 1 \\0 & 0 & 0 & 0 \\0 & 0 & 0 & 0 \end{array} \right]
    $$

    Again, you may want to take the time to confirm this for yourselves. This would be really quick: two quick row operations, and we're about done.

    Note that the second and third rows contain only zeros.

    This means that both $y$ and $z$ serve as parameters; let $y = s, \ s\in \mathbb{R}$ and $z = t, \ t\in \mathbb{R}$.

    Rearranging the first equation and substituting $y=s$ and $z=t$, we get $x = 1 - 3s + 4t$.

    This gives the solution

    $$
    (x, y, z) = (1, 0, 0) + s(-3, 1, 0) + t(4, 0, 1)
    $$

    which is the equation of a plane (in parametric form).

    So we have three planes and they intersect in a plane? Well, we could have noticed that, if we had just taken a moment before doing any matrix work to have a look at the equations that were given to us. If I look back to the original set of equations,

    $$
    \begin{align*}2x + 6y - 8z &= 2 \tag{1}\\x + 3y - 4z &= 1 \tag{2} \\4x + 12y - 16z &= 4 \tag{3}\end{align*}
    $$

    equation one is twice equation two; equation three is twice equation one. These are all scalar multiples of each other and hence all three equations represent the same plane. Geometrically, the three planes are coincident. Therefore, their intersection is any one of the three planes itself. We did not even have to consider writing down the augmented matrix or performing any kind of elimination or row operations on the matrix.

    ![Three coincident planes.](../../../assets/cemc/calculus-and-vectors/ba0928c7-threecoin.png)

    This is not a very interesting example, but one worth looking at. You won't see that too many times; well, if you're lucky, maybe it will appear on your final exam.

    I hope you enjoyed this module, the final one in the fourth vector unit.

### Check Your Understanding A

#### Question—Version 1

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{rrr|r} 1 & -4 & -2 & 13 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 1

d\) The 3 planes have no common intersection.

#### Feedback—Version 1

The second gives $0 x+0 y+0 z=1$. This not possible for any values of $x, y$ and $z$, and thus, the system of equations has no solution.

Therefore, these three planes have no common intersection.

#### Question—Version 2

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{rrr|r} 1 & -2 & -8 & 11 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 2

c\) The 3 planes intersect in a plane.

#### Feedback—Version 2

Observe that the reduced row echelon form has exactly two rows of zeros. Letting $z=t, y=s$, the first row gives $x=11+2 s+8 t$.

Therefore, the intersection of these three planes is the plane $x=11+2 s+8 t, y=s, z=t$.

#### Question—Version 3

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{lll|r} 1 & 0 & 0 & -3 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & -3 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 3

a\) The 3 planes intersect in a single point.

#### Feedback—Version 3

From the reduced row echelon form, we can read off the solution, $x=-3, y=-1, z=-3$.

Therefore, the intersection of these three planes is a single point.

#### Question—Version 4

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{rrr|r} 1 & 0 & -9 & 15 \\ 0 & 1 & -3 & 5 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 4

b\) The 3 planes intersect in a line.

#### Feedback—Version 4

Observe that the reduced row echelon form has exactly one row of zeros. Letting $z=t$, the second row gives $y=5+3 t$ and from the first row we get $x=15+9 t$.

Therefore, the intersection of these three planes is the line $x=15+9 t, y=5+3 t$ and $z=t$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 6: Check Your Understanding A | Question 01 |

## Review

### Question 01—Version 1

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{rrr|r} 1 & -4 & -2 & 13 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 1

d\) The 3 planes have no common intersection.

#### Feedback—Version 1

The second gives $0 x+0 y+0 z=1$. This not possible for any values of $x, y$ and $z$, and thus, the system of equations has no solution.

Therefore, these three planes have no common intersection.

### Question 01—Version 2

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{rrr|r} 1 & -2 & -8 & 11 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 2

c\) The 3 planes intersect in a plane.

#### Feedback—Version 2

Observe that the reduced row echelon form has exactly two rows of zeros. Letting $z=t, y=s$, the first row gives $x=11+2 s+8 t$.

Therefore, the intersection of these three planes is the plane $x=11+2 s+8 t, y=s, z=t$.

### Question 01—Version 3

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{lll|r} 1 & 0 & 0 & -3 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & -3 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 3

a\) The 3 planes intersect in a single point.

#### Feedback—Version 3

From the reduced row echelon form, we can read off the solution, $x=-3, y=-1, z=-3$.

Therefore, the intersection of these three planes is a single point.

### Question 01—Version 4

What is the geometrical interpretation of the three planes whose system of equations corresponds to the following matrix in reduced row echelon form?

$$
\left[\begin{array}{rrr|r} 1 & 0 & -9 & 15 \\ 0 & 1 & -3 & 5 \\ 0 & 0 & 0 & 0 \end{array}\right]
$$

<!-- -->

a.  The 3 planes intersect in a single point.
b.  The 3 planes intersect in a line.
c.  The 3 planes intersect in a plane.
d.  The 3 planes have no common intersection.

#### Answer—Version 4

b\) The 3 planes intersect in a line.

#### Feedback—Version 4

Observe that the reduced row echelon form has exactly one row of zeros. Letting $z=t$, the second row gives $y=5+3 t$ and from the first row we get $x=15+9 t$.

Therefore, the intersection of these three planes is the line $x=15+9 t, y=5+3 t$ and $z=t$.

## Exercises

1.  Given the related augmented matrix, find the solution to the system:

    <!-- -->

    a.  $\left[ \begin{array}{c c c | c} 1 & 0 & 0 & 3 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & -5 \\ \end{array} \right]$
    b.  $\left[ \begin{array}{c c c | c} 0 & 2 & 0 & 6 \\ 0 & 0 & -3 & 9 \\ 4 & 0 & 0 & 8 \\ \end{array} \right]$
    c.  $\left[ \begin{array}{c c c | c} 1 & 0 & 4 & 12 \\ 0 & 1 & 2 & 7 \\ 0 & 0 & 1 & 4 \\ \end{array} \right]$
    d.  $\left[ \begin{array}{c c c | c} 0 & 0 & 1 & 7 \\ 3 & 1 & 0 & 4 \\ 0 & 0 & 0 & -5 \\ \end{array} \right]$

2.  Use Gauss-Jordan elimination to find the intersection of each of the following sets of planes:

    <!-- -->

    a.  $\begin{aligned} x + 3y - z + 9 ~&= 0 \\ x - y + z - 11 ~&= 0 \\ x + 2y + 4z - 5 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} x - y - 2z - 5 ~&= 0 \\ 2x + 2y + z - 1 ~&= 0 \\ x + 3y + 3z - 10 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} 2x + 3y + z - 1 ~&= 0 \\ x - y + z - 2 ~&= 0 \\ 2x - 2y + 2z - 4 ~&= 0 \end{aligned}$
    d.  $\begin{aligned} 2x - y + 3z - 2 ~&= 0 \\ x - 3y + 2z + 10 ~&= 0 \\ 5x - 5y + 8z + 6 ~&= 0 \end{aligned}$

3.  Solve the following system using any method.

    $$
    \begin{align*} 2w + x + y + z + 10 &= 0 \\ 3w + 5x - 2y - z + 6 &= 0 \\ w - 3x + 2y - z + 6 &= 0 \\ 5w - x + 3y + z + 25 &= 0 \end{align*}
    $$

4.  Give the equations of three planes which all intersect at the $y$-axis.

5.  Find value(s) of $a$ and $b$ so that the planes

    $$
    \begin{align*} 2x + y - z & = 0 \\ x + 2y + 3z & = 0 \\ 3x + ay + 2z + b & = 0 \end{align*}
    $$

    <!-- -->

    a.  intersect in a line.
    b.  intersect at a point.

??? success "Answers"

    1.  <!-- -->

        a.  $(3, 2, -5)$
        b.  $(2, 3, -3)$
        c.  $(-4, -1, 4)$
        d.  No solution.

    2.  <!-- -->

        a.  $(5, -4, 2)$
        b.  No solution.
        c.  $\vec{r} = \left( \frac{7}{5}, -\frac{3}{5}, 0 \right) + t \left( -4, 1, 5 \right)$
        d.  $\vec{r} = \left( \frac{16}{5}, \frac{22}{5}, 0 \right) + t(-7, 1, 5)$

    3.  $\left( -4, \frac{1}{2}, -1, -\frac{3}{2} \right)$

    4.  Answers may vary. All three planes will have equations of the form $Ax + Bz = 0, A, B \in \mathbb{R}, A, B \neq 0$.

    5.  <!-- -->

        a.  $a = 3, b = 0$
        b.  $a \neq 3, b \in \mathbb{R}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The augmented matrix is

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 1 & -1 & 1 & 11 \\ 1 & 2 & 4 & 5 \end{array} \right]
            $$

            Reading from left to right, we row reduce:

            $$
            \phantom{\overset{R_3 - R_1}{\longrightarrow}}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 1 & -1 & 1 & 11 \\ 1 & 2 & 4 & 5 \end{array} \right]
            $$

            $$
            \overset{R_2 - R_1}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 0 & -4 & 2 & 20 \\ 1 & 2 & 4 & 5 \end{array} \right]
            $$

            $$
            \overset{R_3 - R_1}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 0 & -4 & 2 & 20 \\ 0 & -1 & 5 & 14 \end{array} \right]
            $$

            $$
            \overset{4R_3 - R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 0 & -4 & 2 & 20 \\ 0 & 0 & 18 & 36 \end{array} \right]
            $$

            $$
            \overset{R_3 \div 18}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 0 & -4 & 2 & 20 \\ 0 & 0 & 1 & 2 \end{array} \right]
            $$

            $$
            \overset{R_2 - 2R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 0 & -4 & 0 & 16 \\ 0 & 0 & 1 & 2 \end{array} \right]
            $$

            $$
            \overset{R_2 \div (-4)}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & -1 & -9 \\ 0 & 1 & 0 & -4 \\ 0 & 0 & 1 & 2 \end{array} \right]
            $$

            $$
            \overset{R_1 + R_3}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 3 & 0 & -7 \\ 0 & 1 & 0 & -4 \\ 0 & 0 & 1 & 2 \end{array} \right]
            $$

            $$
            \overset{R_1 -3R_2}{\longrightarrow}
            $$

            $$
            \underset{\phantom{\downarrow}}{\left[ \begin{array}{c c c | c} 1 & 0 & 0 & 5 \\ 0 & 1 & 0 & -4 \\ 0 & 0 & 1 & 2 \end{array} \right]}
            $$

            Reading off the last column of the matrix, we see the planes intersect at a point $(5, -4, 2)$.

        b.  The augmented matrix is

            $$
            \left[ \begin{array}{c c c | c} 1 & -1 & -2 & 5 \\ 2 & 2 & 1 & 1 \\ 1 & 3 & 3 & 10 \end{array} \right]
            $$

            Reading from left to right, we row reduce:

            $$
            \phantom{\overset{R_3 - R_1}{\longrightarrow}}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -1 & -2 & 5 \\ 2 & 2 & 1 & 1 \\ 1 & 3 & 3 & 10 \end{array} \right]
            $$

            $$
            \overset{R_3 - R_1}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -1 & -2 & 5 \\ 2 & 2 & 1 & 1 \\ 0 & 4 & 5 & 5 \end{array} \right]
            $$

            $$
            \overset{R_2 - 2R_1}{\longrightarrow}
            $$

            $$
            \underset{\phantom{\downarrow}}{\left[ \begin{array}{c c c | c} 1 & -1 & -2 & 5 \\ 0 & 4 & 5 & -9 \\ 0 & 4 & 5 & 5 \end{array} \right]}
            $$

            $$
            \overset{4R_3 - R_2}{\longrightarrow}
            $$

            $$
            \underset{\phantom{\downarrow}}{\left[ \begin{array}{c c c | c} 1 & -1 & -2 & 5 \\ 0 & 0 & 0 & -14 \\ 0 & 4 & 5 & 5 \end{array} \right]}
            $$

            From the second row, we see that $0 = -14$, which is impossible. Therefore, there is no solution.

        c.  The augmented matrix is

            $$
            \left[ \begin{array}{c c c | c} 2 & 3 & 1 & 1 \\ 1 & -1 & 1 & 2 \\ 2 & -2 & 2 & 4 \end{array} \right]
            $$

            Reading from left to right, we row reduce:

            $$
            \phantom{\overset{R_2 - 2R_1}{\longrightarrow}}
            $$

            $$
            \left[ \begin{array}{c c c | c} 2 & 3 & 1 & 1 \\ 1 & -1 & 1 & 2 \\ 2 & -2 & 2 & 4 \end{array} \right]
            $$

            $$
            \overset{R_3 - 2R_2}{\rightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 2 & 3 & 1 & 1 \\ 1 & -1 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            $$
            \overset{R_1 \leftrightarrow R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -1 & 1 & 2 \\ 2 & 3 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            $$
            \overset{R_2 - 2R_1}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -1 & 1 & 2 \\ 0 & 5 & -1 & -3 \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            $$
            \overset{\frac{1}{5}R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -1 & 1 & 2 \\ 0 & 1 & -\tfrac{1}{5} & -\tfrac{3}{5} \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            $$
            \overset{R_1 + R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 0 & \tfrac{4}{5} & \tfrac{7}{5} \\ 0 & 1 & -\tfrac{1}{5} & -\tfrac{3}{5} \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            Therefore, the solution is the line $\vec{r} = \left( \frac{7}{5}, -\frac{3}{5}, 0 \right) + t \left( -\frac{4}{5}, \frac{1}{5}, 1 \right)$, which is equivalent to $\vec{r} = \left( \frac{7}{5}, -\frac{3}{5}, 0 \right) + t \left( -4, 1, 5 \right)$.

        d.  The augmented matrix is

            $$
            \left[ \begin{array}{c c c | c} 2 & -1 & 3 & 2 \\ 1 & -3 & 2 & -10 \\ 5 & -5 & 8 & -6 \end{array} \right]
            $$

            Reading from left to right, we row reduce:

            $$
            \phantom{\overset{R_2 - 2R_1}{\longrightarrow}}
            $$

            $$
            \left[ \begin{array}{c c c | c} 2 & -1 & 3 & 2 \\ 1 & -3 & 2 & -10 \\ 5 & -5 & 8 & -6 \end{array} \right]
            $$

            $$
            \overset{R_1 \div 2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -\tfrac{1}{2} & \tfrac{3}{2} & 1 \\ 1 & -3 & 2 & -10 \\ 5 & -5 & 8 & -6 \end{array} \right]
            $$

            $$
            \overset{R_2-R_1}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -\tfrac{1}{2} & \tfrac{3}{2} & 1 \\ 0 & -\tfrac{5}{2} & \tfrac{1}{2} & -11 \\ 5 & -5 & 8 & -6 \end{array} \right]
            $$

            $$
            \overset{R_3 - 5R_1}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -\tfrac{1}{2} & \tfrac{3}{2} & 1 \\ 0 & -\tfrac{5}{2} & \tfrac{1}{2} & -11 \\ 0 & -\tfrac{5}{2} & \tfrac{1}{2} & -11 \end{array} \right]
            $$

            $$
            \overset{R_3-R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & -\tfrac{1}{2} & \tfrac{3}{2} & 1 \\ 0 & -\tfrac{5}{2} & \tfrac{1}{2} & -11 \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            $$
            \overset{-\tfrac{2}{5}R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & \tfrac{1}{2} & \tfrac{3}{2} & -1 \\ 0 & 1 & -\tfrac{1}{5} & \tfrac{22}{5} \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            $$
            \overset{R_1+\frac{1}{2}R_2}{\longrightarrow}
            $$

            $$
            \left[ \begin{array}{c c c | c} 1 & 0 & \tfrac{7}{5} & \tfrac{16}{5} \\ 0 & 1 & -\tfrac{1}{5} & \tfrac{22}{5} \\ 0 & 0 & 0 & 0 \end{array} \right]
            $$

            $$
            \phantom{\overset{-\tfrac{2}{5}R_2}{\rightarrow}}
            $$

            Therefore, the solution is the line $\vec{r} = \left( \frac{16}{5}, \frac{22}{5}, 0 \right) + t \left(-\frac{7}{5}, \frac{1}{5}, 1 \right)$, which is equivalent to $\vec{r} = \left( \frac{16}{5}, \frac{22}{5}, 0 \right) + t \left( -7, 1, 5 \right)$.

    3.  There is no solution provided for this question.

    4.  If three planes $\pi_1, \pi_2,$ and $\pi_3$ intersect along the line that forms the $y$-axis, then each plane must contain the $y$-axis. In particular, each plane contains the vector $(0, 1, 0)$. Let $\vec{d} = (0, 1, 0)$ be a direction vector for $\pi_1, \pi_2,$ and $\pi_3$.

        Choose a random direction vector, say, $\vec{d_1} = (1, 2, 3)$ for $\pi_1$. Then the normal vector for $\pi_1$ is $\vec{d_1} \times \vec{d} = (-3, 0, 1)$, and so the scalar equation for $\pi_1$ is $-3x + z = 0$, since it passes through the origin.

        Choose a random direction vector, say, $\vec{d_2} = (-1, 0, 1)$ for $\pi_2$, which is not parallel to $\vec{d_1}$. Then the normal vector for $\pi_2$ is $\vec{d_2} \times \vec{d} = (1, 0, 1)$, and so the scalar equation for $\pi_1$ is $x + z = 0$, since it passes through the origin.

        Choose a random direction vector, say, $\vec{d_3} = (0, 0, 1)$ for $\pi_3$, which is not parallel to $\vec{d_1}$ or $\vec{d_2}$. Then the normal vector for $\pi_3$ is $\vec{d_2} \times \vec{d} = (1, 0, 0)$, and so the scalar equation for $\pi_1$ is $x = 0$, since it passes through the origin.

        In general, any planes of the form $Ax + Bz = 0$ where $A$ and $B$ are not simultaneously zero, will intersect in a line along the $y$-axis.

    5.  There is no solution provided for this question.
