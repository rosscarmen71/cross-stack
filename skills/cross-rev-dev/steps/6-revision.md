

The steps i took: 

## STEP 1: Understand The Updated Codebase

Review the code Bass. Identify all functionality of the code base and create a demo or create a list of steps I can take to step through every available functionality a functionality is defined as a way the user can interact with the final product. This includes things like clicking on things using buttons running simulations running scripts. Anything that can control the final product and you can see the output given some input by the user.

Are their existing skills that could help with this either in my code base or search online?

run the understand anything skill form Egonex AI on the repo on all new parts of the code. I don't know what if anything else I would need to do to get an understanding of the code Bass?  Also, we can probably use my design cross skill to demonstrate like the design and all the key decisions because that's what that skill is for so if we're gonna do that, maybe we should just well no I don't know. I don't know. I'm kind of confused I wanted to look into different skills to figure out and make sure that we have actually a good strategy good skills going into making sure that this step is done well and PROFECIONALY.

now I need to use a picking up identified so far to basically make sure that I understand what's going on with the co-base like with the Hyatt level structure is and what all those important decisions were about like what exactly I don't know like the specifics like the specific key decisions about like how it was built, I don't know how we identify that. I don't know how we make sure that I understood it. I don't know how we create the visuals because when I'm learning, I only like to learn, visually I don't know all of these things. We really gotta look for additional skills that can kind of maybe already help with this kind of thing. There's gotta be stuff like that out there?

I think it might actually be really helpful as using that pattern from before where obviously like we run all this stuff first and we kind of identify OK what is known about the code base based off of what you returned from this but then also asking like a mandatory like 2030 additional questions for swarms of agents to go and look for the answers on that way we spam more than it thinks it should. This was extremely helpful when like creating the basic like the design and the fog and stuff and the final product definition so I want to use this strategy again.

Once you've collected all that info, you got all the stuff that you were supposed to look into then you'll start creating one or more visual HTML files for the visual explanations. This can arrange from things like architecture to like the very specific things to like all those extra questions they're supposed to really make sure that you looked at every possible way you could to make sure that you're gonna report everything that's potentially useful for me to know back to the user when they're learning about what's going on in the code base specifically, the portion of the code base that changed cause you don't wanna look at like everything every single time if the user has already understood certain sections.

Even after all of this work has been done to provide the user with adequate understanding of the updated code Bass the user will be prompted to see if they want to get information about how this relates to external code bases. The following are common examples of what they might want:

* "/cross-research find Golden standard reference repositories open source on GitHub that can be compared and used as a holy Grail source for this project."
* "/cross-research how do existing open source get hub repose handle ____________(example: simulators are designed for simulating semiconductor, material and electrical physics at the nanoscale for a few connected transistors forming a few connected logic gates, such as a tiny ALU or RAM unit; what do those simulators tend to measure, and how do they simulate it?)_______________"
...

I would probably just ask the user if there's anything that they want to compare or to find external references or to determine what standard practices for a certain field or type of repost specific to their project or if they just want to do general research background research about the type of thing that they're working on.

## STEP 2: Update The Final Product Definition

Once all functionality has been demonstrated, the user and we have utilized the skills inside that repo for understand anything, and I will pick out the specific skills, Then the user is prepared to contribute their feedback for the revision. 

1) I called the grill me skill I THE SAME SESION SO THAT THE AGENT THAT BUILT THE UPDATED CODEBASE CAN ANSWER THE WHY FOR EACH USER IDENIFYED DELTA with the prompt "grill me about how ____the_updated_codebase___ difers from the intended final product. the first round you must ask me only the folowing question: "What about the ____the_updated_codebase___ is differant from what the entended final product is." Identify form the users answer the things that could/will differ, then you identify 20 additional diferant things about the ____the_updated_codebase___ that could differ. In the second round you will ask one question per potenchila diferance idenifyed in the last round formated as "how might ___thing_that_could_differ___ differ between the ____the_updated_codebase___ and the final product?" 
2) any time i confer a diferance but the difference is not decided in a crystal clear manner and there is any uncertainty about the meaning or vagueness of the description of the difference, i ask for at least 3 more questions about the differance in the next round to get as apecific as posible.

* During the grilling sesion every time i did could not deside somthing about the final product i asked for that question and my responce to be added to the "The Fog" section of "prototype-product-def.md". Note: if the question is already in "The Fog" you dont need to add a duplicate. 
* Evey time i identifyed somthing about the prototype that was differant or user is not able to clarify the difference with specificity than the intended final product i do the folowing:
    1) Ask the agent to "Reacall why you chose to do ____the_thing_done_in_the_updated_codebase_that_differs_from_final_product___. Report evidence of the resoning you found back to me. Then ask me if i want to update the final product definition for the next build sesion."
    2) If i say that I do want to update the final product definition, ask for it to be added to the "The Delta" of "prototype-product-delta.md" in the format "___name_of_updated_code_base___, but the final product _______the_quality_of_the_final_product_in_as_much_verifyed_detail_as_posible_______." I ask to be show this prase that will be added befor so i can ajust it if need be. Then ask the agent "How could definition of the final product have been differant such that the agent would have made the intended choises choices. Get my aproval beofor you upate the final-product-def folder."

## STEP 3: Research Fog

run step 4 again at ____plath_to_4-research-fog.md___.