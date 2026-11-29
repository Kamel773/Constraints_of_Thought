from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Create the base object
base = (cq.Workplane("XY")
           .rect(1.125, 1.5)
           .extrude(0.06))

# Create the slot
slot = (cq.Workplane("XY")
         .rect(0.3825, 0.7575)
         .extrude(-0.03))

# Position the slot at the center of the top face of the base object
slot = slot.translate((1.125/2 - 0.3825/2, 1.5/2 - 0.7575/2, 0.06))

# Cut the slot out of the base object
result = base.cut(slot)

# Export the result as an STL file
result.val().exportStl("CoT.stl")