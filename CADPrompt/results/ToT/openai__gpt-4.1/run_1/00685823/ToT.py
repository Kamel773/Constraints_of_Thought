import cadquery as cq

# Dimensions
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625  # 70% of 0.375
radius = diameter / 2

# Create initial square block (as a rectangle in the XY plane)
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Position of the top-right corner (relative to center at (0,0))
# For a rectangle centered at (0,0):
# X: +length/2
# Y: +width/2
center_x = length / 2
center_y = width / 2

# Subtract the quarter-circle cutout from the top-right corner
# The circle's center is at the corner itself
cutout = (
    cq.Workplane("XY")
    .center(center_x, center_y)
    .circle(radius)
    .extrude(height)
)

# Subtract the circular cutout
final = result.cut(cutout)

# Export to STL
final.val().exportStl("ToT.stl")