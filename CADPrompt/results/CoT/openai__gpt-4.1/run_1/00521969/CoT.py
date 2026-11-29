import cadquery as cq

# Parameters
total_length = 0.74999
width = 0.73843
extrude_height = 0.11078
corner_radius = 0.038
fillet_radius = 0.038

# Create a rounded rectangle on the XY-plane
result = (
    cq.Workplane("XY")
    .rect(total_length, width, forConstruction=False)
    .extrude(extrude_height)
    .edges("|Z").fillet(corner_radius)  # Fillet only vertical (side) edges
)

# Export the result as STL
result.val().exportStl("CoT.stl")