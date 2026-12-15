import math
import random

from networks import Network

def generateTrainingExamples(number):
    examples = []
    for i in range(number):
        cool_number = round(random.random())
        example = [[cool_number], [int(not cool_number)]]
        examples.append(example)

    return examples


    
cool = Network([1, 2, 2, 1])

cool.train(generateTrainingExamples(100))