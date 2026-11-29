import cadquery as cq
# Define the dimensions and positions of the rectangular and triangular parts of the pentagonal shape
rect_height = 0.2727275
rect_length = 0.477273
tri_base = 0.204545
prism_width = 0.75
# Create a sketch of the pentagonal shape with a rectangular lower part and a triangular upper part
pentagon = (cq.Workplane("XY")
              .rect(rect_length, rect_height)
              .extrude(prism_width)
              .faces("<Z")
              .workplane()
              .moveTo((rect_length - tri_base) / 2, 0)
              .lineTo((rect_length + tri_base) / 2, 0)
              .lineTo(rect_length / 2, rect_height)
              .close()
              .extrude(prism_width)
              .faces(">Z")
              .fillet(0.01)
              )
# Extrude the pentagonal shape to create a pentagonal prism with a width of 0.75 units
result = pentagon
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")