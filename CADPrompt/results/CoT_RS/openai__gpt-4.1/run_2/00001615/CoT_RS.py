import cadquery as cq

# Parameters
diameter = 0.6
radius = diameter / 2
height = 1.5

cut_length = 0.235  # Approx 1/4th the diameter
cut_width = diameter  # Equal to cylinder diameter
cut_height = 0.292  # Approx 1/5th the height

# Create the base cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Create the rectangular cut
# The cut will be centered along X, and width along Y. Its bottom will be at (height - cut_height)
# so that it starts at the top and extends downwards.
cut_box = (
    cq.Workplane("XY")
    .center(0, 0)
    .box(cut_length, cut_width, cut_height, centered=(True, True, False))
    .translate((0, 0, height - cut_height))
)

# Subtract the cut from the cylinder
result = cylinder.cut(cut_box)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")