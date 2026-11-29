from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 0.016304 units in width as the base of the object.
rect = cq.Workplane("XY").rect(1.5, 0.016304)

# Step 2: Extrude the sketched rectangle to a height of 1.22283 units to form the 3D rectangular object.
obj = rect.extrude(1.22283)

# Step 3 & 4: Create and cut three cylindrical holes along the height of the rectangle
holes = (
    obj
   .faces("+Z")
   .workplane(-0.611415) # position the workplane at the middle of the object
   .moveTo(0.433378, 0) # move to the position of the first hole
   .hole(0.130435 / 2, 1.22283) # create the first hole
   .workplane(-0.611415)
   .moveTo(0, 0) # reset the position
   .moveTo(-0.195652, 0) # move to the position of the second hole
   .hole(0.130435 / 2, 1.22283) # create the second hole
   .workplane(-0.611415)
   .moveTo(0, 0) # reset the position
   .moveTo(-0.433378, 0) # move to the position of the third hole
   .hole(0.130435 / 2, 1.22283) # create the third hole
)

# Save the output with.val().exportStl("MCTS.stl")
holes.val().exportStl("MCTS.stl")