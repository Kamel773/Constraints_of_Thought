from cadquery import cq

def create_ring():
    # Define the outer diameter and height of the ring
    outer_diameter = 1.5
    height = 0.010714
    
    # Calculate the inner diameter
    inner_diameter = outer_diameter - 0.342858
    
    # Create the ring
    ring = (cq.Workplane("XY")
            .circle(outer_diameter/2).extrude(height)
            .faces("<Z")
            .circle(inner_diameter/2).cutThruAll())
    
    # Define the diameter and position of the holes
    hole_diameter = 0.105429
    hole_radius = outer_diameter/2 - (outer_diameter - inner_diameter)/4
    
    # Create the holes in a triangular formation
    ring = (ring
            .faces(">Z")
            .workplane()
            .pushPoints([(hole_radius, 0), (-hole_radius/2, hole_radius*0.866), (-hole_radius/2, -hole_radius*0.866)])
            .hole(hole_diameter/2))
    
    # Rotate the ring by -90 degrees around the Z-axis
    ring = ring.rotate((0,0,1), (0,0,0), -90)
    
    return ring

# Save the output as an STL file
result = create_ring()
result.val().exportStl("CoT_RS.stl")