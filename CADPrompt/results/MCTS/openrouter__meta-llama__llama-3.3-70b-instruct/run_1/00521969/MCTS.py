from cadquery import cq

# Create a sketch of a square with a length of 0.74999 units and a width of 0.73843 units.
result = cq.Workplane("XY").rect(0.74999, 0.73843)

# Extrude the square sketch to a height of 0.11078 units to create a solid.
result = result.extrude(0.11078)

# Apply a fillet of 0.038 units to the edges of the solid to create a rounded square shape.
result = result.fillet(0.038)

# Finalize the rounded square solid by checking for and resolving any geometric errors or inconsistencies and save the output as an STL file
result.val().exportStl("MCTS.stl")