import cadquery as cq

# Create a workplane, draw a circle of radius 0.75, and extrude by 0.20923 units
result = (
    cq.Workplane("XY")
    .circle(0.75)
    .extrude(0.20923)
)

# Export as STL
result.val().exportStl("ToT.stl")