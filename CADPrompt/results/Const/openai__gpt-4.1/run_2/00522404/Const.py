import cadquery as cq

# Dimensions
base_length = 0.307377  # X direction
base_width = 0.307377   # Z direction
base_thickness = 0.012295  # Y direction

shaft_length = 0.307377  # X direction (same as base)
shaft_width = 0.184426   # Z direction (about half of base)
shaft_height = 0.737705  # Y direction (pillar body)

# Step 1: Create the base on XZ plane centered at (0,0,0)
base = (
    cq.Workplane("XZ")
      .center(0, 0)
      .rect(base_length, base_width)
      .extrude(base_thickness)
)

# Step 2-3: Create the pillar shaft rectangle, centered and sitting atop the base
# The base top face is at Y = base_thickness
shaft = (
    cq.Workplane("XZ")
      .center(0, 0)
      .workplane(offset=base_thickness)  # Move up to the top of the base
      .rect(shaft_length, shaft_width)
      .extrude(shaft_height)
)

# Step 4: Combine base and shaft
pillar = base.union(shaft)

# Export
pillar.val().exportStl("Const.stl")