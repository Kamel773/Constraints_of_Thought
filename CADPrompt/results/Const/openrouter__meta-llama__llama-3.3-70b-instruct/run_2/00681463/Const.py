from cadquery import cq

# Define the dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Create a rectangular base plate with specified dimensions
rectangular_base = (cq.Workplane("XY")
                         .rect(length, width)
                         .extrude(height))

# Filleting the edges along the length to smooth the corners
fillet_edges = rectangular_base.edges('>X')

# Apply the fillet operation to the rectangular base plate
result = rectangular_base.fillet(fillet_radius)

# Export the result as an STL file
result.val().exportStl("Const.stl")