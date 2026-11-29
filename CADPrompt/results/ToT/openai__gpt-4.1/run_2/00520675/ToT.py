import cadquery as cq

# Parameters
height = 0.6
diameter = 1.5
radius = diameter / 2
shell_thickness = 0.075

# 1. Create the cylinder, base at z=0
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# 2. Shell the top face inward
# Find the top face (z = height)
top_face = cyl.faces(">Z")
cyl = top_face.shell(-shell_thickness)

# 3. Translate so base is centered at origin (move down by height/2)
cyl = cyl.translate((0, 0, -height/2))

# 4. Export as STL
cyl.val().exportStl("ToT.stl")