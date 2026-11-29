import cadquery as cq

length = 0.668421
width = 0.334211
height = 0.668421
dia = 0.2625
radius = dia / 2

# Create the rectangle as a Workplane, not a Sketch
wp = cq.Workplane("XY").rect(length, width)
# Find the top-right corner (positive X, positive Y)
corner = wp.vertices("<X and >Y").workplane(offset=0).center(0, 0)
# Actually, we need to move the workplane to the corner
# Get corner coordinates for circle placement
x = length / 2
y = width / 2
result = cq.Workplane("XY") \
    .rect(length, width) \
    .extrude(height)
# Cut a cylinder at the top right corner (positive X, positive Y)
result = result.cut(
    cq.Workplane("XY")
    .center(x, y)
    .circle(radius)
    .extrude(height)
)
result.val().exportStl("MCTS_with_Const.stl")