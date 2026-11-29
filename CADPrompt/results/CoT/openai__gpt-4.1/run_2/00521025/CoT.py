import cadquery as cq

# Prism dimensions
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25
prism_extra = 0.02  # Small extra extrusion for 'slightly' extrude

# Create the main rectangular prism, with a slight extrusion
prism = (
    cq.Workplane("XY")
    .rect(prism_length, prism_width)
    .extrude(prism_height + prism_extra)
)

# Hole dimensions & positioning
hole_length = 0.5
hole_width = prism_width  # matches prism width
hole_height = 0.075
hole_bottom_padding = 0.25

# Calculate hole position: center in X, Y; Z is bottom padding + half hole height
hole_center_z = hole_bottom_padding + hole_height / 2

# Create the hole (cut)
prism_with_hole = (
    prism.faces("<Z")  # select bottom face
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)  # center in X and Y
    .transformed(offset=(0, 0, hole_center_z))
    .rect(hole_length, hole_width)
    .extrude(hole_height, combine=False)
)

# Subtract the extruded hole from the main body
final_part = prism.cut(prism_with_hole)

# Translate the part for better visualization
final_part = final_part.translate((0, -0.25, 0.1))

# Export to STL
final_part.val().exportStl("CoT.stl")