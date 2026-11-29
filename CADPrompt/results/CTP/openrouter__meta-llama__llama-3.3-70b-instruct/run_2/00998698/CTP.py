import cadquery as cq

# Create the initial shape
result = cq.Workplane('XY').rect(0.5, 0.433013).extrude(0.125).fillet(0.01)

# Create the hexagon shape
hexagon = cq.Workplane('XY').polygon(6, 0.25).extrude(0.75)

# Split the result with the hexagon
result = result.faces('<Z').workplane().split(hexagon.val().translate((0, 0.2165065, 0.125)), hexagon.val().translate((0, -0.2165065, 0.125)))

# Export the result as an STL file
result.val().exportStl("CTP.stl")