import cadquery as cq

# Prism dimensions
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25

# Extrude amount (slight extrusion)
extrude_amount = 0.05  # Slight extrusion

# Hole dimensions
hole_length = 0.5
hole_width = 0.1  # Same as prism width
hole_height = 0.075
hole_bottom_padding = 0.25  # Distance from the base of the prism

# Create the main rectangular prism
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height)
    .faces("<Z")  # Select bottom face
    .workplane()
    .rect(prism_length, prism_width)
    .extrude(extrude_amount)
)

# Calculate the hole's center position
hole_center_z = (-prism_height/2) + hole_bottom_padding + (hole_height/2)

# Cut the rectangular hole
result = (
    prism
    .faces("<Y")  # Side face (to access the whole interior in case of width==hole_width)
    .workplane(centerOption="CenterOfMass")
    .center(0, hole_center_z)
    .rect(hole_length, hole_width)
    .cutBlind(hole_height)
)

# Translate the structure for better visualization (e.g., shift in X and Z)
final = result.translate((0.5, 0, 0.75))

# Export as STL
final.val().exportStl("ToT.stl")