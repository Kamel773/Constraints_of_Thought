from cadquery import cq

# Create a new CadQuery script
result = cq.Workplane("XY").moveTo(0.260308 / 2, 0).circle(0.489821).moveTo(-0.260308 / 2, 0).circle(0.489821)

# Add two smaller overlapping circles to the existing sketch
result = result.moveTo(0.260308 / 2, 0).circle(0.319623).moveTo(-0.260308 / 2, 0).circle(0.319623)

# Extrude the resulting 2D shape to a height of 0.006808 units to form the 3D object
result = result.extrude(0.006808)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")