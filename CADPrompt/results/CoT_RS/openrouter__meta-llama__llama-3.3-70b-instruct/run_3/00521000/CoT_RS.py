from cadquery import cq

def create_ring():
    # Define the outer diameter and height of the ring
    outer_diameter = 1.5
    height = 0.010714
    
    # Calculate the inner diameter by subtracting 0.342858 units from the outer diameter
    inner_diameter = outer_diameter - 0.342858
    
    # Create the ring
    ring = (cq.Workplane("XY")
          .circle(outer_diameter/2).extrude(height)
          .faces("<Z").hole(inner_diameter/2)
          )
    
    # Define the diameter of the small circular holes
    hole_diameter = 0.105429
    
    # Calculate the radius from the center of the ring for the holes
    radius = (outer_diameter/2 - (outer_diameter - inner_diameter)/4)
    
    # Create three small circular holes in a triangular formation
    ring = (ring
           .faces("<Z").hole(hole_diameter/2)
           .translate((radius, 0, 0))
           .faces("<Z").hole(hole_diameter/2)
           .rotate((0, 0, 0), (0, 0, 1), 120)
           .faces("<Z").hole(hole_diameter/2)
           .rotate((0, 0, 0), (0, 0, 1), 120)
           .faces("<Z").hole(hole_diameter/2)
           )
    
    # Rotate the final object by -90 degrees around the Z-axis
    ring = ring.rotate((0, 0, 0), (0, 0, 1), -90)
    
    return ring

def main():
    ring = create_ring()
    ring.val().exportStl("CoT_RS.stl")

if __name__ == "__main__":
    main()
