from neural_network.networks import Network
import random

xor_brain = Network([2, 2, 1])

def generateTestExamples(num):
    output = []
    for _ in range(num):
        output_numbers = [round(random.random()), round(random.random())]
        output.append([output_numbers, [output_numbers[0] ^ output_numbers[1]]])
    return output

xor_brain.train(generateTestExamples(100000), 100)
xor_brain.export_weights()
xor_brain.export_bias()

second_brain = Network([2, 2, 1])
second_brain.import_weights()
second_brain.import_bias()

test = generateTestExamples(10)
for t in test:
    print(t)
    print(second_brain.feed_foward(t[0]))
    