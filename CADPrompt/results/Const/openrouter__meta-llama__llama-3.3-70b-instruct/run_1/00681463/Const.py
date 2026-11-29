from cadquery import cq

# Define the dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0001  # decreased fillet radius to avoid BRep_API error

# Create a rectangular base plate
result = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height)
           )

# Fillet the edges along the length
result = result.edges('>X').fillet(fillet_radius)

# Export the result
result.val().exportStl("Const.stl")