import cadquery as cq

# Step 1: Create the base cylinder
diameter = 1.27949
height = 1  # Default height, since not specified
cylinder = cq.Workplane("XY").circle(diameter / 2).extrude(height)

# Step 2: Cut a central rectangular hole
rect_length = 0.787604
rect_width = 0.506095
# Centered rectangle sketch on the top face, cut through all
result = cylinder.faces("<Z").workplane().rect(rect_length, rect_width).cutThruAll()

# Export as STL
result.val().exportStl("CoT_RS.stl")
