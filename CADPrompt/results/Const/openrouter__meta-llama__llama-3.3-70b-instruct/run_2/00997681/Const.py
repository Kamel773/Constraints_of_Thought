from cadquery import cq

# Define the dimensions of the rectangular base
length = 0.058594
width = 0.75
height = 0.216797

# Calculate the fillet radius for the rounded corners
fillet_radius = height - 0.1875

# Create a 2D rectangle with the specified dimensions
rectangle = cq.Workplane("XY").rect(length, width)

# Extrude the 2D shape to create a 3D object
extruded_rectangle = rectangle.extrude(height)

# Modify two corners on one of the longer edges by adding rounded corners with the calculated fillet radius
filleted_rectangle = extruded_rectangle.edges(">|Z and (>|X or >|Y)").fillet(fillet_radius)

# Save the output as an STL file
filleted_rectangle.val().exportStl("Const.stl")