import cadquery as cq

length = 0.47368
width = 0.31579
height = 0.75
hole_dia = 0.196206
hole_top_offset = 0.146132
slit_width = 0.007895
slit_depth = 0.196132

# Create the main block
result = cq.Workplane("XY").box(length, width, height)

# Create the through hole, with its top offset below the top surface
block_top_z = height / 2
hole_top_z = block_top_z - hole_top_offset
hole_depth = height - hole_top_offset  # Ensures the hole starts 0.146132 units below the top and goes through

result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(0,0).transformed(offset=(0,0,-hole_top_offset)).hole(hole_dia, hole_depth)

# Create the slit: it starts at the hole's top edge and goes to the nearest (shorter) rectangle edge
# The slit is on the Y axis, starting at the circle edge and going to the rectangle edge (shorter side is width)
slit_start_y = hole_dia / 2
slit_end_y = width / 2
slit_length = slit_end_y - slit_start_y
slit_center_y = slit_start_y + (slit_length / 2)

slit_profile = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .rect(slit_width, slit_length)
)

# Cut the slit starting from the top surface going down to slit_depth
result = result.faces(">Z").workplane(centerOption="CenterOfMass").cut(slit_profile.extrude(-slit_depth))

result.val().exportStl("MCTS_with_Const.stl")
