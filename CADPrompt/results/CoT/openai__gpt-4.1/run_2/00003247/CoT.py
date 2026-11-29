import cadquery as cq

# Create a long rectangular prism with length=0.3, width=0.7, height=0.3 units
prism = cq.Workplane("XY").box(0.3, 0.7, 0.3)

# Export the result as an STL file
prism.val().exportStl("CoT.stl")