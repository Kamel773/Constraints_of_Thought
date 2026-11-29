import cadquery as cq

# Dimensions
width = 0.333333        # width of bracket (short leg of L)
height = 0.083333       # height (thickness) of bracket
length = 0.666667       # length of bracket (long leg of L)
thickness = height      # thickness of the L shape (extrusion)

# Create the vertical leg
vertical_leg = cq.Workplane("XY").rect(width, height).extrude(thickness)

# Create the horizontal leg (long leg of L), offset from the end of the vertical leg
horiz_offset = (length - width) / 2 + width / 2
horizontal_leg = (
    cq.Workplane("XY")
    .transformed(offset=(horiz_offset, 0, 0))
    .rect(length - width, height)
    .extrude(thickness)
)

# Union the two solids
result = vertical_leg.union(horizontal_leg)

# Export as STL
result.val().exportStl("MCTS.stl")