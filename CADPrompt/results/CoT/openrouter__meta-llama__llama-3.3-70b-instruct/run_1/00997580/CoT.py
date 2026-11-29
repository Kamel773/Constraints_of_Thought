from cadquery import cq

# Create the base object
base_obj = (cq.Workplane("XY")
              .rect(1.125, 1.5)
              .extrude(0.06))

# Create the slot
slot = (cq.Workplane("XY")
         .transformed(offset=(0, 0, 0.06))  # Move to the top face
         .rect(0.3825, 0.7575).center(0, 0)  # Center the slot
         .extrude(-0.03))  # Negatively extrude to create the slot

# Subtract the slot from the base object
result = base_obj.cut(slot)

# Save the result as an STL file
result.val().exportStl("CoT.stl")