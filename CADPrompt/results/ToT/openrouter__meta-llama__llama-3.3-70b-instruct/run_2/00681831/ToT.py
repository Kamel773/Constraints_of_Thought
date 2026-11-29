from cadquery import cq

cq = cq
# Define the parameters
radius = 0.955953 / 2
width = 0.295686
base_length = 0.163062
offset = 0.698688
height = (0.955953 - offset)

# Create a new CADQuery assembly
result = (cq.Workplane("XY").circle(radius).extrude(width)
      .faces("<Z").rect(base_length, height, centered=False).cutThruAll())

# Translate the cylinder to the desired position
cylinder = result.translate((0, width/2, -0.272116))

# Export the result as an STL file
cylinder.val().exportStl("ToT.stl")