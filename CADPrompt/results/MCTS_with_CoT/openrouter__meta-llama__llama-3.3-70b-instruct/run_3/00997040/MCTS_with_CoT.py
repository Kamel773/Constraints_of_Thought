import cadquery as cq
# Define the dimensions
length = 0.75
height = 0.0018
square_side_length_1 = 0.021
square_side_length_2 = 0.0192
depth = 20 * length
# Create a new workplane
wp = cq.Workplane('XY')
# Sketch the thin rectangle
rect = wp.rect(length, height)
# Sketch the first square
square_1 = wp.move(0, height).rect(square_side_length_1, square_side_length_1)
# Sketch the second square
square_2 = wp.move(0, height + square_side_length_1).rect(square_side_length_2, square_side_length_2)
# Combine the sketches and extrude
result = wp.add(rect).add(square_1).add(square_2).extrude(depth)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")