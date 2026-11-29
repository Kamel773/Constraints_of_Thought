import cadquery as cq
# Define the dimensions and positions of the rectangular and triangular parts of the pentagonal shape.
rect_height = 0.2727275
rect_length = 0.477273
tri_base = 0.204545
prism_width = 0.75
# Create a sketch of the rectangular lower part.
rect = (cq.Workplane("XY")
         .rect(rect_length, rect_height)
         .extrude(prism_width))
# Create a sketch of the triangular upper part.
tri = (cq.Workplane("XY")
         .rect(tri_base, rect_height)
         .extrude(prism_width))
# Use the union method to combine the rectangular and triangular parts into a single solid.
result = rect.union(tri)
# Extrude the pentagonal shape to create a pentagonal prism with a width of 0.75 units.
result = result.faces(">Z").fillet(0.1)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")