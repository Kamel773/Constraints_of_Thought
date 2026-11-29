import cadquery as cq

# Parameters
diameter = 0.419231
radius = diameter / 2
height = 0.75

# Centers of the two circles (z=0 for the sketch plane)
c1 = (-0.09259, -0.022198)
c2 = (0.082574, 0.01872)

# Start a new workplane for sketching
result = (
    cq.Workplane("XY")
    .moveTo(*c1)
    .circle(radius)
    .moveTo(*c2)
    .circle(radius)
    .extrude(height)
)

# Export the result to STL
result.val().exportStl("CoT_RS.stl")