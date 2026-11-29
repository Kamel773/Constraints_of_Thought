import cadquery as cq

# Dimensions
main_length = 0.03547
main_width = 1.27689
main_height = 0.14188

hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

padding = 0.047292

def center_offset_y():
    # Center the part with additional offset
    return 0.111555

def center_offset_z():
    # Center the part in z-direction based on its height
    return -main_height / 2

# Sketch the base rectangle and extrude
plate = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Compute y positions for the holes (symmetrical about center)
hole_total_width = 2 * hole_width + padding
assert hole_total_width < main_width, "Holes and padding must fit within main plate."
hole_y_centers = [
    (padding + hole_width) / 2,
    -(padding + hole_width) / 2
]

# Place the holes along the Y direction, centered on X
for y in hole_y_centers:
    plate = (
        plate.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .center(0, y)
        .rect(hole_length, hole_width)
        .cutBlind(-hole_height)
    )

# Final translation: center in Y with offset, center Z
part = plate.translate((0, center_offset_y(), center_offset_z()))

# Export as STL
part.val().exportStl("CoT.stl")
