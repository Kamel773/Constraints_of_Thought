import cadquery as cq
# Define the diameter and height of the cylindrical object
_diameter = 0.419231
height = 0.75
# Calculate the radius of the circles
radius = _diameter / 2
# Create a sketch of two overlapping circles
sketch1 = cq.Workplane('XY').circle(radius).translate((-0.09259, -0.022198))
sketch2 = cq.Workplane('XY').circle(radius).translate((0.082574, 0.01872))
# Extrude the sketches to the specified height to form the cylindrical objects
cylindrical_object1 = sketch1.extrude(height)
cylindrical_object2 = sketch2.extrude(height)
# Position the cylindrical objects at the specified coordinates
first_cylinder = cylindrical_object1.translate((0, 0, height/2))
second_cylinder = cylindrical_object2.translate((0, 0, height/2))
# Create a union of the two cylinders to form a single, cohesive object
result = first_cylinder.union(second_cylinder)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")