import cadquery as cq

# Create a rectangular prism with length=0.3, width=0.7, height=0.3 units
result = cq.Workplane("XY").box(0.3, 0.7, 0.3)

# Export to STL
result.val().exportStl("ToT.stl")