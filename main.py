from logs import logDecorator
from dataframe import graphicalStatistics
@logDecorator
def test():
    return 2 * 2 
test()

test = graphicalStatistics('steam_players.csv') 
test.graphic()
