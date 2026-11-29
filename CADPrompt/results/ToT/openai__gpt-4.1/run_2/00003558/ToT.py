import cadquery as cq

# Dimensions in units
length = 0.59437
width = 0.44577
height = 0.37148

# Create the rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Export to STL
result.val().exportStl("ToT.stl")