import cadquery as cq

# Base square (0.75 x 0.75 units), extruded 0.25 units high
base = (
    cq.Workplane('XY')
    .rect(0.75, 0.75)
    .extrude(0.25)
)

# Small square (0.15 x 0.15 units), positioned at the top-right corner
small_square_size = 0.15
# The bottom-left corner of the small square should be at (0.75 - 0.15, 0.75 - 0.15)
small_square_pos_x = (0.75 / 2) - (small_square_size / 2)
small_square_pos_y = (0.75 / 2) - (small_square_size / 2)
# Position relative to the center (since rect is centered at (0,0))
small_square_corner_x = (0.75 / 2)
small_square_corner_y = (0.75 / 2)
small_square_bl_x = small_square_corner_x - small_square_size
small_square_bl_y = small_square_corner_y - small_square_size
small_square_center_x = small_square_bl_x + small_square_size / 2
small_square_center_y = small_square_bl_y + small_square_size / 2

# Cut the small square negatively (downwards by 0.5 units)
result = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(small_square_center_x, small_square_center_y)
    .rect(small_square_size, small_square_size)
    .cutBlind(-0.5)
)

# Export the result to STL
result.val().exportStl('ToT.stl')