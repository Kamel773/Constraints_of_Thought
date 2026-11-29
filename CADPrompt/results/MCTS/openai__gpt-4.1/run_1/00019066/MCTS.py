import cadquery as cq

# Parameters
length = 0.345        # Length of the base rectangle
width = 0.0024        # Width of the base rectangle
base_thickness = 0.00375  # Extrusion height of base
rod_cross_x = width       # Rod cross-section (matches base width)
rod_cross_y = 0.0075      # Rod cross-section (other axis)
rod_height = 0.75 * length  # Height of the rod (3x base length)

# 1. Create the thin rectangular base
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(base_thickness)
)

# 2. Add a small rectangular rod at one (chosen as lower left) corner, pointing upward (positive Z)
# The rod's cross-section is rod_cross_x by rod_cross_y, height rod_height
# Place the rod at the lower left corner (min X, min Y) of the base
rod = (
    cq.Workplane("XY")
    .center(-length/2 + rod_cross_x/2, -width/2 + rod_cross_y/2)
    .rect(rod_cross_x, rod_cross_y)
    .extrude(rod_height)
)

# 3. Combine base and rod
result = base.union(
    rod.translate((0, 0, base_thickness))  # Position rod atop the base
)

# Export as STL
result.val().exportStl("MCTS.stl")