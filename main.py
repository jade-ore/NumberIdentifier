import math
import random

from networks import Network

def generateTrainingExamples(number):
    examples = []
    for i in range(number):
        cool_number = round(random.random())
        cool_number2 = round(random.random())
        example = [[cool_number, cool_number2], [int(bool(cool_number) ^ bool(cool_number2))]]
        examples.append(example)

    return examples


    
cool = Network([2, 3, 1])


cool.train(generateTrainingExamples(1000000), 10000)

running = True
inputs = []
while running:
    text = input()
    if text == "exit":
        running = False
    else:
        if len(text) != 2:
            print("nononono")
        else:
            for character in text:
                if character == "0":
                    inputs.append(0)
                elif character == "1":
                    inputs.append(1)
                else:
                    print("nonononononononon")
                    break
            print(cool.feed_foward(inputs))
            inputs = []