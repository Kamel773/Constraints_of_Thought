import cadquery as cq

# Block dimensions
length = 0.75
width = 0.1875
height = 0.00391

# Hole parameters
hole_diameter = 0.12512

# Create the rectangular block
result = cq.Workplane("XY").box(length, width, height)

# Cut a central hole
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")