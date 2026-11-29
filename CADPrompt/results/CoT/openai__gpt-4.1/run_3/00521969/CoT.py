import cadquery as cq

# Parameters
total_length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038
corner_radius = fillet_radius  # Use the same radius for rounded corners

# Create a rounded rectangle (rectangle with filleted corners)
result = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
    .edges('|Z')  # Only horizontal edges (lowest and top faces perimeter)
    .fillet(corner_radius)  # Round the vertical edges
)

# Export the result as STL
result.val().exportStl("CoT.stl")
