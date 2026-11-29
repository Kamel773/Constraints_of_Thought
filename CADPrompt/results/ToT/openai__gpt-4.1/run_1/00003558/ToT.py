import cadquery as cq

# Create a rectangular prism with the given dimensions (length, width, height)
length = 0.59437
width = 0.44577
height = 0.37148

result = cq.Workplane("XY").box(length, width, height)

# Export to STL
result.val().exportStl("ToT.stl")