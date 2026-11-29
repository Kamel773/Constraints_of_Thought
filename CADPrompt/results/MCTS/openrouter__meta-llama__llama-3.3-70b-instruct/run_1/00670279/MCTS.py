from cadquery import cq

# Create a sketch of two concentric circles
ring = (cq.Workplane("XY")
           .circle(0.75, forConstruction=True)  # Outer circle radius
           .circle(0.75 - 0.013033)  # Inner circle radius
           .extrude(0.26068)  # Extrude along the y-axis to form the cylindrical ring
          )

# Position the resulting cylindrical ring to align with the y-axis for the final extrusion
ring = ring.translate((0, 0, 0))  # No translation needed in this case

# Extrude the resulting cylindrical ring along the y-axis as per the design requirements to finalize the object
final_object = ring

# Save the output as an STL file
final_object.val().exportStl("MCTS.stl")