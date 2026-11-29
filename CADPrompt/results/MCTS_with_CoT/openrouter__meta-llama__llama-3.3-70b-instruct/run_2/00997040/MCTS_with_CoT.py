import cadquery as cq
# Create a new workplane
result = cq.Workplane('XY')
# Define the dimensions
length = 0.75
height = 0.0018
square_side_length = 0.021
smaller_square_side_length = 0.0192
extrude_depth = 0.84
# Sketch the thin rectangle as the base of the side profile
rect = result.rect(length, height, centered=True).val()
# Sketch the first square on top of the thin rectangle
square = rect.translate((0, height/2 + square_side_length/2))
# Sketch the first square on top of the thin rectangle
result = cq.Compound.makeCompound([rect, cq.Workplane('XY').rect(square_side_length, square_side_length, centered=True).translate((0, height/2 + square_side_length/2)).val()])
# Sketch the second square above the first square
result = cq.Compound.makeCompound([result, cq.Workplane('XY').rect(smaller_square_side_length, smaller_square_side_length, centered=True).translate((0, height/2 + square_side_length + smaller_square_side_length/2)).val()])
# Extrude the completed side profile sketch to a depth of about 20 times the width of the rectangle
result = result.extrude(extrude_depth)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")