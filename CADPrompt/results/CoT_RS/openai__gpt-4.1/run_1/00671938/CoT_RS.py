import cadquery as cq

# Parameters
diameter = 0.419231
radius = diameter / 2
height = 0.75

# Circle centers (XY only)
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Start a 2D workplane
sketch = (
    cq.Workplane("XY")
    .moveTo(center1[0], center1[1])
    .circle(radius)
    .moveTo(center2[0] - center1[0], center2[1] - center1[1])
    .circle(radius)
)

# Extrude the sketch to the specified height
result = sketch.extrude(height)

# Export to STL
result.val().exportStl("CoT_RS.stl")