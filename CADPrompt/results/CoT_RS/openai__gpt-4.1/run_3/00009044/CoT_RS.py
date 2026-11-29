import cadquery as cq

# Step 1: Create main cylinder
cylinder = cq.Workplane("XY").circle(1.5/2).extrude(0.375)

# Step 2: Cut small circular hole at center
diameter_cutout = 0.237219
cylinder = cylinder.faces("<Z").workplane(centerOption='CenterOfBoundBox').hole(diameter_cutout)

# Step 3: Export as STL
cylinder.val().exportStl("CoT_RS.stl")