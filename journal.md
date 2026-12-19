# AI Number Identifier

## Setup project + Start making network

I made the README, set up the venv, and made the main file. 
I learned a bit about neural networks from a 3b1b video 

Bro I haven't used python in SOOOOO long so I genuinely have to relearn everything 

Ngl this is a lot more complicated than I thought.. or maybe I'm just washed at coding

## Network initialization + Foward propagation 2026-12-11

I was kind of stuck initializing the weights for the network since I modified Neuron.weights instead of using a setter function, which caused it to modify the variable for all instances. This doesn't usually happen in other programming langugaes (since they are more explicit having to define static and stuff) but cool learning experience

I then made the foward propagation, and all I did was just have each neuron store the previous neuron and just get its value and take a weighted sum

## Finding cost and starting backpropogation 2026-12-12

I decided that I will make a NOT gate in this basic neural network to make sure everything works. Finding the cost was easy, but the backpropogation is a bit more challenging. I am mainly basing all of this off of [3Blue1Brown's video over backpropogation](https://www.youtube.com/watch?v=tIeHLnjs5U8&list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi&index=4). What I am doing (and hope is right) is to find the changes needed in all of the weights, biases, and neurons.
L stands for layer, not an exponent.
y is the target value for the activation of the end result
$z^L = a^{L-1}w^L + b^L, a^L = \sigma(z^L), C = (a^L - y)$
Then, use chain rule to solve for everything
$\frac{\partial w^L}{\partial C} = \frac{\partial a^L}{\partial C}\frac{\partial z^L}{\partial a^L}\frac{\partial w^L}{\partial z^L}$ for an example for the weight. I really hope this formats correctly on github lol since I haven't ported it there yet :p

## Updating the structure of the network 2026-12-12 and 2026-12-13

While making the backpropogation, I found it was hard to come up with how to find $\frac{\partial a^{L-1}}{\partial C}$ since it needed both previous neurons and number of neurons ahead, and it was just weird with the way that I made it. I decided to instead use Layer classes so that each neuron doesn't have to store each other, causing a bunch of redundancy. I also split each class into its own file so I don't have to keep scrolling around

## Backpropogation

With the new system, and some more calculations and pondering, I realized that each weight and bias needed only 3 values: the previous activation, and $\frac{\partial C}{\partial a^L}$ for any specific neuron. Simplifying it to these three steps made it a LOT easier to wrap my head around things. After realizing that I messed up the calculation for cost, (insane negative error :p) I found that the error is changing randomly to a small number to 1.

## Backpropogation II 2026-12-15

I realized that the network is guessing if it is 0 or 1 which is why the model is bouncing around (which in hindsight is kind of stupid), which made the average over like a bunch of examples 0.5 and it was stuck there. Then, I went around my code and realized I made the same mistake as last time, updating the array for each and every instance of the class, and after fixing that, the average is now stuck at 0.3. I will take another walk around my code to see what the problem is!!!OJ OIJF OFJDSPDFJp

Um wow I forgot to add the bias in foward propogation WHY IS IT STILL STUCK AGHHHHHHHHHHHHHHHHHHHHHHHHHH

But now at least I had the idea to make an input working for the neural network.. it only prints 0.7 or 0.35.,,. I hope that will help me later

Oh shoot I set bias to be 0 initialized maybe that works please pelase please please

IT DOSTILL WORKKKK

After trying to look at the weights and biases of the neural network, I realized it randomly worked!! Maybe observation made it magically work... Just kidding!! I changed the neural network to have less neurons so it would be easier to read. I did some pondering on why it worked, and the answer is that because there are so many neurons, the RELU function would just default it to 1 since the answer is always humongous. 

**KEY LEARNING!!! FOR MEE!!:** The number of hidden neurons matter!

Also something else I noticed was that high epoch numbers resulted in lower cost while lower epoch numbers resulted in higher costs, even though it doesn't affect anything except when it prints the average cost... maybe observation IS magical!

## MNIST picture load + visualisation 2026-12-16

Turns out it was just a coincidence that high epoch numbers and low epoch numbers affecting the cost......

When trying to load the MNIST dataset I tried to use the code snippet from Kaggle, but then I realized that it was made for numpy, and then when trying to modify it into normal arrays I realized I didn't understand nothing (cry)

So then I went on w3schools and figured out how to read files, but I still didn't understand the magic number + size on the original code on Kaggle (which was probably important), so with some help with AI I found that it was the header of the files which gave important information that would help me get the photos on to an array

I'm going to start working on the pygame to see if I am right

I just realized the last time I used pygame was like 2 years ago :D
Time to start a different project to learn pygame and not inflate my hours for this project for Hack Club

## Pygame initalization + visualisation II

I finally figured out pygame!! After messing around and figuring out how to structure the class and how I wanted everything to render, and it works in a way that I understand right now (which is a success!!) 

Then, I wanted to import the photo into the game, and it wouldn't work since my variable name was wrong which took like 20 minutes to figure out

After that, I just drew it in and it worked kinda (for some weird reason the top is tilted i think)

A problem right now is that it takes forever for the game itself to load since it has to wait for all 60000 images to load and all of the labels, which is a problem that is not for now :p

## Import and exporting weights
Before training the number identification network, I want to be able to import and export weights. I will try to do this by going back to the XOR neural network and see if exporting and importing will work

Wow export worked very easy

After making the export, I found that the import wasn't working because of 2 reasons:
1. I had to parse the array using `ast.read_literal` instead of `list()`
2. THE SAME PROBLEM WHER I DECLARED THE VARIABLES GLOBAL ofdsdfojasifjasiodfjasjfadsfj
