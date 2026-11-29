import cadquery as cq
# Step 1: Sketch the base circle (thermometer bulb)
bulb_diameter = 0.15
bulb_height = 0.0375
stem_length = 0.691425
stem_width = 0.093715
stem_height = 0.02625  # Slightly less than bulb height
# Create bulb as a cylinder
bulb = cq.Workplane('XY').circle(bulb_diameter / 2).extrude(bulb_height)
# Step 2 and 3: Create stem rectangle and position it so that one short edge is tangent to the cylinder's top edge
# The rectangle is extruded from the bulb's top face
# Find the Y position so that the rectangle's short edge (width) is tangent to the bulb
# Place the rectangle so its short edge (width) is tangent to the bulb at y = bulb_diameter/2
# The rectangle's center is at y = bulb_diameter/2 + stem_width/2
stem_offset_y = bulb_diameter / 2 + stem_width / 2
stem = (
    cq.Workplane('XY')
    .workplane(offset=bulb_height)
    .center(stem_length / 2, stem_offset_y)
    .rect(stem_length, stem_width)
    .extrude(stem_height)
)
# Union stem to bulb
thermo = bulb.union(stem)
# Rotate the assembly so the stem is oriented along the X axis (optional, based on 'proper orientation')
# Here, the stem already extends along the X axis, so no further rotation is needed.
# Export the solid
thermo.val().exportStl("MCTS_with_CoT.stl")