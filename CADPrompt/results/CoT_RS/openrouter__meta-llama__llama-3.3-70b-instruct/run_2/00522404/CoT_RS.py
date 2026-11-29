from cadquery import cq

# Create a square base on the X-Z plane
base = cq.Workplane('XZ').rect(0.307377, 0.307377).extrude(0.012295)

# Sketch a smaller rectangle centered at the same location as the square
body = cq.Workplane('XZ').rect(0.307377, 0.184426).extrude(0.737705)

# Combine the base and the body to form the pillar
pillar = base.union(body)

# Save the pillar as an STL file
pillar.val().exportStl('CoT_RS.stl')