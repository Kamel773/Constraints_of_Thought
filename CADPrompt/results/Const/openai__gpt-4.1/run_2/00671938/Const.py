import cadquery as cq

# Step 1: Define the overall height and diameter
height = 0.75
diameter = 0.419231

# Step 2: Calculate the radius
radius = diameter / 2

# Step 4 & 5: Define the centers of the circles
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Step 3, 6: Create a 2D sketch with two overlapping circles on the XY plane at z=0
sketch = (
    cq.Workplane('XY')
    .moveTo(center1[0], center1[1]).circle(radius)
    .moveTo(center2[0] - center1[0], center2[1] - center1[1]).circle(radius)
)

# Step 7: Extrude the profile to the specified height
solid = sketch.extrude(height)

# Step 8: Center the object so that its midplane is at z = height/2
solid = solid.translate((0, 0, -height/2))

# Export the final solid
solid.val().exportStl("Const.stl")