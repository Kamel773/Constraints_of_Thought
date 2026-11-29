import cadquery as cq

# Base square: 0.75 x 0.75 units, extruded 0.25 units
base = (
    cq.Workplane("XY")
    .rect(0.75, 0.75)
    .extrude(0.25)
)

# Small square parameters
small_size = 0.15  # 1/5 of 0.75
# Position: align top right corners
# The center of the small square should be at:
# (base_x/2 - small/2, base_y/2 - small/2) from the center
x_offset = (0.75 / 2) - (small_size / 2)
y_offset = (0.75 / 2) - (small_size / 2)

# Cut the small square (negatively extrude) from the top face
tot = (
    base.faces("+Z")
    .workplane()
    .center(x_offset, y_offset)
    .rect(small_size, small_size)
    .cutBlind(-0.5)
)

# Export as STL
tot.val().exportStl("ToT.stl")