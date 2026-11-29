from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.448905
width = 0.75
height = 0.375

# Create a sketch of the rectangular base plate
rect = cq.Workplane("XY").rect(length, width)

# Define the dimensions of the rectangular holes
hole_length = 0.328467
hole_width = 0.229927

# Create two symmetrical rectangular holes within the rectangle
hole1 = cq.Workplane("XY").rect(hole_length, hole_width).translate((-(length - hole_length) / 2 - 0.0520075, 0))
hole2 = cq.Workplane("XY").rect(hole_length, hole_width).translate(((length - hole_length) / 2 + 0.0520075, 0))

# Extrude the sketch to form the 3D cinder block-like object
extrusion_depth = 0.136861
base_plate = rect.extrude(extrusion_depth)
hole1 = hole1.extrude(extrusion_depth)
hole2 = hole2.extrude(extrusion_depth)

# Apply rounded corners to the holes
hole1 = hole1.fillet(0.01)
hole2 = hole2.fillet(0.01)

# Subtract the holes from the base plate
result = base_plate - hole1 - hole2

# Save the result as an STL file
result.val().exportStl("Const.stl")