import cadquery as cq

# Create a long rectangular prism with given dimensions
length = 0.3
width = 0.7
height = 0.3

result = cq.Workplane('XY').box(length, width, height)

# Export to STL
result.val().exportStl('CoT.stl')
