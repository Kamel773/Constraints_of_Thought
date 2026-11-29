import cadquery as cq

base_length = 0.9375
base_width = 1.5
base_height = 0.375
l_arm1_length = 0.234375
l_arm1_height = 0.328125
l_arm2_length = base_length
l_extrude_height = base_height

# Create the base solid
base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

# Create L shape arms on the XY plane (2D), then combine and extrude
l1_2d = (
    cq.Workplane('XY')
    .center(-base_length/2 + l_arm1_length/2, -base_width/2 + l_arm1_height/2)
    .rect(l_arm1_length, l_arm1_height)
    .consolidateWires()
    .close()  # Ensure the wire is closed (usually not needed for rect, but explicit)
)
l2_2d = (
    cq.Workplane('XY')
    .center(0, -base_width/2 + l_arm1_height/2)
    .rect(l_arm2_length, l_arm1_height)
    .consolidateWires()
    .close()
)
# Use each().union() to create solids, since union expects solids, not wires
l1_2d_solid = l1_2d.extrude(l_extrude_height)
l2_2d_solid = l2_2d.extrude(l_extrude_height)
lshape_3d = l1_2d_solid.union(l2_2d_solid)

# Move the L-shape to rest on top of base
lshape_3d = lshape_3d.translate((0, 0, base_height))

# Union the L-shape arm with the base
result = base.union(lshape_3d)

# Move the final object up by half base_height if desired
result = result.translate((0, 0, base_height/2))

# Export the result as STL
result.val().exportStl('CTP.stl')