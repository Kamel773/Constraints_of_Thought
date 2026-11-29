import cadquery as cq

# Parameters
rect_length = 0.051687    # shorter edge (x-axis)
rect_width = 0.120604     # longer edge (y-axis)
trapezium_base = rect_length
trapezium_top = 0.025     # arbitrary, must be < rect_length and > 0
trapezium_height = 0.020  # arbitrary height for the trapezium
extrude_height = 0.75

# 1. Sketch the rectangle as a wire
rect_wire = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width, centered=True)
    .close()  # close ensures it's a wire
)

# 2. Sketch the isosceles trapezium as a wire
trapezium_base_y = -rect_width/2
trapezium_top_y = trapezium_base_y - trapezium_height
half_base = trapezium_base / 2
half_top = trapezium_top / 2

trapezium_pts = [
    ( -half_base, trapezium_base_y ),          # left base
    (  half_base, trapezium_base_y ),          # right base
    (  half_top,  trapezium_top_y ),           # right top
    ( -half_top,  trapezium_top_y )            # left top
]

trapezium_wire = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
)

# 3. Combine both wires into a single face
profile = (
    cq.Workplane("XY")
    .add(rect_wire.ctx.pendingWires[0])
    .add(trapezium_wire.ctx.pendingWires[0])
    .close()
    .consolidateWires()
    .toPending()
    .face()
)

# 4. Extrude the combined face
solid = profile.extrude(extrude_height)

# 5. Export the result as STL
solid.val().exportStl("Const.stl")