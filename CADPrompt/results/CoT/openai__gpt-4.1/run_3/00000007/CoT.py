import cadquery as cq

# Create a workplane on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.75)                 # Draw circle with radius 0.75
    .extrude(0.20923)             # Extrude the circle by 0.20923 units
)

# Export the result as STL
result.val().exportStl("CoT.stl")