import cadquery as cq

# Create a square of 0.02812 x 0.02812 units and extrude by 0.75 units
result = (
    cq.Workplane("XY")
      .rect(0.02812, 0.02812)
      .extrude(0.75)
)

# Export as STL
result.val().exportStl("ToT.stl")