from cadquery import cq

def create_pillar():
    # Create a square base on the X-Z plane with dimensions 0.307377 units by 0.307377 units
    base = cq.Workplane("XY").rect(0.307377, 0.307377).extrude(0.012295)
    
    # Sketch a smaller rectangle centered at the same location as the square, with the same length of 0.307377 units but approximately half its width, around 0.184426 units
    body = cq.Workplane("XY").rect(0.307377, 0.184426).extrude(0.737705)
    
    # Combine the base and the body to form the pillar
    pillar = base.union(body)
    
    return pillar

# Save the output with .val().exportStl("ToT.stl")
result = create_pillar()
result.val().exportStl("ToT.stl")