import cadquery as cq

# Parameters
length = 0.668421
width = 0.334211
height = 0.668421
circle_diameter = 0.2625

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# The circle cutout will be at the top-right corner (on the top face)
# Top-right corner position (relative to center):
# X = +length/2, Y = +width/2
# Move the circle center so that its quadrant coincides with the corner
# That is, the circle center is offset inward by radius from the outer edges
circle_radius = circle_diameter/2
cutout_center_x = (length/2) - circle_radius
cutout_center_y = (width/2) - circle_radius

# Cut the circle down through the height of the block
result = (
    result.faces(">Z")
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .circle(circle_radius)
    .cutThruAll()
)

# Export to STL
result.val().exportStl("CoT.stl")