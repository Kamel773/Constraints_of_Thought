import cadquery as cq

# Parameters
cyl_diameter = 1.27949
cyl_height = 1.0  # Arbitrary positive height, as not specified
slot_length = 0.787604
slot_width = 0.506095
slot_height = cyl_height + 0.2  # Ensure the slot cuts fully through

# Step 1: Create the main cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Create the rectangular prism (slot)
# Rectangle is centered on the XY plane, extruded through the cylinder
slot = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(slot_length, slot_width)
    .extrude(slot_height, both=True)
)

# Step 3 & 4: Subtract the slot from the cylinder
result = cylinder.cut(slot)

# Export the result
result.val().exportStl("Const.stl")