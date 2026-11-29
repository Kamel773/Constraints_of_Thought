import cadquery as cq

length = 0.75
width = 0.5
height = 0.375
cutout_diameter = 0.5357
cutout_radius = cutout_diameter / 2

# Create the base solid
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Make slot cut on >X face
slot_length = cutout_diameter  # slot major axis
slot_width = cutout_radius * 2  # slot minor axis

# The center of the face is at (length/2, 0, height/2) for '>X' face
slot_center = (height/2, 0)  # On >X face, local coordinates (Y,Z)

result = (
    result
    .faces('>X')
    .workplane(origin=slot_center)
    .slot2D(slot_length, slot_width)
    .cutBlind(-length)
)

# Export STL
result.val().exportStl("CTP.stl")