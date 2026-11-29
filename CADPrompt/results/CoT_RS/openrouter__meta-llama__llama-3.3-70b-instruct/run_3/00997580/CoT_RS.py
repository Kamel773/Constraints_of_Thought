from cadquery import cq

# Create the base object
base_obj = (cq.Workplane("XY").rect(1.125, 1.5).extrude(0.06))

# Create the slot
slot = (cq.Workplane("XY").rect(0.3825, 0.7575).extrude(-0.03))

# Position the slot on the top face of the base object
slot = slot.translate((0, 0, 0.06 - 0.03 / 2))

# Subtract the slot from the base object
result = base_obj.cut(slot)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")