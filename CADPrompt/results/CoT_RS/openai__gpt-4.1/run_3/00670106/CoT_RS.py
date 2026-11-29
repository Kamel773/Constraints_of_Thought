import cadquery as cq

# Create a cylinder with diameter 1.5 units and height 0.440903 units
# The cylinder will be created along the Z axis by default, so we will rotate it to align with X
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.440903)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

# Export as STL
cylinder.val().exportStl("CoT_RS.stl")