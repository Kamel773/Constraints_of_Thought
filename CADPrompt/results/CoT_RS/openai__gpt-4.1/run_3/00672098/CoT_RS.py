import cadquery as cq

# Dimensions
overall_length = 0.337772  # X direction
overall_width = 0.75        # Y direction
base_height = 0.021792      # Z direction
margin = 0.01816            # Margin on left, right, and top
extrude_height = 0.01       # Additional extrusion for the U-shape (can be adjusted)

# Calculate the inner rectangle (to subtract)
inner_length = overall_length - 2 * margin
inner_width = overall_width - margin  # Only margin at the top, open at the bottom

# Start with the base
result = (
    cq.Workplane("XY")
    .box(overall_length, overall_width, base_height, centered=(True, True, False))
)

# Create the cutout (the slot to form the U)
# Position: center horizontally, shifted upward (Y) by margin/2
cutout = (
    cq.Workplane("XY")
    .center(0, margin/2)
    .rect(inner_length, inner_width, centered=True)
    .extrude(base_height + 1e-3)  # Extrude a bit more than the base to ensure cut
)

# Subtract the cutout
u_shape = result.cut(cutout)

# FIX: When extruding from a face, you need to create a new sketch/profile on the face
# (workplane().rect(...).extrude(...)), not just workplane().extrude(...)
# Let's create a sketch of the U-shape on the top face and extrude that
# But what you want is probably to extrude the 'wall' portion, not fill the middle
# So: extrude the outer rectangle, subtract the inner rectangle (on top face)

final = (
    u_shape
    .faces("+Z")
    .workplane()
    .rect(overall_length, overall_width, centered=True)
    .rect(inner_length, inner_width, centered=True)
    .cutBlind(-extrude_height)
)

# Save as STL
final.val().exportStl("CoT_RS.stl")
