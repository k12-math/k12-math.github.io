---
title: "Lesson 6: Modelling With Exponential Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/164/assignments/1260"
course: "Exponential and Trigonometric Functions"
---

# Lesson 6: Modelling With Exponential Functions

## Let's Start Thinking

!!! info ""

    A mathematical model is a description of the behaviour of a system in terms of mathematical structures such as equations, graphs, and diagrams.

This description should be consistent with known properties of the system and should also be able to predict unknown properties of the system.

For example, meteorologists develop mathematical models based on observations like temperature, humidity, wind velocity, and air pressure at various locations to be able to forecast weather conditions.

[:material-image-outline: Figure: Aerial view of clouds at sunrise (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-06/ET1-06-P1/clouds-sunrise.jpg){ .figure-link }

<small>Source: Clouds - ansonmiao/E+/Getty Images</small>

Similarly, physicists develop models based on astronomical observations so as to be able to describe the evolution of the universe.

[:material-image-outline: Figure: The Great Orion Nebula (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-06/ET1-06-P1/orion-nebula.jpg){ .figure-link }

<small>Source: Nebula - Manfred\_Konrad/E+/Getty Images</small>

In this lesson, we will show how to develop mathematical models, specifically to describe exponential processes using transformed exponential functions.

!!! abstract "Lesson goals"

    <!-- -->

    -   Given a description of an exponential process, determine an appropriate form for a transformed exponential function which models this process.
    -   Fix the base and parameters of a transformed exponential function so as to accurately describe an exponential process.

### Try This

A skydiver steps out of a plane at time $t = 0$ and accelerates from rest downwards due to gravity. Air resistance limits the maximum downward speed that they can achieve to $200$ km/h. We call this their "terminal velocity." The magnitude of the difference between their downward speed and terminal velocity halves every $5$ seconds. Find a transformed exponential function which models the velocity of the skydiver as a function of time.

## Modelling Simple Exponential Processes

### Modelling Earth's Population

In 2015, the human population of Earth (UNdata, 2019) was approximately $7.4$ billion and increasing at a rate such that the population would double roughly every $60$ years.

Let's suppose we wanted to find an equation to describe the population, $P$, as a function of time, $t$. How might we do this?

First, we must determine the *type* of function.

As this lesson is a lesson in modelling with exponential functions, we expect that the function is some sort of exponential. But how would we determine this based only on the information given above?

!!! info ""

    Recall

    If every change in an independent variable by a fixed amount multiplies the dependent variable by the same constant factor, then the dependent variable is an exponential function of the independent variable.

This property is conveyed by the statement "the population would **double** roughly every $60$ years" indicates that $P(t)$ must be an exponential function.

#### References

UNdata\. (2019). \[Population, Surface Area and Density\]. Retrieved from http://data.un.org/.

### Changing Base

Since $P(t)$ is an exponential function, we can write it in the form

$$
P(t) = a \cdot c^t
$$

We will measure population in billions and have $t = 0$ correspond to the year 2015.

Unfortunately in this form, it is not obvious what value the base should take. What value should the base, $c$, take with this form of $P(t)$?

Choosing $c = 2$, because we are told that the population doubles every $60$ years, would mean we need to measure time in $60$ year increments so that a change in the time variable by $1$ increment would correspond to a doubling of the population. Measuring time in $60$ year increments is not ideal.

However, we learned the following in the previous lesson:

!!! info ""

    Recall

    We can represent an exponential function of this form in any valid base by including a multiplicative factor in the exponent.

In other words, we can choose any base we want for $P(t)$ if we write it in the form

$$
P(t) = a \cdot c^{bt}
$$

### Fixing the Exponential Term

Now that we have flexibility in how we choose our base and we know that the population *doubles* every $60$ years, let's take the base to be equal to $2$. Our function now looks like

$$
P(t) = a \cdot (2)^{bt}
$$

With the base chosen, we can now determine the value of the parameter $b$.

To do so, we note that the exponential term, $2^{bt}$, must be exactly equal to $2$ when $60$ years have elapsed (i.e., when $t=60$). Algebraically, this gives the following condition:

$$
2^{b\cdot60} = 2
$$

Noting that on the right-hand side of the equation $2 = 2^1$, we can compare exponents to get this simplified condition that

$b \cdot 60 = 1$

Dividing both sides by $60$, this gives

$$
b \cdot 60 = 1 \quad\implies \quad b = \frac{1}{60}
$$

Updating our function to reflect this, we have

$$
P(t) = a \cdot (2)^{\frac{t}{60}}
$$

### Arriving at a Model

All that remains now is to fix the parameter $a$. To determine the parameter $a$, we recall that our time variable is defined such that $t=0$ corresponds to the year 2015 and the population in 2015 was $7.4$ billion.

Since the initial value of $P(t)$ is equal to the parameter $a$, it follows that

$P(0) = a\cdot (2)^{0} = a = 7.4$

We have now fixed all of the parameters in our model and have the following equation to describe the population $t$ years after the year 2015:

$P(t) = 7.4 \cdot (2)^{\frac{t}{60}}$

Using this model, we could now estimate the population in any year.

For example, suppose we wanted to know what the population would be in the year 2045. Then we would compute $P(30)$, since 2045 is $30$ years after 2015. Doing so, we find that

$$
P(30) = 7.4 \cdot (2)^{\frac{30}{60}} \approx 10.5
$$

Remember, our model measures population in billions so this predicts that there would be roughly $10.5$ billion people on Earth in the year 2045.

### Alternative Models

The population can be modelled by the function

$$
P(t) = 7.4 \cdot (2)^{\frac{t}{60}}
$$

So we have a function which models the human population. But it is important to realize that this is not the only function that models human population.

Let's look at a few alternative models we could have derived had our setup been a little bit different.

<!-- -->

-   First, suppose that instead of measuring population in billions of humans, we measured population in millions of humans. The initial value, $7.4$, would become $7400$.
-   Alternatively, we could have shown that the population doubling every $60$ years is equivalent to an increase each year by roughly $1.16\%$. This would allow us to keep the exponent of the exponential function as just $t$, but the base would become $1.0116$.
-   Another way that we could have set up our model differently would have been to define the time variable so that it is equal to the corresponding year so that, for example, $t$ equal to $2015$ would correspond to the year 2015. This would have the effect of changing the $t$ in the exponent to a $t-2015$.
-   Finally, suppose we had made all of these changes. In that case, the function we would use to model the population would look like $P(t) = 7400 \cdot (1.0116)^{t-2015}$.

We can summarize these alternative models in the following table:

| Change in set up of model | Modified model |
| --- | --- |
| Measure population in millions of humans. | $P(t) = 7400 \cdot (2)^{\frac{t}{60}}$ |
| Show doubling every $60$ years is equivalent to an increase each year by roughly $1.16\%$. | $P(t) = 7.4 \cdot (1.0116)^t$ |
| Time variable equal to year. | $P(t) = 7.4 \cdot (2)^{\frac{t-2015}{60}}$ |
| All of the above changes. | $P(t) = 7400 \cdot (1.0116)^{t-2015}$ |

All of these models are equally valid. This reflects the following important idea:

!!! info ""

    There are many ways to model the behaviour of a given system.

### Relating Model Parameters and Transformations

Observe that our original model and all of those in the previous table take the form

$$
P(t) = a \cdot c^{b(t-h)} + k
$$

This is the general equation for a transformed exponential function with base $c$.

For our models, the values of the base and transformation parameters depended on how we set up our model.

<!-- -->

-   The vertical stretch parameter, $a$, depended on the units in which we chose to measure population, in billions or millions.
-   The horizontal stretch parameter, $b$, depended on our choice of base and the units of time, in years or in decades.
-   The horizontal translation parameter, $h$, depended on how our time variable related to a given year. Should $t=0$ or $t=2015$ correspond to the year 2015?

There were no reflections and there was no vertical translation in our population model. But we'll look at some models later where these do arise.

The takeaway from these observations is the following.

!!! info ""

    Exponential processes can be modelled using the general equation for a transformed exponential function with base $c$. That is,

    $$
    f(x) = a \cdot c^{b(x-h)}+k
    $$

### Modelling Without Translations

It is important to note that this general equation includes parameters that may not be needed to model a given exponential process. It is helpful to compare a graph of the data your model must represent to the graph of a basic exponential curve of the form $y = c^x$ to determine the precise form that your model should take.

For example, consider a graph of Earth's population versus time. We expect it to undergo exponential growth leading up to and after the year 2015. The following graph depicts this with $t=0$ corresponding to the year 2015.

![The exponential curve corresponding to the population model developed passes through the points (0, 7.4) and (60, 14.8).](../../../assets/cemc/exponential-and-trigonometric-functions/257b1d09-basic-exponential-curve-01.svg)

To go from a basic exponential curve to this one, we need both horizontal and vertical stretches, but we do not need any reflections or translations.

![Another exponential curve is added. This is a basic exponential curve with base 2, which passes through the point (0,1).](../../../assets/cemc/exponential-and-trigonometric-functions/2e259773-basic-exponential-curve-02.svg)

From the graph, we expect that we should be able to model population growth with a function of the form

$$
P(t) = a \cdot c^{bt}
$$

This is just as we did previously.

Let's look at some more processes that can be modelled using transformed exponential functions of the form

$$
f(x) = a \cdot c^{bx}
$$

### Example 1

!!! info ""

    A cup of coffee whose temperature is initially $60^{\circ}$C (degrees Celsius) is left outdoors on a day when the outside temperature is $0^{\circ}$C. The temperature halves every $10$ minutes. Find a function which describes the temperature of the coffee as a function of time.

??? success "Solution"

    Let $T$ be the temperature measured in degrees Celsius after $t$ minutes have elapsed.

    We are given the initial temperature.

    $$
    T(0) = 60
    $$

    The question also states that the temperature halves every $10$ minutes. This allows us to work out the temperature after intervals of $10$ minutes (e.g., $T(10) = 30$) and it also tells us that the temperature of the coffee is decaying exponentially with time.

    Intuitively, we also know that the coffee will cool towards but not below the outside temperature of $0^{\circ}$C.

    **Step 1: Determine Form of Function for Model**

    These observations are sufficient to sketch the temperature of the coffee versus time.

    ![An exponential curve begins at (0, 60) and passes the point (10,30) and decays over time. There is a horizontal asymptote at 0 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/971d4da6-coffee-cooling.svg)

    From the graph, we can infer the following:

    <!-- -->

    -   The temperature of the coffee decays exponentially.
    -   Our model should not include a vertical translation because the curve has a horizontal asymptote at $T = 0^{\circ}$C.
    -   If we choose $t = 0$ to correspond to the instant that the temperature of the coffee is $60^{\circ}$C, then we do not need to include a horizontal translation.

    Since we do not need to include translations, we should be able to model the temperature of the coffee relative to time elapsed with an exponential function of the form

    $$
    T(t) = a \cdot c^{bt}
    $$

    **Step 2: Choose Base and Determine Model Parameters**

    Let's determine the vertical stretch parameter, $a$, first.

    By choosing $t = 0$ to correspond to the instant that the temperature is $60^{\circ}$C, we have

    $$
    T(0) = a \cdot c^{0} = a = 60
    $$

    Now, let's determine the base, $c$, and horizontal stretch parameter, $b$.

    !!! info ""

        Recall

        Changing the base of an exponential function results in a change in the horizontal stretch parameter and vice versa.

    This means we are free to pick any value we like for either the base, $c$, or the horizontal stretch parameter, $b$. The question states that the temperature *halves* every $10$ minutes so let's choose the base to be equal to $\dfrac{1}{2}$.

    $$
    T(t) = 60 \cdot \left(\frac{1}{2}\right)^{bt}
    $$

    The parameter $b$ can now be determined by noting that the temperature should drop to half of its initial value after $10$ minutes. That is, $T(10) = 30$.

    $$
    T(10) = 60 \cdot \left(\frac{1}{2}\right)^{b \cdot 10} = 30
    $$

    Dividing both sides by $60$ gives

    $$
    \left(\frac{1}{2}\right)^{b \cdot 10} = \frac{1}{2}
    $$

    In order to satisfy this equation, we need

    $$
    b \cdot 10 = 1 \quad \implies \quad b = \frac{1}{10}
    $$

    Therefore, the temperature of the coffee in relation to time can be modelled by the function

    $$
    T(t) = 60 \cdot \left(\frac{1}{2}\right)^{\frac{t}{10}}
    $$

    The domain of this function is $t \geq 0$.

    Remember, this is not the only way to model the temperature as a function of time. For example, we could have used a base of $2$ along with a reflection in the $T$-axis. This would introduce a negative sign in the exponent and the resulting function would be

    $$
    T(t) = 60 \cdot (2)^{-\frac{t}{10}}
    $$

    Can you come up with another model that describes the temperature of the coffee as a function of time?

### Check Your Understanding 1

#### Question

A Petri dish initially contains $5$ thousand bacteria. The number of bacteria triples every $6$ hours. Find an exponential funciton, $N(t)$, modelling the number of bacteria in the Petri dish in relation to time. For your model, measure time in hours and count the bacteria in thousands.

Use exact values, not decimal approximations.

??? success "Answer"

    $N(t)=5 \cdot (3)^{\frac{t}{6}}$

    **Feedback**

    The number of bacteria triples every $6$ hours. This indicates that we are dealing with exponential growth. We should be able to model this growth using an exponential function which includes horizontal and vertical stretch transformation parameters.

    $N(t)=a \cdot c^{bt}$

    Keeping in mind that we are counting in thousands, the statement that there are initially $5$ thousand bacteria gives

    $N(0)=a \cdot c^0 = a = 5$

    We take the base of our exponential funtion to be $3$ since the statement of the question gives us a time frame in which the number of bacteria *triples*. Furthermore, since this time frame is equal to $6$ hours, then the exponential term $c^{bt}$ must be equal to $3$ when $t=6$.

    With $c=3$, this gives

    $3^{6\cdot b}=3 \quad \implies \quad b= \dfrac{1}{6}$

    Therefore, the number of bacteria in thousands in relation to time in hours can be modelled by the exponential function

    $N(t)=5 \cdot (3)^{\frac{t}{6}}$

## Modelling Exponentially Decaying Differences

### Newton's Law of Cooling

Earlier in the lesson, we looked at an example involving a hot cup of coffee that had been left outdoors on a cool day. The initial temperature of the coffee was $60^{\circ}$C. The outdoor surrounding temperature was $0^{\circ}$C.

![An exponential curve depicting the temperature of a cup of coffee. The initial temperature is 60 degrees Celsius. The temperature declines toward the environmental temperature of 0 degrees Celsius which is also the horizontal asymptote.The temperature change halves every ten minutes.](../../../assets/cemc/exponential-and-trigonometric-functions/1e40b8f1-coffee-cooling-to-zero-01.svg)

Knowing that the temperature halved every $10$ minutes, we were able to show that the temperature of the coffee in relation to time could be modelled by an exponential function.

Specifically, the temperature as a function of time was equal to

$$
T(t) = 60 \cdot \left(\frac{1}{2}\right)^{\frac{t}{10}}
$$

How would this model change if the same cup of coffee is left indoors in a room whose temperature is $20^{\circ}$C?

!!! info ""

    Newton's Law of Cooling

    The magnitude of the *difference* between the temperature of an object and the temperature of its surroundings decays exponentially.

Observe that our first model is consistent with this law because the $60^{\circ}$C difference between the temperature of the coffee and the outside temperature decays exponentially to zero. This is depicted on the graph by the vertical arrows between the coffee and its surroundings which halves every $10$ minutes.

![Vertical arrows at 0, 10, 20, 30, and 40 minutes show the distance between 0 degrees and the exponential function. At 0 minutes the height is 60 degrees, 10 is 30, 20 is 15, 30 is 7.5, and 70 is 3.75.](../../../assets/cemc/exponential-and-trigonometric-functions/03e8a41b-coffee-cooling-to-zero-06.svg)

By Newton's Law of Cooling, if the $60^{\circ}$C coffee is left in a $20^{\circ}$C room, it would be the $40^{\circ}$ difference between the temperature of the coffee and the inside temperature that decays exponentially to zero.

![An exponential curve depicting the temperature of a cup of coffee. The initial temperature is 60 degrees Celsius. The temperature declines toward the environmental temperature of 20 degrees Celsius. The temperature change halves every ten minutes.](../../../assets/cemc/exponential-and-trigonometric-functions/5f488712-coffee-cooling-to-twenty-06.svg)

From the graph depicting this process, we observed that when the coffee is left indoors, its temperature cannot be described by a function of the form $T(t)=a\cdot c^{bt}$. That is,

$$
T(t) \neq a \cdot c^{bt}
$$

This is because this temperature curve has a horizontal asymptote at $T = 20^{\circ}$C.

![](../../../assets/cemc/exponential-and-trigonometric-functions/486fbe3f-coffee-cooling-to-twenty-07.svg)

In order to account for the vertical translation of the horizontal asymptote, we must include a vertical translation with the exponential function that we are using to model the temperature.

In other words, we need a transformed exponential function of the form

$$
T(t) = a \cdot c^{bt} + k
$$

Now that we know what form of function we need, let's solve this problem.

### Example 2

!!! info ""

    A cup of coffee whose temperature is initially $60^{\circ}$C is left in a room whose temperature is $20^{\circ}$C.\
    The temperature of the coffee halves every $10$ minutes. Find a function which models the temperature of the coffee as a function of time.

??? success "Solution"

    Let $t$ denote time (measured in minutes) and $T$ denote the corresponding temperature of the coffee (measured in $^{\circ}$C).

    By the previous argument based on Newton's law of cooling, the temperature should be described by a function of the form

    $$
    T(t) = a \cdot c^{bt} + k
    $$

    Moreover, we know that the vertical translation parameter $k$ must be equal to the amount by which we have to translate the horizontal asymptote if we were to start with the temperature curve for a cup of coffee cooling to $0^{\circ}$C. More simply stated, the vertical translation parameter, $k$, is equal to the surrounding room temperature.

    $k = 20$

    Next, we solve for the vertical stretch parameter, $a$, using the initial condition, $T(0) = 60$.

    Our function gives

    $T(0) = a \cdot c^{0} + 20$

    If this must be equal to $60$, then

    $T(0) = a \cdot c^{0} + 20 = a + 20 = 60 \quad \implies \quad a = 40$

    Observe that with a vertical translation, $a$ is no longer the initial value of the function. This is also true in the presence of a horizontal translation.

    $$
    T(t) = 40 \cdot c^{bt} + 20
    $$

    Instead, $a$ is equal to the initial temperature difference between the coffee and the room.

    It makes sense that this difference of $40^{\circ}$C would appear as the coefficient of the exponential term in our model because it is this difference that decays exponentially according to Newton's law of cooling.

    Finally, we need to determine a base, $c$, and a value for the horizontal stretch parameter, $b$. Remember that we are free to choose a value for one of these constants.

    $$
    T(t) = 40 \cdot c^{bt} + 20
    $$

    Let's set the base to be equal to $\dfrac{1}{2}$ and solve for $b$ because the question gives a time frame in which the temperature difference *halves*.

    Note that the exponential term, $\left(\dfrac{1}{2}\right)^{bt}$ , must give a factor of exactly $\dfrac{1}{2}$ after $10$ minutes. In other words,

    $$
    \left(\frac{1}{2}\right)^{b \cdot 10} = \frac{1}{2}
    $$

    In order to satisfy this condition, we need

    $$
    b = \frac{1}{10}
    $$

    We have now fixed all of the parameters in our function.

    Therefore, the temperature of the coffee can be modelled by the transformed exponential function

    $$
    T(t) = 40 \cdot \left(\frac{1}{2}\right)^{\frac{t}{10}} + 20
    $$

### Cooling Versus Heating

Newton's law of cooling, which states that the magnitude of the difference between the temperature of an object and the temperature of its surroundings decays exponentially, also applies to objects that are heating up.

For example, suppose a $5^{\circ}$C glass of water is left in a $20^{\circ}$C room. The magnitude of the difference between the temperature of the water, $T(t)$, and the surrounding room temperature, $T_s$, is initially $15^{\circ}$C.

According to Newton's law of cooling, this $15^\circ$ difference decays exponentially as is depicted in the following graph.

![A decaying exponential function represents the absolute difference between starting temperature and current temperature as a glass of water warms to room temperature. The function starts at 15 degrees and cools exponentially toward the horizontal asymptote 0 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/f26dad85-water-warming-absolute.svg)

From this graph, we can generate a second graph that depicts the actual temperature of the water in relation to time.

![An increasing exponential function represents the current temperature of a glass of water as it warms to room temperature. The function starts at 5 degrees and warms exponentially toward the horizontal asymptote 20 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/837bb631-water-warming-relative.svg)

Observe that the temperature curve is an exponentially decaying curve that has undergone a reflection in the time axis and a vertical translation.

This means that for heating we can still model temperature with a function of the form

$$
T(t) = a \cdot c^{bt} + k
$$

### Exponentially Decaying Differences

Based on our study of Newton's law of cooling, we can infer the following:

!!! info ""

    Any process where the magnitude of the difference between a variable, $f$, and a fixed value, $k$, is decaying exponentially can be modelled using a function of the form

    $$
    f(x) = a \cdot c^{bx} + k
    $$

Let's revisit our Try This problem to see another example of a process involving an exponentially decaying difference.

### Try This Revisited

!!! info ""

    A skydiver steps out of a plane at time $t = 0$ and accelerates from rest downwards due to gravity. Air resistance limits the maximum downward speed that they can achieve to $200$ km/h. We call this their "terminal velocity". The magnitude of the difference between their downward speed and terminal velocity halves every $5$ seconds. Find a transformed exponential function which models the velocity of the skydiver as a function of time.

??? success "Solution"

    Let $v(t)$ denote the velocity of the skydiver (with the downward direction being positive) measured in kilometres per hour at time $t$ measured in seconds. Also, let $v_t$ denote the terminal velocity of $200$ km/h.

    **Step 1: Determine the Form of $v(t)$**

    To begin, let's generate a table of values. We determine the velocity of the skydiver at each step by using the fact that the difference between terminal velocity and the skydiver halves every five seconds.

    | $t$ | $v_t$ | $v_t - v(t)$ | $v(t)$ |
    | --- | --- | --- | --- |
    | $0$ | $200$ | $200$ | $0$ |
    | $5$ | $200$ | $100$ | $100$ |
    | $10$ | $200$ | $50$ | $150$ |
    | $15$ | $200$ | $25$ | $175$ |

    Using these values we can sketch the velocity-time curve.

    ![An exponential curve starts at (0,0) and rises to the right, concave down. It approaches a horizontal asymptote at y=200. Vertical arrows between the function and asymptote are drawn to show that the velocity is halved.](../../../assets/cemc/exponential-and-trigonometric-functions/cbf6f76f-terminal-velocity.svg)

    The vertical arrows depict the magnitude of the difference between the velocity of the skydiver and terminal velocity. Observe that the lengths of these arrows halve every $5$ seconds as described in the question.

    The velocity curve has the same behaviour as that of a cold glass of water warming up to room temperature. In particular, it appears to be an exponentially decaying curve that has been reflected in the $t$-axis and vertically translated up. As such, we should be able to model the velocity of a skydiver using a transformed exponential function of the form

    $$
    v(t) = a\cdot c^{bt} + k
    $$

    **Step 2: Determine the Parameters in $v(t)$**

    The vertical translation parameter, $k$, corresponds to the location of the horizontal asymptote which is just the terminal velocity.

    $$
    k = v_t = 200
    $$

    Using the initial condition $v(0) = 0$, we find

    $$
    v(0) = a \cdot c^0 + 200 = 0 \quad \implies \quad a = -200
    $$

    The negative value of $a$ agrees with our observation that the velocity curve is related to a basic exponential curve by a reflection in the $t$-axis (among other transformations).

    Next, we take $c = \dfrac{1}{2}$ since the exponential term *halves* the magnitude of the difference between the velocity of the skydiver and terminal velocity every $5$ seconds. The corresponding value of $b$ can be determined by using the fact that the velocity at $t = 5$ will be equal to $100$ km/h as in our table of values above.

    $$
    v(5) = -200\cdot\left(\dfrac{1}{2}\right)^{b \cdot 5} +200= 100 \quad \implies \quad \left(\frac{1}{2}\right)^{b\cdot 5} = \frac{1}{2}
    $$

    In order to satisfy this condition, we require

    $$
    b = \dfrac{1}{5}
    $$

    Therefore, the velocity of the skydiver in relation to time can be modelled by the function

    $$
    v(t) = -200 \cdot \left(\frac{1}{2}\right)^{\frac{t}{5}} + 200
    $$

### Check Your Understanding 2

#### Question

An empty capacitor is able to store a maximum charge of $10$ millicoulombs. It is connected at $t=0$ to a circuit to begin charging. The magnitude of the difference between its charge and the maximum charge that it can store halves every $3$ milliseconds. Find a transformed exponential function, $Q(t)$, that models the charge stored in the capacitor (measured in millicoulombs) in relation to time (measured in milliseconds).

Use exact values, not decimal approximations.

??? success "Answer"

    $Q(t)=-10 \cdot \left(\dfrac{1}{2} \right)^{\frac{t}{3}} +10$ millicoulombs

    **Feedback**

    We are told that the magnitude of the difference between the stored charge and the maximum charge halves every $3$ milliseconds. This means that we should be able to model the charge stored in the capacitor using a function of the form

    $Q(t) = a \cdot c^{bt} + k$

    The vertical translation parameter, $k$, will be equal to the maximum charge.

    $k=10$

    The initial condition, $Q(0)=0$, gives us

    $Q(0)=a \cdot c^0 +10 = a +10 = 0 \quad \implies \quad a = -10$

    Since the magnitude of the difference between the stored charge and maximum charge is initially $10$ millicoulombs, then after $3$ milliseconds the difference will be half this value or $5$ millicoulombs. Using this fact, and choosing the base to be equal to $\dfrac{1}{2}$, we can solve for $b$.

    $\begin{aligned} Q(3) = -10 \cdot \left( \dfrac{1}{2} \right)^{b \cdot 3} +10 = 7 \quad &\implies \quad \left( \dfrac{1}{2} \right)^{b \cdot 3} = \dfrac{1}{2} \\ &\implies \quad b=\dfrac{1}{3} \end{aligned}$

    Therefore, we can model the charge stored by the capacitor with the function

    $Q(t)=-10 \cdot \left(\dfrac{1}{2} \right)^{\frac{t}{3}} +10$

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   Exponential processes can be modelled using the general equation for a transformed exponential function:

        $$
        f(x) = a \cdot c^{b(x-h)}+k
        $$

        <!-- -->

        -   If desirable, the independent variable $x$ can be defined so that the horizontal translation parameter, $h$, is equal to zero.
        -   One of either the base, $c$, or the horizontal stretch parameter, $b$, can be freely chosen.
        -   A vertical translation is needed if the graph of $y = f(x)$ has a horizontal asymptote at $y \neq 0$.
        -   A reflection in the $x$-axis is needed if the graph of $y = f(x)$ lies below its horizontal asymptote.

### Take It With You

In this lesson, we determined that the Earth's population $t$ years after the year 2015 measured in billions can be modelled by the function

$$
P(t) = 7.4 \cdot (2)^{\frac{t}{60}}
$$

According to this model, in what year will the population exceed $20$ billion?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Modelling Simple Exponential Processes.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Modelling Exponentially Decaying Differences.

## Exercises

1.  The amount of medication in a patient's bloodstream, $m$, measured in milligrams (mg), can be modelled by the exponential function

    $$
    m(t) = 50 \cdot (2)^{-t/3}
    $$

    where $t$ is the number of hours after the medication is administered.

    <!-- -->

    a.  Do you expect the amount of medication in the patient's system to increase or decrease with time? Does the model agree with your expectation? Explain.
    b.  How much medication is present in the patient's bloodstream immediately after it is administered?
    c.  How long will it take for the amount of medication present to halve?

2.  The following table gives the concentration, $C$, of carbon dioxide (CO<sub>2</sub>) in the atmosphere, measured in parts per million (ppm), in relation to time, $t$, in $20$ year increments beginning in the year 1860.

    | $t$ (year) | $C$ (ppm) |
    | --- | --- |
    | 1860 | $286.2$ |
    | 1880 | $290.7$ |
    | 1900 | $295.8$ |
    | 1920 | $303.0$ |
    | 1940 | $310.4$ |
    | 1960 | $316.9$ |
    | 1980 | $338.7$ |
    | 2000 | $368.9$ |

    <small>European Environment Agency. (2019) *Trends in atmospheric concentrations of CO2, CH4 and N2O*. Retrieved from https://www.eea.europa.eu/ds\_resolveuid/35a24b85bad945d5a8a6c8b47ea0fcad</small>

    This data can be modelled approximately using the following exponential function

    $$
    C(t) = (278.7) \cdot (1.034)^{\frac{t-1860}{20}}
    $$

    where $t$ corresponds to the calendar year.

    <!-- -->

    a.  Use the model to determine the expected atmospheric CO<sub>2</sub> concentration in the year 2020 to the nearest part per million.
    b.  According to the European Environment Agency, the concentration of CO<sub>2</sub> in the atmosphere reached $405$ ppm in the year 2017. Does this agree with the model? Explain.

3.  During an experiment, the mass $m$ of an object in relation to time $t$ can be modelled using the transformed exponential function

    $$
    m(t) = -8 \cdot \left(\frac{1}{2}\right)^{3t} + 10
    $$

    In this model, mass is measured in kilograms and time in minutes. Give two alternative models that could be used to describe the mass of the object. Explain why your models are different to the one above but equally valid.

4.  A population of bacteria doubles every three days. Six days ago, the population was $5$ million. Determine a function $P(t)$ which models the population of bacteria in relation to time. Be sure to define how population and time are measured.

5.  The amount of money, $A_n$, in a bank account earning compound interest grows exponentially according to the formula

    $$
    A_n = A_0 \left(1 + i\right)^n
    $$

    where $i$ is the interest rate per growth period, $n$ is the number of growth periods that have elapsed, and $A_0$ is the amount of money initially deposited in the account.

    For example, suppose $\$1500$ is deposited into an account earning a $2\%$ annual interest rate compounded quarterly (i.e., $4$ times per year). Since the interested is being compounded quarterly, then one growth period is equal to $3$ months and the interest rate per growth period would be $i = \dfrac{0.02}{4} = 0.005$. The amount of money in the account after $n$ growth periods of three months would therefore be equal to

    $$
    A_n = \$1500 \cdot \left(1.005\right)^n
    $$

    <!-- -->

    a.  In the example given in the question, determine the amount of money in the account after one year. Round your answer to the nearest cent.
    b.  What would the interest rate per growth period, $i$, be for an account earning a $3\%$ annual interest rate compounded monthly?
    c.  Suppose $\$5000$ is deposited into the account described in part b). Determine the amount of money in the account after $5$ years. Round your answer to the nearest cent.
    d.  For the account described in part b), what amount would need to be deposited initially for there to be at least $\$10~000$ in the account after $20$ years? Round your answer to the nearest cent.

6.  In the year 2000, the population of Canada was approximately $30.7$ million. It is expected that the population will double every $55$ years.

    <!-- -->

    a.  Determine an exponential function, $P(t)$, which models the population of Canada in relation to time.
    b.  Use graphing software to estimate when the population is likely to exceed $50$ million.
    c.  Use the equation you found in part a) to verify your answer to part b).

7.  When light passes through water, its intensity is reduced by $50\%$ for every $4$ metres travelled.

    <!-- -->

    a.  Find a function to model the intensity of light, $I(t)$, at a depth of $d$ metres below the surface. Let $I_0$ denote the intensity of light at the surface.
    b.  What percentage of the light at the surface makes it to a depth of $40$ metres? Round your answer to two significant digits.

8.  As climbers ascend Mount Everest, the amount of oxygen available to them decreases exponentially with altitude. At the summit (altitude of $8850$ metres), only one-third the amount of oxygen that is present at sea level (altitude of $0$ metres) is available.

    <!-- -->

    a.  Determine a function $P(h)$ which models the fraction of oxygen (relative to that at sea level) available at an altitude $h$ metres above sea level.
    b.  At high altitudes, climbers typically suffer from altitude sickness — the effects of which can become severe when oxygen levels drop below $65\%$. Use your model from part a) to construct a table of value to estimate to the nearest $500$ metres at what altitude climbers need to begin to worry about severe altitude sickness.
    c.  Climbers refer to the section of Mount Everest above $8000$ metres as the "death zone" because there is insufficient oxygen there for a human body to survive. Relative to the amount of oxygen available at sea level, what percentage of oxygen is available at $8000$ metres? Round your answer to the nearest percent.

??? success "Answers"

    1.  <!-- -->

        a.  We would expect the amount to decrease with time. Since $m(t)$ is an exponentially *decaying* function, the model agrees with this expectation.
        b.  $50$ mg
        c.  $3$ hours

    2.  <!-- -->

        a.  $364$ ppm
        b.  It does not agree with the model.

    3.  Answer may vary. Two possible alternative models are as follows:

        <!-- -->

        i.  Measuring mass in grams instead of kilograms gives $m(t) = -8000 \cdot \left(\dfrac{1}{2}\right)^{3t} + 10~000$.
        ii. Measuring time in seconds instead of minutes gives $m(t) = -8 \cdot \left(\dfrac{1}{2}\right)^{\frac{t}{20}} + 10$.

    4.  Answers may vary. Please see solutions.

    5.  <!-- -->

        a.  $A_4 = \$1~530.23$
        b.  $i = 0.0025$
        c.  $A_{60} = \$5808.08$
        d.  $\$5492.23$

    6.  Answers will vary. Please see solutions.

    7.  <!-- -->

        a.  Answers may vary but should be equivalent to $I(t) = I_0 \cdot 2^{-d/4}$.
        b.  $0.098\%$

    8.  <!-- -->

        a.  Answers may vary. One possible answer is $P(h) = \left( \dfrac{1}{3}\right)^{\frac{h}{8850}}$.
        b.  $3500$ metres
        c.  $37\%$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Using the model, we compute $C(2020)$.

            $$
            C(2020) = (278.7) \cdot (1.034)^{\frac{2020-1860}{20}} = (278.7) \cdot (1.034)^{8} \simeq 364.17
            $$

            Therefore, according to the model, we would expect a CO<sub>2</sub> concentration of roughly $364$ ppm in the year 2020.

        b.  Our answer to part a) suggests that the atmospheric CO<sub>2</sub> concentration should not reach $405$ ppm until well after the year 2020. This disagrees with the actual data for the year 2017. Our model predicted a slower increase in CO<sub>2</sub>concentration than actually occurred.

    3.  There is no solution provided for this question.

    4.  Solutions will vary. One possible solution is as follows.

        Let us measure population, $P$, in thousands and time, $t$, in days. We will let $t = 0$ correspond to the current day. This means that $P(-6) = 5$ since the population was $5$ million six days ago (and, remember, we are measuring population in millions).

        Let's model $P(t)$ using a function of the form

        $$
        P(t) = a \cdot c^{b(t-h)}
        $$

        We omit a vertical translation parameter because the population would tend to zero sufficiently far into the past. In other words, $P(t)$ naturally has a horizontal asymptote at $P = 0$.

        Imposing $P(-6) = 5$ gives the following condition

        $$
        a \cdot c^{b(-6-h)} = 5
        $$

        A simple way to satisfy this condition is to choose $h = -6$ so that the exponential term is equal to one. This then gives

        $$
        a \cdot c^0 = 5 \quad \implies \quad a = 5
        $$

        We still need to fix the base $c$ and parameter $b$ in our function $P(t)$ - that is, we currently have

        $$
        P(t) = 5 \cdot c^{b(t+6)}
        $$

        Let's set the base equal to $2$ since we are given a time interval in which the population doubles and use the fact that the current population must be $20$ million (since it would have doubled twice in the last six days) to solve for $b$.

        $$
        P(0) = 20 \quad \implies \quad 5 \cdot 2^{6b} = 20
        $$

        Dividing both sides by $5$ yields

        $$
        2^{6b} = 4 \quad \implies \quad 2^{6b} =2^2
        $$

        In order to satisfy this equation, we need

        $$
        6b = 2 \quad \implies \quad b = \frac{1}{3}
        $$

        We now have a complete model which describes the bacteria population.

        $P(t) = 5 \cdot 2^{\frac{t+6}{3}}$

        **Alternative Models**

        It is important to keep in mind that there are other equally valid models. For example, we could have arrived just as easily at any of the following models.

        <!-- -->

        a.  If we had measured population in thousands instead of millions, we would have found

            $$
            P(t) = (5~000) \cdot 2^{\frac{t+6}{3}}
            $$

        b.  If we had measured time so that $t=0$ corresponded to $6$ days ago, we would have found

            $$
            P(t) = 5 \cdot 2^{\frac{t}{3}}
            $$

        c.  If we had omitted a horizontal translation parameter in our model, we would have found

            $$
            P(t) = 20 \cdot 2^{\frac{t}{3}}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Let the population be measured in millions and time be measured in years. Let $t = 0$ correspond to the year 2000.

            With these definitions, we should be able to model the population with an exponential function of the form

            $$
            P(t) = a \cdot c^{bt}
            $$

            We can fix the parameter $a$ using the fact that $P(0) = 30.7$.

            $$
            P(0) = a \cdot c^0 = 30.7 \quad \implies \quad a = 30.7
            $$

            Next, we will choose to set $c = 2$ and solve for $b$ by noting that the population is expected to double from $30.7$ million to $61.4$ million in the year 2055 (i.e., when $t = 55$).

            $$
            P(55) = (30.7)\cdot 2^{55b} = 61.4 \quad \implies \quad 2^{55b} = 2
            $$

            In order to satisfy this equation, we must take $b = \frac{1}{55}$.

            Therefore, the population of Canada, measured in millions, $t$ years after the year 2000 can be modelled by the function

            $$
            P(t) = (30.7)\cdot 2^{\frac{t}{55}}
            $$

        b.  ![A graph showing the year starting at 2000 and the population, in millions, starting at 30. The function hits 50 millions somewhere between 2037 and 2039.](../../../assets/cemc/exponential-and-trigonometric-functions/3ce0dc10-Q6.svg)

            A careful inspection of a graph of $P(t)$ reveals that the population will pass $50$ million sometime between the years 2037 and 2039.

        c.  Using our model from part a), we can determine the expected population in the years 2038 and 2039 by computing $P(38)$ and $P(39)$.

            $$
            \begin{align*} P(38) &= (30.7)\cdot 2^{\frac{38}{55}} \simeq 49.6 \\ P(39) &= (30.7)\cdot 2^{\frac{39}{55}} \simeq 50.2 \end{align*}
            $$

            This tells us that the population will be less than $50$ million at the beginning of the year 2038 but more than $50$ million at the end of 2038 (i.e., the beginning of 2039). In other words, the population is expected to pass $50$ million sometime during the year 2038 just as we found in part b).

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  We expect the amount of oxygen available to eventually drop to zero. This suggests that $P(h)$ will have a horizontal asymptote at $P = 0$. As such, we can omit a vertical translation parameter in our model.

            Moreover, since we are considering the fraction of oxygen available relative to sea level and sea level has been defined at $h=0$, we have $P(0) = 1$. We can achieve this by using an exponential function of the form

            $$
            P(h) = c^{bh}
            $$

            (Note, the quantity $h$ here represents altitude and not a horizontal translation parameter.)

            Since we are told that the fraction of oxygen available drops to one-third at the summit of Mount Everest, let's take the base of our exponential function to be equal to $\dfrac{1}{3}$ and solve for the parameter $b$ using the fact that the summit is at an altitude of $8850$ metres.

            $$
            P(8850) = \left(\frac{1}{3} \right)^{8850b} = \frac{1}{3} \quad \implies \quad b = \frac{1}{8850}
            $$

            Therefore, the fraction of oxygen available at an altitude of $h$ metres can be modelled by the function

            $$
            P(h) = \left( \frac{1}{3}\right)^{\frac{h}{8850}}
            $$

        b.  Using the model we derived in part a), we compute values for $P(h)$ in $500$ metre increments to see when it drops below $65\%$ or $0.65$.

            | $h$ | $P(h)$ |
            | --- | --- |
            | $0$ | $1$ |
            | $500$ | $0.940$ |
            | $1000$ | $0.883$ |
            | $1500$ | $0.830$ |
            | $2000$ | $0.780$ |
            | $2500$ | $0.733$ |
            | $3000$ | $0.689$ |
            | $3500$ | $0.648$ |
            | $4000$ | $0.609$ |

            Therefore, we expect that climbers may begin to experience severe altitude sickness at an altitude of roughly $3500$ m.

        c.  Using our model, we compute $P(8000)$.

            $$
            P(8000) = \left(\frac{1}{3} \right)^{\frac{8000}{8850}} \simeq 0.37
            $$

            Therefore, roughly $37\%$ of the amount of oxygen that would be available at sea level is available to a climber when they enter the "death zone."
