import cadquery as cq

# Create a cylinder with specified height and radius
result = cq.Workplane("XY").circle(0.014425).extrude(1.5)

# Export to STL
result.val().exportStl("ToT.stl")