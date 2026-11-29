import cadquery as cq

# Parameters
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # width (x direction)
rect_length = 0.7  # length (y direction)
rect_height = 0.2375  # extrusion height for rectangle (about half the cylinder height)
rect_thickness = 0.0275  # 'height' of the rectangle as a thin plate (sketched, but used for info)

# Step 1: Sketch a circle on the XY plane
result = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 2: On the top face, sketch a centered rectangle and extrude
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(rect_width, rect_length, forConstruction=False)
    .extrude(rect_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")