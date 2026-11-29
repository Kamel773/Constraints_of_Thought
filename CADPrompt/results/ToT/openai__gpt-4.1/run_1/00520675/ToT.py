import cadquery as cq

# Create a cylinder with diameter 1.5 and height 0.6
cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.6)

# Find the top face (highest Z)
top_face = cyl.faces("+Z").val()

# Shell the top face inward by 0.075 units
cyl = cyl.faces("+Z").shell(-0.075)

# Translate so that the base is centered at the origin (base at Z=0)
cyl = cyl.translate((0, 0, -0.6/2))

# Export to STL
cyl.val().exportStl("ToT.stl")