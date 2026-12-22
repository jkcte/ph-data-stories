# First Principles 01 | Ordinary Least Squares

Can a computer price a 120 m² house from just three examples?

This is an educational demonstration using deliberately fictional house prices. It does not estimate actual Philippine real estate values.

## Reproduce

Python 3.11+; the estimator uses only the standard library. NumPy is needed solely for independent verification tests.

~~~sh
python ols.py
pip install numpy
python -m unittest -v test_ols.py
~~~

## Walk through the math

Let x be area in units of 50 m², and y be price in millions of pesos. The video uses x = 1, 2, 3 and y = 2, 6, 7. These are illustrative constants, not a collected dataset.

1. Predict the average, 5. Signed errors (actual minus predicted) are -3, +1, +2, summing to zero even though each prediction misses.
2. Square the errors: 9 + 1 + 4 = 14. A square has non-negative area, which makes cancellation impossible. Squared error is one useful choice, not the only possible loss.
3. Allow a line: predicted y = m x + b. Its tilt m gives the change in predicted price per unit of x, and b gives predicted y when x = 0.
4. Define total squared error E(m,b) = Σ(yᵢ - m xᵢ - b)². At fixed m the vertical shift minimizing E has b = mean(y) - m mean(x), which forces the line through the point (mean(x), mean(y)). This follows from setting the derivative with respect to b to zero. The second derivative is 2n > 0.
5. Centering x gives predicted y = c + m(x - mean(x)); best c = mean(y) = 5. For the trial tilt m = 1 the error is 6.00 at this vertical position, not the overall minimum. With c = 5, the objective is E(m) = 2m² - 10m + 14.
6. The derivative is 4m - 10. It is zero at m = 2.5; the second derivative 4 > 0 guarantees this is the minimum. The original b = 0 and training SSE = 1.50. Predictions for the three input areas are 2.5, 5, 7.5 (million pesos).
7. For 120 m², x = 120/50 = 2.4, so the line predicts 6 million pesos. This does not guarantee an accurate market valuation. The challenge at the end concerns an area outside the observed range; extrapolation carries additional risk.

The general closed-form slope is Σ[(xᵢ - mean(x))(yᵢ - mean(y))]/Σ[(xᵢ - mean(x))²]; b = mean(y) - m mean(x). When x is not constant, the denominator is positive and the objective has a unique global minimum. This method is ordinary least squares; the animated shifts illustrate the objective, not an iterative gradient-descent algorithm.

## Verification

The tests check the exact toy case, fixed-angle SSE, the 120 m² prediction, a known straight line, invalid inputs and constant x. They compare the implementation with NumPy's lstsq over four reproducible synthetic sample sizes.

Source: [NIST/SEMATECH e-Handbook: Least Squares](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd431.htm).

No raw or acquired datasets, video assets, credentials or private files are included.
