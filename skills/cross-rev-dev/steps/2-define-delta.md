
The steps that i took:

1) i called the grill me skill with the prompt "grill me about how this prototype ____sed_prototype____ difers from the intended final product. the first round you must ask me only the folowing question: "What about the prototype is differant from what the entended final product is." Identify form the userd answer the things that could/will differ, then you identify 20 additional diferant things about the prototye that could differ. In the second round you will ask one question per potenchila diferance idenifyed in the last round formated as "how might ___thing_that_could_differ___ differ between the prototype and the final product?" 
2) any time i confer a diferance but the difference is not decided in a crystal clear manner and there is any uncertainty about the meaning or vagueness of the description of the difference, i ask for at least 3 more questions about the differance in the next round to get as apecific as posible.

* During the grilling sesion every time i did could not deside somthing about the final product i asked for that question and my responce to be added to the "The Fog" section of "prototype-product-def.md". 
* Evey time i identifyed somthing about the prototype that was differant or user is not able to clarify the difference with specificity than the intended final product i asked for it to be added to the "The Delta" of "prototype-product-delta.md" in the format "prototype ___name_of_prototype___, but the final product _______the_quality_of_the_final_product_in_as_much_verifyed_detail_as_posible_______." I ask to be show this prase that will be added befor so i can ajust it if need be.



here is an example:

Round 2
Answer by number, in as few words as you like. "Yes" accepts my guess, and "don't know" is a fine answer.

From your answer
How might the shape of the voxels differ between the prototype and the final product?
Now: open 14-sided frames (cuboctahedra), like MIT's.
My guess: keep MIT's shape unless you can name what cubes would improve.
How might the realism of the robot differ between the prototype and the final product?
Now: a chain of solid cubes with simple rods, claws and three bending joints.
My guess: real-looking motors, brackets and grippers. Which part bothers you most?
How might the physics simulation differ between the prototype and the final product?
Now: physics only after a mistake starts.
My guess: physics always on, for everything.
How might the visualization differ between the prototype and the final product?
Now: drawn in a web page.
My guess: shown in Gazebo, keeping the clean diagram look.
How might clipping and collisions differ between the prototype and the final product?
Now: the planner avoids most overlaps, but nothing physically blocks them in normal moves.
My guess: solid things always block each other.
How might the way mistakes happen differ between the prototype and the final product?
Now: a button or a random timer starts them.
My guess: they come from the physics, plus a way to trigger them for testing.
The robot
How might motor strength differ between the prototype and the final product?
Now: an estimated 3 Nm limit, used only after a mistake.
My guess: always limited, using a real motor's numbers.
How might the robot's weight and size differ between the prototype and the final product?
Now: 0.9 kg, and both are estimates.
My guess: taken from MIT's published robot or a parts list.
How might the feet's grip differ between the prototype and the final product?
Now: perfect in normal walking. Four claws with estimated strengths matter only after a mistake.
My guess: every grip has to physically hold.
How might what the robot can sense differ between the prototype and the final product?
Now: it plans with the exact position of everything.
My guess: only what a real robot could sense, with exact positions available separately.
How might the way the robot decides its moves differ between the prototype and the final product?
Now: a planner searches for a path on a perfect grid.
My guess: pre-written moves for the demos, and learned moves through Billie Gym.
How might the speed of the robot's movements differ between the prototype and the final product?
Now: about one second per foot move, much faster than a real robot.
My guess: realistic speed, with a fast-forward.
The voxels and structure
How might the way voxels join together differ between the prototype and the final product?
Now: a placed voxel locks into the grid. Clips are simulated only in a few mistakes.
My guess: every joint has a strength and can fail. Clips, or magnets?
How might bending and breaking of the structure differ between the prototype and the final product?
Now: the sag is an exaggerated drawing, and breaks are triggered.
My guess: joints break under real load, and visible bending comes later.
How might the voxels' solid shape differ between the prototype and the final product?
Now: physics treats them as solid, so nothing can reach through the gaps.
My guess: open, at least where the grippers go.
How might the supply of new voxels differ between the prototype and the final product?
Now: each one appears from nothing at a fixed spot.
My guess: a visible stack or feeder.
Mistakes
How might the kinds of mistakes differ between the prototype and the final product?
Now: 13 scripted kinds.
My guess: physical ones happen naturally. Sensor, power and overheating faults still need to be added on purpose.
How might how often mistakes happen differ between the prototype and the final product?
Now: one every 4 to 9 foot moves.
My guess: rare by default, with an adjustable rate.
How might the robot's recovery from mistakes differ between the prototype and the final product?
Now: a scripted recovery for each mistake.
My guess: a few simple recoveries, and Billie Gym learns the rest.
How might help from a person differ between the prototype and the final product?
Now: acted out, and a fallen robot reappears at the start.
My guess: no pretend person. The simulator reports the fall and the others carry on.
The whole simulator
How might collisions between robots differ between the prototype and the final product?
Now: robots wait for each other and never bump.
My guess: they can really collide.
How might the number of robots differ between the prototype and the final product?
Now: 1 to 3.
My guess: 6 running well, and 10 or more allowed, as your notes say. What does "well" mean to you?
How might the worlds and things to build differ between the prototype and the final product?
Now: three fixed demos.
My guess: those three, plus a settings file for making your own.
How might the screen and controls differ between the prototype and the final product?
Now: buttons for everything, a progress panel and extra camera windows.
My guess: Gazebo's own controls plus one small progress panel.
How might the connection to Billie Gym differ between the prototype and the final product?
Now: there is none.
My guess: Billie Gym can reset a world, send moves, read results and run without a window.
How might repeatability differ between the prototype and the final product?
Now: random every time.
My guess: the same starting number gives the same run, as closely as Gazebo allows.
Start with 3, 6, 7 and 10 if you don't want to do them all at once, because many of the others depend on them.

ME : 1) cubes probly. add this question to be added to the "The Fog" section of prototype-product-def.md. 2) the realism of the Voxles in Will probably be less realistic because it is intended to be versatile for different applications. However, the robot should be more realistic in its visuals and it's physics and physical properties same with the physical properties of the cubes. ask for at least 3 more questions to clarify this differance in the next round. 3) it's gonna be accurate physics. This is as far as I know either doesn't even have physics at all or if it does it's very minimal. ask for at least 3 more questions to clarify this differance in the next round. 4) Will use Gazebo. 5) it will be more acureat and realistic. ask for at least 3 more questions to clarify this differance in the next round. 6) i dont know yet. add this question to be added to the "The Fog" section of prototype-product-def.md. 7) it will be acurate like a real motor. ask for at least 3 more questions to clarify this differance in the next round. 8) it will be acurate and based on reality. ask for at least 3 more questions to clarify this differance in the next round. 9) it will be acurate and based on reality. ask for at least 3 more questions to clarify this differance in the next round. 10) i have not desided. add this question to be added to the "The Fog" section of prototype-product-def.md. 11) I'm not sure how the prototype is doing it. I think it's just like a predefined set of how it moves but this it could be like a magnitude of different things but it's gonna be actually I don't even know. add this question to be added to the "The Fog" section of prototype-product-def.md. 12) it will be more accurate and more representative of real life. ask for at least 3 more questions to clarify this differance in the next round. 13) I'm not sure yet. the "The Fog" section of prototype-product-def.md. 14) it will be more accurate and more representative of real life. ask for at least 3 more questions to clarify this differance in the next round. 15) you alredy asked that in question 1. 16) I don't know yet potentially it could be the same for some things, but maybe I probably want the option to have different options. add this question to be added to the "The Fog" section of prototype-product-def.md. 17) i dont know what makes sense. add this question to be added to the "The Fog" section of prototype-product-def.md. 18) you just asked this in step 17. 19)  dont know yet. add this question to be added to the "The Fog" section of prototype-product-def.md. 20) in not sure what you mean by help? 21) this is coverd in a previos question. 22) the prototype can only go up to three the final product should be able to go up to six while running well and 10+ although it might just be a little laggy at that point just given rendering. 23) i dont know yet. add this question to be added to the "The Fog" section of prototype-product-def.md. 24) i dont know yet. add this question to be added to the "The Fog" section of prototype-product-def.md. 25) i dont know yet. add this question to be added to the "The Fog" section of prototype-product-def.md. 26) i dont know yet. add this question to be added to the "The Fog" section of prototype-product-def.md.
Show less

I added the 12 open questions to The Fog in prototype-product-def.md: 1, 6, 10, 11, 13, 16, 17, 19, 23, 24, 25 and 26.

Settled: Gazebo (4) and the number of robots (22). I count 18 as part of 17, and 21 as part of 5.

On 11: the moves aren't predefined. The prototype searches for a path each time, then plays it as an animation.

Round 3
Same rules: "yes" accepts my guess, and "don't know" is fine.

Answer this first
A. Which real robot should "based on reality" mean? Weight, motors, grip and speed all depend on it. My guess: MIT's 2024 robot, because it also has 6 joints, 2 grippers and clips.

Still open from round 2
20. How might help from a person differ between the prototype and the final product? By "help", I mean that when the prototype's robot can't fix a problem, it shows a message like "It fell. A person has to pick it up", then puts the robot back at the start. My guess: the final product only reports the fall and leaves the robot there.

2. Realism of the robot and voxels
2a. Must the robot look like a specific real robot, or just like something you could build? My guess: the robot from A.
2b. Which parts must look real: motors, brackets, grippers, wires, screws? My guess: motors, brackets and grippers.
2c. If the voxels become plain cubes, where do their realistic weight and strength come from? My guess: MIT's real voxels, at about 35 g and 10 cm each. ...