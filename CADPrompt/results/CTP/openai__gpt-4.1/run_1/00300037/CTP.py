import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_height = 0.165929
sq_x = 0.126106
sq_y = 0.225664
sq_height = 0.165929
overlap = 0.02

# Create U-profile base as a 2D wire, then extrude
u_outer = cq.Workplane('XY').rect(u_length, u_width)
u_inner = cq.Workplane('XY').rect(u_length - u_width * 2, u_width - overlap * 2)
# Correctly create the U profile wire by subtracting the inner from the outer
u_profile_wire = u_outer.cut(u_inner)
# Extrude the 2D U-profile wire to make a solid
u_solid = u_profile_wire.extrude(u_height)

# Create left and right rectangles and extrude
left_sq = (
    cq.Workplane('XY')
    .center(-u_length / 2 + sq_x / 2, -u_width / 2 + sq_y / 2)
    .rect(sq_x, sq_y)
    .extrude(sq_height)
)
right_sq = (
    cq.Workplane('XY')
    .center(u_length / 2 - sq_x / 2, -u_width / 2 + sq_y / 2)
    .rect(sq_x, sq_y)
    .extrude(sq_height)
)

result = u_solid.union(left_sq).union(right_sq)
result.val().exportStl('CTP.stl')