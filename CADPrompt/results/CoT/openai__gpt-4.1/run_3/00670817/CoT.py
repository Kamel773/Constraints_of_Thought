import cadquery as cq

# Parameters
diameter_outer = 1.5
height = 0.113636
diameter_hole = 0.738636

# Step 1: Create the solid cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter_outer / 2)
    .extrude(height)
)

# Step 2: Cut the central hole
result = (
    cylinder
    .faces('>Z')  # Select the top face only
    .workplane(centerOption='CenterOfMass')
    .hole(diameter_hole, height)
)

# Export as STL
result.val().exportStl("CoT.stl")
