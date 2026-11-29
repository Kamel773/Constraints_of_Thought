import cadquery as cq

# Step 1: Define the 2D right triangle profile with base 0.75 and height 0.75 in the ZX plane
base = 0.75
height = 0.75
thickness = 0.03

# Triangle vertices in the ZX plane (Y=0)
# Right triangle at origin: (0,0), (base,0), (0,height)
triangle_pts = [
    (0, 0),
    (base, 0),
    (0, height),
]

# Workplane in ZX plane (workplane 'XZ')
triangle_profile = cq.Workplane("XZ").polyline(triangle_pts).close()

# Step 2: Extrude the triangle profile by 0.03 units along the Y-axis to create the prism
prism = triangle_profile.extrude(thickness, both=False)

# Step 3: Translate the prism along the Y-axis so it is centered on Y
# The extrusion starts at Y=0 and goes to Y=thickness, so center by shifting by -thickness/2
prism = prism.translate((0, -thickness/2, 0))

# Export the result
prism.val().exportStl("Const.stl")