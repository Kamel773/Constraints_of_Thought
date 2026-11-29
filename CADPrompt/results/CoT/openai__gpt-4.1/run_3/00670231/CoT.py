import cadquery as cq

# Define rectangle parameters
length = 0.9     # along X
width = 1.5      # along Y
height = 0.75    # extrusion height

# Define hole parameters
hole_diameter = 0.45
hole_offset = 0.075   # offset along X (to the left)

# Calculate center position for the hole (offset to the left)
hole_center_x = -hole_offset
hole_center_y = 0

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Add the hole (through all)
result = (
    result
    .faces("+Z")
    .workplane()  # Removed invalid centerOption
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("CoT.stl")
