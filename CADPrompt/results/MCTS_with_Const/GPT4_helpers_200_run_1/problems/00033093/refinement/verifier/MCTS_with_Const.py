import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
d_hole = 0.072899
radius_hole = d_hole / 2
left_offset = 0.252909  # From left edge (X min)
right_offset = 0.127776 # From right edge (X max)
top_offset = 0.595655   # From top edge (Z max)

# Calculate centers of holes
# Plate center at (0, 0, 0), so:
# X: left edge is at -length/2, right edge at +length/2
x_left = -length/2 + left_offset
x_right = length/2 - right_offset
# Y: centered
hole_y = 0
# Z: top face is at +height/2, so move down by top_offset
z_hole = height/2 - top_offset

# Create the plate
result = cq.Workplane('XY').box(length, width, height)

# Cut both holes, placed precisely as requested
result = (
    result
    .faces('>Z')
    .workplane(origin=(0,0,0))  # XY plane at top face, z=+height/2
    .center(x_left, hole_y)
    .hole(d_hole, height)
    .center(x_right - x_left, 0)  # Move to right hole's X
    .hole(d_hole, height)
)

result.val().exportStl("MCTS_with_Const.stl")
