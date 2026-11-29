import cadquery as cq

# Trapezium parameters
bottom_length = 0.628103
height = 0.722001
top_length = 0.240157
top_shift = 0.009237  # shift of top edge right from center
extrude_thickness = 0.011084
final_left_shift = 0.018474

# Compute the coordinates of the four vertices, starting from bottom left and going CCW
# Bottom edge: centered at (0,0)
bottom_left = (-bottom_length/2, 0)
bottom_right = (bottom_length/2, 0)
# Top edge: centered at (top_shift, height)
top_left = (top_shift - top_length/2, height)
top_right = (top_shift + top_length/2, height)

# Make the trapezium sketch
result = (
    cq.Workplane("XY")
    .polyline([bottom_left, bottom_right, top_right, top_left])
    .close()
    .extrude(extrude_thickness)
    .translate((-final_left_shift, 0, 0))
)

# Export as STL
result.val().exportStl("MCTS.stl")