import cadquery as cq

# Parameters
total_length = 0.337772  # X direction
total_width = 0.75       # Y direction
base_height = 0.021792   # Z direction
margin = 0.01816
extrude_amount = 0.005    # Additional extrusion for the 'U' shape

# Start with the base
base = cq.Workplane("XY").box(total_length, total_width, base_height)

# Dimensions for the cutout (smaller rectangle)
cutout_length = total_length - 2 * margin  # Leaves margin on left and right
cutout_width = total_width - margin        # Leaves margin at the top only (open at the bottom for U-shape)

# The cutout is centered in X, but shifted in Y to create a U-shape (open at bottom)
cutout_center_y = (margin/2)  # Shift up by half the margin, so top margin is correct

# Subtract the cutout to form the U shape
u_shape = (
    base.cut(
        cq.Workplane("XY")
        .center(0, cutout_center_y)  # Shift up so cutout leaves top margin
        .rect(cutout_length, cutout_width)
        .extrude(base_height + 0.001)  # Slightly larger than base to ensure cutout
    )
)

# Optionally, extrude the U-shape by a small amount to create the final 3D object
# Fix: Start a new workplane on the bottom face and draw a rectangle to extrude upwards
final_object = (
    u_shape.faces("<Z").workplane(centerOption="CenterOfMass")
    .rect(total_length, total_width)
    .extrude(extrude_amount)
)

# Export as STL
final_object.val().exportStl("CoT_RS.stl")
