import cadquery as cq

# Step 1: Create a cylinder with height 0.6 and diameter 1.5
cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.6)

# Step 2: Shell the top face inward by 0.075 units
# Select the top face by its normal direction (+Z)
cyl = cyl.faces("+Z").shell(-0.075)

# Step 3: Translate so the base is centered at the origin
# By default, the cylinder's base is at Z=0, so move it by -0.6/2
cyl = cyl.translate((0, 0, -0.6/2))

# Export as STL
cyl.val().exportStl("CoT.stl")
