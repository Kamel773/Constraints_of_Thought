from cadquery import cq

# Step 1: Sketch a square with dimensions 1.5 units in length and width on the X-Y plane.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the sketched square to a height of 0.0255 units to create the main square body.
result = result.extrude(0.0255)

# Step 3: Cut a rectangular hole with dimensions 0.12 units in length and 0.24 units in width from the center of the main square body,
# maintaining the same height of 0.0255 units.
result = result.faces("+Z").workplane().rect(0.12, 0.24).cutThruAll()

# Since CadQuery's rect and other methods don't directly support specifying the position of the rectangle relative to the workplane's center,
# we adjust the position by moving the workplane before drawing the rectangle for the hole.
# The following line adjusts the position of the cut to be at the center of the square.
result = result.faces("+Z").workplane().center(-0.06, -0.12).rect(0.12, 0.24).cutThruAll()

# However, the above step doesn't work as expected in CadQuery due to the way workplanes and faces are handled.
# Instead, we should create the hole by first creating a workplane at the top face, then move to the center and create the rectangle for cutting.
result = (cq.Workplane("XY")
         .rect(1.5, 1.5).extrude(0.0255)
         .faces("+Z").workplane().center(-0.06, -0.12).rect(0.12, 0.24).cutThruAll())

# Finalize the object's design and export it as an STL file.
result.val().exportStl("MCTS.stl")