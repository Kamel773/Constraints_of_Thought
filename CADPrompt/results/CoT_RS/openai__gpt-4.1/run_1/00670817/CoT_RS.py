import cadquery as cq

# Step 1: Create a circle with diameter 1.5 units and extrude it to form a cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)  # radius = diameter / 2
    .extrude(0.113636)
)

# Step 2: Create a central hole with diameter 0.738636 units through the entire height
cylinder_with_hole = (
    cylinder
    .faces(">Z")    # Select the top face
    .workplane(centerOption="CenterOfMass")
    .hole(0.738636, depth=0.113636)
)

# Step 3: Export as STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")