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

## Pygame initalization + visualisation II 2026-12-18

I finally figured out pygame!! After messing around and figuring out how to structure the class and how I wanted everything to render, and it works in a way that I understand right now (which is a success!!) 

Then, I wanted to import the photo into the game, and it wouldn't work since my variable name was wrong which took like 20 minutes to figure out

After that, I just drew it in and it worked kinda (for some weird reason the top is tilted i think)

A problem right now is that it takes forever for the game itself to load since it has to wait for all 60000 images to load and all of the labels, which is a problem that is not for now :p

## Import and exporting weights 2026-12-19
Before training the number identification network, I want to be able to import and export weights. I will try to do this by going back to the XOR neural network and see if exporting and importing will work

Wow export worked very easy

After making the export, I found that the import wasn't working because of 2 reasons:
1. I had to parse the array using `ast.read_literal` instead of `list()`
2. THE SAME PROBLEM WHER I DECLARED THE VARIABLES GLOBAL ofdsdfojasifjasiodfjasjfadsfj

## Training my AI 2026-12-20

I plugged in all of the numbers, but a huge problem is that its so so so slow! It takes around 3 seconds to go through 100 examples means all 60000 would take ten minutes and I am too impatient for that

And the cost is stuck at 5 YES LETS GO SO GOOD safjdasfoajdsifojdsfiadsfadsfji

I am going to benchmark some stuff and optimize the longest thing to find thing
Okay the the foward propagation and backpropagation are taking the longest so I am going to walk through the code and hopefully find optimizations
Nvm I have no clue how to optimize I am going to try and fix the cost not going down; I assume its the same problem as my old one where the inputs flood the neurons causing them all to stay at 1

I think now I have to do research cause idk where to go

Okay basically what is happening is that I misinterpreted ReLU function as only using the sigmoid, which works for small example in achieveing the "no more linear equation" in the neural network, but it falls apart in big networks because of the squishing to 1, which floods all the neurons. Theres literally a function called ReLU. I am going to use the normal piecewise ReLU where 
$ 
\begin{cases}
x, x > 0 \\
0, x \le 0
\end{cases}
$

I really hope this works I just implemented it (i think)

It is not working and I've been trying to figure out why but tbh I have no clue because for some reason theres only 128 weights when there are supposed to be 784 but print statement I spam is saying thta there are 784 weights so its ggs NOTHING MAKES SSNSsense

## Training my AI II 2026-12-21 

Okay it was just that I accidentally redefined  `neuron` so then nothing worked JIOFDSJIOFDS

Now I am going to wait for my ai to train and hope that it works

Now the cost is stuck at 13.75 :(

I took a look at the weights after like only 400 training examples and the weights are like -3e84 which kills my relu function  

Okay I did some research and I am going to try out [Kaiming initialization](https://www.geeksforgeeks.org/deep-learning/kaiming-initialization-in-deep-learning/) which might make the weights start out way smaller and better, and its optimized for ReLU

Okay its better! The negative weights are still at around -3.2e5 which is a LOT better than -3e84! I think what it is doing is that the cost is like making the change grow way too big, so maybe make the change smaller

The weights are still giant, maybe I can change the calculation of cost...

Okay I did some research and there are actually better alternatives rather than just Mean Squared Error (the method I am using right now where $C(y, \hat{y}) = \sum^n_{i=0} (\hat{y}_i - y_i)$) and using the Sigmoid function $\frac{1}{1 + e^{-x}}$ at the end. Instead, I am going to use [Softmax](https://www.geeksforgeeks.org/deep-learning/the-role-of-softmax-in-neural-networks-detailed-explanation-and-applications/) ($\frac{e^{a^L_i}}{\sum^n_{j=0} e^{a^L_j}}$) which is basically the Sigmoid function but each number scales in relation to each other instead of being scaled at a constant rate from 0-1 (e.g if the outputs were like 10, 4, 5, it would output something like 0.52, 0.21, 0.26 instead of 0.9, 0.9 0.9) 

For the error, I am going to use [Categorial Cross Entropy](https://www.geeksforgeeks.org/deep-learning/categorical-cross-entropy-in-multi-class-classification/) ($C(y, \hat{y}) = -\sum^n_{i=0} y_i \log{\hat y_i}$) which is made for categorial neural networks. Tbh I don't really understand it that well so I'm just gonna pray that it works better

When I was differenciating, it was kind of annoying that it was log base 10, but if I do ln instead of log I think it will have a similar effect while being much faster to calculate for the code

Omg while differenciating softmax it came out to $\hat{y_i} (1 - \hat y_i)$ which cancels out with the derivative of categorial cross entropy really nicely which means ${\frac{\partial C}{\partial \hat y}} \frac{\partial \hat y}{\partial z}$ comes out to ${y_i - \hat y_i}$!! I think ln was the intended method instead of log and then geeksforgeeks wanted to stand out so they put log instead of ln! I am going to try and put it in code later!

## Training my AI III 2026-12-22

Okay I edited the code a whole bunch and I really hope it works!!!!

So the cost was going up.. BUT IT WAS ACTUALLY following a trend this time which means good things 

okay um now all of the weights exponentially grow what 
This is really weird this is what my outputs before softmax are looking like:
[0, 0, 0, 38.695417150506614, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

And then it gets bigger and bigger until it explodes, maybe I messed up the weights initalization

Okay I changed it and now cost went from 13 on the first run to 2 on the second run and 0.2 on the third run.. It might just be a coincidence icl

Okay it is not a coincidence it is actually working!! Its accuracy is still like 0.15-0.2 but I guess it works for now so I can make the drawing software