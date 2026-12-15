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