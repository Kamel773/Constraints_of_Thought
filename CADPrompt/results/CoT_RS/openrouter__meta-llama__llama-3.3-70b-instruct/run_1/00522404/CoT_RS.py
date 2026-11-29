from cadquery import cq

# Create a square base on the X-Z plane with dimensions 0.307377 units by 0.307377 units
base = cq.Workplane("XY").rect(0.307377, 0.307377)

# Extrude this square by 0.012295 units along the Y-axis
base = base.extrude(0.012295)

# Sketch a smaller rectangle centered at the same location as the square, with the same length of 0.307377 units but approximately half its width, around 0.184426 units
pillar = cq.Workplane("XY").rect(0.307377, 0.184426)

# Extrude this smaller rectangle by a significant amount, specifically 0.737705 units along the Y-axis, to form the main body of the pillar
pillar = pillar.extrude(0.737705)

# Combine the base and the pillar to form the final object
result = base.union(pillar)

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")