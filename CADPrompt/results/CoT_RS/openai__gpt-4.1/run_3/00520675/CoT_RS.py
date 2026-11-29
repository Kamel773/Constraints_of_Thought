import cadquery as cq

# Step 1: Create a cylinder with height 0.6 units and diameter 1.5 units (radius = 0.75)
cyl = cq.Workplane("XY").circle(0.75).extrude(0.6)

# Step 2: Shell the top face inward by 0.075 units
# The top face normal is in +Z direction, so select it
cyl = cyl.faces("+Z").shell(-0.075)

# Step 3: Translate so the base is centered at the origin (base is at Z=0, center is at Z=0.3), so move -0.3 in Z
cyl = cyl.translate((0, 0, -0.3))

# Export as STL
cyl.val().exportStl("CoT_RS.stl")