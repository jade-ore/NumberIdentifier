import math
import random
import struct
from os.path import join
from array import array

from neural_network.networks import Network

                        
def generateTrainingExamples(number):
    examples = []
    for i in range(number):
        cool_number = round(random.random())
        cool_number2 = round(random.random())
        example = [[cool_number, cool_number2], [int(bool(cool_number) ^ bool(cool_number2))]]
        examples.append(example)

    return examples

class MnistDataReader:
    training_labels = []
    training_images = []
    test_labels = []
    test_images = []
 
    def __init__(self, train_labels_fp, train_images_fp, test_labels_fp, test_images_fp):
        self.train_labels_fp = train_labels_fp
        self.train_images_fp = train_images_fp
        self.test_labels_fp = test_labels_fp
        self.test_images_fp = test_images_fp

    def get_file_data(self):
        with open(self.train_labels_fp, 'rb') as file: # read training labels and get bytes
            magic, size = struct.unpack('>II', file.read(8))
            self.training_labels = list(file.read())

        with open(self.test_labels_fp, 'rb') as file: # read training labels and get bytes
            magic, size = struct.unpack('>II', file.read(8))
            self.test_labels = list(file.read())


        with open(self.train_images_fp, 'rb') as file:
            magic, size, rows, cols = struct.unpack(">IIII", file.read(16)) # get header
            img_size = rows * cols

            for i in range(size):
                image = list(file.read(img_size)) # read image size number of bytes
                for i in range(len(image)):
                    image[i] /= 255 # turn byte to a decimal from 0-1 cause thats what my network works with ykyk
                self.test_images.append(image)

            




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