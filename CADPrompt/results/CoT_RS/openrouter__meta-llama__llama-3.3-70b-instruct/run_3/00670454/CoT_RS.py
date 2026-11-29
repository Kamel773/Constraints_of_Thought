from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(1.125, 1.5).extrude(0.039474)

# Add two small holes on the left side of the rectangle
result = result.faces('<Z').workplane().center(-0.5625, 0.75).circle(59211 / 2).cutThruAll()
result = result.faces('<Z').workplane().center(0.5625, -0.25).circle(59211 / 2).cutThruAll()

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")