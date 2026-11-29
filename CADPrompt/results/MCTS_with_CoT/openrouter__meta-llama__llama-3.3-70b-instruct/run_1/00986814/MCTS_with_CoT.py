import cadquery as cq
# Create a sketch of the rectangle with dimensions of length 0.25 units and width 0.75 units.
rect = cq.Workplane('XY').rect(0.25, 0.75)
# Extrude the rectangle sketch to a height of 0.02 units to form the base solid.
base_solid = rect.extrude(0.02)
# Draw two small circles on one end of the rectangle, ensuring they are next to each other, to create the sketches for the cylindrical features.
cyl1 = cq.Workplane('XY').moveTo(0.1, 0.35).circle(0.035).extrude(0.04)
cyl2 = cq.Workplane('XY').moveTo(0.1, 0.1).circle(0.035).extrude(0.04)
# Extrude the circle sketches upwards by the cylinder's height of 0.04 units to form two small cylinders on the rectangle.
result = base_solid.union(cyl1).union(cyl2)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")