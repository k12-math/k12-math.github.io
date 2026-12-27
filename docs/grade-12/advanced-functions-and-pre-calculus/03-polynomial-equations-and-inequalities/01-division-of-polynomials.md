---
title: "Division of Polynomials"
source: "https://courseware.cemc.uwaterloo.ca/8/33/assignments/68"
course: "Advanced Functions and Pre-Calculus"
---

# Division of Polynomials

## Lesson Part 1

Previously, you have studied and worked with problems involving the operations of addition, subtraction, and multiplication of polynomials.

### In This Module

<!-- -->

-   We will extend our knowledge of mathematical operations involving polynomials to include division of polynomials.

### Examples

#### Example 1

Consider the division of a quadratic polynomial by a linear polynomial, as shown here.

Divide $2x^2+5x-8$ by $x+3$.

A restriction must be placed on $x$ in order to avoid division by $0$. Here $x \neq -3$.

The process required to carry out the division of a polynomial by another polynomial is similar to the procedure used for numerical long division.

Recall the process of numerical long division and review the terminology by dividing $1724$ by $13$.

#### Review

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
|   |   |   | $\textcolor{NavyBlue}{1}$ | $\textcolor{NavyBlue}{3}$ | $\textcolor{NavyBlue}{2}$ |
| $\textcolor{BrickRed}{1}$ | $\textcolor{BrickRed}{3}$ | $\textcolor{Mulberry}{1}$ | $\textcolor{Mulberry}{7}$ | $\textcolor{Mulberry}{2}$ | $\textcolor{Mulberry}{4}$ |
|   |   | $1$ | $3$ |   |   |
|   |   |   | $4$ | $2$ |   |
|   |   |   | $3$ | $9$ |   |
|   |   |   |   | $3$ | $4$ |
|   |   |   |   | $2$ | $6$ |
|   |   |   |   |   | $\textcolor{Violet}{8}$ |

Consider this numerical example of long division.

The dividend $\textcolor{Mulberry}{1724}$ is divided by the divisor $\textcolor{BrickRed}{13}$.

The answer to the division is the quotient $\textcolor{NavyBlue}{132}$.

Since the divisor does not divide exactly into the dividend, there is a remainder of $\textcolor{Violet}{8}$.

We can then express the answer to the division question as the quotient plus the remainder divided by the divisor, kind of like a mixed fraction broken up.

$$
\begin{align*} \frac{\textcolor{Mulberry}{\text{Dividend}}}{\textcolor{BrickRed}{\text{Divisor}}} &= \textcolor{NavyBlue}{\text{Quotient}} + \frac{\textcolor{Violet}{\text{Remainder}}}{\textcolor{BrickRed}{\text{Divisor}}} \\ \\ \frac{1724}{13} &= 132 + \frac{8}{13} \end{align*}
$$

We can also express the dividend as the divisor times the quotient plus the remainder.

$$
\begin{align*} \textcolor{Mulberry}{\text{Dividend}} &= \textcolor{BrickRed}{\text{Divisor}} \times \textcolor{NavyBlue}{\text{Quotient}} + \textcolor{Violet}{\text{Remainder}} \\ \\ 1724 &= 132 \times 13 + 8 \end{align*}
$$

Now, let's return to the original problem.

#### Example 1 Alternative

Divide $2x^2+5x-8$ by $x+3$.

??? success "Solution"

    The process is similar to numerical long division.

    The objective is to eliminate the highest degree term at each step.

    To begin, set up the division question and ensure the terms of the divident and divisor are in descending order of degree.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |

    **Step 1:** Eliminate the first term of the dividend.

    Focus on the first term of the dividend. What must you multiply the $x + 3$ by to create a $2x^2$ term in order to eliminate the first term of the dividend?

    The $x$ in the divisor must be multiplied by $2x$ to produce $2x^2$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    |   |   |   | $2x$ |   |   |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |

    Place $2x$ in the quotient above the term with the same degree.

    $$
    \textcolor{NavyBlue}{2x(x+3)=2x^2+6x}
    $$

    Place this product below the dividend, lining up the terms of equal degree.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    |   |   |   | $2x$ |   |   |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |
    |   | $2x^2$ | $+$ | $6x$ |   |   |

    **Step 2:** Like numerical long division, subtract $2x^2+6x$ from the dividend to eliminate the first term.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    |   |   |   | $2x$ |   |   |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |
    |   | $2x^2$ | $+$ | $6x$ |   |   |
    |   |   | $-$ | $1x$ |   |   |

    Bring down the next term of the dividend, $-8$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    |   |   |   | $2x$ |   |   |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |
    |   | $2x^2$ | $+$ | $6x$ |   | $\downarrow$ |
    |   |   | $-$ | $1x$ | $-$ | $8$ |

    **Step 3:** Start the process again. This time, eliminate the first term of the difference, $-x$. The $x$ in the divisor is multiplied by $-1$ to produce $-x$.

    Place $-1$ in the quotient above the constant term.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    |   |   |   | $2x$ | $-$ | $1$ |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |
    |   | $2x^2$ | $+$ | $6x$ |   |   |
    |   |   | $-$ | $1x$ | $-$ | $8$ |

    Multiply the divisor by $-1$.

    $$
    \textcolor{Violet}{-1(x+3)=-1x-3}
    $$

    Then place the product below the last expression, lining up the terms of equal degree.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    |   |   |   | $2x$ | $-$ | $1$ |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |
    |   | $2x^2$ | $+$ | $6x$ |   |   |
    |   |   | $-$ | $1x$ | $-$ | $8$ |
    |   |   | $-$ | $1x$ | $-$ | $3$ |

    Subtract to eliminate the $x$ term.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    |   |   |   | $2x$ | $-$ | $1$ |
    | $x+3$ | $2x^2$ | $+$ | $5x$ | $-$ | $8$ |
    |   | $2x^2$ | $+$ | $6x$ |   |   |
    |   |   | $-$ | $1x$ | $-$ | $8$ |
    |   |   | $-$ | $1x$ | $-$ | $3$ |
    |   |   |   |   | $-$ | $5$ |

    Repeat the steps until the degree of the remainder is less than the degree of the divisor. In this case, the remainder is a constant, degree $0$, and the divisor is of degree $1$. The division is complete.

    The quotient is $2x-1$ and the remainder is $-5$.

    In general, when a polynomial dividend, $p(x)$, is divided by a divisor, $d(x)$, the result is a quotient, $q(x)$, plus the remainder, $r(x)$, divided by the divisor.

    $$
    \frac{P(x)}{d(x)}=q(x)+\frac{r(x)}{d(x)}
    $$

    By multiplying both sides of this equation by the divisor, we can then express the dividend in terms of the divisor, quotient, and remainder.

    $$
    P(x)=d(x)q(x)+r(x)
    $$

    The division question, $(2x^2+5x-8) \div (x+3)$, can now be expressed in terms of the quotient, remainder, and divisor using that general quotient statement

    $$
    \begin{align*} \dfrac{P(x)}{d(x)} &= q(x)+\dfrac{r(x)}{d(x)} \\ \dfrac{2x^2+5x-8}{x+3} &= 2x-1+\dfrac{-5}{x+3}, x \neq -3 \\ &= 2x-1-\dfrac{5}{x+3}, x \neq -3 \end{align*}
    $$

    Alternately, the dividend can be expressed in terms of the divisor, quotient, and remainder, as shown here.

    $$
    \begin{align*} P(x) &= d(x)q(x)+r(x) \\ 2x^2+5x-8 &= (x+3)(2x-1)-5 \end{align*}
    $$

    The latter statement can be used to check if the division was done correctly.

    $$
    \begin{align*} (x+3)(2x-1)-5 &= 2x^2-x+6x-3-5 \\ &= 2x^2+5x-8 \end{align*}
    $$

    By multiplying the divisor by the quotient then adding like terms, we obtain the dividend, thus verifying our work.

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Examples

#### Example 2

Determine the quotient and remainder for $(4x^3-11x-9) \div (2x-3), x \neq \frac{3}{2}$

??? success "Solution"

    In this second example, notice the dividend has no $x^2$ term. When terms are missing in the dividend or divisor, placeholders are used to keep the terms properly aligned.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $2x-3$ | $4x^3$ | $-$ | $11x$ | $-$ | $9$ |

    Here, we will place $0x^{2}$ in as a placeholder in the dividend. This helps to keep terms properly lined up as we carry out the division.

    |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |

    Now, try to complete this division.

    Begin by eliminating the first term, $4x^{3}$. We must multiply the divisor, $2x - 3$, by $2x^{2}$ to obtain the $4x^{3}$.

    $$
    2x^{2}\left(2x-3\right) = 4x^{3}-6x^{2}
    $$

    We place the $2x ^{2}$ in the quotient area above the $x^{2}$ of the dividend.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    |   |   |   |   | $2x^2$ |   |   |   |   |
    |   | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |

    Multiply $2x^{2}$ by the divisor and place the product below the dividend and subtract.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    |   |   |   |   | $2x^2$ |   |   |   |   |
    |   | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |
    |   |   | $4x^3$ | $-$ | $6x^2$ |   |   |   |   |
    |   |   |   |   | $6x^2$ |   |   |   |   |

    We now have $6x^{2}$ and we carry down the $-11x$.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    |   |   |   |   | $2x^2$ |   |   |   |   |
    |   | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |
    |   |   | $4x^3$ | $-$ | $6x^2$ |   | $\downarrow$ |   |   |
    |   |   |   |   | $6x^2$ | $-$ | $11x$ |   |   |

    We now must multiply the divisor by $3x$ to obtain $6x^{2}$.

    $$
    3x(2x-3) = 6x^{2}-9x
    $$

    Place $3x$ in the quotient, multiply the divisor by $3x$, and place the product below the last line.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    |   |   |   |   | $2x^2$ | $+$ | $3x$ |   |   |
    |   | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |
    |   |   | $4x^3$ | $-$ | $6x^2$ |   |   |   |   |
    |   |   |   |   | $6x^2$ | $-$ | $11x$ |   |   |
    |   |   |   |   | $6x^2$ | $-$ | $9x$ |   |   |

    Subtracting, we have a $-2x$ and we carry down the $-9$.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    |   |   |   |   | $2x^2$ | $+$ | $3x$ |   |   |
    |   | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |
    |   |   | $4x^3$ | $-$ | $6x^2$ |   |   |   |   |
    |   |   |   |   | $6x^2$ | $-$ | $11x$ |   |   |
    |   |   |   |   | $6x^2$ | $-$ | $9x$ |   |   |
    |   |   |   |   |   | $-$ | $2x$ | $-$ | $9$ |

    We must now multiply the divisor by $-1$ to obtain the $-2x$.

    $$
    -1(2x-3)=-2x+3
    $$

    Place the $-1$ in the quotient. Multiply the divisor by $-1$. Place the product below the last line and subtract. The difference now is $-12$.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    |   |   |   |   | $2x^2$ | $+$ | $3x$ | $-$ | $1$ |
    |   | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |
    |   |   | $4x^3$ | $-$ | $6x^2$ |   |   |   |   |
    |   |   |   |   | $6x^2$ | $-$ | $11x$ |   |   |
    |   |   |   |   | $6x^2$ | $-$ | $9x$ |   |   |
    |   |   |   |   |   | $-$ | $2x$ | $-$ | $9$ |
    |   |   |   |   |   | $-$ | $2x$ | $+$ | $3$ |
    |   |   |   |   |   |   |   | $-$ | $12$ |

    The division is complete, since the degree of this difference is less than the degree of the divisor.

    The quotient is $2x^2+3x-1$ and the remainder is $-12$. Therefore,

    $$
    \frac{4x^3-11x-9}{2x-3}=2x^2+3x-1-\frac{12}{2x-3}, x \neq \frac{3}{2}
    $$

#### Example 3

In this example, we will show division by a quadratic polynomial.

Determine $\dfrac{3x^4+12x^2-2x^3-5}{x^2-1}, x \neq \pm 1$.

??? success "Solution"

    When setting up the division, we must rearrange the terms of the dividend to ensure the terms of the dividend and divisor are in descending order, and use placeholders for missing terms. A $0x$ placeholder is needed in both the divisor and the dividend.

    |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | $x^2+0x-1$ | $3x^4$ | $-$ | $2x^3$ | $+$ | $12x^2$ | $+$ | $0x$ | $-$ | $5$ |

    Take a moment now to complete this division.

    This division is carried out the same way as the last two examples. However, subtraction will involve three terms and the division is complete when the remainder is linear or constant, since the divisor is quadratic.

    |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    |   |   |   |   |   | $\textcolor{BrickRed}{3x^2}$ | $\textcolor{NavyBlue}{-}$ | $\textcolor{NavyBlue}{2x}$ | $\textcolor{Violet}{+}$ | $\textcolor{Violet}{15}$ |
    | $x^2+0x-1$ | $3x^4$ | $-$ | $2x^3$ | $+$ | $12x^2$ | $+$ | $0x$ | $-$ | $5$ |
    |   | $\textcolor{BrickRed}{3x^4}$ | $\textcolor{BrickRed}{+}$ | $\textcolor{BrickRed}{0x^3}$ | $\textcolor{BrickRed}{-}$ | $\textcolor{BrickRed}{3x^2}$ |   |   |   |   |
    |   |   | $-$ | $2x^3$ | $+$ | $15x^2$ | $+$ | $0x$ |   |   |
    |   |   | $\textcolor{NavyBlue}{-}$ | $\textcolor{NavyBlue}{2x^3}$ | $\textcolor{NavyBlue}{+}$ | $\textcolor{NavyBlue}{0x^2}$ | $\textcolor{NavyBlue}{+}$ | $\textcolor{NavyBlue}{2x}$ |   |   |
    |   |   |   |   |   | $15x^2$ | $-$ | $2x$ | $-$ | $5$ |
    |   |   |   |   |   | $\textcolor{Violet}{15x^2}$ | $\textcolor{Violet}{+}$ | $\textcolor{Violet}{0x}$ | $\textcolor{Violet}{-}$ | $\textcolor{Violet}{15}$ |
    |   |   |   |   |   |   | $-$ | $2x$ | $+$ | $10$ |

    The quotient is $3x^2-2x+15$ and the remainder is $2x-10$. Therefore,

    $$
    \frac{3x^4-2x^3+12x^2-5}{x^2-1}=3x^2-2x+15+\frac{-2x+10}{x^2-1}, x \neq \pm 1
    $$

    When completed, the dividend divided by the divisor can then be expressed as the quotient plus the remainder over the divisor. Again here, we note the restrictions on $x$.

## Lesson Part 3

An alternate method of dividing polynomials is synthetic division. This is a shortcut method to long division, working only with the coefficients of the terms of the dividend, thus requiring less space to carry out the steps.

### Synthetic Division

Synthetic division is a quick and easy method for division of polynomials when the divisor is a binomial of the form $(x-n)$.

We return to our first example completed earlier using long division.

#### Example 1

Divide $2x^2+5x-8$ by $x+3$.

??? success "Solution"

    To perform division of $\dfrac{2x^2+5x-8}{x+3}, x \neq -3$, create a frame as below.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $x+3$ | $\textcolor{BrickRed}{2}x^2$ | $\textcolor{NavyBlue}{+}$ | $\textcolor{NavyBlue}{5}x$ | $\textcolor{Violet}{-}$ | $\textcolor{Violet}{8}$ |

    Then to create a frame for synthetic division, place the value of $n$, in this case $-3$, from the divisor outside the frame and the coefficients of the dividend inside the frame, along the top. Leave a blank line below the numbers.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $-3$ | $\textcolor{BrickRed}{2}$ | $\textcolor{NavyBlue}{5}$ | $\textcolor{Violet}{-8}$ |
    |   |   |   |   |

    Bring the first coefficient down below the frame to begin forming the quotient.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $-3$ | $\textcolor{BrickRed}{2}$ | $\textcolor{NavyBlue}{5}$ | $\textcolor{Violet}{-8}$ |
    |   | $\downarrow$ |   |   |
    |   | $2$ |   |   |

    Multiply the constant, $-3$, from the divisor by the $2$ of the quotient, then place this product, $-6$, under the next coefficient in the frame.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $-3$ | $\textcolor{BrickRed}{2}$ | $\textcolor{NavyBlue}{5}$ | $\textcolor{Violet}{-8}$ |
    |   | $\downarrow$ | $-6$ |   |
    |   | $2$ |   |   |

    Add $-6$ to the coefficient, $5$, and place the sum, $-1$, below the $-6$.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $-3$ | $\textcolor{BrickRed}{2}$ | $\textcolor{NavyBlue}{5}$ | $\textcolor{Violet}{-8}$ |
    |   | $\downarrow$ | $-6$ |   |
    |   | $2$ | $-1$ |   |

    Then repeat by multiplying the $-3$ by the $-1$ and placing the product, $3$, below the next coefficient in the frame.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $-3$ | $\textcolor{BrickRed}{2}$ | $\textcolor{NavyBlue}{5}$ | $\textcolor{Violet}{-8}$ |
    |   | $\downarrow$ | $-6$ | $3$ |
    |   | $2$ | $-1$ |   |

    Complete the process by adding the $-8$ and $3$ and placing the sum, $-5$, below the $3$.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $-3$ | $\textcolor{BrickRed}{2}$ | $\textcolor{NavyBlue}{5}$ | $\textcolor{Violet}{-8}$ |
    |   | $\downarrow$ | $-6$ | $3$ |
    |   | $2$ | $-1$ | $-5$ |

    This last value $-5$ is the remainder. The two preceding values are the coefficients of the quotient, arranged in order of decreasing powers of $x$.

    Working backwards, the $-1$ is the constant term and $2$ is the coefficient of the $x$ term.

    The next value moving left, if there was one, would be the coefficient of the $x^2$ term, and so on.

    The quotient is $2x-1$ and the remainder is the last value, $-5$.

    Therefore,

    $$
    \frac{2x^2+5x-8}{x+3}=2x-1-\frac{5}{x+3}, x \neq -3
    $$

#### Example 2

Divide the quartic polynomial $2x^4-3x^3-12x^2+8$ by $x-4$ using synthetic division.

??? success "Solution"

    Note in the dividend, a $0$ must be used as a placeholder for the missing $x$-term. The divisor, $x - 4$, is of the form $x - n$, where $n = 4$.

    |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | $x-4$ | $2x^4$ | $-$ | $3x^3$ | $-$ | $12x^2$ | $+$ | $0x$ | $+$ | $8$ |

    Set up the frame with the divisor constant, $4$, and the dividend coefficients.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   |   |   |   |   |   |

    Bring down the leading coefficient, $2$, to begin building the quotient.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ |   |   |   |   |
    |   | $2$ |   |   |   |   |

    Multiply the divisor constant, $4$, by the $2$ and place the product, $8$, below the next coefficient.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ |   |   |   |
    |   | $2$ |   |   |   |   |

    Add the $-3$ and $8$, placing the sum, $5$, below the $8$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ |   |   |   |
    |   | $2$ | $5$ |   |   |   |

    Multiply the divisor constant, $4$, by the $5$ and place the product, $20$, below the next coefficient.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ | $20$ |   |   |
    |   | $2$ | $5$ |   |   |   |

    Add the $-12$ and $20$, placing the sum, $8$, below the $20$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ | $20$ |   |   |
    |   | $2$ | $5$ | $8$ |   |   |

    Multiply the divisor constant, $4$, by the $8$ and place the product, $32$, below the next coefficient.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ | $20$ | $32$ |   |
    |   | $2$ | $5$ | $8$ |   |   |

    Add the $0$ and $32$, placing the sum, $32$, below the $32$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ | $20$ | $32$ |   |
    |   | $2$ | $5$ | $8$ | $32$ |   |

    Multiply the divisor constant, $4$, by the $32$ and place the product, $128$, below the next coefficient.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ | $20$ | $32$ | $128$ |
    |   | $2$ | $5$ | $8$ | $32$ |   |

    Add the $8$ and $128$, placing the sum, $136$, below the $128$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $4$ | $2$ | $-3$ | $-12$ | $0$ | $8$ |
    |   | $\downarrow$ | $8$ | $20$ | $32$ | $128$ |
    |   | $2$ | $5$ | $8$ | $32$ | $136$ |

    Reading the bottom line, the remainder is $136$ and the quotient is $2x^3+5x^2+8x+32$.

    Using this information, we can now express the division question in terms of a quotient plus the remainder over the divisor.

    $$
    \frac{2x^4-3x^3-12x^2+8}{x-4}=2x^3+5x^2+8x+32+\frac{136}{x-4}, x \neq 4
    $$

    Or we can express the dividend in terms of the divisor, quotient, and remainder, as shown here.

    $$
    2x^4-3x^3-12x^2+8=(x-4)(2x^3+5x^2+8x+32)+136
    $$

#### Check Your Understanding C and D

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 3

Divide the cubic function $4x^3-11x-9$ by a linear function of the form $2x-3$ using synthetic division.

??? success "Solution"

    |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | $2x-3$ | $4x^3$ | $+$ | $0x^2$ | $-$ | $11x$ | $-$ | $9$ |

    For synthetic division, the divisor must be of the form $(x-n)$.

    The divisor, $2x-3$, can be expressed as $2\left(x-\frac{3}{2}\right)$. Therefore, the divisor constant used for $n$ is $\frac{3}{2}$.

    We now carry out the synthetic division for the following:

    $$
    \frac{4x^3-11x-9}{x-\frac{3}{2}}
    $$

    Again, set up the frame with the divisor constant, $\frac{3}{2}$, on the outside and the coefficients of the dividend on the inside. Notice here, we place a $0$ as a placeholder for the $x^2$ coefficient.

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $\frac{3}{2}$ | $4$ | $0$ | $-11$ | $-9$ |
    |   |   |   |   |   |

    We carry out the same steps as we have done previously using synthetic division. Each time, we will be multiplying by $\frac{3}{2}$.

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $\frac{3}{2}$ | $4$ | $0$ | $-11$ | $-9$ |
    |   | $\downarrow$ | $6$ | $9$ | $-3$ |
    |   | $4$ | $6$ | $-2$ | $-12$ |

    The quotient is $4x^2+6x-2$ and the remainder is $-12$, when dividing $4x^3-11x-9$ by $x-\frac{3}{2}$, so

    $$
    \frac{4x^3-11x-9}{x-\frac{3}{2}}=4x^2+6x-2-\frac{12}{x-\frac{3}{2}}
    $$

    Now, the original division question is slightly different from the division question we have carried out. We worked with a divisor that was $\frac{1}{2}$ the original divisor and therefore, the solution for the division question we are asked to carry out will be $\frac{1}{2}$ the solution we found using synthetic division earlier.

    By substituting our solution into this equation and simplifying the expression, we can then obtain the solution to the original division question.

    Study the steps shown here.

    $$
    \begin{align*} \dfrac{4x^3-11x-9}{2x-3} &= \dfrac{1}{2}\left(\dfrac{4x^3-11x-9}{x-\frac{3}{2}}\right) \\ &= \dfrac{1}{2}\left(4x^2+6x-2-\dfrac{12}{x-\frac{3}{2}}\right) \\ &= 2x^2+3x-1-\dfrac{12}{2x-3}, x \neq \dfrac{3}{2} \end{align*}
    $$

    This example demonstrates the challenge faced when working with a linear divisor of the form $mx-n$, where $m\neq 1$.

    There may be less opportunity for an error to be made or for a step to be missed if long division is used in these situations.

    A more complicated version of synthetic division can be performed when the divisor is non-linear. Again, it is likely much easier to just use long division.

## Lesson Part 4

Our last example is a slightly more challenging problem. Try solving this problem on your own before proceeding.

#### Challenge Example

When $12x^3-14x^2+px-1$ is divided by $qx-2$, the quotient is $4x^2+rx+3$ and the remainder is $5$.

Find $p$, $q$, and $r$.

??? success "Solution"

    One way to solve this problem is to use the fact that the dividend is equal to the divisor times the quotient plus the remainder.

    $$
    P(x)=d(x)q(x)+r(x)
    $$

    where

    <!-- -->

    -   $P(x)=12x^3-14x^2+px-1$,
    -   $q(x)=4x^2+rx+3$,
    -   $d(x)=qx-2$, and
    -   $r(x)=5$.

    Substituting,

    $$
    \begin{align*} 12x^3-14x^2+px-1 &= (qx-2)(4x^2+rx+3)+5 \\ &= 4qx^3-8x^2+qrx^2-2rx+3qx-6+5 \\ &= (4q)x^3+(qr-8)x^2+(3q-2r)x-1 \end{align*}
    $$

    For the left side to equal the right side for all values of $x$, the coefficients of the terms must be equal.

    So $12$, the coefficient of the $x^3$ term, must equal $4q.$

    $$
    4q = 12 \tag{1}
    $$

    Also $-14,$ the coefficient of the $x^2$ term, must equal $qr - 8.$

    $$
    qr - 8 = -14 \tag{2}
    $$

    Similarly, $p$ must equal $3q - 2r.$

    $$
    3q - 2r = p \tag{3}
    $$

    Note the constants on each side of the equation are both $-1$.

    We now have three equations in which to solve for the three unknowns.

    From equation $(1)$,

    $$
    q=3
    $$

    Substituting into equation $(2)$,

    $$
    \begin{align*} 3r-8 &= -14 \\ r& = -2 \end{align*}
    $$

    Substituting $q$ and $r$ into equation $(3)$,

    $$
    \begin{align*} p &= 3(3)-2(-2) \\ &= 13 \end{align*}
    $$

    Therefore, $q=3$, $r=-2$, and $p=13$.

### Summary

Take a moment now to review the concepts presented in this module and summarized here.

<!-- -->

-   Long division or synthetic division can be used to determine the quotient and remainder when a polynomial (dividend) is divided by another polynomial (divisor) of the same or a lesser degree.

-   To carry out the division, ensure the terms of the polynomial are in descending order of degree. Missing powers of $x$ in the dividend or divisor are included using a coefficient of $0$ to keep work accurate and aligned correctly.

-   The division is completed when the degree of the remaining terms after subtraction is less than the degree of the divisor.

-   The result of the division $P(x) \div d(x)$, where $P(x)$ is the polynomial dividend and $d(x)$ is the divisor, is given by

    $$
    \frac{P(x)}{d(x)}=q(x)+\frac{r(x)}{d(x)}
    $$

    where $q(x)$ is the quotient and $r(x)$ is the remainder.

-   The polynomial dividend can be expressed in terms of the quotient, divisor and remainder using

    $$
    P(x)=d(x)q(x)+r(x)
    $$

    To check the result of the division, multiply the quotient by the divisor and add the remainder. The result should be the dividend.

## Exercises

1.  Divide the polynomial $2x^3 - 7x^2 - 4x + 36$ by each of the following divisors. Express the polynomial in terms of the quotient, divisor, and remainder. State any restrictions on the variable.

    <!-- -->

    a.  $x - 1$
    b.  $x + 3$
    c.  $2x - 3$

2.  Express each division in terms of the quotient, divisor, and remainder.

    <!-- -->

    a.  $\dfrac{x^3 + x - 8x^2 + 37}{x + 4}, x \neq -4$
    b.  $\dfrac{10x^3 - 9x^2 - 8x + 11}{5x - 2}, x \neq \frac{2}{5}$
    c.  $\dfrac{3x + 2 - x^3}{x - 2}, x \neq 2$
    d.  $\dfrac{x^4 - 2x^2 + 12}{x - 4}, x \neq 4$
    e.  $\dfrac{x^5 - 2x^4 - 7x^3 + 13x^2 + 2x - 18}{x^2 - 2x - 3}, x \neq -1, 3$

3.  The polynomial $6x^3 - 5x^2 - 49x + 60$ is divided by $2x - 5$.

    <!-- -->

    a.  Identify the restrictions on $x$.
    b.  Show that the remainder is zero.
    c.  Express the polynomial dividend in terms of the divisor, quotient, and remainder.
    d.  What conclusion can be drawn when the remainder is zero?
    e.  Express the polynomial in fully factored form.

4.  <!-- -->

    a.  Divide $f(x) = x^3 + (a + b)x^2 + (ab + c)x + ac$ by $d(x) = x + a$ and express $f(x)$ in terms of the divisor, quotient, and remainder.
    b.  Using your findings in part a, create a cubic polynomial that has $x - 2$ as a factor. Verify your answer by carrying out the division.

5.  <!-- -->

    a.  When dividing a $5^{\text{th}}$ degree polynomial by a $2^{\text{nd}}$ degree polynomial, what is the degree of the quotient and the maximum degree of the remainder?
    b.  When dividing a $n^{\text{th}}$ degree polynomial by a divisor of degree $m$, where $m$ and $n$ are positive integers and $m\leq n$, what is the degree of the quotient and the maximum degree of the remainder?

6.  When a polynomial $P(x)$ is divided by $x + 3$, the quotient is $3x^2 - 5x + 4$ and the remainder is $-10$. Find $P(x)$ in standard form.

7.  Find the divisor given the divident, quotient, and remainder.

    <!-- -->

    a.  The dividend is $3x^3 - 5x^2 - 7x - 1$, the quotient is $3x^2 + 4x + 5$, and the remainder is 14.
    b.  The dividend is $2x^4 + 11x^3 + 5x^2 - 31x + 7$, the quotient is $2x^2 + 3x - 5$, and the remainder is $-8x + 2$.

8.  The volume of a cylinder is given by $(\pi x^3 + 4\pi x^2 - 3\pi x - 18 \pi) \text{ cm}^3$. If the radius of the cylinder is $(x + 3) \text{ cm}$, determine the height of the cylinder in terms of $x$.

9.  Given that

    $\dfrac{x^4 - 3x^3 + px^2 - 11x - 7}{x^2 + 2x + 1} = x^2 + qx - 3 + \dfrac{r}{x^2 + 2x + 1}$ where $p, q, r \in \mathbb{R}$,

    find $p, q$, and $r$.

10. <!-- -->

    a.  When a number $n$ is divided by $7$, the remainder is $3$. What is the remainder when $4n$ is divided by $7$?
    b.  When $P(x)$ is divided by $(x + 1)$, the remainder is $3$. What is the remainder when $xP(x)$ is divided by $(x + 1)$?

11. Prove that $\underbrace{2^0 + 2^1 + 2^2 + 2^3 + \cdots + 2^{n - 2} + 2^{n - 1}}_{n \text{ terms}} = 2^n - 1$, by dividing $x^n - 1$ by $x - 1$.

??? success "Answers"

    1.  <!-- -->

        a.  Quotient: $2x^2 - 5x - 9$\
            Remainder: $27$\
            $2x^3 - 7x^2 - 4x + 36 = (2x^2 - 5x - 9)(x - 1) + 27 , x \neq 1$
        b.  Quotient: $2x^2 - 13x + 35$\
            Remainder: $-69$\
            $2x^3 - 7x^2 - 4x + 36 = (2x^2 - 13x + 35)(x + 3) - 69 , x \neq -3$
        c.  Quotient: $x^2 - 2x - 5$\
            Remainder: $21$\
            $2x^3 - 7x^2 - 4x + 36 = (x^2 - 2x - 5)(2x - 3) + 21 , x \neq \frac{3}{2}$

    2.  <!-- -->

        a.  $\dfrac{x^3 + x - 8x^2 + 37}{x + 4} = x^2 - 12x + 49 - \dfrac{159}{x + 4}$
        b.  $\dfrac{10x^3 - 9x^2 - 8x + 11}{5x - 2} = 2x^2 - x - 2 + \dfrac{7}{5x - 2}$
        c.  $\dfrac{3x + 2 - x^3}{x - 2} = -x^2 - 2x - 1$
        d.  $\dfrac{x^4 - 2x^2 + 12}{x - 4} = x^3 + 4x^2 + 14x + 56 + \dfrac{236}{x - 4}$
        e.  $\dfrac{x^5 - 2x^4 - 7x^3 + 13x^2 + 2x - 18}{x^2 - 2x - 3} = x^3 - 4x + 5 - \dfrac{3}{x^2 - 2x - 3}$

    3.  <!-- -->

        a.  $x \neq \frac{5}{2}, x \in \mathbb{R}$

        b.  &nbsp;

            |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   | $3x^2$ | $+$ | $5x$ | $-$ | $12$ |
            | $2x - 5$ |   | $6x^3$ | $-$ | $5x^2$ | $-$ | $49x$ | $+$ | $60$ |
            |   | $-$ | $(6x^3$ | $-$ | $15x^2)$ |   |   |   |   |
            |   |   |   |   | $10x^2$ | $-$ | $49x$ |   |   |
            |   |   |   | $-$ | $(10x^2$ | $-$ | $25x)$ |   |   |
            |   |   |   |   |   |   | $-24x$ | $+$ | $60$ |
            |   |   |   |   |   | $-$ | $(-24x$ | $+$ | $60)$ |
            |   |   |   |   |   |   |   |   | $0$ |

        c.  $6x^3 - 5x^2 - 49x + 60 = \underbrace{(3x^2 + 5x - 12)}_{\text{quotient}} \underbrace{(2x - 5)}_{\text{divisor}} + \underbrace{0}_{\text{remainder}}=(3x^2 + 5x - 12)(2x - 5)$

        d.  If dividing a polynomial by a divisor gives a remainder of 0, the divisor is a factor of the polynomial.

        e.  $(3x - 4)(x + 3)(2x - 5)$

    4.  <!-- -->

        a.  $x^3 + (a + b)x^2 + (ab + c)x + ac = (x^2 + bx + c)(x + a)$
        b.  Answers may vary but are of the form $f(x) = x^3 + (a + b)x^2 + (ab + c)x + ac$ where $a= -2$; one such polynomial is $f(x) = x^3 - x^2 + x - 6$ .

    5.  <!-- -->

        a.  Quotient: Degree 3\
            Remainder: At most degree 1 (linear)
        b.  Quotient: Degree $(n - m)$\
            Remainder: At most degree $(m - 1)$

    6.  $P(x) = 3x^3 + 4x^2 - 11x + 2$

    7.  <!-- -->

        a.  $3x^3 - 5x^2 - 7x - 1 = (3x^2 + 4x + 5)d(x) + 14$, so $d(x) = x - 3$
        b.  $2x^4 + 11x^3 + 5x^2 - 31x + 7 = (2x^2 + 3x - 5)d(x) + (-8x + 2)$, so $d(x) = x^2 + 4x - 1$

    8.  $h = (x - 2) \text{ cm}$

    9.  $p = -12, q = -5, r = -4$

    10. <!-- -->

        a.  $5$
        b.  $-3$

    11. See solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Ordering the terms of the dividend, $P(x) = x^3 - 8x^2 + x + 37$.

            Performing long division,

            |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   | $x^2$ | $-$ | $12x$ | $+$ | $49$ |
            | $x + 4$ |   | $x^3$ | $-$ | $8x^2$ | $+$ | $x$ | $+$ | $37$ |
            |   | $-$ | $(x^3$ | $+$ | $4x^2)$ |   |   |   |   |
            |   |   |   |   | $-12x^2$ | $+$ | $x$ |   |   |
            |   |   |   | $-$ | $(-12x^2$ | $-$ | $48x)$ |   |   |
            |   |   |   |   |   |   | $49x$ | $+$ | $37$ |
            |   |   |   |   |   | $-$ | $(49x$ | $+$ | $196)$ |
            |   |   |   |   |   |   |   |   | $-159$ |

            Alternatively, by performing synthetic division (since the divisor is of the form $x - n$),

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $-4$ | $1$ | $-8$ | $1$ | $37$ |
            |   |   | $-4$ | $48$ | $-196$ |
            |   | $1$ | $-12$ | $49$ | $-159$ |

            Hence the quotient is $x^2 - 12x + 49$, the remainder is $-159$, and

            $$
            \dfrac{x^3 + x - 8x^2 + 37}{x + 4} = x^2 - 12x + 49 + \dfrac{-159}{x + 4}, x \neq -4
            $$

        b.  Performing long division,

            |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   | $2x^2$ | $-$ | $x$ | $-$ | $2$ |
            | $5x - 2$ |   | $10x^3$ | $-$ | $9x^2$ | $-$ | $8x$ | $+$ | $11$ |
            |   | $-$ | $(10x^3$ | $-$ | $4x^2)$ |   |   |   |   |
            |   |   |   |   | $-5x^2$ | $-$ | $8x$ |   |   |
            |   |   |   | $-$ | $(-5x^2$ | $+$ | $2x)$ |   |   |
            |   |   |   |   |   |   | $-10x$ | $+$ | $11$ |
            |   |   |   |   |   | $-$ | $(-10x$ | $+$ | $4)$ |
            |   |   |   |   |   |   |   |   | $7$ |

            Alternatively, if we use synthetic division, the divisor must be of the form $x - n$. Note that the divisor $5x - 2$ can be expressed as $5(x - \frac{2}{5})$. Performing synthetic division with $n = \frac{2}{5}$,

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $\frac{2}{5}$ | $10$ | $-9$ | $-8$ | $11$ |
            |   |   | $4$ | $-2$ | $-4$ |
            |   | $10$ | $-5$ | $-10$ | $7$ |

            Using the division statement,

            $$
            \begin{align*} \dfrac{10x^3 - 9x^2 - 8x + 11}{5x - 2} &= \frac{1}{5} \left( \dfrac{10x^3 - 9x^2 - 8x + 11}{x - \tfrac{2}{5}} \right) \\ &= \frac{1}{5} \left( 10x^2 - 5x - 10 + \frac{7}{x - \tfrac{2}{5}} \right) & \text{from synthetic division above} \\ &= 2x^2 - x - 2 + \frac{7}{5x - 2} \\ \end{align*}
            $$

            In either method, the quotient is $2x^2 - x - 2$, the remainder is $7$, and

            $$
            \dfrac{10x^3 - 9x^2 - 8x + 11}{5x - 2} = 2x^2 - x - 2 + \dfrac{7}{5x - 2}, x \neq \frac{5}{2}
            $$

        c.  Ordering terms and assigning placeholders, $P(x) = -x^3 + 0x^2 + 3x + 2$. Performing long division,

            |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   | $-x^2$ | $-$ | $2x$ | $-$ | $1$ |
            | $x - 2$ |   | $-x^3$ | $+$ | $0x^2$ | $+$ | $3x$ | $+$ | $2$ |
            |   | $-$ | $(-x^3$ | $+$ | $2x^2)$ |   |   |   |   |
            |   |   |   |   | $-2x^2$ | $+$ | $3x$ |   |   |
            |   |   |   | $-$ | $(-2x^2$ | $+$ | $4x)$ |   |   |
            |   |   |   |   |   |   | $-x$ | $+$ | $2$ |
            |   |   |   |   |   | $-$ | $(-x$ | $+$ | $2)$ |
            |   |   |   |   |   |   |   |   | $0$ |

            Thus the quotient is $-x^2 - 2x - 1$, the remainder is $0$, and

            $$
            \dfrac{3x + 2 - x^3}{x - 2} = -x^2 - 2x - 1, x \neq 2
            $$

        d.  Assigning placeholders, $P(x) = x^4 + 0x^3 - 2x^2 + 0x + 12$.

            Performing long division,

            |   |   |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   | $x^3$ | $+$ | $4x^2$ | $+$ | $14x$ | $+$ | $56$ |
            | $x - 4$ |   | $x^4$ | $+$ | $0x^3$ | $-$ | $2x^2$ | $+$ | $0x$ | $+$ | $12$ |
            |   | $-$ | $(x^4$ | $-$ | $4x^3)$ |   |   |   |   |   |   |
            |   |   |   |   | $4x^3$ | $-$ | $2x^2$ |   |   |   |   |
            |   |   |   | $-$ | $(4x^3$ | $-$ | $16x^2)$ |   |   |   |   |
            |   |   |   |   |   |   | $14x^2$ | $+$ | $0x$ |   |   |
            |   |   |   |   |   | $-$ | $(14x^2$ | $-$ | $56x)$ |   |   |
            |   |   |   |   |   |   |   |   | $56x$ | $+$ | $12$ |
            |   |   |   |   |   |   |   | $-$ | $(56x$ | $-$ | $224)$ |
            |   |   |   |   |   |   |   |   |   |   | $236$ |

            Alternatively, by performing synthetic division (since the divisor is of the form $x - n$),

            |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- |
            | $4$ | $1$ | $0$ | $2$ | $0$ | $12$ |
            |   |   | $4$ | $16$ | $56$ | $224$ |
            |   | $1$ | $4$ | $14$ | $56$ | $236$ |

            Therefore the quotient is $x^3 + 4x^2 + 14x + 56$, the remainder is $236$, and

            $$
            \dfrac{x^4 - 2x^2 + 12}{x - 4} = x^3 + 4x^2 + 14x + 56 + \dfrac{236}{x - 4}, x \neq 4
            $$

        e.  Performing long division,

            |   |   |   |   |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   |   |   | $x^3$ | $+$ | $0x^2$ | $-$ | $4x$ | $+$ | $5$ |
            | $x^2 - 2x - 3$ |   | $x^5$ | $-$ | $2x^4$ | $-$ | $7x^3$ | $+$ | $13x^2$ | $+$ | $2x$ | $-$ | $18$ |
            |   | $-$ | $(x^5$ | $-$ | $2x^4$ | $-$ | $3x^3)$ |   |   |   |   |   |   |
            |   |   |   |   |   |   | $-4x^3$ | $+$ | $13x^2$ | $+$ | $2x$ |   |   |
            |   |   |   |   |   | $-$ | $(-4x^3$ | $+$ | $8x^2$ | $+$ | $12x)$ |   |   |
            |   |   |   |   |   |   |   |   | $5x^2$ | $-$ | $10x$ | $-$ | $18$ |
            |   |   |   |   |   |   |   | $-$ | $(5x^2$ | $-$ | $10x$ | $-$ | $15)$ |
            |   |   |   |   |   |   |   |   |   |   |   |   | $-3$ |

            Therefore the quotient is $x^3 - 4x + 5$, the remainder is $-3$, and

            $$
            \dfrac{x^5 - 2x^4 - 7x^3 + 13x^2 + 2x - 18}{x^2 - 2x - 3} = x^3 - 4x + 5 + \dfrac{-3}{x^2 - 2x - 3}, x \neq -1, 3
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   | $x^2$ | $+$ | $bx$ | $+$ | $c$ |
            | $x + a$ |   | $x^3$ | $+$ | $(a + b)x^2$ | $+$ | $(ab + c)x$ | $+$ | $ac$ |
            |   | $-$ | $(x^3$ | $+$ | $ax^2)$ |   |   |   |   |
            |   |   |   |   | $bx^2$ | $+$ | $(ab + c)x$ |   |   |
            |   |   |   | $-$ | $(bx^2$ | $+$ | $abx)$ |   |   |
            |   |   |   |   |   |   | $cx$ | $+$ | $ac$ |
            |   |   |   |   |   | $-$ | $(cx$ | $+$ | $ac)$ |
            |   |   |   |   |   |   |   |   | $0$ |

            Alternatively, by performing synthetic division with $n = -a$,

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $-a$ | $1$ | $a + b$ | $ab + c$ | $ac$ |
            |   |   | $-a$ | $-ab$ | $-ac$ |
            |   | $1$ | $b$ | $c$ | $0$ |

            Thus the quotient is $x^2 + bx + c$, the remainder is $0$, and

            $$
            f(x) = (x + a)(x^2 + bx + c)
            $$

        b.  From part a), answers will be of the form $f(x) = x^3 + (a + b)x^2 + (ab + c)x + ac$ where $d(x) = x + a$ is a factor. If the factor is $x - 2$, then $a = -2$; choosing $b = 1$ and $c = 3$, $f(x) = x^3 - x^2 + x - 6$.

            Verifying,

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $2$ | $1$ | $-1$ | $1$ | $-6$ |
            |   |   | $2$ | $2$ | $6$ |
            |   | $1$ | $1$ | $3$ | $0$ |

            The remainder is $0$ so $f(x) = x^3 - x^2 + x - 6 = (x - 2)(x^2 + x + 3)$ has a factor of $x - 2$.

    5.  There is no solution provided for this question.

    6.  The general expression for the dividend $P(x)$ in terms of the quotient, $q(x)$, the divisor $d(x)$, and the remainder $r(x)$ is

        $$
        P(x) = q(x)d(x) + r(x)
        $$

        Thus,

        $$
        \begin{align*} P(x) &= (3x^2 - 5x + 4)(x + 3) - 10 \\ &= 3x^3 - 5x^2 + 4x + 9x^2 - 15x + 12 - 10 \\ &= 3x^3 + 4x^2 - 11x + 2 \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  The formula for the volume of a cylinder is $V = \pi r^2 h$ where $r$ is the radius and $h$ is the height.

        The radius is given as $x + 3$, and $V = \pi x^3 + 4\pi x^2 - 3\pi x - 18 \pi$. Substituting the expression for $r$ into $V = \pi r^2 h$:

        $$
        \begin{align*} \pi (x + 3)^2 h &= \pi x^3 + 4\pi x^2 - 3\pi x - 18\pi \\ (x + 3)^2 h &= x^3 + 4x^2 - 3x - 18 \\ h &= \dfrac{x^3 + 4x^2 - 3x - 18}{(x + 3)^2} \\ h &= \dfrac{x^3 + 4x^2 - 3x - 18}{x^2 + 6x + 9} \end{align*}
        $$

        Dividing,

        |   |   |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        |   |   |   |   |   |   | $x$ | $-$ | $2$ |
        | $x^2 + 6x + 9$ |   | $x^3$ | $+$ | $4x^2$ | $-$ | $3x$ | $-$ | $18$ |
        |   | $-$ | $(x^3$ | $+$ | $6x^2$ | $+$ | $9x)$ |   |   |
        |   |   |   |   | $-2x^2$ | $-$ | $12x$ | $-$ | $18$ |
        |   |   |   | $-$ | $(-2x^2$ | $-$ | $12x$ | $-$ | $18)$ |
        |   |   |   |   |   |   |   |   | $0$ |

        Hence the height is $(x - 2) \text{ cm}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  The division statement for integers is

            $$
            \frac{n}{d} = q + \frac{r}{d}
            $$

            where $n$ is the integer divident, $d$ is the divisor, $q$ is the quotient, and $r$ is the remainder such that $0 \leq r \lt d$ and $d, q, r \in \mathbb{Z}$.

            From the question,

            $$
            \begin{align*} \frac{n}{7} &= q + \frac{3}{7} \\ \end{align*}
            $$

            where $q$ is the quotient of the division, $d = 7$, and $r = 3$. Then

            $$
            \begin{align*} \frac{4n}{7} &= 4q + \frac{12}{7} \\ \frac{4n}{7} &= 4q + 1 + \frac{5}{7} & \text{ so that } r \lt d \\ \frac{4n}{7} &= (4q + 1) + \frac{5}{7} \\ \frac{4n}{7} &= u + \frac{5}{7} \end{align*}
            $$

            where $u = 4q + 1$ is the quotient, $u \in \mathbb{Z}$. Therefore the remainder is $5$.

        b.  We can express the statement mathematically as

            $$
            \begin{align*} \frac{P(x)}{x + 1} &= q(x) + \frac{3}{x + 1} \\ \end{align*}
            $$

            where $q(x)$ is the quotient of the division, of degree one less than $P(x)$. Then

            $$
            \begin{align*} \frac{xP(x)}{x + 1} &= xq(x) + \frac{(3x + 3) - 3}{x + 1} \\ &= xq(x) + 3 + \frac{-3}{x + 1} \\ &= (xq(x) + 3) + \frac{-3}{x + 1} \\ &= u(x) + \frac{-3}{x + 1} \end{align*}
            $$

            where $u(x) = xq(x) + 3$ is the quotient, of degree one less than $xP(x)$ since $q(x)$ is of degree one less than $P(x)$. Therefore the remainder of the division is $-3$.

    11. Let $f(x) = x^n - 1$. Divide $f(x)$ by $(x - 1)$ using long division gives

        <table> <tbody> <tr> <td> </td> <td> </td> <td> </td> <td>&#92;(x^{n-1}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(x^{n-2}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(x^{n-3}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(&#92;cdots&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(x&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td>&#92;(x - 1&#92;)</td> <td>&#92;(x^n&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(0x^{n - 1}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(0x^{n - 2}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(0x^{n - 3}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(&#92;cdots&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(0x&#92;)</td> <td>&#92;(-&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td>&#92;(-&#92;)</td> <td>&#92;((x^n&#92;)</td> <td>&#92;(-&#92;)</td> <td>&#92;(x^{n-1} )&#92;)</td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td>&#92;(x^{n - 1}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(0x^{n - 2}&#92;)</td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <td> </td> <td> </td> <td>&#92;(-&#92;)</td> <td>&#92;((x^{n - 1}&#92;)</td> <td>&#92;(-&#92;)</td> <td>&#92;(x^{n - 2} )&#92;)</td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td>&#92;(x^{n - 2}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(0x^{n - 3}&#92;)</td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td> </td> <td>&#92;(-&#92;)</td> <td>&#92;((x^{n - 2}&#92;)</td> <td>&#92;(-&#92;)</td> <td>&#92;(x^{n - 3})&#92;)</td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td>&#92;(x^{n - 3}&#92;)</td> <td>&#92;(+&#92;)</td> <td>&#92;(&#92;cdots&#92;)</td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td>&#92;(&#92;ddots&#92;)</td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td>&#92;(x&#92;)</td> <td>&#92;(-&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td>&#92;(-&#92;)</td> <td>&#92;((x&#92;)</td> <td>&#92;(-&#92;)</td> <td>&#92;(1)&#92;)</td> </tr> <tr> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td>&#92;(0&#92;)</td> </tr> </tbody> </table>

        Therefore,

        $$
        f(x) = x^n - 1 = (x - 1)(x^{n-1} + x^{n-2} + \cdots + x + 1)
        $$

        Substitute $x = 2$ to obtain

        $$
        \begin{align*} f(2) &= (2 - 1)(2^{n-1} + 2^{n-2} + \cdots + 2 + 1) \\ 2^n - 1 &= (1)(2^{n-1} + 2^{n-2} + \cdots + 2 + 1) \\ 2^n - 1 &= 2^{n-1} + 2^{n-2} + \cdots + 2 + 2^0 \end{align*}
        $$
