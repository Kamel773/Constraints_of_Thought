from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.448905
width = 0.75
height = 0.375

dim_hole_length = 0.328467
dim_hole_width = 0.229927
extrude_depth = 0.136861
hole_spacing = 0.104015

# Create a sketch of the rectangular base plate
rect = cq.Workplane("XY").rect(length, width)

# Create sketches of the two rectangular holes with rounded corners
hole1 = cq.Workplane("XY").moveTo(length/2 - hole_spacing/2 - dim_hole_length/2, width/2 - dim_hole_width/2).rect(dim_hole_length, dim_hole_width)
hole2 = cq.Workplane("XY").moveTo(length/2 + hole_spacing/2 + dim_hole_length/2 - dim_hole_length, width/2 - dim_hole_width/2).rect(dim_hole_length, dim_hole_width)

# Extrude the sketches to form the 3D objects
rect_extruded = rect.extrude(extrude_depth).faces("+Z").fillet(0.01)
hole1_extruded = hole1.extrude(extrude_depth)
hole2_extruded = hole2.extrude(extrude_depth)

# Fillet the holes after extrusion
hole1_extruded = hole1_extruded.faces("+Z").fillet(0.01)
hole2_extruded = hole2_extruded.faces("+Z").fillet(0.01)

# Subtract the holes from the base plate
result = rect_extruded - hole1_extruded - hole2_extruded

# Save the result as an STL file
result.val().exportStl("Const.stl")