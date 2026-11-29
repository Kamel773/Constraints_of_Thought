import cadquery as cq

# Dimensions
base_length = 0.75  # length of the U base
u_width = 0.3       # width between U arms
wall_thickness = 0.075  # thickness of the U arms and base
base_height = 0.15
arm_height = 0.45
cap_extra_width = 0.45  # amount wider than U arms for the cap

# Create the base of the U
base = (
    cq.Workplane("XY")
    .rect(base_length, wall_thickness)
    .extrude(base_height)
)

# Create the two arms of the U
arm_length = (base_length - u_width) / 2
arm1 = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=((-(base_length-u_width)/2)/2, (u_width/2)+(wall_thickness/2), 0))
    .rect(arm_length, wall_thickness)
    .extrude(arm_height-base_height)
)
arm2 = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=((base_length-u_width)/2/2, -(u_width/2)-(wall_thickness/2), 0))
    .rect(arm_length, wall_thickness)
    .extrude(arm_height-base_height)
)

# Join base and arms
bracket = base.union(arm1).union(arm2)

# Cap rectangle (crossbar) - close the U and extend width
cap_width = u_width + cap_extra_width
cap_length = wall_thickness
cap_offset_y = 0  # centered
cap_offset_x = 0  # centered
cap_z = arm_height
cap = (
    cq.Workplane("XY")
    .workplane(offset=cap_z)
    .rect(cap_width, cap_length)
    .extrude(wall_thickness)
)

# Move the cap so its center aligns with the top of the U arms
cap = cap.translate((0, 0, 0))

# Combine everything
final = bracket.union(cap)

# Export as STL
final.val().exportStl("ToT.stl")