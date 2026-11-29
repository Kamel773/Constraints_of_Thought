import cadquery as cq

# Parameters
diameter = 0.419231
radius = diameter / 2
height = 0.75

# Positions for the two circle centers (z coordinate is for reference during extrusion)
pos1 = (-0.09259, -0.022198)
pos2 = (0.082574, 0.01872)

# Create a workplane and sketch two overlapping circles
sketch = (
    cq.Workplane("XY")
    .moveTo(*pos1)
    .circle(radius)
    .moveTo(*pos2)
    .circle(radius)
)

# Extrude the combined shape to the specified height
result = sketch.extrude(height)

# Export as STL
result.val().exportStl("CoT.stl")
