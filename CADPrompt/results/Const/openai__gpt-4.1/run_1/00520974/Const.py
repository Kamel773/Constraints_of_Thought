import cadquery as cq

# Step 1: Define parameters for the square
side_length = 0.25
extrusion_length = 0.5

# Step 2: Create a square base and extrude
result = (
    cq.Workplane('XY')
      .rect(side_length, side_length)
      .extrude(extrusion_length)
)

# Export the solid to STL
result.val().exportStl("Const.stl")