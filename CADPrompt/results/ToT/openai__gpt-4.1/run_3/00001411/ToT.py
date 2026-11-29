import cadquery as cq

# Create a cylinder with height 1.5 and radius 0.014425
cylinder = cq.Workplane("XY").circle(0.014425).extrude(1.5)

# Export as STL
cylinder.val().exportStl("ToT.stl")