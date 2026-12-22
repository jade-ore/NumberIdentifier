from game.awesomegame import Game
from neural_network.networks import Network
from neural_network.MNISTDataReader import MnistDataReader


cool_game = Game()
running = True

smart_smart_brain = Network([784, 128, 128, 10])



while running:

    cool_game.draw_frame()

    if cool_game.running == False:
        running = False

    cool_game.render()

cool_game.end()