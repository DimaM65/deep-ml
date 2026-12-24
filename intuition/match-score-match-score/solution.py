import numpy as np

def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    return np.dot(taste, movie)

taste = [2, -1, 0, 1]
movie = [3, 1, 0, 1]

match(taste, movie)