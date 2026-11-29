import cadquery as cq
import math

# Trapezium parameters
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
extrude_depth = 0.011084
top_edge_shift = 0.009237  # Shift of top edge to right (from bottom center)
final_left_shift = 0.018474  # Final translation to the left

# Calculate horizontal offset of top edge relative to bottom edge
# The bottom edge is from (-bottom_length/2, 0) to (bottom_length/2, 0)
# The top edge is from (-top_length/2, height) to (top_length/2, height),
# but is shifted to the right by top_edge_shift

# Compute the four points in order (clockwise)
bot_left = (-bottom_length/2, 0)
bot_right = (bottom_length/2, 0)
top_right = (top_length/2 + top_edge_shift, height)
top_left = (-top_length/2 + top_edge_shift, height)

# Create the 2D trapezium sketch
trapezium = (
    cq.Workplane("XY")
    .moveTo(*bot_left)
    .lineTo(*bot_right)
    .lineTo(*top_right)
    .lineTo(*top_left)
    .close()
)

# Extrude to create the plate
plate = trapezium.extrude(extrude_depth)

# Translate the plate to the left for final centering
result = plate.translate((-final_left_shift, 0, 0))

# Export to STL
result.val().exportStl("MCTS.stl")