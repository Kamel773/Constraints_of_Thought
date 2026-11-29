from cadquery import cq

# Set the unit system to millimeters and degrees
# CadQuery defaults to millimeters

# Create a new CadQuery assembly
pipe = None

# Sketch the cross-section for the first half of the pipe
result1 = (cq.Workplane("XY")
             .circle(16.60715).extrude(24.2143)
             )

# Sketch the cross-section for the second half of the pipe
result2 = (cq.Workplane("XY").workplane(offset=24.2143)
             .circle(36.42855).extrude(32.1568)
             )

# Combine the two halves of the pipe
result = result1.union(result2)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")