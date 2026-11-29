from cadquery import cq

# Create the base object
base_obj = (cq.Workplane("XY")
              .rect(1.125, 1.5)
              .extrude(0.06))

# Create the slot on the top face of the base object
slot = (base_obj.faces("+Z").workplane()
         .rect(0.3825, 0.7575).cutThruAll())

# Save the result to an STL file
slot.val().exportStl("CoT.stl")