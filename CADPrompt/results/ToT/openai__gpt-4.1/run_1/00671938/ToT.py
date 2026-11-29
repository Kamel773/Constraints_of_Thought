import cadquery as cq

# Parameters
diameter = 0.419231
radius = diameter / 2
height = 0.75

# Positions for the circle centers
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Create sketch with two circles
sketch = (
    cq.Workplane('XY')
    .moveTo(*center1)
    .circle(radius)
    .moveTo(*center2)
    .circle(radius)
)

# Extrude the overlapping circles to the specified height
result = sketch.extrude(height)

# Export to STL
result.val().exportStl("ToT.stl")