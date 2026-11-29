import cadquery as cq

# Step 1: Define geometric parameters
height = 0.75
diameter = 0.419231

# Step 2: Compute the radius
radius = diameter / 2

# Step 3: Define centers for the two circles (XY plane)
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Step 4: Create a new sketch and add the two circles
sketch = (
    cq.Workplane("XY")
    .moveTo(center1[0], center1[1]).circle(radius)
    .moveTo(center2[0] - center1[0], center2[1] - center1[1]).circle(radius)
)

# Step 5: Extrude the unioned 2D profile to the specified height
solid = sketch.extrude(height)

# Step 6: Compute centroid of the two base circles for correct Z positioning
centroid_x = (center1[0] + center2[0]) / 2
centroid_y = (center1[1] + center2[1]) / 2
centroid_z = height / 2

# Step 7: Move the solid so that both constituent cylinders are correctly centered in Z
# The default extrusion is from Z=0 to Z=height, so move to Z=height/2
solid = solid.translate((0, 0, -height / 2))  # Move so base is at Z=-height/2, center at Z=0
solid = solid.translate((centroid_x, centroid_y, centroid_z))

# Export
solid.val().exportStl("Const.stl")