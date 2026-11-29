import cadquery as cq

# Parameters
diameter = 1.5
radius = diameter / 2
height = 0.6
shell_thickness = 0.075

# 1. Create the base cylinder centered at (0, 0, 0) at its base
cylinder = (
    cq.Workplane('XY')
    .circle(radius)
    .extrude(height)
)

# 2. Shell the top face inward by 0.075 units
# First, get the top face (Z = height)
shelled = (
    cylinder
    .faces('>Z')  # Select the top face
    .shell(-shell_thickness)
)

# 3. Translate so that the base is centered at the origin (already is, since extrude is positive Z from XY plane)
# No additional translation needed.

# 4. Export as STL
shelled.val().exportStl("CoT_RS.stl")
