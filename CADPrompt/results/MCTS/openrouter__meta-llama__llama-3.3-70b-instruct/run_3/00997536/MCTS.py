from cadquery import cq

cq = cq

# Step 1: Sketch a circle with a diameter of 0.988192 units to form the base of the cylinder.
result = cq.Workplane('XY').circle(0.988192 / 2).extrude(0.75)

# Step 2: Extrude the circular sketch to a height of 0.75 units to form the cylindrical object.
# This step is already included in the code above.

# Step 3: Create a sketch of a regular octagon with a diameter of 0.79436 units on the top face of the cylinder,
# ensuring it is centered and aligned with the cylinder's axis.
octagon = cq.Workplane('XY').polygon(8, 0.79436 / 2)

# Step 4: Negatively extrude the octagonal sketch through the entire height of the cylinder to create the octagonal hole.
result = result.cut(octagon.extrude(-0.75))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")