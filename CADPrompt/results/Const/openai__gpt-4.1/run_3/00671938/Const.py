import cadquery as cq

# Step 1: Define primary dimensions
height = 0.75
diameter = 0.419231

# Step 2: Calculate radius
radius = diameter / 2

# Step 3,4,5: Define centers for the two circles in the XY plane
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Step 6: Create the 2D profile by union of the two circles
sketch = (
    cq.Workplane('XY')
    .moveTo(*center1).circle(radius)
    .moveTo(*center2).circle(radius)
)

# Step 7: Extrude the combined profile
solid = sketch.extrude(height)

# Step 8: Move the solid so that the centers of both circles are at Z == height/2
# The initial extrusion starts at Z=0, so we translate by height/2
solid = solid.translate((0, 0, height/2))

# Export the result
solid.val().exportStl("Const.stl")