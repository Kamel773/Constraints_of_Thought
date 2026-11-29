import cadquery as cq

# Create a cylinder with height 1.5 units and radius 0.014425 units
result = cq.Workplane("XY").circle(0.014425).extrude(1.5)

# Export the model to STL
result.val().exportStl("ToT.stl")