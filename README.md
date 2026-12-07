# Restaurant Profit Prediction — Linear Regression from Scratch

A simple linear regression model, written from scratch in Python with NumPy, that predicts a restaurant's monthly profit from the population of a city.

## The problem

Imagine you're the CEO of a restaurant franchise deciding where to open a new outlet. The chain already has restaurants in several cities, with data on each city's population and the restaurant's profit there. This model learns the relationship between the two, so it can estimate the profit for a candidate city from its population alone.

## The data

`Linear_Reg/restauraunt_dataset.py` holds 97 cities as two NumPy arrays:

- `x_train`: city population, in units of 10,000
- `y_train`: monthly profit, in units of $10,000 (negative values are losses)

The data is synthetic. It was generated to follow the same pattern as the classic exercise from Andrew Ng's Machine Learning course.

![Profit vs population](Linear_Reg/images/scatter_plot.png)

Profit rises roughly in a straight line as population grows, which makes linear regression a good fit.

## How it works

The model fits a straight line:

```
f(x) = w * x + b
```

It's built from three functions, all written by hand:

1. **`compute_cost`**: the mean squared error cost, `J(w, b) = (1 / 2m) * Σ (f(xᵢ) − yᵢ)²`
2. **`compute_gradient`**: the partial derivatives of the cost with respect to `w` and `b`
3. **`gradient_descent`**: starts at `w = 0, b = 0` and updates both parameters for 3000 iterations with a learning rate of `α = 0.01`

## Training

The cost drops quickly at first and then levels off, which shows that gradient descent is converging.

![Gradient descent output](Linear_Reg/images/gradient_descent.png)

## Usage

Requirements: Python 3, NumPy, Matplotlib

```
pip3 install numpy matplotlib
cd Linear_Reg
python3 main.py
```

Enter a population when prompted, and the model prints the predicted profit:

```
PLEASE ENTER THE POPULATION OF YOUR DESIRED AREA: 73849
FOR AN AREA WITH POPULATION 73849
THE PREDICTED PROFIT WOULD BE NEARLY 46783$
```

## Project structure

```
├── Linear_Reg/
│   ├── main.py                  # cost, gradient, gradient descent and prediction
│   ├── restauraunt_dataset.py   # training data (97 cities)
│   └── images/
│       ├── scatter_plot.png
│       └── gradient_descent.png
└── README.md
```

## What I learned

- How the cost function measures how well a line fits the data
- Deriving and coding the gradients for `w` and `b`
- How gradient descent updates the parameters step by step
- Choosing a learning rate and number of iterations by watching the cost converge
