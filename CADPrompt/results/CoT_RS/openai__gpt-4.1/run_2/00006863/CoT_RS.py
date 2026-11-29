import cadquery as cq

# Create a rectangle centered at the origin in the XY plane
length = 0.66788  # X direction
width = 0.75     # Y direction
height = 0.32847 # Extrusion height (Z direction)

result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width, centered=True)
    .extrude(height)
)

# Export the result to STL file
result.val().exportStl("CoT_RS.stl")