from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.74801, 0.00875).extrude(0.03125)

# Create a small rectangular cutout towards the bottom right side of the original rectangle
result = result.faces("+Z").workplane().move(0.01875, -0.003875).rect(0.1625, 0.0125).cutThruAll()

# Save the result to an STL file
result.val().exportStl("CoT.stl")