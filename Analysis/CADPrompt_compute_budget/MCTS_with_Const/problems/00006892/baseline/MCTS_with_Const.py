import cadquery as cq

# Parameters
length = 1.5
width = 0.52105
height = 0.15789
semi_diam = 1.701232  # semi-circle diameter
semi_rad = semi_diam / 2

# Base rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Positioning: select the long face (+Y side)
# The slot will be centered along length (X) and along height (Z), with its flat face flush with +Y
# So, place the semi-circle centered at (0, width/2, 0) in the YZ plane

# Make the semi-circular profile
semi_circle = (
    cq.Workplane("YZ")
    .center(0, width/2)
    .center(0, 0)  # X=0, Y=width/2 in YZ plane
    .moveTo(0, 0)
    .radiusArc((semi_rad, 0), semi_rad)
    .radiusArc((0, 0), semi_rad)
    .close()
)

# Extrude the semi-circle through the height of the prism (thickness = prism height)
# The extrusion should be symmetric about the center height (Z=0), so set both directions
cut_solid = semi_circle.extrude(height, both=True)

# Cut the semi-circular slot from the main prism
result = result.cut(cut_solid)

# Export the result to STL
result.val().exportStl("MCTS_with_Const.stl")
